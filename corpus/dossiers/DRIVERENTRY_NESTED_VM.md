# DriverEntry Nested-VM Bridge Trace

Driver SHA256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

## Result

VMPLift now preserves native call depth across protected handler boundaries.
All three calls to `0x1400CB753` execute the nested VMP subprogram, return via
`0x14043AFD9`, produce `RAX=0`, and resume the original outer chain.

Evidence: `extract/vmplift_driver_entry_nested_ret.log`.

| Call site | Nested exit | Native return |
|---:|---:|---:|
| `0x14049ADC2` | `0x14043AFD9` | `0` |
| `0x14046F96E` | `0x14043AFD9` | `0` |
| `0x1404486FD` | `0x14043AFD9` | `0` |

## Recovered nested path

All three calls use the same handler sequence:

```text
0x1400CB753  -> 0x1403E64A7   ; native jump into VMP entry
0x1403E64A7  -> 0x1401F60B3   ; enter helper 0x14038D2B0
0x1401F60B3  -> 0x14038EFB6   ; context/frame transfer
0x14038EFB6  -> 0x1403A54D8
0x1403A54D8  -> 0x1400C5C50
0x1400C5C50  -> 0x14041C88E
0x14041C88E  -> 0x141820AC3
0x141820AC3  -> 0x1403DAC27
0x1403DAC27  -> 0x1401BE316
0x1401BE316  -> 0x14038EFB6
0x14038EFB6  -> 0x14048FA79
0x14048FA79  -> 0x142971FB4
0x142971FB4  -> 0x14043AFC9
0x14043AFC9  -> caller chain   ; restore helper 0x14038D3D8, then ret
```

The first call resumes the original chain at `0x142AE1B1C`. The same nested
path is observed at the other two callsites.

## Observable side effects

Nested-only write logging (`extract/vmplift_driver_entry_nested_writes.log`)
shows that the helper is not side-effect-free. Let `base = 0x140003DC3` (the
value recovered from `r12+0xB8`) and `frame = *(r12+0xA0)`:

```c
*(uint64_t *)(frame - 8) = 0xEACB140;
*(uint64_t *)(base + 0x373F55) = frame - 8;       // VA 0x140377D18

if (*(uint8_t *)(base + 0x327FCD) == 0) {          // VA 0x14032BD90
    *(uint8_t *)(base + 0x327FCD) = 1;
    *(uint64_t *)(base + 0x327FC5) = 0x3CD3912D58AB3D5C; // VA 0x14032BD88
}
if (*(uint8_t *)(base + 0x327FCE) != 1)            // VA 0x14032BD91
    *(uint8_t *)(base + 0x327FCE) = 1;
```

The first call performs all four global updates. Calls two and three update only
`0x140377D18`, consistent with the two initialized flag bytes suppressing the
remaining writes. The captured frame value `0x7FFFF960` is synthetic and is not
claimed as a live-machine address.

## Consumer trace

Static PDATA scanning found no direct RIP-relative reads of the flag/constant
addresses outside this helper. The only direct references to `0x140377D18` are
writes at `0x1401043DD` and `0x140385199`, both storing another stack-frame
address after writing an `0x0EAC....` marker. This supports a frame-anchor role,
but does not identify a higher-level record type.

Dynamic read watchpoints (`extract/vmplift_driver_entry_globalreads.log`) show:

- `0x14032BD90` read at `0x1400C5C99` during each nested call.
- `0x14032BD91` read at `0x1400C5CC5` during each nested call.
- `0x14032BD88` read at `0x1400C5D4E` during calls two and three.
- No read of any watched address is observed after the nested calls before the
  outer stable loop.

This is a bounded negative for the traced path, not proof that no other driver
path consumes the globals.

## Verification and boundary

- Build: `cmake --build extract/tools/VMPLift/build --config Release --target vmp-lift` — success.
- Run: 500 outer handlers; all three nested enters have matching exits.
- The pre-existing DriverEntry `0x140BFC0CD` loop and its controlling values
  remain unchanged. Nested-VM omission is therefore not the loop's cause.
- This closes the control-flow/return gap for the bridge. It does not assign a
  product-level name to the helper or claim full C-level recovery of every
  nested arithmetic operation.
