# svc.exe — pipe reader + case_id source carve (Stage 23)

Goal: locate the byte of the IPC pipe receive buffer that becomes the case_id value stored into event-id broker `0x004d4660`, and the call chain from pipe-read into fn `0x0042b650` (the only broker writer).

## Candidate pipe-handler summary

| fn | size | ReadFile sites | byte reads | case branches | calls `broker_writer`? | writes broker directly? | transitive to broker? |
|---|---:|---:|---:|---:|---|---|---|
| `0x004246f0` | 0x9b0 | 0 | 4 | 28 | False | False | False |
| `0x0041b100` | 0xa70 | 0 | 4 | 47 | False | False | False |
| `0x0041bb70` | 0x840 | 0 | 7 | 43 | False | False | False |
| `0x0042ae10` | 0x840 | 0 | 9 | 27 | False | False | False |

## Primary pipe handler `0x004246f0` (fn body 0x004246f0..0x004250a0, size=0x9b0)

### ReadFile call-sites (static IAT + dyn-import)

_No ReadFile call-sites inside handler body._

### Byte reads of a pointer (candidate pipe-buffer reads)

- `0x004248c7`  movzx  `eax, byte ptr [ebp - 0xa4]`
- `0x004248fb`  movzx  `eax, byte ptr [ebp - 0xa4]`
- `0x004249e0`  movzx  `ebx, byte ptr [eax + ecx + 0x1c]`
- `0x00424a06`  movzx  `ecx, byte ptr [eax + 0x1d]`

### Case branches (`cmp <...>, imm8` + conditional jump)

- cmp@`0x00424766` `dword ptr [esi + 0x14], 0x08`  jb@`0x0042476c` -> `0x00424770`
- cmp@`0x004247c3` `eax, 0x08`  jb@`0x004247c6` -> `0x00424801`
- cmp@`0x004247e5` `ecx, 0x20`  jae@`0x004247e8` -> `0x00424fc7`
- cmp@`0x00424854` `eax, 0x08`  jb@`0x00424857` -> `0x00424892`
- cmp@`0x00424876` `ecx, 0x20`  jae@`0x00424879` -> `0x00424fc7`
- cmp@`0x004248b3` `dword ptr [ecx + 0x14], 0x14`  jae@`0x004248b7` -> `0x0042495d`
- cmp@`0x004248eb` `dword ptr [ecx + 0x14], 0x12`  jae@`0x004248ef` -> `0x00424926`
- cmp@`0x0042499a` `edx, 0x01`  je@`0x0042499d` -> `0x00424a14`
- cmp@`0x004249d1` `edx, 0x03`  je@`0x004249d4` -> `0x00424a06`
- cmp@`0x00424a33` `dword ptr [ebp - 0x28], 0x08`  jb@`0x00424a3c` -> `0x00424a41`
- cmp@`0x00424a4d` `dword ptr [ebp - 0x28], 0x08`  jb@`0x00424a54` -> `0x00424a59`
- cmp@`0x00424aa5` `dword ptr [ebp - 0x28], 0x08`  jb@`0x00424aa9` -> `0x00424b3c`
- cmp@`0x00424ae6` `eax, 0x08`  jb@`0x00424ae9` -> `0x00424b20`
- cmp@`0x00424b04` `ecx, 0x20`  jae@`0x00424b07` -> `0x00424fc7`
- cmp@`0x00424b87` `dword ptr [ebp - 0x28], 0x08`  jb@`0x00424b8b` -> `0x00424b92`
- cmp@`0x00424c0b` `dword ptr [ebp - 0x28], 0x08`  jb@`0x00424c0f` -> `0x00424c5c`
- cmp@`0x00424c34` `eax, 0x20`  je@`0x00424c37` -> `0x00424d27`
- cmp@`0x00424c99` `dword ptr [esi + 0x14], 0x08`  jb@`0x00424c9f` -> `0x00424ca3`
- cmp@`0x00424d27` `dword ptr [ebp - 0x28], 0x08`  jb@`0x00424d2b` -> `0x00424d32`
- cmp@`0x00424de1` `eax, 0x08`  jb@`0x00424de4` -> `0x00424e1f`
- cmp@`0x00424e03` `ecx, 0x20`  jae@`0x00424e06` -> `0x00424fc7`
- cmp@`0x00424e37` `dword ptr [edx + 0x14], 0x08`  jb@`0x00424e3b` -> `0x00424e3f`
- cmp@`0x00424eb9` `eax, 0x10`  jb@`0x00424ebc` -> `0x00424eee`
- cmp@`0x00424ed4` `ecx, 0x20`  jae@`0x00424ed7` -> `0x00424fc7`
- cmp@`0x00424f0b` `eax, 0x08`  jb@`0x00424f0e` -> `0x00424f49`
- cmp@`0x00424f2d` `ecx, 0x20`  jae@`0x00424f30` -> `0x00424fc7`
- cmp@`0x00424f4c` `eax, 0x08`  jb@`0x00424f4f` -> `0x00424f83`
- cmp@`0x00424f6b` `ecx, 0x20`  jae@`0x00424f6e` -> `0x00424fc7`

