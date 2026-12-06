# svc.exe — IAT calls resolved via thunks (FF 25 pattern)

svc uses IAT thunks, not direct `call [IAT]`. My prior deep JSON missed these. This catalog resolves callers via thunk-based call resolution.

- Total IAT thunks: 25
- Total imports with ≥1 caller: 19

---

## `WS2_32.dll!__WSAFDIsSet` (9 callers)

- `0x45da62`
- `0x45da7b`
- `0x45da94`
- `0x45daa8`
- `0x45dac1`
- `0x45dad5`
- `0x45ddbc`
- `0x45ddd2`
- `0x45dde9`

## `ncrypt.dll!NCryptFreeObject` (5 callers)

- `0x425186`
- `0x425225`
- `0x42522d`
- `0x42539a`
- `0x4253a2`

## `ncrypt.dll!NCryptExportKey` (2 callers)

- `0x4251b4`
- `0x42520d`

## `KERNEL32.dll!K32GetProcessImageFileNameW` (2 callers)

- `0x42542a`
- `0x42847c`

## `VERSION.dll!VerQueryValueW` (2 callers)

- `0x42a356`
- `0x42a39d`

## `SHELL32.dll!SHGetKnownFolderPath` (2 callers)

- `0x431a7a`
- `0x431dea`

## `tbs.dll!Tbsip_Context_Close` (2 callers)

- `0x433b66`
- `0x433c7a`

## `ADVAPI32.dll!ConvertStringSecurityDescriptorToSecurityDescriptorW` (1 callers)

- `0x4243f1`

## `ncrypt.dll!NCryptOpenStorageProvider` (1 callers)

- `0x425113`

## `ncrypt.dll!NCryptImportKey` (1 callers)

- `0x425178`

## `KERNEL32.dll!K32EnumProcesses` (1 callers)

- `0x428414`

## `VERSION.dll!GetFileVersionInfoSizeW` (1 callers)

- `0x42a302`

## `VERSION.dll!GetFileVersionInfoW` (1 callers)

- `0x42a32d`

## `ADVAPI32.dll!ConvertStringSidToSidW` (1 callers)

- `0x43140b`

## `KERNEL32.dll!K32GetModuleFileNameExW` (1 callers)

- `0x4328c1`

## `tbs.dll!Tbsip_Submit_Command` (1 callers)

- `0x433af2`

## `tbs.dll!Tbsip_Cancel_Commands` (1 callers)

- `0x433b87`

## `tbs.dll!Tbsi_Context_Create` (1 callers)

- `0x433c3f`

## `tbs.dll!Tbsi_GetDeviceInfo` (1 callers)

- `0x433c52`

