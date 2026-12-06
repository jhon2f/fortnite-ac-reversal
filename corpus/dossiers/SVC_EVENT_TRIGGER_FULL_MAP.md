# svc.exe — detection trigger → telemetry event (full static map)

Dispatcher `0x00413440` + broker global `0x004d4660`. Every writer of the broker is a detection trigger; the imm written is the case_id; the case_id resolves to an AntiCheat.* event name via the dispatcher's switch.

## Producer → case_id → event (bijective, producer-first)

| producer VA | case_id | event | binding diagnostic |
|---|---:|---|---|
| `0x00413497` | `13` | `AntiCheat.*.DriverInitResult` | `cmp@0x413483 jne@0x413486 tgt=0x41348c [p1b-ft]` |
| `0x004134e6` | `7` | `AntiCheat.*.GameTerminationAbnormal` | `cmp@0x4134c7 jne@0x4134ca tgt=0x4134d0 [p1b-ft]` |
| `0x00413523` | `19` | `AntiCheat.*.Theia` | `cmp@0x41350d jne@0x413510 tgt=0x413516 [p1b-ft]` |
| `0x0041356b` | `4` | `AntiCheat.*.GameApplicationError` | `cmp@0x41354a jne@0x41354d tgt=0x413553 [p1b-ft]` |
| `0x0041359d` | `16` | `AntiCheat.*.DriverUnloadDuration` | `cmp@0x413589 jne@0x41358c tgt=0x413592 [p1b-ft]` |
| `0x004135da` | `22` | `AntiCheat.*.SandboxProcess` | `cmp@0x4135c6 jne@0x4135c9 tgt=0x4135cf [p1b-ft]` |
| `0x0041360e` | `10` | `AntiCheat.*.Launch` | `cmp@0x4135f8 jne@0x4135fb tgt=0x413601 [p1b-ft]` |
| `0x00413636` | `1` | `AntiCheat.*.Bugcheck` | `cmp@0x413622 jne@0x413625 tgt=0x41362b [p1b-ft]` |
| `0x0041364d` | `3` | `AntiCheat.*.GameTrust` | `cmp@0x413541 je@0x413544 tgt=0x413642 [p1]` |
| `0x00413664` | `2` | `AntiCheat.*.BugcheckDetailed` | `cmp@0x413538 je@0x41353b tgt=0x413659 [p1]` |
| `0x00413683` | `12` | `AntiCheat.*.ValidateError` | `cmp@0x41347a je@0x41347d tgt=0x413678 [p1]` |
| `0x0041369a` | `18` | `AntiCheat.*.NetworkProtocol` | `cmp@0x413504 je@0x413507 tgt=0x41368f [p1]` |
| `0x004136b1` | `15` | `AntiCheat.*.DriverInitTime` | `cmp@0x413580 je@0x413583 tgt=0x4136a6 [p1]` |
| `0x004136c8` | `21` | `AntiCheat.*.SandboxEventInfoFile` | `cmp@0x4135bd je@0x4135c0 tgt=0x4136bd [p1]` |
| `0x004136ea` | `10` | `AntiCheat.*.TestValue` | `cmp@0x4135f8 je@0x41361c tgt=0x4136df [p1]` |
| `0x00413701` | `11` | `AntiCheat.*.BadOSVersion` | `cmp@0x413471 je@0x413474 tgt=0x4136f6 [p1]` |
| `0x00413718` | `17` | `AntiCheat.*.GameException` | `cmp@0x4134fb je@0x4134fe tgt=0x41370d [p1]` |
| `0x0041372f` | `14` | `AntiCheat.*.ServiceUpdateFailed` | `cmp@0x413577 je@0x41357a tgt=0x413724 [p1]` |
| `0x00413751` | `20` | `AntiCheat.*.SandboxInfo` | `cmp@0x4135b4 je@0x4135b7 tgt=0x413746 [p1]` |
| `0x00413765` | `6` | `AntiCheat.*.ChunkFailure` | `cmp@0x4134be je@0x4134c1 tgt=0x41375a [p1]` |
| `0x00413779` | `9` | `AntiCheat.*.AbnormalShutdown` | `cmp@0x4135ef je@0x4135f2 tgt=0x41376e [p1]` |
| `0x00413798` | `5` | `AntiCheat.*.IntegrityViolation` | `cmp@0x4134b5 je@0x4134b8 tgt=0x41378d [p1]` |
| `0x004137b7` | `8` | `AntiCheat.*.GameHardError` | `cmp@0x4135e6 je@0x4135e9 tgt=0x4137ac [p1]` |
| `0x004137cb` | `13` | `AntiCheat.*.Undefined` | `cmp@0x413483 jne@0x413486 tgt=0x4137c0 [p1]` |

Resolved: **22/24** producer sites bound to case_id.

## All writes to broker `0x004d4660`

Total writers: **1**

| writer VA | encoding | enclosing fn | event-id | resolved event |
|---|---|---|---:|---|
| `0x0042b692` | `mov [broker], eax (A3 short)` | `0x0042b650` | _unresolved_ | _?_ |

## Caller fanout of each writer-enclosing function

Every caller of a writer function is a more-upstream detection site. Chase these to reach the actual 12-category trigger VAs.

- writer fn `0x0042b650` — **0** direct-E8 callers
  - pointer-table entries holding the fn VA (1): `0x004b19a4` (`.rdata`)
    - inferred table head `0x004b1960`, slot offset `+0x44` (slot index 17)
    - `call [0x004b19a4]` sites (FF 15): 0 → 
    - `mov reg, 0x004b1960` loads: 0 → 

## Reproducibility

```bash
python svc_event_broker_writers.py
```
