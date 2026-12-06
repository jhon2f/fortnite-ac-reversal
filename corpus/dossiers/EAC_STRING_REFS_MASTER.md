# EAC — every function that references EAC-specific strings

Covers: `Global\*`, `EasyAntiCheat*`, `EAC_*`, `epicgames.*`, `error_*`

---

## driver (1 references)

- fn `0x14016a2c3` site `0x14016a743` -> `W:\EasyAntiCheat_EOS\`

---

## bdll (12 references)

- fn `0x1800f4d14` site `0x1800f598d` -> `W:EasyAntiCheat\Localization\`
- fn `0x1800fb2d2` site `0x1800fb425` -> `A:game_error.error_service_unavailable`
- fn `0x1800fb2d2` site `0x1800fb4c0` -> `A:game_error.error_catalogue_not_found`
- fn `0x1800fb2d2` site `0x1800fb553` -> `A:game_error.error_corrupted_memory`
- fn `0x1800fb2d2` site `0x1800fb5e6` -> `A:game_error.error_file_not_found`
- fn `0x1800fb2d2` site `0x1800fb670` -> `A:game_error.error_violation`
- fn `0x1800fb2d2` site `0x1800fb6fa` -> `A:game_error.error_certificate_revoked`
- fn `0x1800fb2d2` site `0x1800fb784` -> `A:game_error.error_system_version`
- fn `0x1800fb2d2` site `0x1800fb80e` -> `A:game_error.error_virtual`
- fn `0x1800fb2d2` site `0x1800fb886` -> `A:game_error.error_module_forbidden`
- fn `0x1800fb2d2` site `0x1800fb8fe` -> `A:game_error.error_tool_forbidden`
- fn `0x18010851e` site `0x180108cb8` -> `A:game_error.error_corrupted_network`

---

## adll (37 references)

- fn `0x18002e840` site `0x18002fec3` -> `A:bugreport.error_code`
- fn `0x180034dc0` site `0x1800383c5` -> `A:bugreport.error_code`
- fn `0x180077d06` site `0x1800781a0` -> `A:launcher_error.error_kernel_modified`
- fn `0x180077d06` site `0x18007847b` -> `A:game_error.error_tool_forbidden`
- fn `0x180077d06` site `0x180078749` -> `A:launcher_error.error_debugger`
- fn `0x180077d06` site `0x180078a17` -> `A:launcher_error.error_instance_count_limit`
- fn `0x180077d06` site `0x180078cd0` -> `A:launcher_error.error_patched`
- fn `0x180077d06` site `0x1800790b2` -> `A:launcher_error.error_generic`
- fn `0x180077d06` site `0x1800794a7` -> `A:launcher_error.error_failed_to_execute`
- fn `0x180077d06` site `0x180079760` -> `A:launcher_error.error_unknown_game`
- fn `0x180077d06` site `0x180079a04` -> `A:launcher_error.error_patched`
- fn `0x18007e860` site `0x18007ee81` -> `W:Software\Wow6432Node\EasyAntiCheat_EOS`
- fn `0x18008f1b6` site `0x18008f7fb` -> `A:launcher_error.error_unsupported_arm64`
- fn `0x18008f1b6` site `0x18008fa5b` -> `A:launcher_error.error_win10_22h2_required`
- fn `0x18008f1b6` site `0x1800900a8` -> `A:launcher_error.error_win10_22h2_required`
- fn `0x18008f1b6` site `0x180090219` -> `A:launcher_error.error_uncpath_forbidden`
- fn `0x18008f1b6` site `0x18009066c` -> `A:launcher_error.error_case_sensitive_game_path`
- fn `0x18008f1b6` site `0x1800907bb` -> `A:launcher_error.error_failed_path_query`
- fn `0x18008f1b6` site `0x180090f8e` -> `A:launcher_error.error_configuration_validation`
- fn `0x1800970ba` site `0x180097297` -> `A:launcher_error.error_disk_space`
- fn `0x1800970ba` site `0x180097621` -> `A:launcher_error.error_bad_exe_format`
- fn `0x1800970ba` site `0x180097692` -> `A:launcher_error.error_certificate_validation`
- fn `0x180097740` site `0x18009795a` -> `A:launcher_error.error_incompatible_service`
- fn `0x180097740` site `0x180098566` -> `A:launcher_error.error_safe_mode`
- fn `0x180097740` site `0x180098bfc` -> `A:setup_error.error_service_ex`
- fn `0x180097740` site `0x180098edb` -> `A:setup_error.error_not_installed`
- fn `0x180097740` site `0x180099a9b` -> `A:setup_error.error_service_ex`
- fn `0x180097740` site `0x180099f88` -> `A:setup_error.error_service_ex`
- fn `0x180097740` site `0x18009a229` -> `A:setup_error.error_not_installed`
- fn `0x180097740` site `0x18009a581` -> `A:setup_error.error_rights`
- fn `0x18009bb6e` site `0x18009c994` -> `A:launcher_error.error_generic_ex`
- fn `0x18009bb6e` site `0x18009cee4` -> `A:launcher_error.error_generic_ex`
- fn `0x18009bb6e` site `0x18009dba4` -> `A:launcher_error.error_generic_ex`
- fn `0x18009bb6e` site `0x18009e68c` -> `A:launcher_error.error_generic_ex`
- fn `0x18009bb6e` site `0x18009eae5` -> `A:launcher_error.error_generic_ex`
- fn `0x18009bb6e` site `0x18009f3d0` -> `A:launcher_error.error_generic_ex`
- fn `0x18009bb6e` site `0x18009f816` -> `A:launcher_error.error_generic_ex`

---

## svc (28 references)

- fn `0x407a09` site `0x407aea` -> `W:Software\EasyAntiCheat_EOS`
- fn `0x413166` site `0x4131c7` -> `A:https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVers`
- fn `0x413166` site `0x41324b` -> `A:https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1`
- fn `0x4179c6` site `0x417a21` -> `W:EasyAntiCheat Oy`
- fn `0x41b106` site `0x41b22a` -> `W:EasyAntiCheat_EOS`
- fn `0x41b106` site `0x41b30b` -> `W:EasyAntiCheat_EOS`
- fn `0x41b106` site `0x41b471` -> `W:EasyAntiCheat_EOS`
- fn `0x41b106` site `0x41b670` -> `A:setup_error.error_registry`
- fn `0x41bb76` site `0x41bc9b` -> `A:setup_error.error_registry`
- fn `0x41bb76` site `0x41bd44` -> `W:EasyAntiCheat_EOS`
- fn `0x41f5ef` site `0x41f602` -> `W:EasyAntiCheat_Setup.exe.tmp`
- fn `0x4243c6` site `0x424401` -> `W:Global\EasyAntiCheat_EOSBin`
- fn `0x424423` site `0x424486` -> `W:Global\EasyAntiCheat_EOSEventModule`
- fn `0x424423` site `0x42449d` -> `W:Global\EasyAntiCheat_EOSEventDriver`
- fn `0x424423` site `0x4244b4` -> `W:Global\EasyAntiCheat_EOSEventGame`
- fn `0x428513` site `0x428539` -> `W:EasyAntiCheat_EOSSys`
- fn `0x428513` site `0x428541` -> `W:EasyAntiCheat_EOSSys`
- fn `0x42b656` site `0x42b687` -> `W:EasyAntiCheat_EOS`
- fn `0x42c762` site `0x42c766` -> `W:Software\EasyAntiCheat_EOS`
- fn `0x42d506` site `0x42d565` -> `W:Software\EasyAntiCheat_EOS`
- fn `0x42d601` site `0x42d61d` -> `W:Software\EasyAntiCheat_EOS`
- fn `0x42d7d5` site `0x42d808` -> `W:Software\EasyAntiCheat_EOS`
- fn `0x42d821` site `0x42d82e` -> `W:Software\EasyAntiCheat_EOS`
- fn `0x42d9aa` site `0x42d9f5` -> `W:Software\EasyAntiCheat_EOS`
- fn `0x431b35` site `0x431b57` -> `W:EasyAntiCheat_EOS`
- fn `0x431c14` site `0x431c81` -> `W:EasyAntiCheat_EOS.exe`
- fn `0x431ca9` site `0x431cd0` -> `W:EasyAntiCheat_EOS.sys`
- fn `0x431ea5` site `0x431ec7` -> `W:EasyAntiCheat`

---

