# svc `ErrRpt_*` registry-state record

Source: `EasyAntiCheat_EOS.exe` SHA-256
`0BBE6D48F45FC155F1C1D029DF8DE67F221B7329010164EDA2DD06D7978340B9`.
`extract/audit_svc_error_report_state.py` passes **100/100 checks**.

## Loader and root

`0x407A00` opens `HKLM\Software\EasyAntiCheat_EOS`, loads 25 `ErrRpt_*`
values, closes the key, and returns a state record in the caller's local
`+0x4D0` buffer. The caller reserves `0x100` bytes; initialized objects extend
through the byte vector at `+0xF0`.

Registry type numbers are the Win32 values: 2=`REG_EXPAND_SZ`, 3=`REG_BINARY`,
4=`REG_DWORD`, 11=`REG_QWORD`.

## State layout

| Offset | Type / source | Meaning proven by this loader |
|---:|---|---|
| `+0x00` | derived qword | `(current FILETIME - LastInitTime) / 10000` via unsigned 64-bit divide |
| `+0x08` | `LastInitTime` QWORD | raw registry value |
| `+0x10` | `LastInitInfo1` QWORD | raw registry value |
| `+0x18` | `LastInitInfo2` DWORD | raw registry value |
| `+0x20` | `GameCrashInfo12` QWORD | raw registry value |
| `+0x28` | `LastInitProductId` EXPAND_SZ | converted narrow `std::string` |
| `+0x40` | `LastInitSandboxId` EXPAND_SZ | converted narrow `std::string` |
| `+0x58` | `LastInitDeploymentId` EXPAND_SZ | converted narrow `std::string` |
| `+0x70` | `LastInitBuildId` DWORD | raw registry value |
| `+0x74` | `LastUnloadDuration` DWORD | copied through a temporary |
| `+0x78` | DWORD validity flag | set to 1 only for a valid unload-duration read |
| `+0x7C` | `LastProductId` EXPAND_SZ | converted narrow `std::string` |
| `+0x94` | `GameState` DWORD | raw registry value |
| `+0x98` | `GameCrashProductId` DWORD | crash-section gate value |
| `+0x9C` | `GameCrashPID` DWORD | raw registry value |
| `+0xA0` | `GameCrashCreateTime` QWORD | raw registry value |
| `+0xA8` | `GameCrashExitTime` QWORD | raw registry value |
| `+0xB0` | `GameCrashExitStatus` DWORD | raw registry value |
| `+0xB4` | `GameCrashInfo01` DWORD | raw registry value |
| `+0xCC` | `GameCrashInfo07` DWORD | raw registry value |
| `+0xD0` | `GameCrashInfo08` DWORD | raw registry value |
| `+0xD4` | `GameCrashInfo09` DWORD | raw registry value |
| `+0xD8` | `GameCrashInfo10` DWORD | raw registry value |
| `+0xDC` | `GameCrashInfo11` DWORD | raw registry value |
| `+0xE0` | byte validity flag | set when `ServiceState` has expected type/size |
| `+0xE1` | byte validity flag | set when `GameCrashProductId` has expected type/size |
| `+0xE4` | `GameCrashInfo13` BINARY | 12-byte byte-vector object |
| `+0xF0` | `GameCrashInfo14` BINARY | 12-byte byte-vector object |

The loader does not query `GameCrashInfo02..06`; no offsets are invented for
them. `ServiceState`'s DWORD value is not retained—only the valid-shape flag at
`+0xE0` is set.

## Crash-section gate

A failed or wrong-shaped `GameCrashProductId` read jumps to key close and skips
all later crash fields. A valid read sets byte `+0xE1` before loading PID,
times, status, Info01/07..14.

## Composer handoff

`0x425570` passes this state into composer `0x40A9C0`:

| Composer argument | State source |
|---|---|
| arg0 | state `+0x00` elapsed value, capped at `0x05265C00` if the high dword is nonzero or the low dword reaches the cap |
| arg1 | constant zero |
| arg2 / arg3 | state `+0x10` (`LastInitInfo1`) low/high dwords |
| arg4 | state `+0x18` (`LastInitInfo2`) |
| arg5 | output vector at caller local `+0xAC` |

The output-record ABI is separately verified in `SVC_COMPOSER_OUTPUT.md`.

## Boundary

This proves the service's persisted error-report input map. It does not prove
which component writes every value, what each opaque Info field means, that a
field represents a cheat detection, or that any event causes a ban. Writer-side
and server-side semantics remain separate gaps.
