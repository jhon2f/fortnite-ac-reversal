# svc event-variant producer chain

Source: `EasyAntiCheat_EOS.exe` SHA-256
`0BBE6D48F45FC155F1C1D029DF8DE67F221B7329010164EDA2DD06D7978340B9`.
`extract/audit_svc_event_variant_chain.py` passes **28/28 checks**.

## Record layout

Each local record is `0x34` bytes:

| Offset | Content |
|---:|---|
| `+0x00` | first `std::string`, size `0x18` |
| `+0x18` | second `std::string`, size `0x18` |
| `+0x30` | trailing DWORD |

Eleven records occupy `0x120..0x328` inclusive. `0x35C` is the one-past-last
sentinel object, not a 12th copied event. It contains inline `LastBuildId`,
which confirms string storage and the sentinel boundary.

## Verified producer chain

```text
11 local records at 0x120..0x328
  -> vector[0x64]       at 0x426779 (count 0xB)
  -> vector[0xD0]       at 0x4267FB
  -> vector[0x74]       at 0x427447
  -> variant[0xB8]      at 0x4273EE via std::string copy 0x402B50
  -> 0x413440           at 0x4267A8
```

Dispatcher arguments are `arg0 = &variant[0xB8]` and
`arg1 = &iterator[0x94]`. It follows the iterator to the first `std::string`
and compares its first four bytes as the numeric event ID. The complete mapping
for those IDs is in `SVC_EVENT_ID_MAP_CURRENT.md`.

## Boundary

This is a local producer/copy chain, not an IOCTL receive path or a recovered
hash decoder. It explains how event variants reach the dispatcher but does not
assign meanings to every source field or prove that all producer paths share
this shape. ServiceMain/control-handler evidence is in
`extract/svc_service_event_path.json`.
