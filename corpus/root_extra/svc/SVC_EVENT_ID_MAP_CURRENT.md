# svc numeric event-ID map — current byte proof

Source: `EasyAntiCheat_EOS.exe` SHA-256
`0BBE6D48F45FC155F1C1D029DF8DE67F221B7329010164EDA2DD06D7978340B9`.

`extract/svc_case_id_to_event.py` passes **30/30 checks**. IDs 0–22 and the
default case are fully recovered with exact producer addresses. The old
15-row mapper was incomplete and used invalid nearest-site guesses on
fall-through blocks.

| ID | Case target | Producer | Event |
|---:|---:|---:|---|
| 0 | `0x004136DF` | `0x004136EA` | `AntiCheat.Generic.TestValue` |
| 1 | `0x0041362B` | `0x00413636` | `AntiCheat.Error.Bugcheck` |
| 2 | `0x00413659` | `0x00413664` | `AntiCheat.Error.BugcheckDetailed` |
| 3 | `0x00413642` | `0x0041364D` | `AntiCheat.Error.GameTrust` |
| 4 | `0x00413553` | `0x0041356B` | `AntiCheat.Error.GameApplicationError` |
| 5 | `0x0041378D` | `0x00413798` | `AntiCheat.Error.IntegrityViolation` |
| 6 | `0x0041375A` | `0x00413765` | `AntiCheat.Warning.ChunkFailure` |
| 7 | `0x004134D0` | `0x004134E6` | `AntiCheat.Warning.GameTerminationAbnormal` |
| 8 | `0x004137AC` | `0x004137B7` | `AntiCheat.Error.GameHardError` |
| 9 | `0x0041376E` | `0x00413779` | `AntiCheat.Warning.AbnormalShutdown` |
| 10 | `0x00413601` | `0x0041360E` | `AntiCheat.Error.Launch` |
| 11 | `0x004136F6` | `0x00413701` | `AntiCheat.Warning.BadOSVersion` |
| 12 | `0x00413678` | `0x00413683` | `AntiCheat.Error.ValidateError` |
| 13 | `0x0041348C` | `0x00413497` | `AntiCheat.Info.DriverInitResult` |
| 14 | `0x00413724` | `0x0041372F` | `AntiCheat.Error.ServiceUpdateFailed` |
| 15 | `0x004136A6` | `0x004136B1` | `AntiCheat.Info.DriverInitTime` |
| 16 | `0x00413592` | `0x0041359D` | `AntiCheat.Info.DriverUnloadDuration` |
| 17 | `0x0041370D` | `0x00413718` | `AntiCheat.Error.GameException` |
| 18 | `0x0041368F` | `0x0041369A` | `AntiCheat.Error.NetworkProtocol` |
| 19 | `0x00413516` | `0x00413523` | `AntiCheat.Error.Theia` |
| 20 | `0x00413746` | `0x00413751` | `AntiCheat.Info.SandboxInfo` |
| 21 | `0x004136BD` | `0x004136C8` | `AntiCheat.Info.SandboxEventInfoFile` |
| 22 | `0x004135CF` | `0x004135DA` | `AntiCheat.Info.SandboxProcess` |
| default | `0x004137C0` | `0x004137CB` | `AntiCheat.Error.Undefined` |

Direct cases use adjacent `cmp eax,id; je target`. Other cases use
`cmp eax,id; jne default` and fall through to their body. ID zero uses
`test eax,eax; je target`. Unknown values reach `Undefined`.

## Transport boundary

`0x425570` is a ServiceMain event processor, not a proven IOCTL receive
handler. `0x42B650` is ServiceMain: it registers `0x42C430` through
`RegisterServiceCtrlHandlerExW` and updates status through `SetServiceStatus`.
`0x42C430` is the four-argument service control handler; control 1 signals the
worker and control 4 returns. Public caller `0x42B770` invokes the event
processor with `thiscall ECX=0x4D45E0` after `0x42B728` writes global state 4.
`DeviceIoControl` is absent from both svc's import table and its strings.
`extract/audit_svc_service_event_path.py` verifies this boundary (24/24).

The local producer chain is now verified in `SVC_EVENT_VARIANT_CHAIN.md`:
11 records at `0x120..0x328` feed `vector[0x64] -> [0xD0] -> [0x74] ->
variant[0xB8]`, and the dispatcher reads the first string's first four bytes.
`0x35C` is the one-past-last sentinel. Upstream composer `0x40A9C0` emits
`0x50`-byte records consumed by this processor; its corrected ABI is in
`SVC_COMPOSER_OUTPUT.md` (43/43 checks). Original parsed-field semantics and
the original transport/hash decoder remain unrecovered. This map proves plain
numeric event IDs only; it does not bind driver/bdll detections to events.
