# EAC IMAGE_IMPORT_DIRECTORY Full Byte-Dump

Generated: 2026-11-23 15:37:05

| binary | DLLs imported | total funcs |
|---|---:|---:|
| driver | 1 | 1 |
| bdll | 0 | 0 |
| adll | 2 | 31 |
| eossdk | 29 | 536 |
| launcher | 14 | 419 |
| svc | 9 | 245 |

## driver

### `FLTMGR.SYS` - 1 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h178 | `FltRegisterFilter` | `0x14031de78` |

## adll

### `KERNEL32.dll` - 24 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h157 | `CloseHandle` | `0x180100aa8` |
| h217 | `CreateEventW` | `0x180100ab0` |
| h271 | `CreateThread` | `0x180100ab8` |
| h310 | `DeleteFileW` | `0x180100ac0` |
| h615 | `GetExitCodeProcess` | `0x180100ac8` |
| h653 | `GetLastError` | `0x180100ad0` |
| h657 | `GetLocaleInfoW` | `0x180100ad8` |
| h677 | `GetModuleHandleW` | `0x180100ae0` |
| h740 | `GetProcessHeap` | `0x180100ae8` |
| h794 | `GetSystemTimeAsFileTime` | `0x180100af0` |
| h809 | `GetTempPathW` | `0x180100af8` |
| h892 | `HeapAlloc` | `0x180100b00` |
| h896 | `HeapFree` | `0x180100b08` |
| h1015 | `LoadLibraryW` | `0x180100b10` |
| h1042 | `MapViewOfFile` | `0x180100b18` |
| h1075 | `OpenEventW` | `0x180100b20` |
| h1079 | `OpenFileMappingW` | `0x180100b28` |
| h1087 | `OpenProcess` | `0x180100b30` |
| h1098 | `OutputDebugStringA` | `0x180100b38` |
| h1370 | `SetEnvironmentVariableW` | `0x180100b40` |
| h1372 | `SetEvent` | `0x180100b48` |
| h1534 | `UnmapViewOfFile` | `0x180100b50` |
| h1573 | `WaitForSingleObject` | `0x180100b58` |
| h1574 | `WaitForSingleObjectEx` | `0x180100b60` |

### `ADVAPI32.dll` - 7 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h101 | `CloseServiceHandle` | `0x180100b70` |
| h106 | `ControlService` | `0x180100b78` |
| h529 | `OpenSCManagerW` | `0x180100b80` |
| h531 | `OpenServiceW` | `0x180100b88` |
| h581 | `QueryServiceConfigW` | `0x180100b90` |
| h586 | `QueryServiceStatus` | `0x180100b98` |
| h757 | `StartServiceW` | `0x180100ba0` |

## eossdk

### `WS2_32.dll` - 45 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| 13 | `listen` | `0x181a78a40` |
| h183 | `inet_pton` | `0x181a78a48` |
| h166 | `getaddrinfo` | `0x181a78a50` |
| 115 | `WSAStartup` | `0x181a78a58` |
| 5 | `getpeername` | `0x181a78a60` |
| 6 | `getsockname` | `0x181a78a68` |
| 19 | `send` | `0x181a78a70` |
| 23 | `socket` | `0x181a78a78` |
| 15 | `ntohs` | `0x181a78a80` |
| 4 | `connect` | `0x181a78a88` |
| 57 | `gethostname` | `0x181a78a90` |
| 17 | `recvfrom` | `0x181a78a98` |
| 16 | `recv` | `0x181a78aa0` |
| 7 | `getsockopt` | `0x181a78aa8` |
| 8 | `htonl` | `0x181a78ab0` |
| 9 | `htons` | `0x181a78ab8` |
| 22 | `shutdown` | `0x181a78ac0` |
| 20 | `sendto` | `0x181a78ac8` |
| 10 | `ioctlsocket` | `0x181a78ad0` |
| h170 | `getnameinfo` | `0x181a78ad8` |
| 21 | `setsockopt` | `0x181a78ae0` |
| h94 | `WSAWaitForMultipleEvents` | `0x181a78ae8` |
| h47 | `WSAEventSelect` | `0x181a78af0` |
| h77 | `WSAResetEvent` | `0x181a78af8` |
| h44 | `WSAEnumNetworkEvents` | `0x181a78b00` |
| h83 | `WSASetEvent` | `0x181a78b08` |
| 112 | `WSASetLastError` | `0x181a78b10` |
| 52 | `gethostbyname` | `0x181a78b18` |
| 151 | `__WSAFDIsSet` | `0x181a78b20` |
| 11 | `inet_addr` | `0x181a78b28` |
| 53 | `getprotobyname` | `0x181a78b30` |
| h20 | `WSAAddressToStringW` | `0x181a78b38` |
| h91 | `WSAStringToAddressW` | `0x181a78b40` |
| 14 | `ntohl` | `0x181a78b48` |
| 18 | `select` | `0x181a78b50` |
| 3 | `closesocket` | `0x181a78b58` |
| h59 | `WSAIoctl` | `0x181a78b60` |
| 2 | `bind` | `0x181a78b68` |
| h32 | `WSACloseEvent` | `0x181a78b70` |
| 111 | `WSAGetLastError` | `0x181a78b78` |
| 116 | `WSACleanup` | `0x181a78b80` |
| h182 | `inet_ntop` | `0x181a78b88` |
| h165 | `freeaddrinfo` | `0x181a78b90` |
| h37 | `WSACreateEvent` | `0x181a78b98` |
| 1 | `accept` | `0x181a78ba0` |

### `WINMM.dll` - 5 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h140 | `timeSetEvent` | `0x181a789f0` |
| h135 | `timeEndPeriod` | `0x181a789f8` |
| h138 | `timeGetTime` | `0x181a78a00` |
| h139 | `timeKillEvent` | `0x181a78a08` |
| h134 | `timeBeginPeriod` | `0x181a78a10` |

