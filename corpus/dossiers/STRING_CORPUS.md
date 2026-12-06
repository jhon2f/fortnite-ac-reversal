# EAC String Corpus — Every ASCII + UTF-16LE String

Generated: 2026-11-23 12:45:45

Minimum length: 5 chars.  NUL-terminated only.

| binary | ASCII strings | UTF-16LE strings | total | per-binary dump |
|---|---:|---:|---:|---|
| adll | 1422 | 89 | **1511** | [STRING_CORPUS_adll.txt](./STRING_CORPUS_adll.txt) |
| bdll | 221 | 42 | **263** | [STRING_CORPUS_bdll.txt](./STRING_CORPUS_bdll.txt) |
| driver | 214 | 45 | **259** | [STRING_CORPUS_driver.txt](./STRING_CORPUS_driver.txt) |
| eossdk | 20364 | 13321 | **33685** | [STRING_CORPUS_eossdk.txt](./STRING_CORPUS_eossdk.txt) |
| launcher | 9961 | 618 | **10579** | [STRING_CORPUS_launcher.txt](./STRING_CORPUS_launcher.txt) |
| svc | 1728 | 664 | **2392** | [STRING_CORPUS_svc.txt](./STRING_CORPUS_svc.txt) |
| **TOTAL** | **33910** | **14779** | **48689** | — |

## Thematic buckets (top 30 strings per bucket per binary)

### Registry paths

**adll** (1 total, 1 unique, showing 30):
- `Software\Wow6432Node\EasyAntiCheat_EOS`

**eossdk** (5 total, 5 unique, showing 30):
- `SOFTWARE\Epic Games\EOS\MainService`
- `SOFTWARE\Epic Games\EOS`
- `SOFTWARE\Microsoft\Windows NT\CurrentVersion`
- `Software\Microsoft\Windows\Shell\Associations\UrlAssociations\http\UserChoice`
- `Software\Microsoft\Cryptography`

**launcher** (1 total, 1 unique, showing 30):
- `System\CurrentControlSet\Control\MediaCategories\{%02X%02X%02X%02X-%02X%02X-%02X%02X-%02X%02X-%02X%02X%02X%02X%02X%02X}`

**svc** (4 total, 3 unique, showing 30):
- `SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys`
- `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation`
- `Software\EasyAntiCheat_EOS`

### File paths

**adll** (8 total, 8 unique, showing 30):
- `/h2Z$`
- `/Z'g<`
- `/&J~ 3h~_`
- `/EEgd`
- `/Z$5h-`
- `/*wq/`
- `/s5&e`
- `/P'KDL@N(`

**bdll** (1 total, 1 unique, showing 30):
- `\\?\GLOBALROOT\Device\`

**driver** (1 total, 1 unique, showing 30):
- `/c:T&`

**eossdk** (210 total, 30 unique, showing 30):
- `/B8\%`
- `/G_wx`
- `\\\\\\\\\\\\\\\\6666666666666666md5`
- `/webrtc_receive_stream_`
- `/webrtc_encoded_frames`
- `d:\p4\depot\depot\3rdparty\openssl\source\openssl-1.1.1n\ssl\packet_local.h`
- `C:\Windows`
- `C:\Windows/certs`
- `C:\Windows/cert.pem`
- `C:\Windows\lib\engines-1_1`
- `/:#?!@{}[]\$'"^'*<>=;,+&()%`
- `/\:*?"<>\|`
- `/MATCH:`
- `/FIND:`
- `/DEFINE:`
- `/LOOKUP:`
- `D:\W\3rdParty\libwebsocket\source\3.0\libwebsockets-3.0-stable\lib\tls\openssl\ssl.c`
- `/dev/urandom`
- `/%s/account/%s`
- `/GameClips`
- `/v8/games/client/message/`
- `/v1/{deployment}/custominvite`
- `/v6/service/status/`
- `/v1/{deployment}/signals`
- `/v2/access/{appname}/{folder}/{fileslug}`
- `/v1/copy`
- `/v1/data/{appname}/{folder}/{fileslug}`
- `/v3/platforms/{platform}/identities/{identityId}/ownership`
- `/v4/identities/{identityId}/entitlements`
- `/v3/platforms/{platform}/identities/{identityId}/ownershipToken`

