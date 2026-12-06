# svc.exe - 245 imports classified by functional category

## other (131)

- `advapi32.dll!BuildExplicitAccessWithNameW`
- `advapi32.dll!ConvertStringSecurityDescriptorToSecurityDescriptorW`
- `advapi32.dll!ConvertStringSidToSidW`
- `advapi32.dll!GetSecurityDescriptorDacl`
- `advapi32.dll!LookupAccountSidW`
- `advapi32.dll!RegGetValueW`
- `advapi32.dll!SetEntriesInAclW`
- `crypt32.dll!CertAddCertificateContextToStore`
- `crypt32.dll!CertCloseStore`
- `crypt32.dll!CertCreateCertificateChainEngine`
- `crypt32.dll!CertEnumCertificatesInStore`
- `crypt32.dll!CertFindCertificateInStore`
- `crypt32.dll!CertFindExtension`
- `crypt32.dll!CertFreeCertificateChain`
- `crypt32.dll!CertFreeCertificateChainEngine`
- `crypt32.dll!CertFreeCertificateContext`
- `crypt32.dll!CertGetCertificateChain`
- `crypt32.dll!CertGetNameStringW`
- `crypt32.dll!CertOpenStore`
- `kernel32.dll!AcquireSRWLockExclusive`
- `kernel32.dll!CompareStringEx`
- `kernel32.dll!CompareStringW`
- `kernel32.dll!CreateDirectoryW`
- `kernel32.dll!DecodePointer`
- `kernel32.dll!DuplicateHandle`
- `kernel32.dll!EncodePointer`
- `kernel32.dll!EnumSystemLocalesW`
- `kernel32.dll!ExpandEnvironmentStringsW`
- `kernel32.dll!FileTimeToSystemTime`
- `kernel32.dll!FindClose`
- `kernel32.dll!FlsAlloc`
- `kernel32.dll!FlsFree`
- `kernel32.dll!FlsGetValue`
- `kernel32.dll!FlsSetValue`
- `kernel32.dll!FlushFileBuffers`
- `kernel32.dll!FormatMessageA`
- `kernel32.dll!FreeEnvironmentStringsW`
- `kernel32.dll!FreeLibrary`
- `kernel32.dll!GetACP`
- `kernel32.dll!GetCPInfo`
- `kernel32.dll!GetCommandLineA`
- `kernel32.dll!GetCommandLineW`
- `kernel32.dll!GetConsoleMode`
- `kernel32.dll!GetConsoleOutputCP`
- `kernel32.dll!GetCurrentDirectoryW`
- `kernel32.dll!GetDateFormatW`
- `kernel32.dll!GetDriveTypeW`
- `kernel32.dll!GetEnvironmentStringsW`
- `kernel32.dll!GetEnvironmentVariableA`
- `kernel32.dll!GetFileInformationByHandle`
- `kernel32.dll!GetFileTime`
- `kernel32.dll!GetFileType`
- `kernel32.dll!GetFullPathNameW`
- `kernel32.dll!GetLastError`
- `kernel32.dll!GetLocaleInfoEx`
- `kernel32.dll!GetLocaleInfoW`
- `kernel32.dll!GetModuleFileNameW`
- `kernel32.dll!GetModuleHandleA`
- `kernel32.dll!GetModuleHandleExW`
- `kernel32.dll!GetModuleHandleW`
- `kernel32.dll!GetOEMCP`
- `kernel32.dll!GetProcAddress`
- `kernel32.dll!GetProcessHeap`
- `kernel32.dll!GetStartupInfoW`
- `kernel32.dll!GetStdHandle`
- `kernel32.dll!GetStringTypeW`
- `kernel32.dll!GetSystemDirectoryW`
- `kernel32.dll!GetTempPathW`
- `kernel32.dll!GetTimeFormatW`
- `kernel32.dll!GetTimeZoneInformation`
- `kernel32.dll!GetUserDefaultLCID`
- `kernel32.dll!HeapReAlloc`
- `kernel32.dll!HeapSize`
- `kernel32.dll!InitializeSListHead`
- `kernel32.dll!IsDebuggerPresent`
- `kernel32.dll!IsProcessorFeaturePresent`
- `kernel32.dll!IsValidCodePage`
- `kernel32.dll!IsValidLocale`
- `kernel32.dll!K32EnumProcesses`
- `kernel32.dll!K32GetModuleFileNameExW`
- `kernel32.dll!K32GetProcessImageFileNameW`
- `kernel32.dll!LCMapStringEx`
- `kernel32.dll!LCMapStringW`
- `kernel32.dll!LoadLibraryA`
- `kernel32.dll!LoadLibraryExW`
- `kernel32.dll!LoadLibraryW`
- `kernel32.dll!MapViewOfFile`
- `kernel32.dll!MoveFileExA`
- `kernel32.dll!MoveFileExW`
- `kernel32.dll!MoveFileW`
- `kernel32.dll!PeekNamedPipe`
- `kernel32.dll!QueryDosDeviceW`
- `kernel32.dll!RaiseException`
- `kernel32.dll!ReadConsoleW`
- `kernel32.dll!ReleaseSRWLockExclusive`
- `kernel32.dll!RemoveDirectoryW`
- `kernel32.dll!RtlUnwind`
- `kernel32.dll!SetEndOfFile`
- `kernel32.dll!SetEnvironmentVariableW`
- `kernel32.dll!SetFileAttributesW`
- `kernel32.dll!SetLastError`
- `kernel32.dll!SetStdHandle`
- `kernel32.dll!SetUnhandledExceptionFilter`
- `kernel32.dll!SystemTimeToTzSpecificLocalTime`
- `kernel32.dll!UnhandledExceptionFilter`
- `kernel32.dll!UnmapViewOfFile`
- `kernel32.dll!VerSetConditionMask`
- `kernel32.dll!VerifyVersionInfoW`
- `kernel32.dll!WakeAllConditionVariable`
- `kernel32.dll!WriteConsoleW`
- `ole32.dll!CoTaskMemFree`
- `shell32.dll!SHFileOperationW`
- `shell32.dll!SHGetFolderPathW`
- `shell32.dll!SHGetKnownFolderPath`
- `shell32.dll!ShellExecuteExW`
- `tbs.dll!Tbsi_Context_Create`
- `tbs.dll!Tbsi_GetDeviceInfo`
- `tbs.dll!Tbsip_Cancel_Commands`
- `tbs.dll!Tbsip_Context_Close`
- `tbs.dll!Tbsip_Submit_Command`
- `version.dll!GetFileVersionInfoSizeW`
- `version.dll!GetFileVersionInfoW`
- `version.dll!VerQueryValueW`
- `ws2_32.dll!freeaddrinfo`
- `ws2_32.dll!getpeername`
- `ws2_32.dll!getsockname`
- `ws2_32.dll!getsockopt`
- `ws2_32.dll!htonl`
- `ws2_32.dll!htons`
- `ws2_32.dll!ntohs`
- `ws2_32.dll!setsockopt`