### `KERNEL32.dll` - 154 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h1399 | `SetLastError` | `0x181a781e8` |
| h511 | `GetCommandLineW` | `0x181a781f0` |
| h644 | `GetFullPathNameW` | `0x181a781f8` |
| h672 | `GetModuleFileNameW` | `0x181a78200` |
| h1014 | `LoadLibraryW` | `0x181a78208` |
| h270 | `CreateThread` | `0x181a78210` |
| h732 | `GetProcAddress` | `0x181a78218` |
| h1025 | `LocalFree` | `0x181a78220` |
| h676 | `GetModuleHandleW` | `0x181a78228` |
| h1438 | `SetThreadErrorMode` | `0x181a78230` |
| h1513 | `TlsAlloc` | `0x181a78238` |
| h1514 | `TlsFree` | `0x181a78240` |
| h899 | `HeapSetInformation` | `0x181a78248` |
| h1394 | `SetHandleInformation` | `0x181a78250` |
| h1572 | `WaitForSingleObject` | `0x181a78258` |
| h577 | `GetCurrentProcessId` | `0x181a78260` |
| h576 | `GetCurrentProcess` | `0x181a78268` |
| h229 | `CreateFileW` | `0x181a78270` |
| h623 | `GetFileAttributesW` | `0x181a78278` |
| h1175 | `RaiseException` | `0x181a78280` |
| h216 | `CreateEventW` | `0x181a78288` |
| h1279 | `ResetEvent` | `0x181a78290` |
| h1383 | `SetFilePointer` | `0x181a78298` |
| h631 | `GetFileSizeEx` | `0x181a782a0` |
| h401 | `FileTimeToSystemTime` | `0x181a782a8` |
| h1491 | `SystemTimeToFileTime` | `0x181a782b0` |
| h1178 | `ReOpenFile` | `0x181a782b8` |
| h455 | `FlushFileBuffers` | `0x181a782c0` |
| h1365 | `SetEndOfFile` | `0x181a782c8` |
| h1041 | `MapViewOfFile` | `0x181a782d0` |
| h1533 | `UnmapViewOfFile` | `0x181a782d8` |
| h620 | `GetFileAttributesExW` | `0x181a782e0` |
| h309 | `DeleteFileW` | `0x181a782e8` |
| h1054 | `MoveFileW` | `0x181a782f0` |
| h1378 | `SetFileAttributesW` | `0x181a782f8` |
| h1387 | `SetFileTime` | `0x181a78300` |
| h635 | `GetFinalPathNameByHandleW` | `0x181a78308` |
| h226 | `CreateFileMappingW` | `0x181a78310` |
| h211 | `CreateDirectoryW` | `0x181a78318` |
| h1266 | `RemoveDirectoryW` | `0x181a78320` |
| h423 | `FindFirstFileW` | `0x181a78328` |
| h435 | `FindNextFileW` | `0x181a78330` |
| h412 | `FindClose` | `0x181a78338` |
| h880 | `GlobalMemoryStatusEx` | `0x181a78340` |
| h986 | `K32GetProcessMemoryInfo` | `0x181a78348` |
| h787 | `GetSystemInfo` | `0x181a78350` |
| h1561 | `VirtualProtect` | `0x181a78358` |
| h1555 | `VirtualAlloc` | `0x181a78360` |
| h1558 | `VirtualFree` | `0x181a78368` |
| h1550 | `VerSetConditionMask` | `0x181a78370` |
| h1554 | `VerifyVersionInfoW` | `0x181a78378` |
| h689 | `GetNativeSystemInfo` | `0x181a78380` |
| h849 | `GetVersionExW` | `0x181a78388` |
| h1258 | `ReleaseSRWLockShared` | `0x181a78390` |
| h611 | `GetEnvironmentVariableW` | `0x181a78398` |
| h1369 | `SetEnvironmentVariableW` | `0x181a783a0` |
| h1098 | `OutputDebugStringW` | `0x181a783a8` |
| h580 | `GetCurrentThread` | `0x181a783b0` |
| h661 | `GetLogicalProcessorInformationEx` | `0x181a783b8` |
| h710 | `GetOverlappedResult` | `0x181a783c0` |
| h1631 | `WriteFile` | `0x181a783c8` |
| h1192 | `ReadFile` | `0x181a783d0` |
| h675 | `GetModuleHandleExW` | `0x181a783d8` |
| h467 | `FreeLibrary` | `0x181a783e0` |
| h257 | `CreateProcessW` | `0x181a783e8` |
| h279 | `CreateToolhelp32Snapshot` | `0x181a783f0` |
| h1118 | `Process32FirstW` | `0x181a783f8` |
| h1120 | `Process32NextW` | `0x181a78400` |
| h1435 | `SetThreadAffinityMask` | `0x181a78408` |
| h1515 | `TlsGetValue` | `0x181a78410` |
| h1153 | `QueryPerformanceFrequency` | `0x181a78418` |
| h770 | `GetStdHandle` | `0x181a78420` |
| h569 | `GetCurrentDirectoryW` | `0x181a78428` |
| h808 | `GetTempPathW` | `0x181a78430` |
| h665 | `GetLongPathNameW` | `0x181a78438` |
| h1490 | `SwitchToThread` | `0x181a78440` |
| h1479 | `Sleep` | `0x181a78448` |
| h1371 | `SetEvent` | `0x181a78450` |
| h1446 | `SetThreadPriority` | `0x181a78458` |
| h1488 | `SuspendThread` | `0x181a78460` |
| h1286 | `ResumeThread` | `0x181a78468` |
| h1107 | `PeekNamedPipe` | `0x181a78470` |
| h1259 | `ReleaseSemaphore` | `0x181a78478` |
| h653 | `GetLocalTime` | `0x181a78480` |
| h791 | `GetSystemTime` | `0x181a78488` |
| h749 | `GetProcessTimes` | `0x181a78490` |
| h793 | `GetSystemTimeAsFileTime` | `0x181a78498` |
| h1570 | `WaitForMultipleObjects` | `0x181a784a0` |
| h1523 | `TryEnterCriticalSection` | `0x181a784a8` |
| h1611 | `WideCharToMultiByte` | `0x181a784b0` |
| h292 | `DebugBreak` | `0x181a784b8` |
| h462 | `FormatMessageA` | `0x181a784c0` |
| h1097 | `OutputDebugStringA` | `0x181a784c8` |
| h1093 | `OpenThread` | `0x181a784d0` |
| h673 | `GetModuleHandleA` | `0x181a784d8` |
| h1162 | `QueueUserAPC` | `0x181a784e0` |
| h815 | `GetThreadId` | `0x181a784e8` |
| h1058 | `MultiByteToWideChar` | `0x181a784f0` |
| h913 | `InitializeConditionVariable` | `0x181a784f8` |
| h1580 | `WakeAllConditionVariable` | `0x181a78500` |
| h1481 | `SleepConditionVariableSRW` | `0x181a78508` |
| h813 | `GetThreadGroupAffinity` | `0x181a78510` |
| h909 | `InitOnceBeginInitialize` | `0x181a78518` |
| h910 | `InitOnceComplete` | `0x181a78520` |
| h1581 | `WakeConditionVariable` | `0x181a78528` |
| h660 | `GetLogicalProcessorInformation` | `0x181a78530` |
| h917 | `InitializeCriticalSectionAndSpinCount` | `0x181a78538` |
| h1489 | `SwitchToFiber` | `0x181a78540` |
| h303 | `DeleteFiber` | `0x181a78548` |
| h217 | `CreateFiber` | `0x181a78550` |
| h633 | `GetFileType` | `0x181a78558` |
| h1303 | `RtlVirtualUnwind` | `0x181a78560` |
| h184 | `ConvertFiberToThread` | `0x181a78568` |
| h187 | `ConvertThreadToFiber` | `0x181a78570` |
| h1011 | `LoadLibraryA` | `0x181a78578` |
| h548 | `GetConsoleMode` | `0x181a78580` |
| h1342 | `SetConsoleMode` | `0x181a78588` |
| h1179 | `ReadConsoleA` | `0x181a78590` |
| h1189 | `ReadConsoleW` | `0x181a78598` |
| h449 | `FlsAlloc` | `0x181a785a0` |
| h453 | `FlsSetValue` | `0x181a785a8` |
| h650 | `GetLargePageMinimum` | `0x181a785b0` |
| h1565 | `VirtualUnlock` | `0x181a785b8` |
| h610 | `GetEnvironmentVariableA` | `0x181a785c0` |
| h827 | `GetTickCount` | `0x181a785c8` |
| h918 | `InitializeCriticalSectionEx` | `0x181a785d0` |
| h783 | `GetSystemDirectoryA` | `0x181a785d8` |
| h1573 | `WaitForSingleObjectEx` | `0x181a785e0` |
| h1482 | `SleepEx` | `0x181a785e8` |
| h1050 | `MoveFileExA` | `0x181a785f0` |
| h221 | `CreateFileA` | `0x181a785f8` |
| h630 | `GetFileSize` | `0x181a78600` |
| h1384 | `SetFilePointerEx` | `0x181a78608` |
| h1480 | `SleepConditionVariableCS` | `0x181a78610` |
| h261 | `CreateSemaphoreA` | `0x181a78618` |
| h1563 | `VirtualQuery` | `0x181a78620` |
| h1012 | `LoadLibraryExA` | `0x181a78628` |
| h156 | `CloseHandle` | `0x181a78630` |
| h463 | `FormatMessageW` | `0x181a78638` |
| h0 | `AcquireSRWLockExclusive` | `0x181a78640` |
| h1257 | `ReleaseSRWLockExclusive` | `0x181a78648` |
| h922 | `InitializeSRWLock` | `0x181a78650` |
| h581 | `GetCurrentThreadId` | `0x181a78658` |
| h1152 | `QueryPerformanceCounter` | `0x181a78660` |
| h302 | `DeleteCriticalSection` | `0x181a78668` |
| h1355 | `SetCriticalSectionSpinCount` | `0x181a78670` |
| h916 | `InitializeCriticalSection` | `0x181a78678` |
| h1007 | `LeaveCriticalSection` | `0x181a78680` |
| h342 | `EnterCriticalSection` | `0x181a78688` |
| h921 | `InitializeSListHead` | `0x181a78690` |
| h1517 | `TlsSetValue` | `0x181a78698` |
| h652 | `GetLastError` | `0x181a786a0` |
| h614 | `GetExitCodeProcess` | `0x181a786a8` |
| h1 | `AcquireSRWLockShared` | `0x181a786b0` |

### `USER32.dll` - 25 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h468 | `GetSystemMetrics` | `0x181a78850` |
| h341 | `GetDlgItem` | `0x181a78858` |
| h919 | `SetWindowPos` | `0x181a78860` |
| h842 | `SetDlgItemTextW` | `0x181a78868` |
| h509 | `GetWindowRect` | `0x181a78870` |
| h797 | `ScreenToClient` | `0x181a78878` |
| h924 | `SetWindowTextW` | `0x181a78880` |
| h478 | `GetTopWindow` | `0x181a78888` |
| h847 | `SetForegroundWindow` | `0x181a78890` |
| h762 | `RegisterHotKey` | `0x181a78898` |
| h990 | `UnregisterHotKey` | `0x181a788a0` |
| h247 | `EndDialog` | `0x181a788a8` |
| h189 | `DialogBoxParamW` | `0x181a788b0` |
| h664 | `MessageBoxW` | `0x181a788b8` |
| h259 | `EnumDisplayDevicesW` | `0x181a788c0` |
| h485 | `GetUserObjectInformationW` | `0x181a788c8` |
| h443 | `GetProcessWindowStation` | `0x181a788d0` |
| h901 | `SetTimer` | `0x181a788d8` |
| h606 | `KillTimer` | `0x181a788e0` |
| h192 | `DispatchMessageW` | `0x181a788e8` |
| h977 | `TranslateMessage` | `0x181a788f0` |
| h672 | `MsgWaitForMultipleObjectsEx` | `0x181a788f8` |
| h702 | `PostThreadMessageW` | `0x181a78900` |
| h334 | `GetDesktopWindow` | `0x181a78908` |
| h695 | `PeekMessageW` | `0x181a78910` |

### `GDI32.dll` - 3 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h401 | `DeleteDC` | `0x181a781b8` |
| h742 | `GetTextExtentPoint32W` | `0x181a781c0` |
| h49 | `CreateCompatibleDC` | `0x181a781c8` |

### `ADVAPI32.dll` - 33 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h409 | `LookupPrivilegeValueA` | `0x181a78000` |
| h646 | `RegOpenKeyExW` | `0x181a78008` |
| h597 | `RegCloseKey` | `0x181a78010` |
| h675 | `RegSetValueExW` | `0x181a78018` |
| h606 | `RegCreateKeyExW` | `0x181a78020` |
| h237 | `DeregisterEventSource` | `0x181a78028` |
| h698 | `ReportEventW` | `0x181a78030` |
| h680 | `RegisterEventSourceW` | `0x181a78038` |
| h659 | `RegQueryValueExW` | `0x181a78040` |
| h358 | `GetUserNameW` | `0x181a78048` |
| h194 | `CryptAcquireContextW` | `0x181a78050` |
| h220 | `CryptReleaseContext` | `0x181a78058` |
| h186 | `CredWriteW` | `0x181a78060` |
| h200 | `CryptDestroyKey` | `0x181a78068` |
| h221 | `CryptSetHashParam` | `0x181a78070` |
| h215 | `CryptGetProvParam` | `0x181a78078` |
| h216 | `CryptGetUserKey` | `0x181a78080` |
| h150 | `CredDeleteW` | `0x181a78088` |
| h156 | `CredFree` | `0x181a78090` |
| h175 | `CredReadW` | `0x181a78098` |
| h208 | `CryptExportKey` | `0x181a780a0` |
| h203 | `CryptEncrypt` | `0x181a780a8` |
| h219 | `CryptImportKey` | `0x181a780b0` |
| h217 | `CryptHashData` | `0x181a780b8` |
| h213 | `CryptGetHashParam` | `0x181a780c0` |
| h193 | `CryptAcquireContextA` | `0x181a780c8` |
| h31 | `AdjustTokenPrivileges` | `0x181a780d0` |
| h527 | `OpenProcessToken` | `0x181a780d8` |
| h207 | `CryptEnumProvidersW` | `0x181a780e0` |
| h229 | `CryptSignHashW` | `0x181a780e8` |
| h199 | `CryptDestroyHash` | `0x181a780f0` |
| h196 | `CryptCreateHash` | `0x181a780f8` |
| h197 | `CryptDecrypt` | `0x181a78100` |

### `SHELL32.dll` - 3 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h9 | `CommandLineToArgvW` | `0x181a78830` |
| h432 | `ShellExecuteW` | `0x181a78838` |
| h346 | `SHGetKnownFolderPath` | `0x181a78840` |

### `ole32.dll` - 6 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h96 | `CoInitialize` | `0x181a79170` |
| h145 | `CoUninitialize` | `0x181a79178` |
| h466 | `PropVariantClear` | `0x181a79180` |
| h42 | `CoCreateGuid` | `0x181a79188` |
| h43 | `CoCreateInstance` | `0x181a79190` |
| h140 | `CoTaskMemFree` | `0x181a79198` |

### `IPHLPAPI.DLL` - 1 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h69 | `GetAdaptersAddresses` | `0x181a781d8` |