**launcher** (15 total, 15 unique, showing 30):
- `/////////////////`
- `/tmp/eac_wine_pid_%X`
- `/#6$..$6$qNG6GNMH6H`
- `/F0_1][`
- `/41/C<6`
- `/proc/%i/maps`
- `/proc/self/fd/%i`
- `/builds/`
- `/sfnts`
- `/rsrc`
- `C:\openssl-unused/certs`
- `C:\openssl-unused/cert.pem`
- `/FSType`
- `C:\openssl-unused`
- `/..namedfork/rsrc`

**svc** (1 total, 1 unique, showing 30):
- `\Device\`

### Kernel/NT API names

**adll** (20 total, 20 unique, showing 30):
- `Send error report`
- `NtWriteVirtualMemory`
- `NtAllocateVirtualMemory`
- `Secure Boot`
- `NtCreateUserProcess`
- `NtWow64WriteVirtualMemory64`
- `NtWow64AllocateVirtualMemory64`
- `Key not found '`
- `Section not found '`
- `System`
- `Expected an expression at position %i`
- `Expected '{' at position %i`
- `Expected '=' at position %i`
- `SysWOW64`
- `System32`
- `Selkie`
- `SetEnvironmentVariableW`
- `SetEvent`
- `Ki$'3+<:`
- `Key '`

**bdll** (7 total, 7 unique, showing 30):
- `Key not found '`
- `Section not found '`
- `Expected an expression at position %i`
- `Expected '{' at position %i`
- `Expected '=' at position %i`
- `SysWOW64`
- `System32`

**driver** (3 total, 3 unique, showing 30):
- `Selkie`
- `FltRegisterFilter`
- `Fs0N+A`

**eossdk** (498 total, 30 unique, showing 30):
- `Keccak-1600 absorb and squeeze for x86_64, CRYPTOGAMS by <appro@openssl.org>`
- `Setting field trial string:`
- `SetCurrentThreadAffinityMask was failed`
- `Expect one line only`
- `Expects at least `
- `Expects m line.`
- `Expected format "msid:<identifier>[ <appdata>]".`
- `Expected format "<encoding name>/<clock rate>[/<encodingparameters>]".`
- `Expected a stream ID and optionally a track ID`
- `SetEvent(event_handle_)`
- `SetThreadDescription`
- `Kernel32.dll`
- `Explicitly added H264 constrained baseline to list of supported formats.`
- `Setting output_format_request_: `
- `SetRates while not initialized`
- `Sending GOOG_DELTA_ACK`
- `Sending GOOG_DELTA: len: `
- `Server Error`
- `Set Opus bitrate to `
- `Set Opus playback rate to `
- `Set Opus coding complexity to `
- `Set Opus frame length to `
- `External FEC Controller will be used.`
- `SetPayloadTypeSuggester can be called only once`
- `Setting voice channel options: `
- `Set voice send channel options. Current options: `
- `SetLocalSource failed with ssrc `
- `Set voice receive channel options. Current options: `
- `Setting receive voice codecs. Mid is `
- `SetOutputVolume`

**launcher** (202 total, 30 unique, showing 30):
- `Ntilde`
- `Fsmall`
- `Psmall`
- `Ntildesmall`
- `Semibold`
- `Setting NOPROXY URLs: %s`
- `Settings.json`
- `Exit requested before the launch finished, waiting for the anti-cheat module to stop.`
- `Sent messages to the bootstrapper window for setting the icon.`
- `Exit button pressed by the user, setting exit flag.`
- `Exit defer time crossed, the bootstrapper will leave the visible state despite the game window not being visible.`
- `System name: '%s'.`
- `Key not found '`
- `Section not found '`
- `Expected an expression at position %i`
- `Expected '{' at position %i`
- `Expected '=' at position %i`
- `Expect`
- `Select`
- `Server`
- `SysReq`
- `ExSel`
- `Seed:`
- `Keypad }`
- `Keypad \|\|`
- `Keypad \|`
- `Keypad {`
- `Security`
- `Keypad ClearEntry`
- `Keypad Binary`

**svc** (45 total, 30 unique, showing 30):
- `Service/1.5.9`
- `NtQueryObject`
- `Setting NOPROXY URLs: %s`
- `NtQuerySystemInformation`
- `Sep  9 2026 14:20:37`
- `Key not found '`
- `Section not found '`
- `System`
- `SetServiceObjectSecurity failed with %i`
- `SetSecurityDescriptorDacl failed with %i`
- `SetEntriesInAcl failed with %i`
- `SetupAction already specified. New OptionId: %i; Existing SetupAction: %i.`
- `Expect`
- `Send failure: %s`
- `Exec format error`
- `Server`
- `Serial Number`
- `September`
- `Excessive user name length for proxy auth`
- `Excessive password length for proxy auth`
- `Expire Date`
- `Send failed since rewinding of the data stream failed`
- `Expect:`
- `Set-Cookie:`
- `Server returned nothing (no headers, no data)`
- `Kerberos`
- `Services`
- `ExitProcess`
- `ExitThread`
- `ExpandEnvironmentStringsW`