### Call targets inside handler

- `0x0042479b`  direct  -> `0x00405940`
- `0x004247b5`  direct  -> `0x00430f00`
- `0x004247f9`  direct  -> `0x0044c724`
- `0x0042482a`  direct  -> `0x00405940`
- `0x00424844`  direct  -> `0x00430bc0`
- `0x0042488a`  direct  -> `0x0044c724`
- `0x004248e1`  direct  -> `0x0040b4b0`
- `0x00424915`  direct  -> `0x0040b4b0`
- `0x00424a23`  direct  -> `0x00431a30`
- `0x00424a47`  indirect  -> `dword ptr [0x4cc114]`  **[SetFileAttributesW]**
- `0x00424a7b`  indirect  -> `dword ptr [0x4cbf48]`  **[CreateFileW]**
- `0x00424a83`  indirect  -> `dword ptr [0x4cc008]`  **[GetLastError]**
- `0x00424a9f`  indirect  -> `dword ptr [0x4cc128]`  **[Sleep]**
- `0x00424ab7`  indirect  -> `dword ptr [0x4cc008]`  **[GetLastError]**
- `0x00424aca`  direct  -> `0x0042a590`
- `0x00424b18`  direct  -> `0x0044c724`
- `0x00424b61`  indirect  -> `dword ptr [0x4cbf48]`  **[CreateFileW]**
- `0x00424b69`  indirect  -> `dword ptr [0x4cc008]`  **[GetLastError]**
- `0x00424b81`  indirect  -> `dword ptr [0x4cc128]`  **[Sleep]**
- `0x00424bb7`  indirect  -> `dword ptr [0x4cbf48]`  **[CreateFileW]**
- `0x00424bbf`  indirect  -> `dword ptr [0x4cc008]`  **[GetLastError]**
- `0x00424bf0`  indirect  -> `dword ptr [0x4cc17c]`  **[WriteFile]**
- `0x00424bf8`  indirect  -> `dword ptr [0x4cc008]`  **[GetLastError]**
- `0x00424c01`  indirect  -> `dword ptr [0x4cbf30]`  **[CloseHandle]**
- `0x00424c4f`  direct  -> `0x0042a590`
- `0x00424c84`  indirect  -> `dword ptr [0x4cbf48]`  **[CreateFileW]**
- `0x00424cb8`  direct  -> `0x00423aa0`
- `0x00424cc8`  indirect  -> `dword ptr [0x4cbf30]`  **[CloseHandle]**
- `0x00424cd3`  indirect  -> `dword ptr [0x4cc008]`  **[GetLastError]**
- `0x00424ce6`  direct  -> `0x0042a590`
- `0x00424cf8`  direct  -> `0x0041dfc0`
- `0x00424cff`  direct  -> `0x00404960`
- `0x00424d40`  direct  -> `0x0040f110`
- `0x00424d5e`  direct  -> `0x00431f50`
- `0x00424d6d`  direct  -> `0x00404960`
- `0x00424da5`  direct  -> `0x0042a590`
- `0x00424dc0`  direct  -> `0x0042a590`
- `0x00424dcf`  direct  -> `0x0041dfc0`
- `0x00424dd6`  direct  -> `0x00404960`
- `0x00424e17`  direct  -> `0x0044c724`
- `0x00424e2c`  direct  -> `0x004287e0`
- `0x00424e55`  direct  -> `0x00429b50`
- `0x00424e60`  direct  -> `0x00428a20`
- `0x00424eae`  direct  -> `0x0049be60`
- `0x00424ee6`  direct  -> `0x0044c724`
- `0x00424eff`  indirect  -> `dword ptr [0x4cc110]`  **[SetEvent]**
- `0x00424f41`  direct  -> `0x0044c724`
- `0x00424f7b`  direct  -> `0x0044c724`
- `0x00424fa2`  direct  -> `0x004284d0`
- `0x00424fb2`  indirect  -> `dword ptr [0x4cbf30]`  **[CloseHandle]**
- `0x00424fd9`  direct  -> `0x00495efa`
- `0x00424fea`  direct  -> `0x00404960`
- `0x0042500d`  direct  -> `0x00404960`
- `0x0042502d`  direct  -> `0x00428a20`
- `0x0042504d`  direct  -> `0x00404960`
- `0x0042506d`  direct  -> `0x00404960`
- `0x0042508d`  direct  -> `0x00404960`
- `0x00425095`  direct  -> `0x00404960`

