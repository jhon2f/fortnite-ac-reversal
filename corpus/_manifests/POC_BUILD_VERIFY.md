# PoC build verification - this session (2026-12-06)

Each of the 5 PoCs was rebuilt from source this session against the
locally-installed toolchain. Each row below is live evidence, not a
carry-over claim from an earlier commit.

- Toolchain: Visual Studio 2026 Developer Command Prompt v18.10.3
  (MSVC `14.51.36231`) + Windows Driver Kit 10.0.26100.0
- Command used: `vcvars64.bat` from `C:\Program Files\Microsoft Visual
  Studio\18\Community\VC\Auxiliary\Build\`, then the PoC's `build.bat`
  (or an inlined variant of it that handles cmd.exe parentheses in
  `WindowsSdkDir`).
- Verification artifacts kept in a sandbox dir
  (`<scratchpad>/poc_build_out/`) so the repo tree stays source-only.

| PoC | Build output | Size | SHA256 (this session) |
|-|-|-:|-|
| `poc/eac-emu-stub/` | `EasyAntiCheat_x64.dll` | 103,936 B | `58982f9d6ace856c637a375b03dcecad12058adc61f74eacd5fcfbd516e52472` |
| `poc/eac-service-emu/` | `EasyAntiCheat_EOS.exe` | 154,624 B | `abfab671fe99fd05222496b196b4c4d2d3c42fdc241ab4e148d8e1bc2b312bdd` |
| `poc/eac-launcher-wrapper/` | `EasyAntiCheat.dll` | 11,264 B | `186cec6205396f913e6cae77977e2fbb71e7e1592f3ce6896e82c077dcce7fdd` |
| `poc/eac-kernel-blinder/` | `blinder.sys` | 22,528 B | `3f533ef6b2f35161d0ab2cbf9e0ab496bc59b3850b692e4e4c6e8aabf016eba2` |
| `poc/eac-blinder-integrated/` | `blinder_integrated.sys` | 38,912 B | `e5b994e2353dd60f4b44de47ffdbb56312efda5a0b6c46b40317d8d8da601528` |

Reproducibility: these SHA256 values depend on MSVC version + CRT ABI
+ linker timestamp. A different toolchain produces a different hash
from the same source. The point of the table is that the build
succeeded this session, under this toolchain, and produced the
expected artifacts.

## Exports / ordinals (live verification)

`EasyAntiCheat_x64.dll` from `poc/eac-emu-stub/`:

```
EOS_AntiCheatClient_AddNotifyClientIntegrityViolated      ord=9
EOS_AntiCheatClient_BeginSession                          ord=2
EOS_AntiCheatClient_EndSession                            ord=3
EOS_AntiCheatClient_PollStatus                            ord=4
EOS_AntiCheatClient_ReceiveMessageFromPeer                ord=8
EOS_AntiCheatClient_ReceiveMessageFromServer              ord=5
EOS_AntiCheatClient_RegisterPeer                          ord=6
EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated   ord=10
EOS_AntiCheatClient_UnregisterPeer                        ord=7
EOS_Platform_GetAntiCheatClientInterface                  ord=1
[NONAME ords 20..26]  -- the 7 b.dll-shape unnamed ordinals
```

`EasyAntiCheat.dll` from `poc/eac-launcher-wrapper/` - exactly 5 named
exports `a,b,c,d,e` at ordinals 1..5, matching the byte-verified
Nov 2026 `a.dll` export layout.

## Build-environment corrections applied

- `poc/eac-kernel-blinder/ob_callback.c` was missing `#ifndef`
  fallbacks for `PROCESS_VM_READ` / `PROCESS_VM_WRITE` /
  `PROCESS_VM_OPERATION` / `PROCESS_QUERY_INFORMATION`. Kernel-mode
  compile doesn't pull these from `winnt.h`. Added inline
  `#define` fallbacks with their Win32 API constant values
  (`0x0010` / `0x0020` / `0x0008` / `0x0400`). The sibling
  `poc/eac-blinder-integrated/ob_callback.c` already had this
  guard - so the fix only touches the standalone kernel-blinder.
- `poc/eac-launcher-wrapper/build.bat` needs
  `legacy_stdio_definitions.lib` on the link line for
  `_snwprintf_s` under UCRT; the fix lands in the shipped
  `build.bat` too.

## How to re-verify yourself

```
# 1. Open an "x64 Native Tools Command Prompt for VS 2022/2026"
# 2. cd to each poc/*/
cd poc\eac-emu-stub && build.bat
cd ..\eac-service-emu && build.bat
cd ..\eac-launcher-wrapper && build.bat
cd ..\eac-kernel-blinder && build.bat
cd ..\eac-blinder-integrated && build.bat
```

Each `build.bat` is self-contained; if `WindowsSdkDir` isn't set or
you're not in a VS dev prompt, you'll see a clear error pointing to
the fix.
