# adll - functions with BOTH string refs AND IAT imports

7 functions. These are the richest static-analysis targets.

---

## `0x18007e860` (63331B)

- IAT: `KERNEL32.dll!GetSystemTimeAsFileTime`
- Strings (26): `W:Software\Wow6432Node\EasyAntiCheat_EOS` `W:ErrRpt_ServiceState` `W:ErrRpt_LastInitTime` `W:ErrRpt_LastInitInfo1` `W:ErrRpt_LastInitInfo2` 

## `0x18008f1b6` (30718B)

- IAT: `KERNEL32.dll!CreateEventW, KERNEL32.dll!GetLastError, KERNEL32.dll!GetModuleHandleW, KERNEL32.dll!GetTempPathW, KERNEL32.dll!LoadLibraryW`
- Strings (42): `W:gdi32.dll` `A:launcher_error.error_unsupported_arm64` `A:ARM64 CPU is not supported.` `A:launcher_error.error_win10_22h2_requir` `A:Windows 10 version 22H2 or newer is re` 

## `0x180077d06` (26566B)

- IAT: `KERNEL32.dll!SetEvent`
- Strings (38): `A:launcher_error.error_kernel_modified` `A:Forbidden Windows kernel modification ` `A:game_error.error_tool_forbidden` `A:Forbidden tool` `A:launcher_error.error_debugger` 

## `0x18002e840` (25683B)

- IAT: `KERNEL32.dll!LoadLibraryW`
- Strings (34): `A:bugreport.lbl_header` `A:Couldn't start the game` `W:Static` `A:bugreport.lbl_body2` `A:Please help us by reporting this issue` 

## `0x180034dc0` (25480B)

- IAT: `KERNEL32.dll!LoadLibraryW`
- Strings (8): `A:bugreport.title` `A:Launch Error` `W:%s (%i)` `W:eac_bugreport` `A:bugreport.error_code` 

## `0x18009bb6e` (20495B)

- IAT: `KERNEL32.dll!CloseHandle, KERNEL32.dll!GetLastError, KERNEL32.dll!MapViewOfFile, KERNEL32.dll!OpenEventW, KERNEL32.dll!OpenFileMappingW`
- Strings (17): `A:launcher_error.error_generic_ex` `A:Unexpected error. {0}` `A:launcher_error.error_generic_ex` `A:Unexpected error. {0}` `A:launcher_error.error_generic_ex` 

## `0x180097740` (17454B)

- IAT: `ADVAPI32.dll!CloseServiceHandle, ADVAPI32.dll!OpenSCManagerW, ADVAPI32.dll!OpenServiceW, ADVAPI32.dll!QueryServiceConfigW, ADVAPI32.dll!QueryServiceStatus`
- Strings (27): `A:An incompatible Easy Anti-Cheat servic` `A:launcher_error.error_incompatible_serv` `A:Easy Anti-Cheat cannot run under Windo` `A:launcher_error.error_safe_mode` `A:setup_error.error_service_ex` 

