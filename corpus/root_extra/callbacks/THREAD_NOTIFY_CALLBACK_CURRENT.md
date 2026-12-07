# Thread-notify callback — current controlled evidence

Driver SHA-256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`.

## Identity and ABI

The LiveKD callback walk identifies thread notify at RVA `0x137315`
(VA `0x140137315`), whose first instruction is `jmp 0x140444F37`.
WDK `10.0.26100.0/km/ntddk.h:11269-11273` verifies:

```cpp
void callback(HANDLE ProcessId, HANDLE ThreadId, BOOLEAN Create);
```

## Controlled execution

```bash
python extract/probe_thread_notify.py
```

Result: **74/74 PASS**. Every case completes 37 outer VM steps with zero
unknown operations and no argument-memory reads or writes.

| Case | PID | TID | Create | Classified ops |
|---|---:|---:|---:|---:|
| User create | `0x1234` | `0x5678` | 1 | 71 |
| User exit | `0x1234` | `0x5678` | 0 | 78 |
| Kernel-model create | 0 | `0x5678` | 1 | 71 |
| Kernel-model exit | 0 | `0x5678` | 0 | 78 |
| Alternate-TID create | `0x1234` | `0x9ABC` | 1 | 71 |

`Create` still selects the outer path: exit adds seven operations, including a
second call to shared computed bridge `0xEB4B40642F325FD7`. PID zero does not
change the bounded target shape.

## Protected helper `0x140190570`

The outer callback calls the helper with
`(0, ThreadId, 0x72716FCF93FD5DCB, Create)`. VMPLift now executes this helper
as a nested protected call while preserving the caller's VM/resolver state,
instead of replacing it with an immediate zero-return model.

For all five cases:

- nested entry: `0x140430FF4` -> `0x140190570` -> `0x140479F0C`;
- nested path: 23 additional classified operations, zero unknown;
- nested return: `0x140444F36`, RAX=`0`;
- outer callback resumes and retains its original 37 VIP steps;
- one nested image write updates frame-anchor global `0x140377D18` from writer
  `0x1426B2D4D` (the captured value is synthetic stack state).

Create, exit, PID-zero, and alternate-TID cases have the same helper return and
bounded nested shape. This closes the helper control-flow/return gap; it does
not assign a product-level record meaning to the helper.

## Other scalar dataflow

- PID reaches unresolved process bridge `0x88FE3A782CACB724` from handler
  `0x1404809C7`, paired with a stack output pointer.
- TID reaches unresolved thread bridge `0x2ED822D5D1CF330C` from handler
  `0x14046F842`, paired with a different stack output pointer.
- The alternate-TID case confirms both helper and unresolved-bridge arguments
  are input-derived rather than fixed constants.

## Boundary

The protected helper now executes, but the process/thread lookup bridges still
use the explicit zero-return model. Remote-thread classification, report
emission, blocking, and ban behavior remain unproven. The nested image write is
synthetic controlled state, not a live detection record.