### `CRYPT32.dll` - 20 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h61 | `CertFreeCertificateChain` | `0x181a78110` |
| h62 | `CertFreeCertificateChainEngine` | `0x181a78118` |
| h75 | `CertGetNameStringW` | `0x181a78120` |
| h91 | `CertOpenSystemStoreW` | `0x181a78128` |
| h44 | `CertEnumCertificatesInStore` | `0x181a78130` |
| h18 | `CertCloseStore` | `0x181a78138` |
| h89 | `CertOpenStore` | `0x181a78140` |
| h53 | `CertFindCertificateInStore` | `0x181a78148` |
| h37 | `CertDuplicateCertificateContext` | `0x181a78150` |
| h64 | `CertFreeCertificateContext` | `0x181a78158` |
| h70 | `CertGetCertificateContextProperty` | `0x181a78160` |
| h222 | `CryptStringToBinaryA` | `0x181a78168` |
| h292 | `PFXImportCertStore` | `0x181a78170` |
| h131 | `CryptDecodeObjectEx` | `0x181a78178` |
| h4 | `CertAddCertificateContextToStore` | `0x181a78180` |
| h55 | `CertFindExtension` | `0x181a78188` |
| h74 | `CertGetNameStringA` | `0x181a78190` |
| h197 | `CryptQueryObject` | `0x181a78198` |
| h27 | `CertCreateCertificateChainEngine` | `0x181a781a0` |
| h69 | `CertGetCertificateChain` | `0x181a781a8` |

### `WINTRUST.dll` - 3 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h110 | `WTHelperProvDataFromStateData` | `0x181a78a20` |
| h105 | `WTHelperGetProvSignerFromChain` | `0x181a78a28` |
| h146 | `WinVerifyTrust` | `0x181a78a30` |

### `WINHTTP.dll` - 2 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h38 | `WinHttpGetIEProxyConfigForCurrentUser` | `0x181a789d8` |
| h37 | `WinHttpGetDefaultProxyConfiguration` | `0x181a789e0` |

### `MSVCP140.dll` - 45 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h674 | `?cerr@std@@3V?$basic_ostream@DU?$char_traits@D@std@@@1@A` | `0x181a786c0` |
| h316 | `??_7?$basic_ostream@DU?$char_traits@D@std@@@std@@6B@` | `0x181a786c8` |
| h655 | `?_Xout_of_range@std@@YAXPEBD@Z` | `0x181a786d0` |
| h1424 | `_Query_perf_counter` | `0x181a786d8` |
| h654 | `?_Xlength_error@std@@YAXPEBD@Z` | `0x181a786e0` |
| h604 | `?_Raise_handler@std@@3P6AXAEBVexception@stdext@@@ZEA` | `0x181a786e8` |
| h1307 | `?uflow@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAAHXZ` | `0x181a786f0` |
| h1425 | `_Query_perf_frequency` | `0x181a786f8` |
| h47 | `??0?$basic_streambuf@DU?$char_traits@D@std@@@std@@IEAA@XZ` | `0x181a78700` |
| h580 | `?_Osfx@?$basic_ostream@DU?$char_traits@D@std@@@std@@QEAAXXZ` | `0x181a78708` |
| h1221 | `?setstate@?$basic_ios@DU?$char_traits@D@std@@@std@@QEAAXH_N@Z` | `0x181a78710` |
| h12 | `??0?$basic_ios@DU?$char_traits@D@std@@@std@@IEAA@XZ` | `0x181a78718` |
| h1246 | `?sputc@?$basic_streambuf@DU?$char_traits@D@std@@@std@@QEAAHD@Z` | `0x181a78720` |
| h1249 | `?sputn@?$basic_streambuf@DU?$char_traits@D@std@@@std@@QEAA_JPEBD_J@Z` | `0x181a78728` |
| h137 | `??1?$basic_streambuf@DU?$char_traits@D@std@@@std@@UEAA@XZ` | `0x181a78730` |
| h1347 | `?xsgetn@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAA_JPEAD_J@Z` | `0x181a78738` |
| h1350 | `?xsputn@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAA_JPEBD_J@Z` | `0x181a78740` |
| h1205 | `?setbuf@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAAPEAV12@PEAD_J@Z` | `0x181a78748` |
| h1277 | `?sync@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAAHXZ` | `0x181a78750` |
| h1014 | `?imbue@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAAXAEBVlocale@2@@Z` | `0x181a78758` |
| h256 | `??6?$basic_ostream@DU?$char_traits@D@std@@@std@@QEAAAEAV01@I@Z` | `0x181a78760` |
| h1412 | `_Mtx_init_in_situ` | `0x181a78768` |
| h1360 | `_Cnd_init_in_situ` | `0x181a78770` |
| h1357 | `_Cnd_destroy_in_situ` | `0x181a78778` |
| h1409 | `_Mtx_destroy_in_situ` | `0x181a78780` |
| h1413 | `_Mtx_lock` | `0x181a78788` |
| h1355 | `_Cnd_broadcast` | `0x181a78790` |
| h1417 | `_Mtx_unlock` | `0x181a78798` |
| h629 | `?_Throw_Cpp_error@std@@YAXH@Z` | `0x181a787a0` |
| h1460 | `_Thrd_id` | `0x181a787a8` |
| h1365 | `_Cnd_wait` | `0x181a787b0` |
| h1484 | `_Xtime_get_ticks` | `0x181a787b8` |
| h37 | `??0?$basic_ostream@DU?$char_traits@D@std@@@std@@QEAA@PEAV?$basic_streambuf@DU?$char_traits@D@std@@@1@_N@Z` | `0x181a787c0` |
| h1407 | `_Mtx_current_owns` | `0x181a787c8` |
| h1363 | `_Cnd_timedwait` | `0x181a787d0` |
| h1237 | `?showmanyc@?$basic_streambuf@DU?$char_traits@D@std@@@std@@MEAA_JXZ` | `0x181a787d8` |
| h639 | `?_Unlock@?$basic_streambuf@DU?$char_traits@D@std@@@std@@UEAAXXZ` | `0x181a787e0` |
| h552 | `?_Lock@?$basic_streambuf@DU?$char_traits@D@std@@@std@@UEAAXXZ` | `0x181a787e8` |
| h652 | `?_Xbad_function_call@std@@YAXXZ` | `0x181a787f0` |
| h125 | `??1?$basic_ios@DU?$char_traits@D@std@@@std@@UEAA@XZ` | `0x181a787f8` |
| h872 | `?flush@?$basic_ostream@DU?$char_traits@D@std@@@std@@QEAAAEAV12@XZ` | `0x181a78800` |
| h119 | `??0ios_base@std@@IEAA@XZ` | `0x181a78808` |
| h1026 | `?init@?$basic_ios@DU?$char_traits@D@std@@@std@@IEAAXPEAV?$basic_streambuf@DU?$char_traits@D@std@@@2@_N@Z` | `0x181a78810` |
| h1230 | `?setw@std@@YA?AU?$_Smanip@_J@1@_J@Z` | `0x181a78818` |
| h172 | `??1ios_base@std@@UEAA@XZ` | `0x181a78820` |

### `VERSION.dll` - 3 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h8 | `GetFileVersionInfoW` | `0x181a789b8` |
| h7 | `GetFileVersionInfoSizeW` | `0x181a789c0` |
| h16 | `VerQueryValueW` | `0x181a789c8` |

### `bcrypt.dll` - 1 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h29 | `BCryptGenRandom` | `0x181a79160` |

### `VCRUNTIME140.dll` - 16 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h54 | `_purecall` | `0x181a78920` |
| h70 | `wcsstr` | `0x181a78928` |
| h65 | `strrchr` | `0x181a78930` |
| h68 | `wcschr` | `0x181a78938` |
| h66 | `strstr` | `0x181a78940` |
| h69 | `wcsrchr` | `0x181a78948` |
| h62 | `memset` | `0x181a78950` |
| h60 | `memcpy` | `0x181a78958` |
| h61 | `memmove` | `0x181a78960` |
| h58 | `memchr` | `0x181a78968` |
| h59 | `memcmp` | `0x181a78970` |
| h57 | `longjmp` | `0x181a78978` |
| h37 | `__std_type_info_destroy_list` | `0x181a78980` |
| h64 | `strchr` | `0x181a78988` |
| h8 | `__C_specific_handler` | `0x181a78990` |
| h29 | `__intrinsic_setjmp` | `0x181a78998` |

### `VCRUNTIME140_1.dll` - 1 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h0 | `__CxxFrameHandler4` | `0x181a789a8` |

### `api-ms-win-crt-heap-l1-1-0.dll` - 8 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h26 | `realloc` | `0x181a78c98` |
| h23 | `calloc` | `0x181a78ca0` |
| h13 | `_heapchk` | `0x181a78ca8` |
| h25 | `malloc` | `0x181a78cb0` |
| h24 | `free` | `0x181a78cb8` |
| h12 | `_get_heap_handle` | `0x181a78cc0` |
| h0 | `_aligned_free` | `0x181a78cc8` |
| h1 | `_aligned_malloc` | `0x181a78cd0` |

### `api-ms-win-crt-string-l1-1-0.dll` - 30 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h139 | `strlen` | `0x181a78ff0` |
| h138 | `strcspn` | `0x181a78ff8` |
| h140 | `strncat` | `0x181a79000` |
| h134 | `strcmp` | `0x181a79008` |
| h52 | `_strnicmp` | `0x181a79010` |
| h107 | `islower` | `0x181a79018` |
| h108 | `isprint` | `0x181a79020` |
| h151 | `tolower` | `0x181a79028` |
| h163 | `wcslen` | `0x181a79030` |
| h147 | `strspn` | `0x181a79038` |
| h41 | `_strdup` | `0x181a79040` |
| h101 | `isalpha` | `0x181a79048` |
| h152 | `toupper` | `0x181a79050` |
| h136 | `strcpy` | `0x181a79058` |
| h142 | `strncmp` | `0x181a79060` |
| h167 | `wcsncpy` | `0x181a79068` |
| h42 | `_stricmp` | `0x181a79070` |
| h110 | `isspace` | `0x181a79078` |
| h143 | `strncpy` | `0x181a79080` |
| h118 | `iswdigit` | `0x181a79088` |
| h112 | `iswalnum` | `0x181a79090` |
| h113 | `iswalpha` | `0x181a79098` |
| h125 | `iswxdigit` | `0x181a790a0` |
| h145 | `strnlen` | `0x181a790a8` |
| h100 | `isalnum` | `0x181a790b0` |
| h123 | `iswspace` | `0x181a790b8` |
| h158 | `wcscmp` | `0x181a790c0` |
| h160 | `wcscpy` | `0x181a790c8` |
| h166 | `wcsncmp` | `0x181a790d0` |
| h146 | `strpbrk` | `0x181a790d8` |