### URL/host

**adll** (1 total, 1 unique, showing 30):
- `https://www.easy.ac/r/gameissues`

**eossdk** (539 total, 30 unique, showing 30):
- `http://www.webrtc.org/experiments/rtp-hdrext/abs-send-time`
- `http://www.webrtc.org/experiments/rtp-hdrext/abs-capture-time`
- `http://www.webrtc.org/experiments/rtp-hdrext/video-content-type`
- `http://www.webrtc.org/experiments/rtp-hdrext/video-timing`
- `http://www.webrtc.org/experiments/rtp-hdrext/generic-frame-descriptor-00`
- `https://aomediacodec.github.io/av1-rtp-spec/#dependency-descriptor-rtp-header-extension`
- `http://www.webrtc.org/experiments/rtp-hdrext/video-layers-allocation00`
- `http://www.ietf.org/id/draft-holmer-rmcat-transport-wide-cc-extensions-01`
- `http://www.webrtc.org/experiments/rtp-hdrext/transport-wide-cc-02`
- `http://www.webrtc.org/experiments/rtp-hdrext/playout-delay`
- `http://www.webrtc.org/experiments/rtp-hdrext/color-space`
- `http://www.webrtc.org/experiments/rtp-hdrext/video-frame-tracking-id`
- `http://www.webrtc.org/experiments/rtp-hdrext/corruption-detection`
- `http://www.webrtc.org/experiments/rtp-hdrext/inband-cn`
- `d.compressedData`
- `http://`
- `https://`
- `https://%s/`
- `http://{authority}/{credential_name}/exchange_code`
- `com.epicgames.notifications.*`
- `com.epicgames.p2p.*`
- `com.epicgames.p2p.custominvite`
- `com.epicgames.notifications.signal`
- `ws://`
- `wss://`
- `errors.com.epicgames.common.insufficient_scopes`
- `errors.com.epicgames.forbidden`
- `errors.com.epicgames.friends.account_not_found`
- `errors.com.epicgames.friends.friendship_not_found`
- `errors.com.epicgames.validation.validation_failed`

**launcher** (15 total, 10 unique, showing 30):
- `https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=sdkevents&AppID=EOSSDK.AntiCheatExt.Launcher&SessionId=`
- `https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=eteventstream&AppID=easyanticheat&SessionId=`
- `http://www.brownfox.org`
- `https://modules-cdn.eac-gamedev.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}`
- `https://modules-cdn.eac-prod.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}`
- `launcher.network_error`
- `https://modules-cdn.eac-gamedev.on.epicgames.com/`
- `https://modules-cdn.eac-prod.on.epicgames.com/`
- `https://`
- `d.compressedData`

**svc** (3 total, 3 unique, showing 30):
- `https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=sdkevents&AppID=EOSSDK.AntiCheatExt.Service&SessionId=`
- `https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=eteventstream&AppID=easyanticheat&SessionId=`
- `https://`

### Error-ish strings

**adll** (96 total, 30 unique, showing 30):
- `Launch Error`
- `Error Code:`
- `Send error report`
- `Failed to start the game`
- `Failed to execute the game process.`
- `Forbidden Windows kernel modification detected`
- `Unexpected error.`
- `Forbidden tool`
- `Unexpected error. {0}`
- `Game client encountered an application error. Error code: {0}`
- `Validation of the anti-cheat configuration failed.`
- `Unexpected error. (Failed to open driver handle)`
- `Unexpected error. (Another launcher is already running)`
- `Unexpected error. (Game already running)`
- `Error validating Easy Anti-Cheat code signing certificate`
- `Failed to get the process' path`
- `Failed to set environment variables for game process.`
- `DriverInit Error: {0}`
- `launcher_error.error_memory`
- `launcher_error.error_failed_path_query`
- `launcher_error.error_memory_ex`
- `setup_error.error_service_ex`
- `launcher_error.error_generic_ex`
- `launcher_error.error_service_update_timeout`
- `launcher_error.error_start`
- `launcher_error.error_instance_count_limit`
- `launcher_error.error_bad_exe_format`
- `setup_error.error_rights`
- `launcher_error.error_unknown_process`
- `launcher_error.error_set_environment_variables`

