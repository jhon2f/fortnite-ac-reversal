# EAC Every Error / Tamper Keyword String

Generated: 2026-11-23 14:33:13

Byte-grep every PE for 8-200-char printable strings containing error-ish keywords (error/fail/invalid/corrupt/denied/forbidden/unauthoriz/tamper/malform/cheat/exploit/detect/suspicious/blocked/refused/violation).

| binary | unique strings |
|---|---:|
| driver | 5 |
| bdll | 35 |
| adll | 130 |
| eossdk | 5344 |
| launcher | 995 |
| svc | 335 |

## driver — 5 strings

- `[UTF-16] Easy Anti-Cheat (EOS)`
- `[UTF-16] Easy Anti-Cheat (EOS) driver`
- `[UTF-16] EasyAntiCheat Oy`
- `[UTF-16] EasyAntiCheat_EOS.sys`
- `[UTF-16] \EasyAntiCheat_EOS\`

## bdll — 35 strings

- `%Anti-Cheat Integrity Intermediate CA1`
- `%Anti-Cheat Integrity Intermediate CA10`
- `Anti-Cheat Integrity CA11`
- `Corrupt Easy Anti-Cheat Hash Catalogue`
- `Corrupted memory`
- `Corrupted packet flow`
- `Easy Anti-Cheat Hash Catalogue not found`
- `Easy Anti-Cheat service is unavailable`
- `Forbidden module`
- `Forbidden system configuration`
- `Forbidden tool`
- `Identifier syntax error: expected "<section>.<key>"`
- `Internal anti-cheat error`
- `MMCorruptedData`
- `W2U8_ERROR`
- `[UTF-16] Config parsing error`
- `[UTF-16] EasyAntiCheat/Certificates/`
- `[UTF-16] EasyAntiCheat\Localization\`
- `[UTF-16] U82W_ERROR`
- `game_error.error_catalogue_corrupted`
- `game_error.error_catalogue_not_found`
- `game_error.error_certificate_revoked`
- `game_error.error_corrupted_memory`
- `game_error.error_corrupted_network`
- `game_error.error_file_forbidden`
- `game_error.error_file_not_found`
- `game_error.error_file_version`
- `game_error.error_module_forbidden`
- `game_error.error_service_unavailable`
- `game_error.error_system_configuration`
- `game_error.error_system_version`
- `game_error.error_tool_forbidden`
- `game_error.error_violation`
- `game_error.error_virtual`
- `game_error.executable_not_hashed`

## adll — 130 strings

- `%Anti-Cheat Integrity Intermediate CA1`
- `%Anti-Cheat Integrity Intermediate CA10`
- `(OpenEvent failed: {0})`
- `(OpenFileMapping failed: {0})`
- `(OpenSCManager failed: {0})`
- `(OpenService failed: {0})`
- `(QueryServiceStatus failed: {0})`
- `(SetEvent failed: {0})`
- `(StartService failed: {0})`
- `An application using Easy Anti-Cheat is already running! {0}`
- `An incompatible Easy Anti-Cheat driver version is already running. Please exit other running games or reboot`
- `An incompatible Easy Anti-Cheat service is already running. Please exit other running games or reboot`
- `Anti-Cheat Integrity CA11`
- `Cheat Engine`
- `Debugger has been detected. Please unload it and try again`
- `DotLocal DLL redirection detected.`
- `DriverInit Error: {0}`
- `Easy Anti-Cheat can check online for a solution for the problem and try to help in resolving it.`
- `Easy Anti-Cheat cannot run if Driver Signature Enforcement has been disabled`
- `Easy Anti-Cheat cannot run if Dynamic Tracing (DTrace) is enabled`
- `Easy Anti-Cheat cannot run if Kernel Debugging is enabled`
- `Easy Anti-Cheat cannot run under Windows Safe Mode`
- `Easy Anti-Cheat cannot run with Driver Verifier enabled.`
- `Easy Anti-Cheat installation folder has been encrypted`
- `Easy Anti-Cheat is not installed.`
- `Easy Anti-Cheat service update timed out.`
- `Easy Anti-Cheat successfully loaded in-game`
- `Error Code:`
- `Error Code: %i`
- `Error validating Easy Anti-Cheat code signing certificate`
- `Failed to execute the game process.`
- `Failed to get the process' path`
- `Failed to set environment variables for game process.`
- `Failed to start the game`
- `File failed with 112`
- `Forbidden Windows kernel modification detected`
- `Forbidden tool`
- `Game Security Violation {0}`
- `Game client encountered an application error. Error code: {0}`
- `GetLastError`
- `Identifier syntax error: expected "<section>.<key>"`
- `Internal acerrorpacket flowrun der Virtual Machine.configuratuld loexecutable entry in the c.service is unavail`
- `Launch Error`
- `N/A has been detected. Please unload it and try again.`
- `Patched Windows boot loader detected`
- `Patched Windows boot loader detected. (Kernel Patch Protection disabled)`
- `Send error report`
- `Unexpected error.`
- `Unexpected error. (Another launcher is already running)`
- `Unexpected error. (Failed to open driver handle)`

