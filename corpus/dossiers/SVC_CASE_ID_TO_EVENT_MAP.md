# svc.exe — case-id → event name + wrapper callsite arg map

Built by `extract/svc_case_id_to_event.py`. Dispatcher `0x00413440` wrapped by fn `0x00425570`; the dispatcher is called exactly once from inside the wrapper (at `0x004267a8`).

## Case-table (compare-and-jump chain)

| case_id | `cmp eax, imm` je-target | first producer site in case | event |
|---:|---|---|---|
| 11 | `0x004136f6` | `0x004136ea` | `AntiCheat.*.TestValue (~)` |
| 12 | `0x00413678` | `0x00413664` | `AntiCheat.*.BugcheckDetailed (~)` |
| 5 | `0x0041378d` | `0x00413779` | `AntiCheat.*.AbnormalShutdown (~)` |
| 6 | `0x0041375a` | `0x00413751` | `AntiCheat.*.SandboxInfo (~)` |
| 17 | `0x0041370d` | `0x00413701` | `AntiCheat.*.BadOSVersion (~)` |
| 18 | `0x0041368f` | `0x00413683` | `AntiCheat.*.ValidateError (~)` |
| 2 | `0x00413659` | `0x0041364d` | `AntiCheat.*.GameTrust (~)` |
| 3 | `0x00413642` | `0x00413636` | `AntiCheat.*.Bugcheck (~)` |
| 14 | `0x00413724` | `0x00413718` | `AntiCheat.*.GameException (~)` |
| 15 | `0x004136a6` | `0x0041369a` | `AntiCheat.*.NetworkProtocol (~)` |
| 20 | `0x00413746` | `0x0041372f` | `AntiCheat.*.ServiceUpdateFailed (~)` |
| 21 | `0x004136bd` | `0x004136b1` | `AntiCheat.*.DriverInitTime (~)` |
| 8 | `0x004137ac` | `0x00413798` | `AntiCheat.*.IntegrityViolation (~)` |
| 9 | `0x0041376e` | `0x00413751` | `AntiCheat.*.SandboxInfo (~)` |
| 10 | `0x004136df` | `0x004136c8` | `AntiCheat.*.SandboxEventInfoFile (~)` |

## Callers of wrapper fn `0x00425570` (the public entry to the 24-event emit path)

The imm pushed immediately before each call is the event-id argument. Cross-reference against the case-table above to resolve which AntiCheat.* event this detection site emits.

Total callers: **1**

| caller VA | last `push` before call | resolved event (if imm) |
|---|---|---|
| `0x0042b770` | `push dword ptr [0x4d4660]` @ `0x0042b75f` | _non-imm — trace needed_ |

## Reproducibility

```bash
python svc_case_id_to_event.py
```