**bdll** (27 total, 27 unique, showing 30):
- `Unknown file version`
- `Unknown game file`
- `Forbidden module`
- `Forbidden tool`
- `Internal anti-cheat error`
- `Forbidden system configuration`
- `game_error.error_corrupted_memory`
- `Unknown`
- `game_error.error_system_configuration`
- `game_error.error_violation`
- `game_error.error_system_version`
- `game_error.error_file_version`
- `game_error.error_tool_forbidden`
- `game_error.error_module_forbidden`
- `game_error.error_file_forbidden`
- `game_error.error_virtual`
- `game_error.error_corrupted_network`
- `game_error.error_service_unavailable`
- `game_error.error_catalogue_not_found`
- `game_error.error_file_not_found`
- `game_error.error_catalogue_corrupted`
- `game_error.error_certificate_revoked`
- `game_error.executable_not_hashed`
- `W2U8_ERROR`
- `Identifier syntax error: expected "<section>.<key>"`
- `Config parsing error`
- `U82W_ERROR`

**eossdk** (5041 total, 30 unique, showing 30):
- `unknown`
- `[Invalid CheckArgType]`
- `# Check failed: %s`
- `error`
- `invalid string_view position`
- `When unwrapping thread, failed to close handle.`
- `SetCurrentThreadAffinityMask was failed`
- `Unable to get handle to thread.`
- `assertion failed: 0`
- `invalid argument`
- `internal error`
- `assertion failed: cbr_bytes>=0`
- `assertion failed: st->mode == MODE_HYBRID \|\| curr_bandwidth == OPUS_BANDWIDTH_WIDEBAND`
- `assertion failed: st->silk_mode.internalSampleRate == 16000`
- `INVALID_PARAMETER`
- `INVALID_RANGE`
- `SYNTAX_ERROR`
- `INVALID_STATE`
- `INVALID_MODIFICATION`
- `NETWORK_ERROR`
- `INTERNAL_ERROR`
- `OPERATION_ERROR_WITH_DATA`
- `redacted-ip.invalid`
- `redacted-literal.invalid`
- `'InlinedVector::at(size_type) const' failed bounds check`
- `Failed to match SdpVideoFormat `
- `Invalid port number.`
- `Invalid TCP candidate type.`
- `Invalid non-TCP candidate`
- `Invalid sctp port value.`

**launcher** (976 total, 30 unique, showing 30):
- `unknown`
- `iostream stream error`
- `Failed at creating the background thread!`
- `Connection failed: `
- `Unexpected error. (Incorrect CDN url)`
- `DNS resolve to proxy failed!`
- `DNS resolve to the Content Distribution Network failed!`
- `Connection to the Content Distribution Network failed! Curl Code: {0}!`
- `Invalid game executable path: `
- `Failed to create the game process: {0}`
- `Error validating Easy Anti-Cheat code signing certificate`
- `Failed to load the anti-cheat module.`
- `Internal error!`
- `Failed to locate the game binary (Wine)`
- `Module initialization failed with {0}`
- `Failed to query the working directory.`
- `Failed at essential procedures, please run the system repair.`
- `Launch Error`
- `Network error`
- `Install Error`
- `Failed to parse the settings file with: 0x%X.`
- `Failed to initialize the bootstrapper window`
- `Failed to load the embedded resources.`
- `Failed to create the user interface elements.`
- `Failed to initialize the user interface elements.`
- `{0} contains an invalid EOS identifier: ({1})`
- `Failed to initialize Wine helper buffer`
- `Easy Anti-Cheat Launch Error`
- `Failed to initialize dependencies.`
- `Failed to start the anti-cheat module download.`

**svc** (258 total, 30 unique, showing 30):
- `AntiCheat.Error.Bugcheck`
- `AntiCheat.Error.BugcheckDetailed`
- `AntiCheat.Error.GameTrust`
- `AntiCheat.Error.GameApplicationError`
- `AntiCheat.Error.IntegrityViolation`
- `AntiCheat.Error.GameHardError`
- `AntiCheat.Error.Launch`
- `AntiCheat.Error.ValidateError`
- `AntiCheat.Error.ServiceUpdateFailed`
- `AntiCheat.Error.GameException`
- `AntiCheat.Error.NetworkProtocol`
- `AntiCheat.Error.Theia`
- `AntiCheat.Error.Undefined`
- `Access to registry denied`
- `iostream stream error`
- `setup_error.error_registry`
- `invalid map<K, T> key`
- `Unknown`
- `Unknown exception`
- `invalid string position`
- `W2U8_ERROR`
- `curl_easy_setopt failed! Option: %i ErrCode: %i ErrStr: %s.`
- `Identifier syntax error: expected "<section>.<key>"`
- `Invalid parameters`
- `Failed to allocate %i bytes`
- `QueryServiceObjectSecurity failed with %i`
- `SetServiceObjectSecurity failed with %i`
- `RegOpenKeyEx failed with %i`
- `RegCreateKeyEx failed with %i`
- `RegQueryValueEx failed with %i`