_(…+80 more)_

## eossdk — 5344 strings

- ` -- error want read`
- ` -- error want write`
- ` Failed to parse payload for `
- ` RTCP blocks were skipped due to being malformed or of unrecognized/unsupported type, during the past `
- ` SRTP session: invalid key`
- ` and an unexpected number of SSRCs.`
- ` bytes failed with error `
- ` called with invalid session options`
- ` called with invalid session options.`
- ` error code: `
- ` failed because DTLS identity request failed`
- ` failed because remote_description is not an offer.`
- ` failed because the session was shut down`
- ` failed with error `
- ` failed: No send codec is registered.`
- ` failed; result: `
- ` overuse detections `
- ` ping failures and `
- ` retries for STUN_ERROR_ALLOCATION_MISMATCH`
- ` which is a protocol violation`
- ` with error `
- ` with invalid message integrity: `
- ` with report-error bit set`
- ` without a error code from `
- `!race_checker1058.RaceDetected()`
- `!race_checker139.RaceDetected()`
- `!race_checker368.RaceDetected()`
- `!race_checker52.RaceDetected()`
- `!race_checker521.RaceDetected()`
- `" (error=`
- `# Check failed: %s`
- `# Fatal error in: %s, line %d`
- `# last system error: %u`
- `%*s<INVALID PRIVATE KEY>`
- `%*s<INVALID PUBLIC KEY>`
- `%*s<Parse Error>`
- `%s called on invalid iterator. The element might have been erased or the table might have rehashed. Consider running with --config=asan to diagnose rehashing issues.`
- `%s failed`
- `%s: (failure at byte %u)`
- `%s: allocation failed (asked for %zu bytes)`
- `%s: corrupt list points to self`
- `%s: fail inserting socket`
- `%s: failed to detach from parent`
- `%s: failed to insert into fds`
- `%s: getaddrinfo failed %d`
- `%s: lws_change_pollfd failed`
- `%s: lws_context_init_client_ssl failed`
- `%s: lws_context_init_server_ssl failed`
- `%s: lws_protocol_init failed`
- `%s: protocol %s failed init`

_(…+5294 more)_

## launcher — 995 strings

