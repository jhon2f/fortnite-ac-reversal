# Process-notify callback — current controlled evidence

Driver SHA-256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`.

## Identity and ABI

The LiveKD `EX_CALLBACK_ROUTINE_BLOCK` walk identifies process notify at RVA
`0x136B3D` (VA `0x140136B3D`), whose first instruction is
`jmp 0x140491BCA`. WDK `10.0.26100.0/km/ntddk.h:11235-11239` verifies:

```cpp
void callback(PEPROCESS Process, HANDLE ProcessId,
              PPS_CREATE_NOTIFY_INFO CreateInfo);
```

`CreateInfo == nullptr` denotes exit. WDK lines 11196-11212 place
`ParentProcessId`, `ImageFileName`, and `CommandLine` at `+0x10`, `+0x30`, and
`+0x38` on x64.

## Controlled execution

```bash
python extract/probe_process_notify.py
```

Result: **35/35 PASS**.

| Case | Outer steps | Classified / unknown ops | Native-argument reads | Final RAX |
|---|---:|---:|---|---:|
| Exit, PID `0x1234`, null CreateInfo | 69 | 101 / 0 | none | 0 |
| Create, same PID plus valid CreateInfo | 69 | 100 / 0 | qword at `CreateInfo+0x10` | 0 |

Both paths pass PID `0x1234` to unresolved computed bridge
`0x88FE3A782CACB724`. Only create reads parent PID `0x777` at native reader
`0x142AAD530` and passes it to native helpers `0x14001C8BB` and
`0x14001D9F6`. No native-argument writes occur.

## Nested helpers

Create-only helper `0x140104F26` runs at outer site `0x1404741CE`:

- adds 17 classified operations;
- writes frame-anchor global `0x140377D18` from `0x1422B2A67`;
- returns the captured synthetic frame address `0x7FFFFAE0`;
- resumes the outer callback.

Common late helper `0x1401328C2` runs on both create and exit:

- adds 17 classified operations;
- writes `0x140377D18` from `0x1426BEC2B`;
- returns RAX=0 at `0x140417A2E`;
- receives create-dependent args `(salt=0x06FADFE486935E19, output=stack)` on
  create versus `(0,0)` on exit.

Exit-only helper `0x14018A71C` runs at outer site `0x1403FDCF7`:

- adds 21 classified operations;
- writes `0x140377D18` from `0x14226B903`;
- returns RAX=0 at `0x140437A36`;
- does not run on create.

Second exit-only helper `0x14017232B` runs at outer site `0x140405E97`:

- adds 11 classified operations;
- writes `0x140377D18` from `0x14229E78A`;
- returns the captured synthetic frame address `0x7FFFFAC0` at `0x140456519`;
- does not run on create.

All four helpers preserve the 69-step outer path. Synthetic frame values are
controlled-state evidence, not live kernel addresses.

## Field-use boundary

For this bounded path, `Process` is not dereferenced and `ImageFileName`,
`CommandLine`, `CreatingThreadId`, `FileObject`, and `CreationStatus` are not
read. The valid fixture includes all fields, so this is a real field-use
differential rather than missing-pointer avoidance. Other live branches and
unresolved bridges may consume them.

## Legacy-label correction

`0x14006787C`, `0x140067F68`, and `0x1400684C6` are not valid callback entry
identities. The first two are mid-instruction; the third is inside a
four-argument PDATA function and is incompatible with the three-argument image
ABI. Older claims based on those entries remain retracted.

## Boundary

The ProcessId lookup bridge and other non-image targets remain unresolved and
use explicit zero-return models. No reporting, blocking, blacklist, or ban
verdict follows from this controlled execution.