### `api-ms-win-crt-convert-l1-1-0.dll` - 16 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h99 | `strtoll` | `0x181a78bc0` |
| h82 | `atoll` | `0x181a78bc8` |
| h113 | `wcstombs` | `0x181a78bd0` |
| h33 | `_strtoi64` | `0x181a78bd8` |
| h101 | `strtoull` | `0x181a78be0` |
| h71 | `_wtoi` | `0x181a78be8` |
| h115 | `wcstoul` | `0x181a78bf0` |
| h95 | `strtof` | `0x181a78bf8` |
| h72 | `_wtoi64` | `0x181a78c00` |
| h97 | `strtol` | `0x181a78c08` |
| h62 | `_wcstoui64` | `0x181a78c10` |
| h69 | `_wtof` | `0x181a78c18` |
| h80 | `atoi` | `0x181a78c20` |
| h100 | `strtoul` | `0x181a78c28` |
| h54 | `_wcstoi64` | `0x181a78c30` |
| h107 | `wcstod` | `0x181a78c38` |

### `api-ms-win-crt-math-l1-1-0.dll` - 37 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h208 | `ldexp` | `0x181a78ce0` |
| h182 | `expf` | `0x181a78ce8` |
| h237 | `modf` | `0x181a78cf0` |
| h183 | `expm1` | `0x181a78cf8` |
| h180 | `exp2f` | `0x181a78d00` |
| h179 | `exp2` | `0x181a78d08` |
| h215 | `llround` | `0x181a78d10` |
| h254 | `pow` | `0x181a78d18` |
| h283 | `tanhf` | `0x181a78d20` |
| h225 | `log2f` | `0x181a78d28` |
| h230 | `logf` | `0x181a78d30` |
| h255 | `powf` | `0x181a78d38` |
| h266 | `roundf` | `0x181a78d40` |
| h203 | `frexp` | `0x181a78d48` |
| h20 | `_dpcomp` | `0x181a78d50` |
| h239 | `nan` | `0x181a78d58` |
| h265 | `round` | `0x181a78d60` |
| h281 | `tanf` | `0x181a78d68` |
| h145 | `cosf` | `0x181a78d70` |
| h16 | `_dclass` | `0x181a78d78` |
| h287 | `trunc` | `0x181a78d80` |
| h124 | `ceil` | `0x181a78d88` |
| h190 | `floor` | `0x181a78d90` |
| h178 | `exp` | `0x181a78d98` |
| h274 | `sin` | `0x181a78da0` |
| h144 | `cos` | `0x181a78da8` |
| h219 | `log10` | `0x181a78db0` |
| h33 | `_fdopen` | `0x181a78db8` |
| h125 | `ceilf` | `0x181a78dc0` |
| h218 | `log` | `0x181a78dc8` |
| h48 | `_isnan` | `0x181a78dd0` |
| h220 | `log10f` | `0x181a78dd8` |
| h41 | `_finite` | `0x181a78de0` |
| h191 | `floorf` | `0x181a78de8` |
| h25 | `_dtest` | `0x181a78df0` |
| h23 | `_dsign` | `0x181a78df8` |
| h74 | `acos` | `0x181a78e00` |

### `api-ms-win-crt-utility-l1-1-0.dll` - 3 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h25 | `qsort` | `0x181a79140` |
| h29 | `srand` | `0x181a79148` |
| h27 | `rand` | `0x181a79150` |

### `api-ms-win-crt-time-l1-1-0.dll` - 10 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h8 | `__daylight` | `0x181a790e8` |
| h35 | `_localtime64` | `0x181a790f0` |
| h31 | `_gmtime64` | `0x181a790f8` |
| h70 | `strftime` | `0x181a79100` |
| h48 | `_time64` | `0x181a79108` |
| h40 | `_mktime64` | `0x181a79110` |
| h51 | `_tzset` | `0x181a79118` |
| h10 | `__timezone` | `0x181a79120` |
| h32 | `_gmtime64_s` | `0x181a79128` |
| h69 | `clock` | `0x181a79130` |

### `api-ms-win-crt-stdio-l1-1-0.dll` - 28 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h117 | `feof` | `0x181a78f08` |
| h98 | `_wfopen` | `0x181a78f10` |
| h7 | `__stdio_common_vfwprintf` | `0x181a78f18` |
| h118 | `ferror` | `0x181a78f20` |
| h82 | `_read` | `0x181a78f28` |
| h16 | `__stdio_common_vsscanf` | `0x181a78f30` |
| h119 | `fflush` | `0x181a78f38` |
| h122 | `fgets` | `0x181a78f40` |
| h107 | `_write` | `0x181a78f48` |
| h13 | `__stdio_common_vsprintf` | `0x181a78f50` |
| h70 | `_lseeki64` | `0x181a78f58` |
| h127 | `fputc` | `0x181a78f60` |
| h47 | `_fseeki64` | `0x181a78f68` |
| h23 | `_close` | `0x181a78f70` |
| h73 | `_open` | `0x181a78f78` |
| h17 | `__stdio_common_vswprintf` | `0x181a78f80` |
| h87 | `_setmode` | `0x181a78f88` |
| h66 | `_isatty` | `0x181a78f90` |
| h38 | `_fileno` | `0x181a78f98` |
| h3 | `__stdio_common_vfprintf` | `0x181a78fa0` |
| h0 | `__acrt_iob_func` | `0x181a78fa8` |
| h137 | `ftell` | `0x181a78fb0` |
| h125 | `fopen` | `0x181a78fb8` |
| h128 | `fputs` | `0x181a78fc0` |
| h116 | `fclose` | `0x181a78fc8` |
| h138 | `fwrite` | `0x181a78fd0` |
| h135 | `fseek` | `0x181a78fd8` |
| h131 | `fread` | `0x181a78fe0` |

### `api-ms-win-crt-runtime-l1-1-0.dll` - 25 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h34 | `_execute_onexit_table` | `0x181a78e38` |
| h100 | `strerror` | `0x181a78e40` |
| h54 | `_initterm` | `0x181a78e48` |
| h35 | `_exit` | `0x181a78e50` |
| h58 | `_invoke_watson` | `0x181a78e58` |
| h57 | `_invalid_parameter_noinfo_noreturn` | `0x181a78e60` |
| h30 | `_crt_atexit` | `0x181a78e68` |
| h97 | `raise` | `0x181a78e70` |
| h20 | `_beginthreadex` | `0x181a78e78` |
| h51 | `_initialize_narrow_environment` | `0x181a78e80` |
| h24 | `_configure_narrow_argv` | `0x181a78e88` |
| h84 | `abort` | `0x181a78e90` |
| h63 | `_seh_filter_dll` | `0x181a78e98` |
| h99 | `signal` | `0x181a78ea0` |
| h55 | `_initterm_e` | `0x181a78ea8` |
| h12 | `__sys_errlist` | `0x181a78eb0` |
| h13 | `__sys_nerr` | `0x181a78eb8` |
| h33 | `_errno` | `0x181a78ec0` |
| h101 | `strerror_s` | `0x181a78ec8` |
| h65 | `_set_abort_behavior` | `0x181a78ed0` |
| h52 | `_initialize_onexit_table` | `0x181a78ed8` |
| h32 | `_endthreadex` | `0x181a78ee0` |
| h22 | `_cexit` | `0x181a78ee8` |
| h85 | `exit` | `0x181a78ef0` |
| h60 | `_register_onexit_function` | `0x181a78ef8` |

### `api-ms-win-crt-environment-l1-1-0.dll` - 1 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h16 | `getenv` | `0x181a78c48` |

### `api-ms-win-crt-filesystem-l1-1-0.dll` - 7 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h16 | `_fstat64` | `0x181a78c58` |
| h35 | `_unlink` | `0x181a78c60` |
| h31 | `_stat64` | `0x181a78c68` |
| h0 | `_access` | `0x181a78c70` |
| h32 | `_stat64i32` | `0x181a78c78` |
| h30 | `_stat32i64` | `0x181a78c80` |
| h64 | `rename` | `0x181a78c88` |

### `api-ms-win-crt-conio-l1-1-0.dll` - 1 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h12 | `_cputs` | `0x181a78bb0` |

### `api-ms-win-crt-multibyte-l1-1-0.dll` - 4 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h123 | `_mbsnbcmp` | `0x181a78e10` |
| h129 | `_mbsnbcpy` | `0x181a78e18` |
| h169 | `_mbspbrk` | `0x181a78e20` |
| h94 | `_mbschr` | `0x181a78e28` |

## launcher