### Format specifiers

**adll** (13 total, 13 unique, showing 30):
- `%04d-%02d-%02dT%02d:%02d:%02d.%03dZ`
- `%s:%X:%X`
- `%u.%u %s (Build %u.%u)`
- `%s/?error_id=%i&source=client`
- `%s %i (%s)`
- `%s (%i)`
- `;<%s6`
- `%goudDT`
- `%%fL.`
- `l%xtsd`
- `erha%d.%d.%d.%d`
- `%u.%u %s (Build )`
- `21%s9`

**bdll** (4 total, 4 unique, showing 30):
- `%d.%d.%d.%d`
- `%u.%u %s (Build %u.%u)`
- `%04u-%02u-%02u %02u:%02u:%02u`
- `%04d-%02d-%02d`

**driver** (9 total, 9 unique, showing 30):
- `6'!%6g2`
- `MBR:%08x`
- `%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x`
- `%02x:%02x:%02x:%02x:%02x:%02x`
- `Part:%u`
- `CD:%u`
- `%u.%u.%u.%u`
- `%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\`
- `)%u4"`

**eossdk** (3347 total, 30 unique, showing 30):
- `# Check failed: %s`
- `%s%02x`
- `@Check %s failed: %s`
- `%.16g`
- `%x:%x:%x:x:x:x:x:x`
- `[%s : %d] RAW: `
- `Enabled-%d`
- `WRVMC::%s({ssrc=%u}, {volume=%.2f})`
- `WRVMC::%s => (WARNING: no receive stream for SSRC %u)`
- `WRVMC::%s => (stream with SSRC %u now uses volume %.2f)`
- `{name: %s, clockrate_hz: %d, num_channels: %d, parameters: %v}`
- `%s/%d/%d`
- `%lf%1s`
- `Enabled-%d,%d,%d`
- `This can't happen; base64 decoder state = %d`
- `%d.%d.%d.%d`
- `%lf%7s`
- `-%d,%d,%d`
- `%d-%d-%d`
- `%f,%lld,%d,%d,%d,%d`
- `{mid: %s, media_type: %s}`
- `Failed to remove send stream with ssrc %u from m-section with mid='%s'.`
- `Failed to add send stream: %u into m-section with mid='%s'. Stream has both SSRCs and RIDs.`
- `Failed to add send stream ssrc: %u into m-section with mid='%s'`
- `Failed to remove remote stream with ssrc %u from m-section with mid='%s'.`
- `Failed to add remote stream ssrc: %s to %s`
- `Failed to set up audio demuxing for mid='%s'.`
- `Failed to set local audio description recv parameters for m-section with mid='%s'.`
- `Failed to set remote audio description send parameters for m-section with mid='%s'.`
- `Failed to set local answer due to incompatible codec packetization for pt='%d' specified in m-section with mid='%s'.`

**launcher** (366 total, 30 unique, showing 30):
- `E8!%x`
- `%-18s`
- `%08x-%04x-%04x-%04x-%08x%04x`
- `%02u:%02u:%02u:%03u`
- `Trying proxy: %s`
- `Setting NOPROXY URLs: %s`
- `Connect result: %s (%i) Response Code: %i Destination IP: %s`
- `Connecting to URL: %s`
- `%04u-%02u-%02u %02u:%02u:%02uZ`
- `%Y.%m.%d-%H.%M.%S`
- `%Y-%m-%d %H:%M:%S UTC`
- `Button press occurred when being held for %u.`
- `Event %u occurred for button %u.`
- `Failed to render the drop shadow for object type %u.`
- `Called with multiline text element, substring count: %u.`
- `Called with dynamic text element, substring count: %u.`
- `Failed to query the process executable directory, result: %u.`
- `Successfully loaded the embedded font key: '%u', size: %u.`
- `Successfully loaded the system font: '%s', size: %u.`
- `Failed to confirm underlying system architecture: %u.`
- `Called with unsupported type: %u.`
- `Could not reach the Easy Anti-Cheat CDN, launching with null client, result code: %u.`
- `Fatal error, game process handle: %p, exit code: %u.`
- `Tried initializing for the wrong type, current %u, attempted: %u.`
- `Called with invalid parameters: '%s', %u, %u.`
- `Called with invalid parameters: %p, '%p', %u.`
- `Failed to load required font file for the locale: '%s', falling back to default locale: en_us.`
- `The provided file: '%s' exceeds the maximum allowed file size of %lld bytes.`
- `Answering the prompt automatically as requested by %s.`
- `Changing the BeingDragged flag to %s.`

