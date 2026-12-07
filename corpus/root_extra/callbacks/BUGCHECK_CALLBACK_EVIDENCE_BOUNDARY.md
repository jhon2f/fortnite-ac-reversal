# Bugcheck-reason callback evidence boundary

Driver SHA-256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`.

## Verdict

Both old callback entry identities are rejected. Reason=1 flush and Reason=2
secondary-dump scrubbing are not recovered by the current evidence. Live
registration was not reacquired, so no anti-dump behavior is asserted.

## Static audit

```bash
python extract/audit_bugcheck_callbacks.py
```

Result: **18/18 PASS**. WDK `10.0.26100.0/km/wdm.h:24126-24187` verifies:

- `KbCallbackReserved1 == 1` and `KbCallbackSecondaryDumpData == 2`.
- Callback ABI: `(Reason, Record, ReasonSpecificData, ReasonSpecificDataLength)`.
- `KBUGCHECK_REASON_CALLBACK_RECORD` and `KBUGCHECK_SECONDARY_DUMP_DATA`
  are each `0x30` bytes on x64.

| Old label | Byte evidence | ABI verdict |
|---|---|---|
| `0x140058B45` | Inside `movabs rax,0x18B6616578A3C755` at `0x140058B3E`, within PDATA `0x140058607..0x1400593EE`; direct decode fails | Not an entry. The containing function copies RCX to R10 and dereferences `+0x1024/+0x1030`, incompatible with the small `Reason` enum |
| `0x1400A1120` | Inside `lea rsi,[r8+0x63DEF]` at `0x1400A111B`; no PDATA parent; direct decode fails | Unnamed handler fragment, not a proven callback entry |

The old disassembly began in immediate operands and cannot support flush or
secondary-dump scrub claims. Recovering those behaviors requires a genuine
bugcheck registration record/caller or same-epoch callback capture.