### `KERNEL32.dll` - 177 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h0 | `AcquireSRWLockExclusive` | `0x14046ac70` |
| h136 | `CancelIo` | `0x14046ac78` |
| h157 | `CloseHandle` | `0x14046ac80` |
| h176 | `CompareStringA` | `0x14046ac88` |
| h177 | `CompareStringEx` | `0x14046ac90` |
| h179 | `CompareStringW` | `0x14046ac98` |
| h212 | `CreateDirectoryW` | `0x14046aca0` |
| h214 | `CreateEventA` | `0x14046aca8` |
| h217 | `CreateEventW` | `0x14046acb0` |
| h222 | `CreateFileA` | `0x14046acb8` |
| h230 | `CreateFileW` | `0x14046acc0` |
| h258 | `CreateProcessW` | `0x14046acc8` |
| h262 | `CreateSemaphoreA` | `0x14046acd0` |
| h265 | `CreateSemaphoreW` | `0x14046acd8` |
| h271 | `CreateThread` | `0x14046ace0` |
| h280 | `CreateToolhelp32Snapshot` | `0x14046ace8` |
| h293 | `DebugBreak` | `0x14046acf0` |
| h296 | `DecodePointer` | `0x14046acf8` |
| h303 | `DeleteCriticalSection` | `0x14046ad00` |
| h307 | `DeleteFileA` | `0x14046ad08` |
| h310 | `DeleteFileW` | `0x14046ad10` |
| h321 | `DeviceIoControl` | `0x14046ad18` |
| h335 | `DuplicateHandle` | `0x14046ad20` |
| h339 | `EncodePointer` | `0x14046ad28` |
| h343 | `EnterCriticalSection` | `0x14046ad30` |
| h379 | `EnumSystemLocalesW` | `0x14046ad38` |
| h390 | `ExitProcess` | `0x14046ad40` |
| h391 | `ExitThread` | `0x14046ad48` |
| h402 | `FileTimeToSystemTime` | `0x14046ad50` |
| h413 | `FindClose` | `0x14046ad58` |
| h419 | `FindFirstFileExW` | `0x14046ad60` |
| h424 | `FindFirstFileW` | `0x14046ad68` |
| h436 | `FindNextFileW` | `0x14046ad70` |
| h450 | `FlsAlloc` | `0x14046ad78` |
| h451 | `FlsFree` | `0x14046ad80` |
| h452 | `FlsGetValue` | `0x14046ad88` |
| h454 | `FlsSetValue` | `0x14046ad90` |
| h456 | `FlushFileBuffers` | `0x14046ad98` |
| h463 | `FormatMessageA` | `0x14046ada0` |
| h464 | `FormatMessageW` | `0x14046ada8` |
| h467 | `FreeEnvironmentStringsW` | `0x14046adb0` |
| h468 | `FreeLibrary` | `0x14046adb8` |
| h469 | `FreeLibraryAndExitThread` | `0x14046adc0` |
| h475 | `GetACP` | `0x14046adc8` |
| h489 | `GetBinaryTypeW` | `0x14046add0` |
| h490 | `GetCPInfo` | `0x14046add8` |
| h511 | `GetCommandLineA` | `0x14046ade0` |
| h512 | `GetCommandLineW` | `0x14046ade8` |
| h549 | `GetConsoleMode` | `0x14046adf0` |
| h553 | `GetConsoleOutputCP` | `0x14046adf8` |
| h570 | `GetCurrentDirectoryW` | `0x14046ae00` |
| h577 | `GetCurrentProcess` | `0x14046ae08` |
| h578 | `GetCurrentProcessId` | `0x14046ae10` |
| h581 | `GetCurrentThread` | `0x14046ae18` |
| h582 | `GetCurrentThreadId` | `0x14046ae20` |
| h588 | `GetDateFormatW` | `0x14046ae28` |
| h602 | `GetDriveTypeW` | `0x14046ae30` |
| h610 | `GetEnvironmentStringsW` | `0x14046ae38` |
| h611 | `GetEnvironmentVariableA` | `0x14046ae40` |
| h612 | `GetEnvironmentVariableW` | `0x14046ae48` |
| h615 | `GetExitCodeProcess` | `0x14046ae50` |
| h621 | `GetFileAttributesExW` | `0x14046ae58` |
| h624 | `GetFileAttributesW` | `0x14046ae60` |
| h626 | `GetFileInformationByHandle` | `0x14046ae68` |
| h632 | `GetFileSizeEx` | `0x14046ae70` |
| h633 | `GetFileTime` | `0x14046ae78` |
| h634 | `GetFileType` | `0x14046ae80` |
| h645 | `GetFullPathNameW` | `0x14046ae88` |
| h653 | `GetLastError` | `0x14046ae90` |
| h655 | `GetLocaleInfoA` | `0x14046ae98` |
| h657 | `GetLocaleInfoW` | `0x14046aea0` |
| h673 | `GetModuleFileNameW` | `0x14046aea8` |
| h674 | `GetModuleHandleA` | `0x14046aeb0` |
| h676 | `GetModuleHandleExW` | `0x14046aeb8` |
| h677 | `GetModuleHandleW` | `0x14046aec0` |
| h710 | `GetOEMCP` | `0x14046aec8` |
| h711 | `GetOverlappedResult` | `0x14046aed0` |
| h733 | `GetProcAddress` | `0x14046aed8` |
| h740 | `GetProcessHeap` | `0x14046aee0` |
| h769 | `GetStartupInfoW` | `0x14046aee8` |
| h771 | `GetStdHandle` | `0x14046aef0` |
| h776 | `GetStringTypeW` | `0x14046aef8` |
| h785 | `GetSystemDirectoryW` | `0x14046af00` |
| h788 | `GetSystemInfo` | `0x14046af08` |
| h792 | `GetSystemTime` | `0x14046af10` |
| h794 | `GetSystemTimeAsFileTime` | `0x14046af18` |
| h828 | `GetTickCount` | `0x14046af20` |
| h833 | `GetTimeFormatW` | `0x14046af28` |
| h835 | `GetTimeZoneInformation` | `0x14046af30` |
| h841 | `GetUserDefaultLCID` | `0x14046af38` |
| h868 | `GlobalAlloc` | `0x14046af40` |
| h875 | `GlobalFree` | `0x14046af48` |
| h879 | `GlobalLock` | `0x14046af50` |
| h881 | `GlobalMemoryStatusEx` | `0x14046af58` |
| h886 | `GlobalUnlock` | `0x14046af60` |
| h892 | `HeapAlloc` | `0x14046af68` |
| h896 | `HeapFree` | `0x14046af70` |
| h899 | `HeapReAlloc` | `0x14046af78` |
| h901 | `HeapSize` | `0x14046af80` |
| h917 | `InitializeCriticalSection` | `0x14046af88` |
| h918 | `InitializeCriticalSectionAndSpinCount` | `0x14046af90` |
| h919 | `InitializeCriticalSectionEx` | `0x14046af98` |
| h922 | `InitializeSListHead` | `0x14046afa0` |
| h944 | `IsDebuggerPresent` | `0x14046afa8` |
| h952 | `IsProcessorFeaturePresent` | `0x14046afb0` |
| h958 | `IsValidCodePage` | `0x14046afb8` |
| h960 | `IsValidLocale` | `0x14046afc0` |
| h965 | `IsWow64Process2` | `0x14046afc8` |
| h995 | `LCMapStringEx` | `0x14046afd0` |
| h996 | `LCMapStringW` | `0x14046afd8` |
| h1008 | `LeaveCriticalSection` | `0x14046afe0` |
| h1012 | `LoadLibraryA` | `0x14046afe8` |
| h1014 | `LoadLibraryExW` | `0x14046aff0` |
| h1015 | `LoadLibraryW` | `0x14046aff8` |
| h1026 | `LocalFree` | `0x14046b000` |
| h1051 | `MoveFileExA` | `0x14046b008` |
| h1055 | `MoveFileW` | `0x14046b010` |
| h1058 | `MulDiv` | `0x14046b018` |
| h1059 | `MultiByteToWideChar` | `0x14046b020` |
| h1087 | `OpenProcess` | `0x14046b028` |
| h1099 | `OutputDebugStringW` | `0x14046b030` |
| h1108 | `PeekNamedPipe` | `0x14046b038` |
| h1118 | `Process32First` | `0x14046b040` |
| h1120 | `Process32Next` | `0x14046b048` |
| h1153 | `QueryPerformanceCounter` | `0x14046b050` |
| h1154 | `QueryPerformanceFrequency` | `0x14046b058` |
| h1176 | `RaiseException` | `0x14046b060` |
| h1190 | `ReadConsoleW` | `0x14046b068` |
| h1193 | `ReadFile` | `0x14046b070` |
| h1258 | `ReleaseSRWLockExclusive` | `0x14046b078` |
| h1260 | `ReleaseSemaphore` | `0x14046b080` |
| h1280 | `ResetEvent` | `0x14046b088` |
| h1289 | `RtlCaptureContext` | `0x14046b090` |
| h1297 | `RtlLookupFunctionEntry` | `0x14046b098` |
| h1299 | `RtlPcToFileHeader` | `0x14046b0a0` |
| h1302 | `RtlUnwind` | `0x14046b0a8` |
| h1303 | `RtlUnwindEx` | `0x14046b0b0` |
| h1304 | `RtlVirtualUnwind` | `0x14046b0b8` |
| h1327 | `SetConsoleCtrlHandler` | `0x14046b0c0` |
| h1366 | `SetEndOfFile` | `0x14046b0c8` |
| h1369 | `SetEnvironmentVariableA` | `0x14046b0d0` |
| h1370 | `SetEnvironmentVariableW` | `0x14046b0d8` |
| h1371 | `SetErrorMode` | `0x14046b0e0` |
| h1372 | `SetEvent` | `0x14046b0e8` |
| h1384 | `SetFilePointer` | `0x14046b0f0` |
| h1385 | `SetFilePointerEx` | `0x14046b0f8` |
| h1400 | `SetLastError` | `0x14046b100` |
| h1427 | `SetStdHandle` | `0x14046b108` |
| h1440 | `SetThreadExecutionState` | `0x14046b110` |
| h1447 | `SetThreadPriority` | `0x14046b118` |
| h1464 | `SetUnhandledExceptionFilter` | `0x14046b120` |
| h1480 | `Sleep` | `0x14046b128` |
| h1482 | `SleepConditionVariableSRW` | `0x14046b130` |
| h1483 | `SleepEx` | `0x14046b138` |
| h1492 | `SystemTimeToFileTime` | `0x14046b140` |
| h1493 | `SystemTimeToTzSpecificLocalTime` | `0x14046b148` |
| h1496 | `TerminateProcess` | `0x14046b150` |
| h1514 | `TlsAlloc` | `0x14046b158` |
| h1515 | `TlsFree` | `0x14046b160` |
| h1516 | `TlsGetValue` | `0x14046b168` |
| h1518 | `TlsSetValue` | `0x14046b170` |
| h1522 | `TryAcquireSRWLockExclusive` | `0x14046b178` |
| h1524 | `TryEnterCriticalSection` | `0x14046b180` |
| h1531 | `UnhandledExceptionFilter` | `0x14046b188` |
| h1551 | `VerSetConditionMask` | `0x14046b190` |
| h1555 | `VerifyVersionInfoW` | `0x14046b198` |
| h1556 | `VirtualAlloc` | `0x14046b1a0` |
| h1559 | `VirtualFree` | `0x14046b1a8` |
| h1562 | `VirtualProtect` | `0x14046b1b0` |
| h1573 | `WaitForSingleObject` | `0x14046b1b8` |
| h1574 | `WaitForSingleObjectEx` | `0x14046b1c0` |
| h1581 | `WakeAllConditionVariable` | `0x14046b1c8` |
| h1612 | `WideCharToMultiByte` | `0x14046b1d0` |
| h1631 | `WriteConsoleW` | `0x14046b1d8` |
| h1632 | `WriteFile` | `0x14046b1e0` |
| h1665 | `lstrcmpA` | `0x14046b1e8` |
| h1677 | `lstrlenA` | `0x14046b1f0` |

### `ADVAPI32.dll` - 13 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h194 | `CryptAcquireContextW` | `0x14046b200` |
| h196 | `CryptCreateHash` | `0x14046b208` |
| h199 | `CryptDestroyHash` | `0x14046b210` |
| h210 | `CryptGenRandom` | `0x14046b218` |
| h213 | `CryptGetHashParam` | `0x14046b220` |
| h217 | `CryptHashData` | `0x14046b228` |
| h220 | `CryptReleaseContext` | `0x14046b230` |
| h237 | `DeregisterEventSource` | `0x14046b238` |
| h597 | `RegCloseKey` | `0x14046b240` |
| h646 | `RegOpenKeyExW` | `0x14046b248` |
| h659 | `RegQueryValueExW` | `0x14046b250` |
| h680 | `RegisterEventSourceW` | `0x14046b258` |
| h698 | `ReportEventW` | `0x14046b260` |

### `SHELL32.dll` - 7 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h9 | `CommandLineToArgvW` | `0x14046b270` |
| h37 | `DragAcceptFiles` | `0x14046b278` |
| h38 | `DragFinish` | `0x14046b280` |
| h42 | `DragQueryFileW` | `0x14046b288` |
| h53 | `ExtractIconExW` | `0x14046b290` |
| h336 | `SHGetFolderPathW` | `0x14046b298` |
| h432 | `ShellExecuteW` | `0x14046b2a0` |