- ` (timestamp=%u touchid=%I64d gestureid=%I64d numfingers=%u error=%f x=%f y=%f)`
- `# Fatal libcurl error`
- `%*s<INVALID PRIVATE KEY>`
- `%*s<INVALID PUBLIC KEY>`
- `%s (call to %s failed, reporting an error of %s)`
- `%s() DirectX error 0x%8.8lx`
- `%s, Convert Pixels failed: %s`
- `%s, ID3D11DeviceContext::OMGetRenderTargets failed`
- `%s, ID3D11View::GetResource failed`
- `%s, Unexpected feature level: %d`
- `%s: Unknown DirectSound error: 0x%x`
- `%s:%d: OpenSSL internal error: %s`
- `(INVALID PSS PARAMETERS)`
- `-anticheat_settings=`
- `.?AV<lambda_0>@?0??InitializeAntiCheat@cWinLoader@@EEAAXAEBV?$vector@EV?$allocator@E@std@@@std@@@Z@`
- `.?AV<lambda_0>@?0??Start@AntiCheatLauncher@launcher@easyanticheat@@QEAA_NXZ@`
- `.?AV<lambda_0>@?0??StartModuleDownload@cGameLauncher@launcher@easyanticheat@@QEAAXPEBDAEBV?$vector@V?$basic_string@DU?$char_traits@D@std@@V?$allocator@D@2@@std@@V?$allocator@V?$basic_string@DU?$char_t`
- `.?AV<lambda_11>@?0??CreateUserInterfaceElements@AntiCheatLauncher@launcher@easyanticheat@@AEAA_NXZ@`
- `.?AV<lambda_11>@?0??LogEventsAsync@Analytics@@SAXAEAVcBackgroundWorker@easyanticheat@@W4Destinations@2@AEBV?$vector@UEventDescriptor@Analytics@@V?$allocator@UEventDescriptor@Analytics@@@std@@@std@@@Z@`
- `.?AV<lambda_12>@?0??CreateUserInterfaceElements@AntiCheatLauncher@launcher@easyanticheat@@AEAA_NXZ@`
- `.?AV<lambda_13>@?0??CreateUserInterfaceElements@AntiCheatLauncher@launcher@easyanticheat@@AEAA_NXZ@`
- `.?AV<lambda_14>@?0??CreateUserInterfaceElements@AntiCheatLauncher@launcher@easyanticheat@@AEAA_NXZ@`
- `.?AV<lambda_1>@?0??Start@AntiCheatLauncher@launcher@easyanticheat@@QEAA_NXZ@`
- `.?AV<lambda_2>@?0??Start@AntiCheatLauncher@launcher@easyanticheat@@QEAA_NXZ@`
- `.?AV<lambda_3>@?0??OnModuleDownloadProgress@AntiCheatLauncher@launcher@easyanticheat@@AEAA?AW4EAC_ModuleDownloadProgressResult@@II@Z@`
- `.?AV<lambda_4>@?0??OnModulePrompt@AntiCheatLauncher@launcher@easyanticheat@@AEAA?AW4EAC_PromptResponse@@AEBV?$basic_string@DU?$char_traits@D@std@@V?$allocator@D@2@@std@@0W45@@Z@`
- `.?AV<lambda_5>@?0??OnGameLauncherFinished@AntiCheatLauncher@launcher@easyanticheat@@AEAAXW4EAC_ProtectedGameLaunchResult@@PEBD@Z@`
- `.?AV<lambda_7>@?0??BeginExitPolling@AntiCheatLauncher@launcher@easyanticheat@@AEAAXXZ@`
- `.?AV_Generic_error_category@std@@`
- `.?AV_System_error@std@@`
- `.?AVerror_category@std@@`
- `.?AVfailure@ios_base@std@@`
- `.?AVinvalid_argument@std@@`
- `.?AVlength_error@std@@`
- `.?AVlogic_error@std@@`
- `.?AVregex_error@std@@`
- `.?AVruntime_error@std@@`
- `.?AVsystem_error@std@@`
- `<INVALID>`
- `<invalid>`
- `Access denied to remote resource`
- `An authentication function returned an error`
- `An unknown error occured`
- `Anti-cheat module signature validation failed.`
- `Anti-cheat service disabled on backend.`
- `AntiCheat.Info.BootstrapperDownloadPerf`
- `AntiCheat.Info.BootstrapperGameWindowVisibilityCheckDuration`
- `AntiCheat.Info.BootstrapperInitPerf`
- `AntiCheat.Info.BootstrapperResult`
- `Assertion Failed`