**svc** (133 total, 30 unique, showing 30):
- `%08x-%04x-%04x-%04x-%08x%04x`
- `Trying proxy: %s`
- `Setting NOPROXY URLs: %s`
- `Connect result: %s (%i) Response Code: %i Destination IP: %s`
- `Connecting to URL: %s`
- `%04d-%02d-%02dT%02d:%02d:%02d.%03dZ`
- `%s:%X:%X`
- `curl_easy_setopt failed! Option: %i ErrCode: %i ErrStr: %s.`
- `%u.%u %s (Build %u.%u)`
- `%02u:%02u:%02u:%03u`
- `install %s`
- `'%s' (pid: %i) is preventing EAC from starting`
- `Operation %u completed successfully.`
- `Argument handling done, requested action: %u.`
- `Process started, running as admin: %s.`
- `Operation %u failed with %i.`
- `Failed to delete the directory '%s' with: %i.`
- `Started with '%s'.`
- `Unknown driver certificate publisher: '%s'.`
- `%d / %m / %y`
- `%m / %d / %y`
- `%s%lx`
- `schannel: CertGetCertificateChain error mask: 0x%08x`
- `%s%02x%02x`
- `%%%02x`
- `schannel: Failed to open cert store %x %s, last error is %x`
- `Connection #%ld to host %s left intact`
- `schannel: CA file exceeds max size of %u bytes`
- `%.4s-%.2s-%.2s %.2s:%.2s:%c%c%s%.*s%s%.*s`
- `%u%.2s-%.2s-%.2s %.2s:%.2s:%.2s %.*s`

### GUID / UUID

**driver** (2 total, 2 unique, showing 30):
- `F750E6C3-38EE-11D1-85E5-00C04FC295EE`
- `00AAC56B-CD44-11D0-8CC2-00C04FC295EE`

**eossdk** (2 total, 2 unique, showing 30):
- `%s258EAFA5-E914-47DA-95CA-C5AB0DC85B11`
- `upportedOS Id="{8e0f7a12-bfb3-4fe8-b9a5-48fd50a15a9a}"></supportedOS><supportedOS Id="{1f676c76-80e1-4239-95bb-83d0f6d0da78}"></supportedOS><supportedOS Id="{e2011457-1546-43c5-a5fe-008deee3d3f0}"></s`

**svc** (1 total, 1 unique, showing 30):
- `portedOS><ms_compatibility:supportedOS xmlns:ms_compatibility="urn:schemas-microsoft-com:compatibility.v1" Id="{35138b9a-5d96-4fbd-8e2d-a2440225f93a}"></ms_compatibility:supportedOS><ms_compatibility:`

### User-mode DLL names

**adll** (13 total, 12 unique, showing 30):
- `ntdll.dll`
- `dnsapi.dll`
- `kernelbase.dll`
- `user32.dll`
- `shell32.dll`
- `Shell32.dll`
- `gdi32.dll`
- `ws2_32.dll`
- `riched20.dll`
- `a.dll`
- `KERNEL32.dll`
- `ADVAPI32.dll`

**bdll** (12 total, 12 unique, showing 30):
- `bassmididrv.dll`
- `physxupdateloader.dll`
- `apphelp.dll`
- `ntdll.dll`
- `\mswsock.dll`
- `scrobj.dll`
- `dnsapi.dll`
- `bassmidi.dll`
- `user32.dll`
- `imm32.dll`
- `ws2_32.dll`
- `b.dll`

