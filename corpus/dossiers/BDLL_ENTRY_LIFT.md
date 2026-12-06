# bdll Entry Point Lift

**Date:** 2026-12-05
**Target:** `EasyAntiCheat_EOS.dll` (in-process scanner agent)

## Result

- Entry point: `0x18000A9EE`
- VMPLift produced a clean 2-operation path with zero unknowns.
- Output: `extract/vmplift_bdll_entry/devirt.vasm`.

## Recovered behavior

The entry path reaches `0x180001000` and emits an `xor` operation, consistent with the known broken DllMain:

```asm
xor eax, eax
ret
```

## Significance

- Confirms the toolchain handles the in-process scanner image as well as the driver and a.dll.
- Confirms bdll cannot be initialized via ordinary `LoadLibrary`; it must be manual-mapped by the EAC service.
- The real agent initialization is driven by EOS SDK lifecycle calls, not by the PE entry point.

## Note

This is the PE entry point only. It is not the scanner's main worker path. The worker threads are created later by the runtime agent after `EOS_AntiCheatClient_BeginSession`.
