# DriverEntry Native-Bridge Inventory

Driver SHA256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

Evidence: `extract/vmplift_driver_entry_keyhistory.log` and
`extract/vmplift_driver_entry_nativeinit.log`.

## Recovered calls

Seven `call qword ptr [rsp+8]` bridges occur before the first stable loop.
They resolve to **five** internal targets:

| Bridge site | Target | Behavior from static bytes |
|---:|---:|---|
| `0x14049ADC2` | `0x1400CB753` | Jumps to `0x1403E64A7`; VMP subprogram, not a native leaf |
| `0x14046F96E` | `0x1400CB753` | Same VMP subprogram |
| `0x14048DBC2` (call 1) | `0x140013298` | Initializes eight `0x30`-byte records at `0x140329290` |
| `0x14048DBC2` (call 2) | `0x14008EDDD` | Zeroes a 16-byte global and performs a bounded `lock cmpxchg` update |
| `0x14048DBC2` (call 3) | `0x1400B1119` | Initializes a block of scalar/vector globals; returns zero |
| `0x14048DBC2` (call 4) | `0x14021B1B6` | Clears `0x180` bytes and initializes a 32-element vector table |
| `0x1404486FD` | `0x1400CB753` | Same VMP subprogram |

The four ordinary initializers ignore the recovered incoming arguments. The
current emulator executes those four targets. Persistent call-depth tracking now
also executes all three `0x1400CB753` nested-VMP calls; each returns `RAX=0` via
`0x14043AFD9`. See `DRIVERENTRY_NESTED_VM.md`.

## Verification

- Build: `cmake --build extract/tools/VMPLift/build --config Release --target vmp-lift` — success.
- Run: 235 handlers, output `extract/vmplift_driver_entry_nativeinit.log`.
- Native execution is observable through changed arguments at subsequent bridge
  sites, while the protected baseline path through handlers 228–234 remains
  identical to the zero-return run.
- Producer/loop values remain unchanged. Executing these initializers therefore
  does **not** explain or remove the `0x140BFC0CD` self-loop.

## Next boundary

Nested control flow and zero returns are closed. Product-level semantics of the
nested arithmetic operations remain open. The `native_r12_qword=0` field is a
read through restored native `r12`, not a rolling-key observation.