## network (17)

- `ws2_32.dll!WSACleanup`
- `ws2_32.dll!WSAGetLastError`
- `ws2_32.dll!WSAIoctl`
- `ws2_32.dll!WSASetLastError`
- `ws2_32.dll!WSAStartup`
- `ws2_32.dll!__WSAFDIsSet`
- `ws2_32.dll!accept`
- `ws2_32.dll!bind`
- `ws2_32.dll!closesocket`
- `ws2_32.dll!connect`
- `ws2_32.dll!getaddrinfo`
- `ws2_32.dll!ioctlsocket`
- `ws2_32.dll!listen`
- `ws2_32.dll!recv`
- `ws2_32.dll!select`
- `ws2_32.dll!send`
- `ws2_32.dll!socket`

## service_mgmt (14)

- `advapi32.dll!ChangeServiceConfig2W`
- `advapi32.dll!CloseServiceHandle`
- `advapi32.dll!ControlService`
- `advapi32.dll!CreateServiceW`
- `advapi32.dll!DeleteService`
- `advapi32.dll!OpenSCManagerW`
- `advapi32.dll!OpenServiceW`
- `advapi32.dll!QueryServiceObjectSecurity`
- `advapi32.dll!QueryServiceStatus`
- `advapi32.dll!RegisterServiceCtrlHandlerExW`
- `advapi32.dll!SetServiceObjectSecurity`
- `advapi32.dll!SetServiceStatus`
- `advapi32.dll!StartServiceCtrlDispatcherW`
- `advapi32.dll!StartServiceW`

## crypto (14)