### `CRYPT32.dll` - 16 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h4 | `CertAddCertificateContextToStore` | `0x14046b2b0` |
| h18 | `CertCloseStore` | `0x14046b2b8` |
| h27 | `CertCreateCertificateChainEngine` | `0x14046b2c0` |
| h44 | `CertEnumCertificatesInStore` | `0x14046b2c8` |
| h53 | `CertFindCertificateInStore` | `0x14046b2d0` |
| h55 | `CertFindExtension` | `0x14046b2d8` |
| h61 | `CertFreeCertificateChain` | `0x14046b2e0` |
| h62 | `CertFreeCertificateChainEngine` | `0x14046b2e8` |
| h64 | `CertFreeCertificateContext` | `0x14046b2f0` |
| h69 | `CertGetCertificateChain` | `0x14046b2f8` |
| h75 | `CertGetNameStringW` | `0x14046b300` |
| h89 | `CertOpenStore` | `0x14046b308` |
| h91 | `CertOpenSystemStoreW` | `0x14046b310` |
| h131 | `CryptDecodeObjectEx` | `0x14046b318` |
| h197 | `CryptQueryObject` | `0x14046b320` |
| h223 | `CryptStringToBinaryW` | `0x14046b328` |

### `USER32.dll` - 112 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h4 | `AdjustWindowRectEx` | `0x14046b338` |
| h8 | `AllowSetForegroundWindow` | `0x14046b340` |
| h32 | `CallNextHookEx` | `0x14046b348` |
| h34 | `CallWindowProcW` | `0x14046b350` |
| h41 | `ChangeDisplaySettingsExW` | `0x14046b358` |
| h78 | `ClientToScreen` | `0x14046b360` |
| h79 | `ClipCursor` | `0x14046b368` |
| h80 | `CloseClipboard` | `0x14046b370` |
| h111 | `CreateIconFromResource` | `0x14046b378` |
| h113 | `CreateIconIndirect` | `0x14046b380` |
| h121 | `CreateWindowExA` | `0x14046b388` |
| h122 | `CreateWindowExW` | `0x14046b390` |
| h171 | `DefWindowProcW` | `0x14046b398` |
| h181 | `DestroyIcon` | `0x14046b3a0` |
| h185 | `DestroyWindow` | `0x14046b3a8` |
| h188 | `DialogBoxIndirectParamW` | `0x14046b3b0` |
| h193 | `DispatchMessageW` | `0x14046b3b8` |
| h226 | `DrawTextW` | `0x14046b3c0` |
| h237 | `EmptyClipboard` | `0x14046b3c8` |
| h248 | `EndDialog` | `0x14046b3d0` |
| h260 | `EnumDisplayDevicesW` | `0x14046b3d8` |
| h261 | `EnumDisplayMonitors` | `0x14046b3e0` |
| h265 | `EnumDisplaySettingsW` | `0x14046b3e8` |
| h273 | `EnumWindows` | `0x14046b3f0` |
| h285 | `FlashWindowEx` | `0x14046b3f8` |
| h296 | `GetAsyncKeyState` | `0x14046b400` |
| h305 | `GetClassInfoExW` | `0x14046b408` |
| h314 | `GetClientRect` | `0x14046b410` |
| h315 | `GetClipCursor` | `0x14046b418` |
| h317 | `GetClipboardData` | `0x14046b420` |
| h322 | `GetClipboardSequenceNumber` | `0x14046b428` |
| h330 | `GetCursorPos` | `0x14046b430` |
| h331 | `GetDC` | `0x14046b438` |
| h335 | `GetDesktopWindow` | `0x14046b440` |
| h342 | `GetDlgItem` | `0x14046b448` |
| h346 | `GetDoubleClickTime` | `0x14046b450` |
| h353 | `GetFocus` | `0x14046b458` |
| h370 | `GetKeyState` | `0x14046b460` |
| h371 | `GetKeyboardLayout` | `0x14046b468` |
| h375 | `GetKeyboardState` | `0x14046b470` |
| h385 | `GetMenu` | `0x14046b478` |
| h400 | `GetMessageExtraInfo` | `0x14046b480` |
| h403 | `GetMessageW` | `0x14046b488` |
| h405 | `GetMonitorInfoW` | `0x14046b490` |
| h410 | `GetParent` | `0x14046b498` |
| h444 | `GetProcessWindowStation` | `0x14046b4a0` |
| h447 | `GetPropW` | `0x14046b4a8` |
| h450 | `GetRawInputData` | `0x14046b4b0` |
| h451 | `GetRawInputDeviceInfoA` | `0x14046b4b8` |
| h453 | `GetRawInputDeviceList` | `0x14046b4c0` |
| h469 | `GetSystemMetrics` | `0x14046b4c8` |
| h482 | `GetUpdateRect` | `0x14046b4d0` |
| h486 | `GetUserObjectInformationW` | `0x14046b4d8` |
| h502 | `GetWindowLongPtrW` | `0x14046b4e0` |
| h503 | `GetWindowLongW` | `0x14046b4e8` |
| h510 | `GetWindowRect` | `0x14046b4f0` |
| h516 | `GetWindowTextLengthW` | `0x14046b4f8` |
| h517 | `GetWindowTextW` | `0x14046b500` |
| h518 | `GetWindowThreadProcessId` | `0x14046b508` |
| h560 | `InvalidateRect` | `0x14046b510` |
| h572 | `IsClipboardFormatAvailable` | `0x14046b518` |
| h579 | `IsIconic` | `0x14046b520` |
| h587 | `IsRectEmpty` | `0x14046b528` |
| h604 | `IsWindowVisible` | `0x14046b530` |
| h607 | `KillTimer` | `0x14046b538` |
| h615 | `LoadCursorW` | `0x14046b540` |
| h617 | `LoadIconW` | `0x14046b548` |
| h619 | `LoadImageW` | `0x14046b550` |
| h651 | `MapVirtualKeyW` | `0x14046b558` |
| h658 | `MessageBoxA` | `0x14046b560` |
| h665 | `MessageBoxW` | `0x14046b568` |
| h682 | `OpenClipboard` | `0x14046b570` |
| h696 | `PeekMessageW` | `0x14046b578` |
| h700 | `PostMessageW` | `0x14046b580` |
| h703 | `PostThreadMessageW` | `0x14046b588` |
| h710 | `PtInRect` | `0x14046b590` |
| h749 | `RegisterClassExA` | `0x14046b598` |
| h750 | `RegisterClassExW` | `0x14046b5a0` |
| h751 | `RegisterClassW` | `0x14046b5a8` |
| h757 | `RegisterDeviceNotificationW` | `0x14046b5b0` |
| h770 | `RegisterRawInputDevices` | `0x14046b5b8` |
| h782 | `RegisterWindowMessageA` | `0x14046b5c0` |
| h785 | `ReleaseDC` | `0x14046b5c8` |
| h791 | `RemovePropW` | `0x14046b5d0` |
| h798 | `ScreenToClient` | `0x14046b5d8` |
| h813 | `SendMessageW` | `0x14046b5e0` |
| h826 | `SetClipboardData` | `0x14046b5e8` |
| h831 | `SetCursor` | `0x14046b5f0` |
| h833 | `SetCursorPos` | `0x14046b5f8` |
| h846 | `SetFocus` | `0x14046b600` |
| h848 | `SetForegroundWindow` | `0x14046b608` |
| h854 | `SetLayeredWindowAttributes` | `0x14046b610` |
| h883 | `SetPropW` | `0x14046b618` |
| h902 | `SetTimer` | `0x14046b620` |
| h916 | `SetWindowLongPtrW` | `0x14046b628` |
| h917 | `SetWindowLongW` | `0x14046b630` |
| h920 | `SetWindowPos` | `0x14046b638` |
| h921 | `SetWindowRgn` | `0x14046b640` |
| h925 | `SetWindowTextW` | `0x14046b648` |
| h930 | `SetWindowsHookExW` | `0x14046b650` |
| h945 | `ShowWindow` | `0x14046b658` |
| h960 | `SystemParametersInfoA` | `0x14046b660` |
| h962 | `SystemParametersInfoW` | `0x14046b668` |
| h969 | `ToUnicode` | `0x14046b670` |
| h971 | `TrackMouseEvent` | `0x14046b678` |
| h978 | `TranslateMessage` | `0x14046b680` |
| h983 | `UnhookWindowsHookEx` | `0x14046b688` |
| h988 | `UnregisterClassA` | `0x14046b690` |
| h989 | `UnregisterClassW` | `0x14046b698` |
| h990 | `UnregisterDeviceNotification` | `0x14046b6a0` |
| h1015 | `ValidateRect` | `0x14046b6a8` |
| h1032 | `WindowFromPoint` | `0x14046b6b0` |

### `WS2_32.dll` - 25 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| 116 | `WSACleanup` | `0x14046b6c0` |
| 111 | `WSAGetLastError` | `0x14046b6c8` |
| h59 | `WSAIoctl` | `0x14046b6d0` |
| 112 | `WSASetLastError` | `0x14046b6d8` |
| 115 | `WSAStartup` | `0x14046b6e0` |
| 151 | `__WSAFDIsSet` | `0x14046b6e8` |
| 1 | `accept` | `0x14046b6f0` |
| 2 | `bind` | `0x14046b6f8` |
| 3 | `closesocket` | `0x14046b700` |
| 4 | `connect` | `0x14046b708` |
| h165 | `freeaddrinfo` | `0x14046b710` |
| h166 | `getaddrinfo` | `0x14046b718` |
| 5 | `getpeername` | `0x14046b720` |
| 6 | `getsockname` | `0x14046b728` |
| 7 | `getsockopt` | `0x14046b730` |
| 8 | `htonl` | `0x14046b738` |
| 9 | `htons` | `0x14046b740` |
| 10 | `ioctlsocket` | `0x14046b748` |
| 13 | `listen` | `0x14046b750` |
| 15 | `ntohs` | `0x14046b758` |
| 16 | `recv` | `0x14046b760` |
| 18 | `select` | `0x14046b768` |
| 19 | `send` | `0x14046b770` |
| 21 | `setsockopt` | `0x14046b778` |
| 23 | `socket` | `0x14046b780` |

### `WINMM.dll` - 21 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h134 | `timeBeginPeriod` | `0x14046b790` |
| h135 | `timeEndPeriod` | `0x14046b798` |
| h138 | `timeGetTime` | `0x14046b7a0` |
| h141 | `waveInAddBuffer` | `0x14046b7a8` |
| h142 | `waveInClose` | `0x14046b7b0` |
| h144 | `waveInGetDevCapsW` | `0x14046b7b8` |
| h148 | `waveInGetNumDevs` | `0x14046b7c0` |
| h151 | `waveInOpen` | `0x14046b7c8` |
| h152 | `waveInPrepareHeader` | `0x14046b7d0` |
| h153 | `waveInReset` | `0x14046b7d8` |
| h154 | `waveInStart` | `0x14046b7e0` |
| h156 | `waveInUnprepareHeader` | `0x14046b7e8` |
| h158 | `waveOutClose` | `0x14046b7f0` |
| h160 | `waveOutGetDevCapsW` | `0x14046b7f8` |
| h162 | `waveOutGetErrorTextW` | `0x14046b800` |
| h164 | `waveOutGetNumDevs` | `0x14046b808` |
| h170 | `waveOutOpen` | `0x14046b810` |
| h172 | `waveOutPrepareHeader` | `0x14046b818` |
| h173 | `waveOutReset` | `0x14046b820` |
| h178 | `waveOutUnprepareHeader` | `0x14046b828` |
| h179 | `waveOutWrite` | `0x14046b830` |

