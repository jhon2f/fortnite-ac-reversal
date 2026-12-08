# `eac-service-emu` — service-side emulator skeleton

Companion to [`eac-emu-stub`](../eac-emu-stub) (the agent DLL replacement). That one replaces the client-side scanner; this one stands up the on-host service stack that the agent and game expect to be present.

> **Research-only. Not safe as a trusted service.** The default IPC ACL is `D:(A;;GA;;;WD)` — GENERIC_ALL to Everyone (local) — chosen so an unprivileged test client can connect to the shared memory and named events. If this emulator is installed as a real Windows service running as `LocalSystem` or `NetworkService`, every local user can read, modify, or signal its IPC objects. Tighten the ACL to a service-SID allowlist before running it anywhere outside a clean lab VM. The source comment above `g_sd_everyone` already flags this.

## What it provides

| Surface | Object |
|-|-|
| Windows service | `EasyAntiCheat_EOSSys` |
| Pipe server | `\\.\pipe\EasyAntiCheat_EOS` |
| Shared memory mapping | `Global\EasyAntiCheat_EOSBin` (64 KB) |
| Named event (driver → UM) | `Global\EasyAntiCheat_EOSEventDriver` |
| Named event (service → game) | `Global\EasyAntiCheat_EOSEventGame` |
| Named event (agent → service) | `Global\EasyAntiCheat_EOSEventModule` |
| Registry values | 26× `HKLM\Software\EasyAntiCheat_EOS\ErrRpt_*` (7 `LastInit*` + 5 `GameCrash*` + 14 `GameCrashInfo01..14`) |
| TPM status stubs | `HKLM\SYSTEM\...\EasyAntiCheat_EOS\Attestation\QuoteKey*` |
| CLI subcommands | `install`, `uninstall`, `repair`, `verify-and-install`, `verify-installation`, `qa-factory-reset` |

## What it does not provide

- Driver (`\Device\EasyAntiCheat_EOS` creation requires a kernel driver — see `docs/10_architecture_overview.md`)
- TPM attestation — only stubs the status values; a real TPM quote requires `Microsoft Platform Crypto Provider` + a provisioned AIK
- EventLog subscription — the strings are documented in `docs/62_protocol_recreation.md` Part 5 but not reimplemented here
- Real crypto on the pipe frames — frames are echoed as success
- Chain to EOS backend — see `docs/62_protocol_recreation.md` Part 13

## Build + install

```cmd
rem Build (open "x64 Native Tools Command Prompt for VS")
cl /O2 /DUNICODE /D_UNICODE eac_service_emu.c /Fe:EasyAntiCheat_EOS.exe ^
   /link advapi32.lib kernel32.lib user32.lib

rem Install as Windows service (requires Administrator)
sc create EasyAntiCheat_EOSSys binPath= "C:\path\to\EasyAntiCheat_EOS.exe" start= demand
sc description EasyAntiCheat_EOSSys "Provides security for online multiplayer games."

rem Also register install-time (writes registry baseline)
EasyAntiCheat_EOS.exe install 95e760e6a6a447c28dc50db3e78d060f

rem Start
sc start EasyAntiCheat_EOSSys
```

## Observability

When running, use Process Explorer to verify:
- Service process has handles to all 3 named events
- `Global\EasyAntiCheat_EOSBin` appears in `\BaseNamedObjects\Global`
- `\Device\NamedPipe\EasyAntiCheat_EOS` appears in Named Pipes
- `HKLM\Software\EasyAntiCheat_EOS` contains the 26 `ErrRpt_*` values

To probe the pipe from another process:

```c
HANDLE p = CreateFileW(L"\\\\.\\pipe\\EasyAntiCheat_EOS",
                      GENERIC_READ|GENERIC_WRITE, 0, NULL,
                      OPEN_EXISTING, 0, NULL);
/* Write any frame → service echoes success envelope. */
```

## Known limits

- Shared memory header uses speculative magic (`'EACS'`). Real magic is not byte-verified from current binaries. If you're trying to drive an actual game process against this stub, patch the game side to accept the stub header, or recover the real magic by tracing what `b.dll` ordinal 1 writes into the mapping at runtime. The ord-1 entry point is byte-verified at RVA `0x4FEA3` (init/unpack trampoline — see `eac-emu-stub` README and `b_dll_ordinals.c`), but the magic constant itself lives in what that function stores into the section, not in the static bytes at that RVA.
- Pipe frame format assumes the reconstructed `{len,seq,opcode,flags,body}` layout from doc 05. Real opcodes are not byte-verified.
- `QuoteKeyStatus=1` is accepted locally but server-side TPM attestation will reject without a real quote.

## See also

- `docs/62_protocol_recreation.md` — complete recreation dossier (byte-verified service internals)
- `docs/10_architecture_overview.md` — IOCTL surface for the driver side
- `docs/56_pipe_protocol.md` — pipe frame format
- `../eac-emu-stub/` — client-side agent replacement (ordinals + EOS SDK)
- `../eac-launcher-wrapper/` — launcher wrapper replacement (`a.dll` exports)