- `advapi32.dll!CryptAcquireContextW`
- `advapi32.dll!CryptCreateHash`
- `advapi32.dll!CryptDestroyHash`
- `advapi32.dll!CryptGenRandom`
- `advapi32.dll!CryptGetHashParam`
- `advapi32.dll!CryptHashData`
- `advapi32.dll!CryptReleaseContext`
- `crypt32.dll!CryptDecodeObjectEx`
- `crypt32.dll!CryptQueryObject`
- `crypt32.dll!CryptStringToBinaryW`
- `ncrypt.dll!NCryptExportKey`
- `ncrypt.dll!NCryptFreeObject`
- `ncrypt.dll!NCryptImportKey`
- `ncrypt.dll!NCryptOpenStorageProvider`

## file_io (13)

- `kernel32.dll!CloseHandle`
- `kernel32.dll!CreateFileMappingW`
- `kernel32.dll!CreateFileW`
- `kernel32.dll!DeleteFileW`
- `kernel32.dll!FindFirstFileExW`
- `kernel32.dll!FindFirstFileW`
- `kernel32.dll!FindNextFileW`
- `kernel32.dll!GetFileAttributesExW`
- `kernel32.dll!GetFileAttributesW`
- `kernel32.dll!GetFileSizeEx`
- `kernel32.dll!ReadFile`
- `kernel32.dll!SetFilePointerEx`
- `kernel32.dll!WriteFile`

## sync (12)

- `kernel32.dll!CreateEventW`
- `kernel32.dll!DeleteCriticalSection`
- `kernel32.dll!EnterCriticalSection`
- `kernel32.dll!InitializeCriticalSection`
- `kernel32.dll!InitializeCriticalSectionAndSpinCount`
- `kernel32.dll!InitializeCriticalSectionEx`
- `kernel32.dll!LeaveCriticalSection`
- `kernel32.dll!ResetEvent`
- `kernel32.dll!SetEvent`
- `kernel32.dll!WaitForMultipleObjects`
- `kernel32.dll!WaitForSingleObject`
- `kernel32.dll!WaitForSingleObjectEx`

## thread (9)

- `kernel32.dll!CreateThread`
- `kernel32.dll!ExitThread`
- `kernel32.dll!FreeLibraryAndExitThread`
- `kernel32.dll!GetCurrentThreadId`
- `kernel32.dll!TerminateThread`
- `kernel32.dll!TlsAlloc`
- `kernel32.dll!TlsFree`
- `kernel32.dll!TlsGetValue`
- `kernel32.dll!TlsSetValue`

## process (9)

- `advapi32.dll!OpenProcessToken`
- `kernel32.dll!ExitProcess`
- `kernel32.dll!GetCurrentProcess`
- `kernel32.dll!GetCurrentProcessId`
- `kernel32.dll!GetExitCodeProcess`
- `kernel32.dll!IsWow64Process`
- `kernel32.dll!IsWow64Process2`
- `kernel32.dll!OpenProcess`
- `kernel32.dll!TerminateProcess`

## time (8)

- `kernel32.dll!GetSystemTime`
- `kernel32.dll!GetSystemTimeAsFileTime`
- `kernel32.dll!GetTickCount`
- `kernel32.dll!QueryPerformanceCounter`
- `kernel32.dll!QueryPerformanceFrequency`
- `kernel32.dll!Sleep`
- `kernel32.dll!SleepConditionVariableSRW`
- `kernel32.dll!SleepEx`

## registry (7)

- `advapi32.dll!RegCloseKey`
- `advapi32.dll!RegCreateKeyExW`
- `advapi32.dll!RegDeleteKeyW`
- `advapi32.dll!RegDeleteValueW`
- `advapi32.dll!RegOpenKeyExW`
- `advapi32.dll!RegQueryValueExW`
- `advapi32.dll!RegSetValueExW`

## memory (6)

- `kernel32.dll!GlobalFree`
- `kernel32.dll!HeapAlloc`
- `kernel32.dll!HeapFree`
- `kernel32.dll!LocalAlloc`
- `kernel32.dll!LocalFree`
- `kernel32.dll!VirtualProtect`

## security (3)

- `advapi32.dll!GetTokenInformation`
- `advapi32.dll!InitializeSecurityDescriptor`
- `advapi32.dll!SetSecurityDescriptorDacl`

## string (2)

- `kernel32.dll!MultiByteToWideChar`
- `kernel32.dll!WideCharToMultiByte`