### `ole32.dll` - 5 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h43 | `CoCreateInstance` | `0x14046b840` |
| h97 | `CoInitializeEx` | `0x14046b848` |
| h140 | `CoTaskMemFree` | `0x14046b850` |
| h145 | `CoUninitialize` | `0x14046b858` |
| h466 | `PropVariantClear` | `0x14046b860` |

### `GDI32.dll` - 23 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h19 | `BitBlt` | `0x14046b870` |
| h25 | `ChoosePixelFormat` | `0x14046b878` |
| h34 | `CombineRgn` | `0x14046b880` |
| h41 | `CreateBitmap` | `0x14046b888` |
| h48 | `CreateCompatibleBitmap` | `0x14046b890` |
| h49 | `CreateCompatibleDC` | `0x14046b898` |
| h52 | `CreateDCW` | `0x14046b8a0` |
| h55 | `CreateDIBSection` | `0x14046b8a8` |
| h67 | `CreateFontIndirectW` | `0x14046b8b0` |
| h83 | `CreateRectRgn` | `0x14046b8b8` |
| h402 | `DeleteDC` | `0x14046b8c0` |
| h405 | `DeleteObject` | `0x14046b8c8` |
| h406 | `DescribePixelFormat` | `0x14046b8d0` |
| h657 | `GetDIBits` | `0x14046b8d8` |
| h658 | `GetDeviceCaps` | `0x14046b8e0` |
| h659 | `GetDeviceGammaRamp` | `0x14046b8e8` |
| h717 | `GetPixelFormat` | `0x14046b8f0` |
| h742 | `GetTextExtentPoint32A` | `0x14046b8f8` |
| h751 | `GetTextMetricsW` | `0x14046b900` |
| h892 | `SelectObject` | `0x14046b908` |
| h911 | `SetDeviceGammaRamp` | `0x14046b910` |
| h929 | `SetPixelFormat` | `0x14046b918` |
| h956 | `SwapBuffers` | `0x14046b920` |

### `VERSION.dll` - 3 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h0 | `GetFileVersionInfoA` | `0x14046b930` |
| h4 | `GetFileVersionInfoSizeA` | `0x14046b938` |
| h15 | `VerQueryValueA` | `0x14046b940` |

### `IMM32.dll` - 9 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h26 | `ImmAssociateContext` | `0x14046b950` |
| h52 | `ImmGetCandidateListW` | `0x14046b958` |
| h57 | `ImmGetCompositionStringW` | `0x14046b960` |
| h59 | `ImmGetContext` | `0x14046b968` |
| h72 | `ImmGetIMEFileNameA` | `0x14046b970` |
| h100 | `ImmNotifyIME` | `0x14046b978` |
| h107 | `ImmReleaseContext` | `0x14046b980` |
| h118 | `ImmSetCompositionStringW` | `0x14046b988` |
| h119 | `ImmSetCompositionWindow` | `0x14046b990` |

### `OLEAUT32.dll` - 1 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| 6 | `SysFreeString` | `0x14046b9a0` |

### `SETUPAPI.dll` - 6 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h317 | `SetupDiDestroyDeviceInfoList` | `0x14046b9b0` |
| h320 | `SetupDiEnumDeviceInfo` | `0x14046b9b8` |
| h321 | `SetupDiEnumDeviceInterfaces` | `0x14046b9c0` |
| h337 | `SetupDiGetClassDevsA` | `0x14046b9c8` |
| h363 | `SetupDiGetDeviceInterfaceDetailA` | `0x14046b9d0` |
| h369 | `SetupDiGetDeviceRegistryPropertyA` | `0x14046b9d8` |

### `bcrypt.dll` - 1 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h31 | `BCryptGenRandom` | `0x14046b9e8` |

## svc

### `KERNEL32.dll` - 149 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h0 | `AcquireSRWLockExclusive` | `0x4cbf2c` |
| h157 | `CloseHandle` | `0x4cbf30` |
| h177 | `CompareStringEx` | `0x4cbf34` |
| h179 | `CompareStringW` | `0x4cbf38` |
| h212 | `CreateDirectoryW` | `0x4cbf3c` |
| h217 | `CreateEventW` | `0x4cbf40` |
| h227 | `CreateFileMappingW` | `0x4cbf44` |
| h230 | `CreateFileW` | `0x4cbf48` |
| h272 | `CreateThread` | `0x4cbf4c` |
| h295 | `DecodePointer` | `0x4cbf50` |
| h302 | `DeleteCriticalSection` | `0x4cbf54` |
| h309 | `DeleteFileW` | `0x4cbf58` |
| h331 | `DuplicateHandle` | `0x4cbf5c` |
| h335 | `EncodePointer` | `0x4cbf60` |
| h339 | `EnterCriticalSection` | `0x4cbf64` |
| h374 | `EnumSystemLocalesW` | `0x4cbf68` |
| h384 | `ExitProcess` | `0x4cbf6c` |
| h385 | `ExitThread` | `0x4cbf70` |
| h388 | `ExpandEnvironmentStringsW` | `0x4cbf74` |
| h396 | `FileTimeToSystemTime` | `0x4cbf78` |
| h407 | `FindClose` | `0x4cbf7c` |
| h413 | `FindFirstFileExW` | `0x4cbf80` |
| h418 | `FindFirstFileW` | `0x4cbf84` |
| h430 | `FindNextFileW` | `0x4cbf88` |
| h444 | `FlsAlloc` | `0x4cbf8c` |
| h445 | `FlsFree` | `0x4cbf90` |
| h446 | `FlsGetValue` | `0x4cbf94` |
| h448 | `FlsSetValue` | `0x4cbf98` |
| h450 | `FlushFileBuffers` | `0x4cbf9c` |
| h457 | `FormatMessageA` | `0x4cbfa0` |
| h461 | `FreeEnvironmentStringsW` | `0x4cbfa4` |
| h462 | `FreeLibrary` | `0x4cbfa8` |
| h463 | `FreeLibraryAndExitThread` | `0x4cbfac` |
| h469 | `GetACP` | `0x4cbfb0` |
| h484 | `GetCPInfo` | `0x4cbfb4` |
| h505 | `GetCommandLineA` | `0x4cbfb8` |
| h506 | `GetCommandLineW` | `0x4cbfbc` |
| h543 | `GetConsoleMode` | `0x4cbfc0` |
| h547 | `GetConsoleOutputCP` | `0x4cbfc4` |
| h564 | `GetCurrentDirectoryW` | `0x4cbfc8` |
| h571 | `GetCurrentProcess` | `0x4cbfcc` |
| h572 | `GetCurrentProcessId` | `0x4cbfd0` |
| h576 | `GetCurrentThreadId` | `0x4cbfd4` |
| h581 | `GetDateFormatW` | `0x4cbfd8` |
| h595 | `GetDriveTypeW` | `0x4cbfdc` |
| h603 | `GetEnvironmentStringsW` | `0x4cbfe0` |
| h604 | `GetEnvironmentVariableA` | `0x4cbfe4` |
| h608 | `GetExitCodeProcess` | `0x4cbfe8` |
| h614 | `GetFileAttributesExW` | `0x4cbfec` |
| h617 | `GetFileAttributesW` | `0x4cbff0` |
| h619 | `GetFileInformationByHandle` | `0x4cbff4` |
| h625 | `GetFileSizeEx` | `0x4cbff8` |
| h626 | `GetFileTime` | `0x4cbffc` |
| h627 | `GetFileType` | `0x4cc000` |
| h638 | `GetFullPathNameW` | `0x4cc004` |
| h647 | `GetLastError` | `0x4cc008` |
| h650 | `GetLocaleInfoEx` | `0x4cc00c` |
| h651 | `GetLocaleInfoW` | `0x4cc010` |
| h667 | `GetModuleFileNameW` | `0x4cc014` |
| h668 | `GetModuleHandleA` | `0x4cc018` |
| h670 | `GetModuleHandleExW` | `0x4cc01c` |
| h671 | `GetModuleHandleW` | `0x4cc020` |
| h703 | `GetOEMCP` | `0x4cc024` |
| h726 | `GetProcAddress` | `0x4cc028` |
| h733 | `GetProcessHeap` | `0x4cc02c` |
| h762 | `GetStartupInfoW` | `0x4cc030` |
| h764 | `GetStdHandle` | `0x4cc034` |
| h769 | `GetStringTypeW` | `0x4cc038` |
| h778 | `GetSystemDirectoryW` | `0x4cc03c` |
| h785 | `GetSystemTime` | `0x4cc040` |
| h787 | `GetSystemTimeAsFileTime` | `0x4cc044` |
| h802 | `GetTempPathW` | `0x4cc048` |
| h821 | `GetTickCount` | `0x4cc04c` |
| h826 | `GetTimeFormatW` | `0x4cc050` |
| h828 | `GetTimeZoneInformation` | `0x4cc054` |
| h832 | `GetUserDefaultLCID` | `0x4cc058` |
| h866 | `GlobalFree` | `0x4cc05c` |
| h883 | `HeapAlloc` | `0x4cc060` |
| h887 | `HeapFree` | `0x4cc064` |
| h890 | `HeapReAlloc` | `0x4cc068` |
| h892 | `HeapSize` | `0x4cc06c` |
| h908 | `InitializeCriticalSection` | `0x4cc070` |
| h909 | `InitializeCriticalSectionAndSpinCount` | `0x4cc074` |
| h910 | `InitializeCriticalSectionEx` | `0x4cc078` |
| h913 | `InitializeSListHead` | `0x4cc07c` |
| h941 | `IsDebuggerPresent` | `0x4cc080` |
| h949 | `IsProcessorFeaturePresent` | `0x4cc084` |
| h955 | `IsValidCodePage` | `0x4cc088` |
| h957 | `IsValidLocale` | `0x4cc08c` |
| h962 | `IsWow64Process2` | `0x4cc090` |
| h961 | `IsWow64Process` | `0x4cc094` |
| h969 | `K32EnumProcesses` | `0x4cc098` |
| h979 | `K32GetModuleFileNameExW` | `0x4cc09c` |
| h983 | `K32GetProcessImageFileNameW` | `0x4cc0a0` |
| h992 | `LCMapStringEx` | `0x4cc0a4` |
| h993 | `LCMapStringW` | `0x4cc0a8` |
| h1005 | `LeaveCriticalSection` | `0x4cc0ac` |
| h1009 | `LoadLibraryA` | `0x4cc0b0` |
| h1011 | `LoadLibraryExW` | `0x4cc0b4` |
| h1012 | `LoadLibraryW` | `0x4cc0b8` |
| h1018 | `LocalAlloc` | `0x4cc0bc` |
| h1023 | `LocalFree` | `0x4cc0c0` |
| h1039 | `MapViewOfFile` | `0x4cc0c4` |
| h1048 | `MoveFileExA` | `0x4cc0c8` |
| h1049 | `MoveFileExW` | `0x4cc0cc` |
| h1052 | `MoveFileW` | `0x4cc0d0` |
| h1056 | `MultiByteToWideChar` | `0x4cc0d4` |
| h1084 | `OpenProcess` | `0x4cc0d8` |
| h1105 | `PeekNamedPipe` | `0x4cc0dc` |
| h1141 | `QueryDosDeviceW` | `0x4cc0e0` |
| h1150 | `QueryPerformanceCounter` | `0x4cc0e4` |
| h1151 | `QueryPerformanceFrequency` | `0x4cc0e8` |
| h1172 | `RaiseException` | `0x4cc0ec` |
| h1186 | `ReadConsoleW` | `0x4cc0f0` |
| h1189 | `ReadFile` | `0x4cc0f4` |
| h1254 | `ReleaseSRWLockExclusive` | `0x4cc0f8` |
| h1263 | `RemoveDirectoryW` | `0x4cc0fc` |
| h1276 | `ResetEvent` | `0x4cc100` |
| h1289 | `RtlUnwind` | `0x4cc104` |
| h1350 | `SetEndOfFile` | `0x4cc108` |
| h1354 | `SetEnvironmentVariableW` | `0x4cc10c` |
| h1356 | `SetEvent` | `0x4cc110` |
| h1363 | `SetFileAttributesW` | `0x4cc114` |
| h1369 | `SetFilePointerEx` | `0x4cc118` |
| h1385 | `SetLastError` | `0x4cc11c` |
| h1412 | `SetStdHandle` | `0x4cc120` |
| h1448 | `SetUnhandledExceptionFilter` | `0x4cc124` |
| h1464 | `Sleep` | `0x4cc128` |
| h1466 | `SleepConditionVariableSRW` | `0x4cc12c` |
| h1467 | `SleepEx` | `0x4cc130` |
| h1477 | `SystemTimeToTzSpecificLocalTime` | `0x4cc134` |
| h1480 | `TerminateProcess` | `0x4cc138` |
| h1481 | `TerminateThread` | `0x4cc13c` |
| h1498 | `TlsAlloc` | `0x4cc140` |
| h1499 | `TlsFree` | `0x4cc144` |
| h1500 | `TlsGetValue` | `0x4cc148` |
| h1502 | `TlsSetValue` | `0x4cc14c` |
| h1514 | `UnhandledExceptionFilter` | `0x4cc150` |
| h1517 | `UnmapViewOfFile` | `0x4cc154` |
| h1534 | `VerSetConditionMask` | `0x4cc158` |
| h1538 | `VerifyVersionInfoW` | `0x4cc15c` |
| h1545 | `VirtualProtect` | `0x4cc160` |
| h1554 | `WaitForMultipleObjects` | `0x4cc164` |
| h1556 | `WaitForSingleObject` | `0x4cc168` |
| h1557 | `WaitForSingleObjectEx` | `0x4cc16c` |
| h1564 | `WakeAllConditionVariable` | `0x4cc170` |
| h1595 | `WideCharToMultiByte` | `0x4cc174` |
| h1614 | `WriteConsoleW` | `0x4cc178` |
| h1615 | `WriteFile` | `0x4cc17c` |

