# svc - functions with BOTH string refs AND IAT imports

76 functions. These are the richest static-analysis targets.

---

## `0x47f69f` (2907B)

- IAT: `WS2_32.dll!htons, WS2_32.dll!ntohs`
- Strings (21): `A:%s/%s` `W:Kerberos` `A:AcquireCredentialsHandle` `A:Failed to acquire credentials.` `A:InitializeSecurityContext` 

## `0x4639dc` (2612B)

- IAT: `CRYPT32.dll!CertCloseStore, CRYPT32.dll!CertFindCertificateInStore, CRYPT32.dll!CertFreeCertificateContext, CRYPT32.dll!CertOpenStore, CRYPT32.dll!CryptStringToBinaryW`
- Strings (16): `A:wine_get_version` `A:ntdll` `A:schannel: this version of Windows is t` `A:Unable to set ciphers to passed via SS` `A:schannel: Failed to get certificate lo` 

## `0x407a09` (1879B)

- IAT: `KERNEL32.dll!GetSystemTimeAsFileTime`
- Strings (26): `W:Software\EasyAntiCheat_EOS` `W:ErrRpt_ServiceState` `W:ErrRpt_LastInitTime` `W:ErrRpt_LastInitInfo1` `W:ErrRpt_LastInitInfo2` 

## `0x41b106` (1739B)

- IAT: `ADVAPI32.dll!CloseServiceHandle, ADVAPI32.dll!OpenSCManagerW, KERNEL32.dll!GetLastError, KERNEL32.dll!Sleep`
- Strings (12): `W:ProductId already marked as installed,` `W:EasyAntiCheat_EOS` `W:Provides security for online multiplay` `W:Easy Anti-Cheat (Epic Online Services)` `W:EasyAntiCheat_EOS` 

## `0x449967` (1417B)

- IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!bind, WS2_32.dll!getsockname, WS2_32.dll!htons, WS2_32.dll!ntohs`
- Strings (4): `A:Couldn't bind to interface '%s'` `A:Couldn't bind to '%s'` `A:getsockname() failed with errno %d: %s` `A:bind failed with errno %d: %s` 

## `0x41e639` (1058B)

- IAT: `KERNEL32.dll!GetLastError, KERNEL32.dll!SetFileAttributesW, KERNEL32.dll!Sleep`
- Strings (3): `W:Empty service executable image path` `W:CopyFileData failed with %i` `W:GetModuleFileName failed with %i` 

## `0x4804e9` (920B)

- IAT: `CRYPT32.dll!CertCreateCertificateChainEngine, CRYPT32.dll!CertGetCertificateChain, CRYPT32.dll!CertOpenStore, KERNEL32.dll!GetLastError`
- Strings (10): `A:schannel: this version of Windows is t` `A:schannel: failed to create certificate` `A:schannel: failed to create certificate` `A:schannel: CertGetCertificateChain fail` `A:schannel: CertGetCertificateChain trus` 

## `0x464c83` (909B)

- IAT: `CRYPT32.dll!CertFreeCertificateContext`
- Strings (8): `A:schannel: failed to setup sequence det` `A:schannel: failed to setup replay detec` `A:schannel: failed to setup confidential` `A:schannel: failed to setup memory alloc` `A:schannel: failed to setup stream orien` 

## `0x41aa4c` (903B)

- IAT: `ADVAPI32.dll!GetTokenInformation, ADVAPI32.dll!OpenProcessToken, KERNEL32.dll!CloseHandle, KERNEL32.dll!GetCurrentProcess, KERNEL32.dll!Sleep`
- Strings (1): `W:install %s` 

## `0x4495d2` (894B)

- IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!connect`
- Strings (1): `A:sa_addr inet_ntop() failed with errno ` 

## `0x41bb76` (886B)

- IAT: `KERNEL32.dll!GetLastError, KERNEL32.dll!SetFileAttributesW`
- Strings (5): `A:Access to registry denied` `A:setup_error.error_registry` `W:ProductId already not installed, no ac` `W:EasyAntiCheat_EOS` `W:GetServiceImagePathByType failed with ` 

## `0x424c62` (869B)

- IAT: `KERNEL32.dll!CloseHandle, KERNEL32.dll!CreateFileW, KERNEL32.dll!GetLastError, KERNEL32.dll!SetEvent`
- Strings (3): `W:CreateFile for read failed with %i.` `W:'%s' (pid: %i) is preventing EAC from ` `W:CreateFile failed with %i.` 

## `0x41bfe3` (806B)

- IAT: `KERNEL32.dll!DeleteFileW, KERNEL32.dll!GetLastError, KERNEL32.dll!RemoveDirectoryW, KERNEL32.dll!SetFileAttributesW`
- Strings (1): `W:DeleteFile failed with %i` 

## `0x448782` (766B)

- IAT: `WS2_32.dll!WSASetLastError`
- Strings (1): `A:Failed to connect to %s port %ld: %s` 

## `0x42a1c6` (747B)