_(…+945 more)_

## svc — 335 strings

- `    Completely removes Easy Anti-Cheat from the machine, this means removal of the service setup from Program Files (x86)`
- `    Easy Anti-Cheat protected game installed on the system, the removal of the service is completed as part of the uninstall step.`
- `    Example: EasyAntiCheat_EOS_Setup.exe install 95e760e6a6a447c28dc50db3e78d060f`
- `    Example: EasyAntiCheat_EOS_Setup.exe qa-factory-reset`
- `    Example: EasyAntiCheat_EOS_Setup.exe repair`
- `    Example: EasyAntiCheat_EOS_Setup.exe uninstall 95e760e6a6a447c28dc50db3e78d060f`
- `    Example: EasyAntiCheat_EOS_Setup.exe verify-and-install 95e760e6a6a447c28dc50db3e78d060f`
- `    Example: EasyAntiCheat_EOS_Setup.exe verify-installation 95e760e6a6a447c28dc50db3e78d060f`
- `    In addition, the cache directory will be removed which is under %AppData%\EasyAntiCheat`
- `    Installs the Easy Anti-Cheat service for the provided Epic Online Services Product Id.`
- `    Repairs the Easy Anti-Cheat service by reinstalling it, this essentially runs the uninstall, followed by install.`
- `    Should the service be installed for the provided identifier, success (0) is returned, otherwise a non-zero error code is returned.`
- `    Should this be the first Easy Anti-Cheat protected game on the system, the service setup will be copied`
- `    Should this be the last remaining Easy Anti-Cheat protected game installed on the system, the setup will be removed`
- `    Uninstalls the Easy Anti-Cheat service for the provided Epic Online Services Product Id.`
- `    from Program Files (x86), which by default is under the C drive. (C:\Program Files (x86)\EasyAntiCheat_EOS)`
- `    under Program Files (x86), which by default is under the C drive. (C:\Program Files (x86)\EasyAntiCheat_EOS)`
- `    which by default is under the C drive. (C:\Program Files (x86)\EasyAntiCheat_EOS)`
- `# Fatal libcurl error`
- `.?AV<lambda_11>@?0??LogEventsAsync@Analytics@@SAXAAVcBackgroundWorker@easyanticheat@@W4Destinations@2@ABV?$vector@UEventDescriptor@Analytics@@V?$allocator@UEventDescriptor@Analytics@@@std@@@std@@@Z@`
- `.?AV_Iostream_error_category2@std@@`
- `.?AV_System_error@std@@`
- `.?AVerror_category@std@@`
- `.?AVfailure@ios_base@std@@`
- `.?AVlength_error@std@@`
- `.?AVlogic_error@std@@`
- `.?AVrange_error@std@@`
- `.?AVruntime_error@std@@`
- `.?AVsystem_error@std@@`
- `Access denied to remote resource`
- `Access to registry denied`
- `An authentication function returned an error`
- `AntiCheat.Error.Bugcheck`
- `AntiCheat.Error.BugcheckDetailed`
- `AntiCheat.Error.GameApplicationError`
- `AntiCheat.Error.GameException`
- `AntiCheat.Error.GameHardError`
- `AntiCheat.Error.GameTrust`
- `AntiCheat.Error.IntegrityViolation`
- `AntiCheat.Error.Launch`
- `AntiCheat.Error.NetworkProtocol`
- `AntiCheat.Error.ServiceUpdateFailed`
- `AntiCheat.Error.Theia`
- `AntiCheat.Error.Undefined`
- `AntiCheat.Error.ValidateError`
- `AntiCheat.Generic.TestValue`
- `AntiCheat.Info.DriverInitResult`
- `AntiCheat.Info.DriverInitTime`
- `AntiCheat.Info.DriverUnloadDuration`
- `AntiCheat.Info.SandboxEventInfoFile`

_(…+285 more)_