### Pipe-read → broker write chain

- direct call to broker writer `0x0042b650`: **False**
- writes broker `0x004d4660` directly inside body: **False**
- transitive (depth-1) reach: **False**

## Runner-up handler `0x0041b100` (size=0xa70)

- ReadFile sites: 0
- byte reads: 4
- case branches: 47
- calls broker writer directly: False
- writes broker directly: False
- transitive to broker: False

## Runner-up handler `0x0041bb70` (size=0x840)

- ReadFile sites: 0
- byte reads: 7
- case branches: 43
- calls broker writer directly: False
- writes broker directly: False
- transitive to broker: False

## Runner-up handler `0x0042ae10` (size=0x840)

- ReadFile sites: 0
- byte reads: 9
- case branches: 27
- calls broker writer directly: False
- writes broker directly: False
- transitive to broker: False

## Global ReadFile call-sites in svc.exe

ReadFile is in the STATIC IAT (slot `0x004cc0f4`), NOT dyn-imported in this binary. 0-byte thunk exists; all callers use `ff 15 [slot]` directly. Occurrences: **6**.

| call_va | enclosing fn |
|---|---|
| `0x00432a9f` | `0x004329c0` |
| `0x00480b04` | `0x00480940` |
| `0x0049660e` | `0x00496341` |
| `0x00496960` | `0x004968a1` |
| `0x00496ae0` | `0x004969f4` |
| `0x0049a8ca` | `0x0049a7f5` |

Distinct enclosing functions (candidate real pipe readers):
- `0x004329c0`
- `0x00480940`
- `0x00496341`
- `0x004968a1`
- `0x004969f4`
- `0x0049a7f5`

## Dynamic-import table (GetProcAddress resolver carve)

Total GetProcAddress call-sites scanned: **40**. Resolved (name + store slot): **17**.