**eossdk** (57 total, 30 unique, showing 30):
- `Kernel32.dll`
- `kernel32.dll`
- `%s.dll`
- `KERNEL32.DLL`
- `kernelbase.dll`
- `ntdll.dll`
- `iphlpapi.dll`
- `security.dll`
- `secur32.dll`
- `DSOUND.dll`
- `XAudio2_9Redist.dll`
- `MFPlat.DLL`
- `aAMdxgi.dll`
- `d3d11.dll`
- `d3d12.dll`
- `mfplat.dll`
- `steam_api64.dll`
- `EOSOVH-Win64-Shipping.dll`
- `msmpeg2vdec.dll`
- `mf.dll`
- `nvEncodeAPI64.dll`
- `XAudio2_7.dll`
- `xaudio2_9redist.dll`
- `EOSSDK-Win64-Shipping.dll`
- `WS2_32.dll`
- `WINMM.dll`
- `KERNEL32.dll`
- `USER32.dll`
- `GDI32.dll`
- `ADVAPI32.dll`

**launcher** (58 total, 30 unique, showing 30):
- `winhttp.dll`
- `wintrust.dll`
- `ntdll.dll`
- `crypt32.dll`
- `kernel32.dll`
- `%s.dll`
- `Couldn't load psapi.dll`
- `dxgi.dll`
- `combase.dll`
- `hid.dll`
- `libGLES_CM.dll`
- `libGLESv1_CM.dll`
- `libEGL.dll`
- `d3dcompiler_47.dll`
- `d3dcompiler_46.dll`
- `d3dcompiler_43.dll`
- `libGLESv2.dll`
- `cfgmgr32.dll`
- `imm32.dll`
- `d3d11.dll`
- `vulkan-1.dll`
- `DXGI.DLL`
- `SHCORE.DLL`
- `DirectSound: failed to load DSOUND.DLL`
- `DSOUND.DLL`
- `D3D9.DLL`
- `USER32.DLL`
- `OPENGL32.DLL`
- `security.dll`
- `avrt.dll`

**svc** (25 total, 24 unique, showing 30):
- `Wkernel32.dll`
- `Wadvapi32.dll`
- `evtapi.dll`
- `rtbs.dll`
- `pmCoreProvisioning.dll`
- `winhttp.dll`
- `wintrust.dll`
- `ntdll.dll`
- `dbgeng.dll`
- `crypt32.dll`
- `ole32.dll`
- `security.dll`
- `iphlpapi.dll`
- `mscoree.dll`
- `secur32.dll`
- `kernel32.dll`
- `KERNEL32.dll`
- `SHELL32.dll`
- `ADVAPI32.dll`
- `ncrypt.dll`
- `VERSION.dll`
- `WS2_32.dll`
- `CRYPT32.dll`
- `tbs.dll`

### Driver (.sys) names

**adll** (1 total, 1 unique, showing 30):
- `EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys`

**driver** (2 total, 2 unique, showing 30):
- `FLTMGR.SYS`
- `EasyAntiCheat_EOS.sys`

**svc** (1 total, 1 unique, showing 30):
- `EasyAntiCheat_EOS.sys`

### EAC/Epic brand

