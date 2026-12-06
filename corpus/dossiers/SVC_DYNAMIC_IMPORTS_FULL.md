# svc.exe — Dynamic-Import Full Carve (Stage 33)

Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)

* GetProcAddress IAT slot    : `0x4cc028`
* GetProcAddress call sites  : **40**
* Resolved (dll, api) pairs  : **38**
* Unresolved call sites      : **2**
* LoadLibrary* call sites    : **15**

## Resolved dynamic-import table

| # | callsite_va | api_dll | api_name | storage_va | caller_count | hModule_source |
|---|---|---|---|---|---|---|
| 1 | `0x4029e1` | winhttp | `WinHttpGetIEProxyConfigForCurrentUser` | — | 0 | mov dword ptr [ebp + 8] |
| 2 | `0x402a04` | winhttp | `WinHttpOpen` | — | 0 | mov eax |
| 3 | `0x402a24` | winhttp | `WinHttpGetProxyForUrl` | — | 0 | mov eax |
| 4 | `0x40993d` | dbgeng | `DebugCreate` | — | 0 | mod_handle_ret LoadLibraryW(dbgeng.dll) |
| 5 | `0x409962` | ole32 | `CoInitializeEx` | — | 0 | mod_handle_ret LoadLibraryW(ole32.dll) |
| 6 | `0x409977` | ole32 | `CoUninitialize` | — | 0 | mov eax |
| 7 | `0x4171e3` | advapi32 | `RegOpenKeyExW` | `0x4d44a4` | 2 | global [0x4d44d4]=advapi32.dll |
| 8 | `0x4172dd` | advapi32 | `RegCloseKey` | `0x4d44ac` | 2 | global [0x4d44d4]=advapi32.dll |
| 9 | `0x417357` | advapi32 | `RegQueryValueExW` | `0x4d44c4` | 3 | global [0x4d44d4]=advapi32.dll |
| 10 | `0x4175ef` | wintrust | `WinVerifyTrust` | `0x4d44dc` | 2 | mod_handle_ret LoadLibraryW(?) |
| 11 | `0x417608` | crypt32 | `CryptDecodeObject` | `0x4d4514` | 0 | mov eax |
| 12 | `0x417621` | crypt32 | `CryptQueryObject` | `0x4d44f0` | 1 | mov eax |
| 13 | `0x41763a` | crypt32 | `CryptMsgGetParam` | `0x4d44f4` | 2 | mov eax |
| 14 | `0x417653` | crypt32 | `CertEnumCertificatesInStore` | `0x4d450c` | 0 | mov eax |
| 15 | `0x41766c` | crypt32 | `CertFindCertificateInStore` | `0x4d44f8` | 1 | mov eax |
| 16 | `0x417685` | crypt32 | `CertGetNameStringW` | `0x4d44ec` | 3 | mov eax |
| 17 | `0x41769e` | crypt32 | `CertFreeCertificateContext` | `0x4d44fc` | 1 | mov eax |
| 18 | `0x4176b7` | crypt32 | `CertOpenSystemStoreW` | `0x4d4508` | 0 | mov eax |
| 19 | `0x4176cc` | crypt32 | `CertCloseStore` | `0x4d4500` | 1 | mov eax |
| 20 | `0x4176e1` | crypt32 | `CryptMsgClose` | `0x4d4504` | 1 | mov eax |
| 21 | `0x4176f6` | wintrust | `WTHelperProvDataFromStateData` | `0x4d44e0` | 1 | mod_handle_ret LoadLibraryW(?) |
| 22 | `0x41770b` | wintrust | `WTHelperGetProvSignerFromChain` | `0x4d44e4` | 1 |   |
| 23 | `0x417720` | wintrust | `WTHelperGetProvCertFromChain` | `0x4d44e8` | 1 |   |
| 24 | `0x418acf` | wevtapi | `EvtClose` | — | 0 | mod_handle_ret LoadLibraryW(Wevtapi.dll) |
| 25 | `0x418ae3` | wevtapi | `EvtNext` | — | 0 | mov eax |
| 26 | `0x418af7` | wevtapi | `EvtQuery` | — | 0 | mov eax |
| 27 | `0x418b0b` | wevtapi | `EvtRender` | — | 0 | mov eax |
| 28 | `0x418b1f` | wevtapi | `EvtCreateRenderContext` | — | 0 | mov eax |
| 29 | `0x424030` | tbs | `Tbsi_GetDeviceInfo` | — | 0 | mod_handle_ret LoadLibraryW(tbs.dll) |
| 30 | `0x4240ae` | tpmcoreprovisioning | `TpmRetrieveEkCertificate` | — | 0 | mod_handle_ret LoadLibraryW(TpmCoreProvisioning.dll) |
| 31 | `0x44a4ce` | iphlpapi | `if_nametoindex` | — | 0 | call_clobber 0x44a690 |
| 32 | `0x44a6b3` | kernel32 | `LoadLibraryExW` | — | 0 | mov eax |
| 33 | `0x44a706` | kernel32 | `AddDllDirectory` | — | 0 | mod_handle_ret LoadLibraryW(?) |
| 34 | `0x463a88` | ntdll | `wine_get_version` | — | 0 | mod_handle_ret GetModuleHandleA(ntdll) |
| 35 | `0x46991e` | secur32 | `InitSecurityInterfaceW` | — | 0 | call_clobber 0x44a690 |
| 36 | `0x47d0d4` | kernel32 | `GetSystemTimePreciseAsFileTime` | `0x4d50b8` | 0 | mov eax |
| 37 | `0x47d0e5` | kernel32 | `GetTempPath2W` | `0x4d50bc` | 0 | mov eax |
| 38 | `0x49277b` | mscoree | `CorExitProcess` | — | 0 | gmh_ex GetModuleHandleExW(mscoree.dll) |