### `SHELL32.dll` - 4 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h313 | `SHFileOperationW` | `0x4cc184` |
| h336 | `SHGetFolderPathW` | `0x4cc188` |
| h346 | `SHGetKnownFolderPath` | `0x4cc18c` |
| h431 | `ShellExecuteExW` | `0x4cc190` |

### `ADVAPI32.dll` - 39 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h74 | `BuildExplicitAccessWithNameW` | `0x4cc198` |
| h91 | `ChangeServiceConfig2W` | `0x4cc19c` |
| h101 | `CloseServiceHandle` | `0x4cc1a0` |
| h106 | `ControlService` | `0x4cc1a4` |
| h129 | `ConvertStringSecurityDescriptorToSecurityDescriptorW` | `0x4cc1a8` |
| h131 | `ConvertStringSidToSidW` | `0x4cc1ac` |
| h145 | `CreateServiceW` | `0x4cc1b0` |
| h194 | `CryptAcquireContextW` | `0x4cc1b4` |
| h196 | `CryptCreateHash` | `0x4cc1b8` |
| h199 | `CryptDestroyHash` | `0x4cc1bc` |
| h210 | `CryptGenRandom` | `0x4cc1c0` |
| h213 | `CryptGetHashParam` | `0x4cc1c4` |
| h217 | `CryptHashData` | `0x4cc1c8` |
| h220 | `CryptReleaseContext` | `0x4cc1cc` |
| h236 | `DeleteService` | `0x4cc1d0` |
| h328 | `GetSecurityDescriptorDacl` | `0x4cc1d4` |
| h347 | `GetTokenInformation` | `0x4cc1d8` |
| h378 | `InitializeSecurityDescriptor` | `0x4cc1dc` |
| h404 | `LookupAccountSidW` | `0x4cc1e0` |
| h527 | `OpenProcessToken` | `0x4cc1e4` |
| h529 | `OpenSCManagerW` | `0x4cc1e8` |
| h531 | `OpenServiceW` | `0x4cc1ec` |
| h585 | `QueryServiceObjectSecurity` | `0x4cc1f0` |
| h586 | `QueryServiceStatus` | `0x4cc1f4` |
| h597 | `RegCloseKey` | `0x4cc1f8` |
| h606 | `RegCreateKeyExW` | `0x4cc1fc` |
| h617 | `RegDeleteKeyW` | `0x4cc200` |
| h621 | `RegDeleteValueW` | `0x4cc204` |
| h635 | `RegGetValueW` | `0x4cc208` |
| h646 | `RegOpenKeyExW` | `0x4cc20c` |
| h659 | `RegQueryValueExW` | `0x4cc210` |
| h675 | `RegSetValueExW` | `0x4cc214` |
| h684 | `RegisterServiceCtrlHandlerExW` | `0x4cc218` |
| h722 | `SetEntriesInAclW` | `0x4cc21c` |
| h738 | `SetSecurityDescriptorDacl` | `0x4cc220` |
| h747 | `SetServiceObjectSecurity` | `0x4cc224` |
| h748 | `SetServiceStatus` | `0x4cc228` |
| h756 | `StartServiceCtrlDispatcherW` | `0x4cc22c` |
| h757 | `StartServiceW` | `0x4cc230` |

### `ncrypt.dll` - 4 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h78 | `NCryptExportKey` | `0x4cc238` |
| h81 | `NCryptFreeObject` | `0x4cc23c` |
| h84 | `NCryptImportKey` | `0x4cc240` |
| h91 | `NCryptOpenStorageProvider` | `0x4cc244` |

### `VERSION.dll` - 3 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h7 | `GetFileVersionInfoSizeW` | `0x4cc24c` |
| h8 | `GetFileVersionInfoW` | `0x4cc250` |
| h16 | `VerQueryValueW` | `0x4cc254` |

### `ole32.dll` - 1 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h137 | `CoTaskMemFree` | `0x4cc25c` |

### `WS2_32.dll` - 25 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| 116 | `WSACleanup` | `0x4cc264` |
| 111 | `WSAGetLastError` | `0x4cc268` |
| h59 | `WSAIoctl` | `0x4cc26c` |
| 112 | `WSASetLastError` | `0x4cc270` |
| 115 | `WSAStartup` | `0x4cc274` |
| 151 | `__WSAFDIsSet` | `0x4cc278` |
| 1 | `accept` | `0x4cc27c` |
| 2 | `bind` | `0x4cc280` |
| 3 | `closesocket` | `0x4cc284` |
| 4 | `connect` | `0x4cc288` |
| h150 | `freeaddrinfo` | `0x4cc28c` |
| h151 | `getaddrinfo` | `0x4cc290` |
| 5 | `getpeername` | `0x4cc294` |
| 6 | `getsockname` | `0x4cc298` |
| 7 | `getsockopt` | `0x4cc29c` |
| 8 | `htonl` | `0x4cc2a0` |
| 9 | `htons` | `0x4cc2a4` |
| 10 | `ioctlsocket` | `0x4cc2a8` |
| 13 | `listen` | `0x4cc2ac` |
| 15 | `ntohs` | `0x4cc2b0` |
| 16 | `recv` | `0x4cc2b4` |
| 18 | `select` | `0x4cc2b8` |
| 19 | `send` | `0x4cc2bc` |
| 21 | `setsockopt` | `0x4cc2c0` |
| 23 | `socket` | `0x4cc2c4` |

### `CRYPT32.dll` - 15 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h4 | `CertAddCertificateContextToStore` | `0x4cc2cc` |
| h18 | `CertCloseStore` | `0x4cc2d0` |
| h27 | `CertCreateCertificateChainEngine` | `0x4cc2d4` |
| h44 | `CertEnumCertificatesInStore` | `0x4cc2d8` |
| h53 | `CertFindCertificateInStore` | `0x4cc2dc` |
| h55 | `CertFindExtension` | `0x4cc2e0` |
| h61 | `CertFreeCertificateChain` | `0x4cc2e4` |
| h62 | `CertFreeCertificateChainEngine` | `0x4cc2e8` |
| h64 | `CertFreeCertificateContext` | `0x4cc2ec` |
| h69 | `CertGetCertificateChain` | `0x4cc2f0` |
| h75 | `CertGetNameStringW` | `0x4cc2f4` |
| h89 | `CertOpenStore` | `0x4cc2f8` |
| h133 | `CryptDecodeObjectEx` | `0x4cc2fc` |
| h200 | `CryptQueryObject` | `0x4cc300` |
| h228 | `CryptStringToBinaryW` | `0x4cc304` |

### `tbs.dll` - 5 imports

| ord/hint | name | IAT slot |
|---:|---|---|
| h3 | `Tbsi_Context_Create` | `0x4cc30c` |
| h7 | `Tbsi_GetDeviceInfo` | `0x4cc310` |
| h17 | `Tbsip_Cancel_Commands` | `0x4cc314` |
| h18 | `Tbsip_Context_Close` | `0x4cc318` |
| h19 | `Tbsip_Submit_Command` | `0x4cc31c` |

