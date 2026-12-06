# a.dll - CORRECTED IAT call site enumeration (64-bit FF 15)

Prior stage19 missed these because of capstone op_str formatting. This scan matches raw bytes `FF 15 disp32` = `call qword ptr [rip+disp32]`.

- Total unique imports called: 29
- Total call sites: 118

---

## `KERNEL32.dll!LoadLibraryW` (52 callers)

- `0x18001e275`
- `0x18001e5bf`
- `0x18001e953`
- `0x18001ed10`
- `0x18001f0ca`
- `0x18001f453`
- `0x18001f876`
- `0x18001fbcb`
- `0x18001ff44`
- `0x18002030b`
- `0x1800206f7`
- `0x180020ae0`
- `0x180020e89`
- `0x1800211e7`
- `0x18002ebc4`
- `0x18002ef30`
- `0x18002f182`
- `0x18002f392`
- `0x180030f55`
- `0x1800312ec`
- `0x180031a0f`
- `0x18003221b`
- `0x1800328b5`
- `0x180032d22`
- `0x180033029`
- `0x180033401`
- `0x1800338a6`
- `0x180033d83`
- `0x180034185`
- `0x18003451c`
- `0x180034849`
- `0x180037e2d`
- `0x1800389f0`
- `0x180038e7f`
- `0x1800392f5`
- `0x1800396a4`
- `0x18003a59c`
- `0x18003a76e`
- `0x18003a963`
- `0x18003ab63`
- `0x18003ad4f`
- `0x18003af41`
- `0x18003ca55`
- `0x18003cf8e`
- `0x18003d631`
- `0x1800401ee`
- `0x180040675`
- `0x180040a43`
- `0x180040ddc`
- `0x180041181`
- `0x1800414e6`
- `0x18008f629`

## `KERNEL32.dll!GetLastError` (11 callers)

- `0x180092420`
- `0x180097cd9`
- `0x1800985e8`
- `0x180098e6c`
- `0x1800990be`
- `0x18009948c`
- `0x18009a7f0`
- `0x18009c1a8`
- `0x18009c43c`
- `0x18009fd30`
- `0x1800a0378`

## `KERNEL32.dll!CloseHandle` (7 callers)

- `0x18007d972`
- `0x18008eabe`
- `0x18008eaf8`
- `0x18008eb15`
- `0x18009826f`
- `0x18009fb63`
- `0x18009fb71`

## `ADVAPI32.dll!CloseServiceHandle` (7 callers)

- `0x18008ed40`
- `0x18008ed49`
- `0x1800978d8`
- `0x18009b198`
- `0x18009b1a6`
- `0x1800a4997`
- `0x1800a4e1e`

## `ADVAPI32.dll!OpenServiceW` (4 callers)

- `0x18008ecf7`
- `0x18009789c`
- `0x180097b3c`
- `0x1800a3dcc`

## `KERNEL32.dll!SetEvent` (3 callers)

- `0x180079daf`
- `0x18008ea47`
- `0x18009f0eb`

## `ADVAPI32.dll!OpenSCManagerW` (3 callers)

- `0x18008ecbc`
- `0x180097816`
- `0x1800a3d8f`

## `KERNEL32.dll!OpenEventW` (3 callers)

- `0x18009bd6d`
- `0x18009bd89`
- `0x18009bdc0`

## `KERNEL32.dll!GetLocaleInfoW` (2 callers)

- `0x18001211f`
- `0x18001246e`

## `KERNEL32.dll!GetExitCodeProcess` (2 callers)

- `0x18007d554`
- `0x180098261`

## `ADVAPI32.dll!QueryServiceStatus` (2 callers)

- `0x1800978c6`
- `0x180097b59`

## `ADVAPI32.dll!StartServiceW` (2 callers)

- `0x180097cb7`
- `0x18009ba23`

## `KERNEL32.dll!WaitForSingleObject` (2 callers)

- `0x180098242`
- `0x18009f113`

## `KERNEL32.dll!GetProcessHeap` (2 callers)

- `0x1800cab90`
- `0x1800cabe9`

## `KERNEL32.dll!OutputDebugStringA` (2 callers)

- `0x1800cac59`
- `0x1800caca4`

## `KERNEL32.dll!CreateThread` (1 callers)

- `0x1800473a0`

## `KERNEL32.dll!OpenProcess` (1 callers)

- `0x18007d536`

## `KERNEL32.dll!GetSystemTimeAsFileTime` (1 callers)

- `0x18007ef81`

## `KERNEL32.dll!UnmapViewOfFile` (1 callers)

- `0x18008eadb`

## `ADVAPI32.dll!ControlService` (1 callers)

- `0x18008ed37`

## `KERNEL32.dll!GetModuleHandleW` (1 callers)

- `0x180090ca1`

## `KERNEL32.dll!SetEnvironmentVariableW` (1 callers)

- `0x1800918e5`

## `KERNEL32.dll!GetTempPathW` (1 callers)

- `0x180091c99`

## `KERNEL32.dll!CreateEventW` (1 callers)

- `0x180092117`

## `KERNEL32.dll!DeleteFileW` (1 callers)

- `0x18009667f`

## `ADVAPI32.dll!QueryServiceConfigW` (1 callers)

- `0x180097d60`

## `KERNEL32.dll!OpenFileMappingW` (1 callers)

- `0x18009bea2`

## `KERNEL32.dll!MapViewOfFile` (1 callers)

- `0x18009bed1`

## `KERNEL32.dll!HeapAlloc` (1 callers)

- `0x1800caba2`