**adll** (15 total, 15 unique, showing 30):
- `Maximum simultaneous game instances reached!`
- `EasyAntiCheat`
- `eac_bugreport`
- `EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys`
- `Global\EasyAntiCheat_EOSEventDriver`
- `EasyAntiCheat/Localization`
- `Global\EasyAntiCheat_EOSBin`
- `EasyAntiCheat_EOS_Setup.exe`
- `Global\EasyAntiCheat_EOSEventGame`
- `Global\EasyAntiCheat_EOSEventModule`
- `config "EasyAntiCheat_EOS" start= demand`
- `EasyAntiCheat\Certificates\`
- `EasyAntiCheat\Localization\`
- `Software\Wow6432Node\EasyAntiCheat_EOS`
- `EAC_CLICKABLESTATIC`

**bdll** (4 total, 4 unique, showing 30):
- `EAC index certificate revoked`
- `EasyAntiCheat\Localization\`
- `EAC_LAUNCHERDIR`
- `EasyAntiCheat/Certificates/`

**driver** (6 total, 6 unique, showing 30):
- `\EasyAntiCheat_EOS\`
- `EasyAntiCheat Oy`
- `Copyright Epic Games, Inc. All Rights Reserved.`
- `Easy Anti-Cheat (EOS)`
- `Easy Anti-Cheat (EOS) driver`
- `EasyAntiCheat_EOS.sys`

**eossdk** (6804 total, 30 unique, showing 30):
- `@.eos`
- `Call::CreateVideoSendStream`
- `Call::DestroyVideoSendStream`
- `WebRtcVideoSendChannel::SetSenderParameters`
- `WebRtcVideoSendChannel::SetRtpSendParameters`
- `WebRtcVideoSendChannel::SetSend`
- `SetVideoSend`
- `SetVideoSend (ssrc= `
- `WebRtcVideoSendChannel::GetSendStats`
- `WebRtcVideoSendStream::SetVideoSend`
- `VideoReceiveStreamInterface not connected to a VideoSink.`
- `VideoSendStream stats: `
- `VideoSendStreamImpl: `
- `~VideoSendStreamImpl: `
- ` VideoSendStream config: `
- `VideoSendStreamImpl::Stop`
- `VideoSendStream::Stop`
- `VideoSendStream::OnEncoderConfigurationChanged`
- `SetVideoSend: No video channel exists.`
- `WebRTC-Vp9IssueKeyFrameOnLayerDeactivation`
- ` bindings has been reached.`
- `Cumulative loss reached maximum value for ssrc `
- `IncomingVideoStream`
- `IncomingVideoStream::OnFrame`
- `IncomingVideoStream::Dequeue`
- `UpdateVideoSourceRestrictions`
- `VideoStreamEncoder::VideoStreamEncoder`
- `VideoStreamEncoder::AddAdaptationResource`
- `VideoStreamEncoder::AddAdaptationResource(latency)`
- `VideoStreamEncoder::AugmentEncodedImage`

**launcher** (61 total, 30 unique, showing 30):
- `Eacute`
- `eacute`
- `Eacutesmall`
- `https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=sdkevents&AppID=EOSSDK.AntiCheatExt.Launcher&SessionId=`
- `https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=eteventstream&AppID=easyanticheat&SessionId=`
- `Easy Anti-Cheat EOS Bootstrapper/2.0.0`
- `/tmp/eac_wine_pid_%X`
- `EasyAntiCheatLauncherSemaphore`
- `{0} contains an invalid EOS identifier: ({1})`
- `https://modules-cdn.eac-gamedev.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}`
- `https://modules-cdn.eac-prod.on.epicgames.com/modules/{{productid}}/{{deploymentid}}/{{system}}`
- `EasyAntiCheat`
- `launcher.error_invalid_eos_identifier`
- `easyanticheat_`
- `EOS_ANTICHEAT_BOOTSTRAPPER_IMMEDIATE_EXIT_ON_ERROR`
- `EOS_USE_ANTICHEATCLIENTNULL`
- `EOS_ANTICHEAT_BOOTSTRAPPER_PROMPT_RESPONSE`
- `EOS_ANTICHEAT_BOOTSTRAPPER_RUN_IN_HEADLESS_MODE`
- `User-Agent: EasyAntiCheat-Client/1.0`
- `https://modules-cdn.eac-gamedev.on.epicgames.com/`
- `https://modules-cdn.eac-prod.on.epicgames.com/`
- `Could not reach the Easy Anti-Cheat CDN, launching with null client, result code: %u.`
- `[EAC Callback] Code: {0}. Message: '{1}'.`
- `Could not reach the Easy Anti-Cheat CDN!`
- `[EAC `
- `EasyAntiCheat Oy`
- `.cache\com.epicgames.easyanticheat\allow_unsigned_module`
- `Epic Games Inc`
- `Epic Games, Inc`
- `EasyAntiCheat\Localization\`

**svc** (44 total, 30 unique, showing 30):
- `https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=sdkevents&AppID=EOSSDK.AntiCheatExt.Service&SessionId=`
- `https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=eteventstream&AppID=easyanticheat&SessionId=`
- `Easy Anti-Cheat EOS/1.0.0`
- `Easy Anti-Cheat (Epic Online Services)`
- `EacQuoteKey`
- `YSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation`
- `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation`
- `EasyAntiCheat`
- `Easy Anti-Cheat Service (EOS)`
- `EasyAntiCheat Oy`
- `EAC unload timeout`
- `EasyAntiCheat_EOS.sys`
- `EasyAntiCheat_EOSSys`
- `Global\EasyAntiCheat_EOSEventDriver`
- `EasyAntiCheat_Setup.exe.tmp`
- `Global\EasyAntiCheat_EOSBin`
- `'%s' (pid: %i) is preventing EAC from starting`
- `EasyAntiCheat_EOS.exe`
- `Global\EasyAntiCheat_EOSEventGame`
- `Global\EasyAntiCheat_EOSEventModule`
- `Epic Games Inc`
- `Epic Games, Inc`
- `EasyAntiCheat\Localization\`
- `[EAC Setup] [`
- `Software\EasyAntiCheat_EOS`
- `Epic Games Inc.`
- `Epic Games, Inc.`
- `host unreachable`
- `Host unreachable`
- `network unreachable`