## Unresolved call sites

- `0x49fc13`  (push-reg-no-lea)
- `0x4a9baa`  (push-reg-no-lea)

## Capability summary

### Cert*  (6 APIs)
`CertCloseStore`, `CertEnumCertificatesInStore`, `CertFindCertificateInStore`, `CertFreeCertificateContext`, `CertGetNameStringW`, `CertOpenSystemStoreW`

### WinVerifyTrust/WinTrust  (4 APIs)
`WTHelperGetProvCertFromChain`, `WTHelperGetProvSignerFromChain`, `WTHelperProvDataFromStateData`, `WinVerifyTrust`

### Crypt*  (4 APIs)
`CryptDecodeObject`, `CryptMsgClose`, `CryptMsgGetParam`, `CryptQueryObject`

### Networking (WSA/WinHttp/wininet)  (3 APIs)
`WinHttpGetIEProxyConfigForCurrentUser`, `WinHttpGetProxyForUrl`, `WinHttpOpen`

### Registry (Reg*)  (3 APIs)
`RegCloseKey`, `RegOpenKeyExW`, `RegQueryValueExW`

### WMI / COM (Co*/IWbem)  (2 APIs)
`CoInitializeEx`, `CoUninitialize`

### TPM / TBS  (2 APIs)
`Tbsi_GetDeviceInfo`, `TpmRetrieveEkCertificate`

### Time precise / tempdir  (2 APIs)
`GetSystemTimePreciseAsFileTime`, `GetTempPath2W`


## LoadLibrary targets

| callsite_va | api | library |
|---|---|---|
| `0x402997` | LoadLibraryA | `winhttp.dll` |
| `0x40992b` | LoadLibraryW | `dbgeng.dll` |
| `0x40994f` | LoadLibraryW | `ole32.dll` |
| `0x417254` | LoadLibraryW | `advapi32.dll` |
| `0x4175aa` | LoadLibraryW | `?` |
| `0x4175cc` | LoadLibraryW | `?` |
| `0x418abd` | LoadLibraryW | `Wevtapi.dll` |
| `0x42400c` | LoadLibraryW | `tbs.dll` |
| `0x42408a` | LoadLibraryW | `TpmCoreProvisioning.dll` |
| `0x44a6ed` | LoadLibraryW | `?` |
| `0x44a7ed` | LoadLibraryW | `?` |
| `0x49fb02` | LoadLibraryExW | `?` |
| `0x49fb4a` | LoadLibraryExW | `?` |
| `0x4a9adf` | LoadLibraryExW | `?` |
| `0x4a9b11` | LoadLibraryExW | `?` |

### Unique DLLs explicitly LoadLibrary'd

- `winhttp.dll`  (1 call-site)
- `dbgeng.dll`  (1 call-site)
- `ole32.dll`  (1 call-site)
- `advapi32.dll`  (1 call-site)
- `wevtapi.dll`  (1 call-site)
- `tbs.dll`  (1 call-site)
- `tpmcoreprovisioning.dll`  (1 call-site)

## Dyn-import slot cross-reference

| storage_va | APIs resolved into this slot | readers in .text |
|---|---|---|
| `0x4d44a4` | `RegOpenKeyExW` | 2 |
| `0x4d44ac` | `RegCloseKey` | 2 |
| `0x4d44c4` | `RegQueryValueExW` | 3 |
| `0x4d44dc` | `WinVerifyTrust` | 2 |
| `0x4d44e0` | `WTHelperProvDataFromStateData` | 1 |
| `0x4d44e4` | `WTHelperGetProvSignerFromChain` | 1 |
| `0x4d44e8` | `WTHelperGetProvCertFromChain` | 1 |
| `0x4d44ec` | `CertGetNameStringW` | 3 |
| `0x4d44f0` | `CryptQueryObject` | 1 |
| `0x4d44f4` | `CryptMsgGetParam` | 2 |
| `0x4d44f8` | `CertFindCertificateInStore` | 1 |
| `0x4d44fc` | `CertFreeCertificateContext` | 1 |
| `0x4d4500` | `CertCloseStore` | 1 |
| `0x4d4504` | `CryptMsgClose` | 1 |
| `0x4d4508` | `CertOpenSystemStoreW` | 0 |
| `0x4d450c` | `CertEnumCertificatesInStore` | 0 |
| `0x4d4514` | `CryptDecodeObject` | 0 |
| `0x4d50b8` | `GetSystemTimePreciseAsFileTime` | 0 |
| `0x4d50bc` | `GetTempPath2W` | 0 |