- IAT: `KERNEL32.dll!GetFileAttributesW, KERNEL32.dll!GetLastError`
- Strings (5): `W:Invalid file attributes %X for QueryFi` `W:\StringFileInfo\040904b0\InternalName` `W:GetFileVersionInfoSizeW returned %i. L` `W:GetFileVersionInfoW failed. LastErrorC` `W:VS_FIXEDFILEINFO invalid. ValueLen: %i` 

## `0x43173b` (719B)

- IAT: `ADVAPI32.dll!BuildExplicitAccessWithNameW, ADVAPI32.dll!InitializeSecurityDescriptor, ADVAPI32.dll!LookupAccountSidW, ADVAPI32.dll!SetEntriesInAclW, ADVAPI32.dll!SetSecurityDescriptorDacl`
- Strings (8): `W:ConvertStringSidToSid failed with %i` `W:Failed to allocate %i bytes` `W:HeapAlloc failed with %i` `W:SetEntriesInAcl failed with %i` `W:LookupAccountSid failed with %i` 

## `0x4624f3` (653B)

- IAT: `WS2_32.dll!WSAGetLastError`
- Strings (2): `A:select/poll on SSL socket, errno: %d` `A:schannel: timed out sending data (byte` 

## `0x42ce07` (602B)

- IAT: `KERNEL32.dll!GetLastError`
- Strings (1): `W:RegQueryValueEx failed with %i` 

## `0x428513` (600B)

- IAT: `ADVAPI32.dll!CreateServiceW, ADVAPI32.dll!StartServiceW, KERNEL32.dll!GetLastError`
- Strings (5): `W:EasyAntiCheat_EOSSys` `W:EasyAntiCheat_EOSSys` `W:StartService failed with %i.` `W:OpenSCManager failed with %i.` `W:CreateService failed with %i.` 

## `0x431f56` (574B)

- IAT: `KERNEL32.dll!GetCurrentProcessId, KERNEL32.dll!GetModuleHandleW, KERNEL32.dll!QueryDosDeviceW`
- Strings (3): `W:ntdll.dll` `A:NtQuerySystemInformation` `A:NtQueryObject` 

## `0x448ec3` (573B)

- IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!getpeername, WS2_32.dll!getsockname`
- Strings (4): `A:getpeername() failed with errno %d: %s` `A:getsockname() failed with errno %d: %s` `A:ssrem inet_ntop() failed with errno %d` `A:ssloc inet_ntop() failed with errno %d` 

## `0x42b656` (569B)

- IAT: `ADVAPI32.dll!RegisterServiceCtrlHandlerExW, ADVAPI32.dll!SetServiceStatus, KERNEL32.dll!GetLastError, KERNEL32.dll!GetModuleFileNameW`
- Strings (1): `W:EasyAntiCheat_EOS` 

## `0x42d9aa` (562B)

- IAT: `ADVAPI32.dll!RegCloseKey, ADVAPI32.dll!RegOpenKeyExW, KERNEL32.dll!GetLastError`
- Strings (2): `W:Software\EasyAntiCheat_EOS` `W:RegOpenKeyEx failed with %i` 

## `0x417546` (554B)

- IAT: `KERNEL32.dll!GetProcAddress, KERNEL32.dll!GetSystemDirectoryW, KERNEL32.dll!LoadLibraryW`
- Strings (18): `W:wintrust.dll` `W:%s%s` `W:crypt32.dll` `W:%s%s` `A:WinVerifyTrust` 

## `0x4a4549` (519B)

- IAT: `KERNEL32.dll!GetACP, KERNEL32.dll!IsValidCodePage`
- Strings (1): `W:utf8` 

## `0x46501a` (518B)

- IAT: `WS2_32.dll!WSAGetLastError`
- Strings (2): `A:select/poll on SSL/TLS socket, errno: ` `A:SSL/TLS connection timeout` 

## `0x430f7f` (477B)

- IAT: `ADVAPI32.dll!CloseServiceHandle, KERNEL32.dll!GetLastError`
- Strings (3): `W:Invalid parameters` `W:OpenSCManager failed with %i` `W:OpenService failed with %i` 

## `0x42a73d` (463B)

- IAT: `KERNEL32.dll!GetLastError`
- Strings (2): `W:.tmp` `W:Easy Anti-Cheat Service (EOS)` 

## `0x480d8c` (452B)

- IAT: `CRYPT32.dll!CertFindExtension, CRYPT32.dll!CertGetNameStringW, CRYPT32.dll!CryptDecodeObjectEx`
- Strings (8): `A:schannel: Null certificate context.` `A:schannel: Null certificate info.` `A:2.5.29.17` `A:schannel: CertFindExtension() returned` `A:2.5.29.17` 

## `0x41ca29` (422B)

- IAT: `KERNEL32.dll!CloseHandle, KERNEL32.dll!GetExitCodeProcess, KERNEL32.dll!GetLastError, KERNEL32.dll!WaitForSingleObject, SHELL32.dll!ShellExecuteExW`
- Strings (1): `W: --elevated` 

## `0x44a690` (416B)

- IAT: `KERNEL32.dll!GetModuleHandleW, KERNEL32.dll!GetProcAddress, KERNEL32.dll!GetSystemDirectoryW, KERNEL32.dll!LoadLibraryW`
- Strings (3): `W:kernel32` `A:LoadLibraryExW` `A:AddDllDirectory` 

## `0x480963` (416B)

- IAT: `KERNEL32.dll!CreateFileW, KERNEL32.dll!GetFileSizeEx, KERNEL32.dll!GetLastError`
- Strings (4): `A:schannel: invalid path name for CA fil` `A:schannel: failed to open CA file '%s':` `A:schannel: failed to determine size of ` `A:schannel: CA file exceeds max size of ` 

## `0x4251e2` (398B)

- IAT: `ADVAPI32.dll!RegCloseKey, ADVAPI32.dll!RegOpenKeyExW, ADVAPI32.dll!RegSetValueExW`
- Strings (1): `W:OpaqueKeyBlob` 

## `0x414c42` (384B)

- IAT: `KERNEL32.dll!WideCharToMultiByte`
- Strings (2): `A:W2U8_ERROR` `A:W2U8_ERROR` 

## `0x4315bf` (380B)

- IAT: `ADVAPI32.dll!CloseServiceHandle, ADVAPI32.dll!QueryServiceObjectSecurity, KERNEL32.dll!GetLastError, KERNEL32.dll!GetProcessHeap, KERNEL32.dll!HeapAlloc`
- Strings (3): `W:QueryServiceObjectSecurity failed with` `W:GetSecurityDescriptorDacl failed with ` `W:QueryServiceObjectSecurity failed with` 

## `0x42c7fc` (378B)

- IAT: `ADVAPI32.dll!RegCloseKey`
- Strings (1): `W:Invalid ProductId` 

## `0x462783` (365B)

- IAT: `CRYPT32.dll!CertFreeCertificateContext`
- Strings (3): `A:SSL: public key does not match pinned ` `A:SSL: failed retrieving public key from` `A:schannel: Failed to read remote certif` 

## `0x402956` (362B)

- IAT: `KERNEL32.dll!GetProcAddress, KERNEL32.dll!GlobalFree, KERNEL32.dll!LoadLibraryA`
- Strings (4): `A:winhttp.dll` `A:WinHttpGetIEProxyConfigForCurrentUser` `A:WinHttpOpen` `A:WinHttpGetProxyForUrl` 

## `0x431306` (362B)

- IAT: `ADVAPI32.dll!GetSecurityDescriptorDacl, ADVAPI32.dll!LookupAccountSidW, ADVAPI32.dll!OpenSCManagerW, ADVAPI32.dll!OpenServiceW, ADVAPI32.dll!QueryServiceObjectSecurity`
- Strings (2): `W:S-1-1-0` `W:LookupAccountSid failed with %i` 

## `0x42d641` (331B)

- IAT: `ADVAPI32.dll!RegCloseKey, KERNEL32.dll!GetLastError`
- Strings (2): `W:Invalid ProductId` `W:RegOpenKeyEx failed with %i` 

## `0x437e03` (305B)

- IAT: `KERNEL32.dll!GetLastError`
- Strings (15): `A:SEC_E_ALGORITHM_MISMATCH` `A:%s (0x%08X)` `A:%s - %s` `A:SEC_E_BAD_BINDINGS` `A:SEC_E_BAD_PKGID` 

## `0x42cce9` (286B)

- IAT: `ADVAPI32.dll!RegQueryValueExW`
- Strings (1): `W:ProductsInstalled` 

## `0x41eef9` (280B)

- IAT: `KERNEL32.dll!GetLastError`
- Strings (1): `W:CreateService failed with %i` 

## `0x42d506` (251B)

- IAT: `ADVAPI32.dll!RegOpenKeyExW`
- Strings (1): `W:Software\EasyAntiCheat_EOS` 

## `0x41f5ef` (245B)

- IAT: `KERNEL32.dll!MoveFileW`
- Strings (1): `W:EasyAntiCheat_Setup.exe.tmp` 

## `0x414de0` (240B)

- IAT: `KERNEL32.dll!MultiByteToWideChar`
- Strings (1): `W:U82W_ERROR` 

## `0x447e03` (237B)

- IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!recv`
- Strings (1): `A:Recv failure: %s` 

## `0x42d821` (227B)

- IAT: `ADVAPI32.dll!RegCloseKey, ADVAPI32.dll!RegDeleteKeyW, KERNEL32.dll!GetLastError`
- Strings (3): `W:Software\EasyAntiCheat_EOS` `W:RegDeleteKeyW failed with %i` `W:RegOpenKeyEx failed with %i` 

## `0x424423` (221B)

- IAT: `KERNEL32.dll!CreateEventW, KERNEL32.dll!LocalFree, KERNEL32.dll!MapViewOfFile`
- Strings (3): `W:Global\EasyAntiCheat_EOSEventModule` `W:Global\EasyAntiCheat_EOSEventDriver` `W:Global\EasyAntiCheat_EOSEventGame` 

## `0x447ef3` (205B)

- IAT: `WS2_32.dll!WSAGetLastError, WS2_32.dll!send`
- Strings (1): `A:Send failure: %s` 


+26 more
