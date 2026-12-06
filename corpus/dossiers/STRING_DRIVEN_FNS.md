# EAC — functions that reference specific anti-cheat strings

For each keyword category, list every function that references a string containing that keyword. Byte-verified via per-function disasm string resolution.

---

## driver

### regkey (1 unique strings)

- `W:%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\` -> fns: `0x1401f9f9e`

### epic_identifier (1 unique strings)

- `W:\EasyAntiCheat_EOS\` -> fns: `0x14016a2c3`

---

## bdll

### error_enum (11 unique strings)

- `A:game_error.error_catalogue_not_found` -> fns: `0x1800fb2d2`
- `A:game_error.error_certificate_revoked` -> fns: `0x1800fb2d2`
- `A:game_error.error_corrupted_memory` -> fns: `0x1800fb2d2`
- `A:game_error.error_corrupted_network` -> fns: `0x18010851e`
- `A:game_error.error_file_not_found` -> fns: `0x1800fb2d2`
- `A:game_error.error_module_forbidden` -> fns: `0x1800fb2d2`
- `A:game_error.error_service_unavailable` -> fns: `0x1800fb2d2`
- `A:game_error.error_system_version` -> fns: `0x1800fb2d2`
- `A:game_error.error_tool_forbidden` -> fns: `0x1800fb2d2`
- `A:game_error.error_violation` -> fns: `0x1800fb2d2`
- `A:game_error.error_virtual` -> fns: `0x1800fb2d2`

### epic_identifier (1 unique strings)

- `W:EasyAntiCheat\Localization\` -> fns: `0x1800f4d14`

---

## adll

### error_enum (24 unique strings)

- `A:bugreport.error_code` -> fns: `0x18002e840, 0x180034dc0`
- `A:game_error.error_tool_forbidden` -> fns: `0x180077d06`
- `A:launcher_error.error_bad_exe_format` -> fns: `0x1800970ba`
- `A:launcher_error.error_case_sensitive_game_path` -> fns: `0x18008f1b6`
- `A:launcher_error.error_certificate_validation` -> fns: `0x1800970ba`
- `A:launcher_error.error_configuration_validation` -> fns: `0x18008f1b6`
- `A:launcher_error.error_debugger` -> fns: `0x180077d06`
- `A:launcher_error.error_disk_space` -> fns: `0x1800970ba`
- `A:launcher_error.error_failed_path_query` -> fns: `0x18008f1b6`
- `A:launcher_error.error_failed_to_execute` -> fns: `0x180077d06`
- `A:launcher_error.error_generic` -> fns: `0x180077d06`
- `A:launcher_error.error_generic_ex` -> fns: `0x18009bb6e`
- `A:launcher_error.error_incompatible_service` -> fns: `0x180097740`
- `A:launcher_error.error_instance_count_limit` -> fns: `0x180077d06`
- `A:launcher_error.error_kernel_modified` -> fns: `0x180077d06`
- `A:launcher_error.error_patched` -> fns: `0x180077d06`
- `A:launcher_error.error_safe_mode` -> fns: `0x180097740`
- `A:launcher_error.error_uncpath_forbidden` -> fns: `0x18008f1b6`
- `A:launcher_error.error_unknown_game` -> fns: `0x180077d06`
- `A:launcher_error.error_unsupported_arm64` -> fns: `0x18008f1b6`
- `A:launcher_error.error_win10_22h2_required` -> fns: `0x18008f1b6`
- `A:setup_error.error_not_installed` -> fns: `0x180097740`
- `A:setup_error.error_rights` -> fns: `0x180097740`
- `A:setup_error.error_service_ex` -> fns: `0x180097740`

### epic_identifier (1 unique strings)

- `W:Software\Wow6432Node\EasyAntiCheat_EOS` -> fns: `0x18007e860`

---

## svc

### error_enum (1 unique strings)

- `A:setup_error.error_registry` -> fns: `0x41b106, 0x41bb76`

### global_obj (4 unique strings)

- `W:Global\EasyAntiCheat_EOSBin` -> fns: `0x4243c6`
- `W:Global\EasyAntiCheat_EOSEventDriver` -> fns: `0x424423`
- `W:Global\EasyAntiCheat_EOSEventGame` -> fns: `0x424423`
- `W:Global\EasyAntiCheat_EOSEventModule` -> fns: `0x424423`

### url (3 unique strings)

- `A:https://` -> fns: `0x403463`
- `A:https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVers` -> fns: `0x413166`
- `A:https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1` -> fns: `0x413166`

### epic_identifier (21 unique strings)

- `A:Easy Anti-Cheat Service (EOS)` -> fns: `0x41e4f0`
- `A:https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVers` -> fns: `0x413166`
- `A:https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1` -> fns: `0x413166`
- `W:Easy Anti-Cheat (Epic Online Services)` -> fns: `0x41b106`
- `W:Easy Anti-Cheat Service (EOS)` -> fns: `0x42a73d`
- `W:EasyAntiCheat` -> fns: `0x431ea5`
- `W:EasyAntiCheat Oy` -> fns: `0x4179c6`
- `W:EasyAntiCheat_EOS` -> fns: `0x41b106, 0x41bb76, 0x42b656, 0x431b35`
- `W:EasyAntiCheat_EOS.exe` -> fns: `0x431c14`
- `W:EasyAntiCheat_EOS.sys` -> fns: `0x431ca9`
- `W:EasyAntiCheat_EOSSys` -> fns: `0x428513`
- `W:EasyAntiCheat_Setup.exe.tmp` -> fns: `0x41f5ef`
- `W:Epic Games Inc` -> fns: `0x4179c6`
- `W:Epic Games Inc.` -> fns: `0x4179c6`
- `W:Epic Games, Inc` -> fns: `0x4179c6`
- `W:Epic Games, Inc.` -> fns: `0x4179c6`
- `W:Global\EasyAntiCheat_EOSBin` -> fns: `0x4243c6`
- `W:Global\EasyAntiCheat_EOSEventDriver` -> fns: `0x424423`
- `W:Global\EasyAntiCheat_EOSEventGame` -> fns: `0x424423`
- `W:Global\EasyAntiCheat_EOSEventModule` -> fns: `0x424423`
- `W:Software\EasyAntiCheat_EOS` -> fns: `0x407a09, 0x42c762, 0x42d506, 0x42d601, 0x42d7d5, 0x42d821, 0x42d9aa`

### driver_name (1 unique strings)

- `W:EasyAntiCheat_EOS.sys` -> fns: `0x431ca9`

---

