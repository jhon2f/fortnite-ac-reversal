# DETECTION → telemetry event — static trigger→event xref

Built by `extract/svc_event_trigger_xref.py` from `EasyAntiCheat_EOS.exe` (1,041,336 bytes, I386, ImageBase 0x400000).

- events resolved: **24**
- producer sites: **24**
- distinct producer fns: **1**
- total callers: **1**

## Per-event producer sites

### `AntiCheat.Warning.AbnormalShutdown`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413779` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Warning.BadOSVersion`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413701` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.Bugcheck`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413636` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.BugcheckDetailed`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413664` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Warning.ChunkFailure`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413765` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Info.DriverInitResult`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413497` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Info.DriverInitTime`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x004136b1` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Info.DriverUnloadDuration`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x0041359d` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.GameApplicationError`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x0041356b` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.GameException`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413718` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.GameHardError`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x004137b7` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Warning.GameTerminationAbnormal`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x004134e6` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.GameTrust`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x0041364d` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.IntegrityViolation`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413798` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.Launch`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x0041360e` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.NetworkProtocol`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x0041369a` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Info.SandboxEventInfoFile`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x004136c8` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Info.SandboxInfo`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413751` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Info.SandboxProcess`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x004135da` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.ServiceUpdateFailed`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x0041372f` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Generic.TestValue`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x004136ea` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.Theia`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413523` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.Undefined`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x004137cb` | movups xmm0, [imm32] | `.text` | `0x00413440` |

### `AntiCheat.Error.ValidateError`

| site VA | kind | section | enclosing fn |
|---|---|---|---|
| `0x00413683` | movups xmm0, [imm32] | `.text` | `0x00413440` |

## Call-graph upstream from every producer function

The producer function is the event-emit dispatcher. A single function typically carries all per-event stubs via a switch on the event-id arg. Direct callers of this dispatcher pass event-ids downward; grand-callers are the detection trigger sites themselves.

### producer `0x00413440` → events: `AbnormalShutdown`, `BadOSVersion`, `Bugcheck`, `BugcheckDetailed`, `ChunkFailure`, `DriverInitResult`, `DriverInitTime`, `DriverUnloadDuration`, `GameApplicationError`, `GameException`, `GameHardError`, `GameTerminationAbnormal`, `GameTrust`, `IntegrityViolation`, `Launch`, `NetworkProtocol`, `SandboxEventInfoFile`, `SandboxInfo`, `SandboxProcess`, `ServiceUpdateFailed`, `TestValue`, `Theia`, `Undefined`, `ValidateError`

- **direct callers** (1): `0x004267a8`

  - `0x004267a8` is inside fn `0x00425570`
    - grand-callers (1): `0x0042b770`

## Caller→known-channel proximity (loose, ±0x80 bytes)

| caller VA | depth | producer fn | event(s) | channel |
|---|---|---|---|---|
| _(no channel proximity hits; widen window or walk deeper upstream)_ |

## Reproducibility

```bash
python svc_event_trigger_xref.py
```
