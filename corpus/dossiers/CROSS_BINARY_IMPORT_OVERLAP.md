# EAC - Import overlap across all 4 binaries

Which functions do ALL binaries import vs unique imports.

## Shared by ALL 4 (0)


## Shared by 3 of 4 (0)


## Unique to driver (1)

- `FltRegisterFilter`

## Unique to bdll (0)


## Unique to adll (4)

- `OpenEventW`
- `OpenFileMappingW`
- `OutputDebugStringA`
- `QueryServiceConfigW`

## Unique to svc (218)

- `AcquireSRWLockExclusive`
- `BuildExplicitAccessWithNameW`
- `CertAddCertificateContextToStore`
- `CertCloseStore`
- `CertCreateCertificateChainEngine`
- `CertEnumCertificatesInStore`
- `CertFindCertificateInStore`
- `CertFindExtension`
- `CertFreeCertificateChain`
- `CertFreeCertificateChainEngine`
- `CertFreeCertificateContext`
- `CertGetCertificateChain`
- `CertGetNameStringW`
- `CertOpenStore`
- `ChangeServiceConfig2W`
- `CoTaskMemFree`
- `CompareStringEx`
- `CompareStringW`
- `ConvertStringSecurityDescriptorToSecurityDescriptorW`
- `ConvertStringSidToSidW`
- `CreateDirectoryW`
- `CreateFileMappingW`
- `CreateFileW`
- `CreateServiceW`
- `CryptAcquireContextW`
- `CryptCreateHash`
- `CryptDecodeObjectEx`
- `CryptDestroyHash`
- `CryptGenRandom`
- `CryptGetHashParam`
- `CryptHashData`
- `CryptQueryObject`
- `CryptReleaseContext`
- `CryptStringToBinaryW`
- `DecodePointer`
- `DeleteCriticalSection`
- `DeleteService`
- `DuplicateHandle`
- `EncodePointer`
- `EnterCriticalSection`
- `EnumSystemLocalesW`
- `ExitProcess`
- `ExitThread`
- `ExpandEnvironmentStringsW`
- `FileTimeToSystemTime`
- `FindClose`
- `FindFirstFileExW`
- `FindFirstFileW`
- `FindNextFileW`
- `FlsAlloc`
- `FlsFree`
- `FlsGetValue`
- `FlsSetValue`
- `FlushFileBuffers`
- `FormatMessageA`
- `FreeEnvironmentStringsW`
- `FreeLibrary`
- `FreeLibraryAndExitThread`
- `GetACP`
- `GetCPInfo`
- `GetCommandLineA`
- `GetCommandLineW`
- `GetConsoleMode`
- `GetConsoleOutputCP`
- `GetCurrentDirectoryW`
- `GetCurrentProcess`
- `GetCurrentProcessId`
- `GetCurrentThreadId`
- `GetDateFormatW`
- `GetDriveTypeW`
- `GetEnvironmentStringsW`
- `GetEnvironmentVariableA`
- `GetFileAttributesExW`
- `GetFileAttributesW`
- `GetFileInformationByHandle`
- `GetFileSizeEx`
- `GetFileTime`
- `GetFileType`
- `GetFileVersionInfoSizeW`
- `GetFileVersionInfoW`
- `GetFullPathNameW`
- `GetLocaleInfoEx`
- `GetModuleFileNameW`
- `GetModuleHandleA`
- `GetModuleHandleExW`
- `GetOEMCP`
- `GetProcAddress`
- `GetSecurityDescriptorDacl`
- `GetStartupInfoW`
- `GetStdHandle`
- `GetStringTypeW`
- `GetSystemDirectoryW`
- `GetSystemTime`
- `GetTickCount`
- `GetTimeFormatW`
- `GetTimeZoneInformation`
- `GetTokenInformation`
- `GetUserDefaultLCID`
- `GlobalFree`
- `HeapReAlloc`

... +118 more