| site_va | lpProcName | name_va | store slot (dyn-import table) | store_va |
|---|---|---|---|---|
| `0x004029e1` | `WinHttpGetIEProxyConfigForCurrentUser` | `0x004bbd05` | `_?_` | `_?_` |
| `0x00402a04` | `WinHttpOpen` | `0x004bbdc9` | `_?_` | `_?_` |
| `0x00402a24` | `WinHttpGetProxyForUrl` | `0x004bbdf2` | `_?_` | `_?_` |
| `0x0040993d` | `DebugCreate` | `0x004bbe6e` | `_?_` | `_?_` |
| `0x00409962` | `CoInitializeEx` | `0x004bbbaa` | `_?_` | `_?_` |
| `0x00409977` | `CoUninitialize` | `0x004bbe5f` | `_?_` | `_?_` |
| `0x004171e3` | `_?_` | `_?_` | `0x004d44a4` | `0x004171e9` |
| `0x004172dd` | `_?_` | `_?_` | `0x004d44ac` | `0x004172e3` |
| `0x00417357` | `_?_` | `_?_` | `0x004d44c4` | `0x0041735d` |
| `0x004175ef` | `WinVerifyTrust` | `0x004bbbe2` | `0x004d44dc` | `0x004175f5` |
| `0x00417608` | `CryptDecodeObject` | `0x004bbc59` | `0x004d4514` | `0x0041760e` |
| `0x00417621` | `CryptQueryObject` | `0x004bbc3a` | `0x004d44f0` | `0x00417627` |
| `0x0041763a` | `CryptMsgGetParam` | `0x004bbdd8` | `0x004d44f4` | `0x00417640` |
| `0x00417653` | `CertEnumCertificatesInStore` | `0x004bbe88` | `0x004d450c` | `0x00417659` |
| `0x0041766c` | `CertFindCertificateInStore` | `0x004bbea4` | `0x004d44f8` | `0x00417672` |
| `0x00417685` | `CertGetNameStringW` | `0x004bbf4e` | `0x004d44ec` | `0x0041768b` |
| `0x0041769e` | `CertFreeCertificateContext` | `0x004bbbc7` | `0x004d44fc` | `0x004176a4` |
| `0x004176b7` | `CertOpenSystemStoreW` | `0x004bbf61` | `0x004d4508` | `0x004176bd` |
| `0x004176cc` | `CertCloseStore` | `0x004bbebf` | `0x004d4500` | `0x004176d2` |
| `0x004176e1` | `CryptMsgClose` | `0x004bbe7a` | `0x004d4504` | `0x004176e7` |
| `0x004176f6` | `WTHelperProvDataFromStateData` | `0x004bbeed` | `0x004d44e0` | `0x004176fc` |
| `0x0041770b` | `WTHelperGetProvSignerFromChain` | `0x004bbdaa` | `0x004d44e4` | `0x00417711` |
| `0x00417720` | `WTHelperGetProvCertFromChain` | `0x004bbd8d` | `0x004d44e8` | `0x00417726` |
| `0x00418acf` | `_?_` | `_?_` | `_?_` | `_?_` |
| `0x00418ae3` | `_?_` | `_?_` | `_?_` | `_?_` |
| `0x00418af7` | `_?_` | `_?_` | `_?_` | `_?_` |
| `0x00418b0b` | `_?_` | `_?_` | `_?_` | `_?_` |
| `0x00418b1f` | `_?_` | `_?_` | `_?_` | `_?_` |
| `0x00424030` | `_?_` | `_?_` | `_?_` | `_?_` |
| `0x004240ae` | `_?_` | `_?_` | `_?_` | `_?_` |
| `0x0044a4ce` | `if_nametoindex` | `0x004bf4c4` | `_?_` | `_?_` |
| `0x0044a6b3` | `LoadLibraryExW` | `0x004c2aa8` | `_?_` | `_?_` |
| `0x0044a706` | `AddDllDirectory` | `0x004bf2d4` | `_?_` | `_?_` |
| `0x00463a88` | `ntdll` | `0x004c11e8` | `_?_` | `_?_` |
| `0x0046991e` | `InitSecurityInterfaceW` | `0x004c2ab8` | `0x004d4f5c` | `0x00469934` |
| `0x0047d0d4` | `GetSystemTimePreciseAsFileTime` | `0x004c194c` | `0x004d50b8` | `0x0047d0e0` |
| `0x0047d0e5` | `GetTempPath2W` | `0x004c2ae0` | `0x004d50bc` | `0x0047d0eb` |
| `0x0049277b` | `CorExitProcess` | `0x004bfc74` | `_?_` | `_?_` |
| `0x0049fc13` | `_?_` | `_?_` | `_?_` | `_?_` |
| `0x004a9baa` | `_?_` | `_?_` | `_?_` | `_?_` |

### Grouped (name → dyn-import slot(s))

- `CertCloseStore` -> `0x004d4500`
- `CertEnumCertificatesInStore` -> `0x004d450c`
- `CertFindCertificateInStore` -> `0x004d44f8`
- `CertFreeCertificateContext` -> `0x004d44fc`
- `CertGetNameStringW` -> `0x004d44ec`
- `CertOpenSystemStoreW` -> `0x004d4508`
- `CryptDecodeObject` -> `0x004d4514`
- `CryptMsgClose` -> `0x004d4504`
- `CryptMsgGetParam` -> `0x004d44f4`
- `CryptQueryObject` -> `0x004d44f0`
- `GetSystemTimePreciseAsFileTime` -> `0x004d50b8`
- `GetTempPath2W` -> `0x004d50bc`
- `InitSecurityInterfaceW` -> `0x004d4f5c`
- `WTHelperGetProvCertFromChain` -> `0x004d44e8`
- `WTHelperGetProvSignerFromChain` -> `0x004d44e4`
- `WTHelperProvDataFromStateData` -> `0x004d44e0`
- `WinVerifyTrust` -> `0x004d44dc`

## Byte-offset-to-case_id mapping

Pipe-receive-buffer byte at **offset +0** is the message-type / case_id value. Rationale: the primary handler reads this byte then dispatches via a case-branch chain within 0x200 bytes.

- byte-read site: `0x004248c7` `eax, byte ptr [ebp - 0xa4]`
- first subsequent case cmp: `0x004248eb` vs imm8 `0x12`

## Counts

- readfile_callsites: **6**
- pipe_buffer_reads: **4**
- case_branches_in_handler: **28**
- chain_to_broker_found: **0**
- dynimport_table_entries: **17**

