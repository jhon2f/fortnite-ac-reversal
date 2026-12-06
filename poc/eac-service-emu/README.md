# `eac-service-emu` — service-side emulator skeleton

**Last audit:** 2026-12-05. Byte-verified against installed-Fortnite-on-reference-host corpus (cycles 1-3). Service-side emulation is interoperability research per DMCA §1201(f) and EU Directive 2009/24/EC Articles 5(3)/6 — not a bypass. Pipe-frame and shared-memory internals remain reconstructed from doc 15 and have **not** been live-byte-verified against the driver's IPC side (that side is the arbitrate IOCTL, not the pipe; see corrections below).

Companion to [`eac-emu-stub`](../eac-emu-stub) (the agent DLL replacement). That one stands in for the client-side `bdll` / usermode-stub scanner surface; this one stands up the on-host service stack that the agent and game expect to be present.

## What it provides

| Surface | Object | Status |
|-|-|-|
| Windows service | `EasyAntiCheat_EOS` (WIN32_OWN_PROCESS, 32-bit / WOW64 image, DEMAND_START, LocalSystem, PROTECTION_LEVEL=NONE, SERVICE_SID_TYPE=NONE) | live-verified cycle 3 |
| Pipe server | `\\.\pipe\EasyAntiCheat_EOS` | reconstructed (doc 15), not live-byte-verified |
| Shared memory mapping | `Global\EasyAntiCheat_EOSBin` (speculative 64 KB) | reconstructed, not live-byte-verified |
| Named event (driver → UM) | `Global\EasyAntiCheat_EOSEventDriver` | reconstructed |
| Named event (service → game) | `Global\EasyAntiCheat_EOSEventGame` | reconstructed |
| Named event (agent → service) | `Global\EasyAntiCheat_EOSEventModule` | reconstructed |
| Registry persistence | `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS\ErrRpt_*` (`ErrRpt_LastInitInfo1` = last driver kernel VA; `ErrRpt_LastInitInfo2` = loaded image size) | live-verified cycle 3 |
| TPM status stubs | `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS\Attestation\QuoteKeyStatus` (`0x2` = AIK provisioned) · `QuoteKeyStatusCode` (`0x0` = TPM_RC_SUCCESS) | live-verified cycle 3 |
| CLI subcommands | `install`, `uninstall`, `repair`, `verify-and-install`, `verify-installation`, `qa-factory-reset` | [unverified against current corpus — carried from doc 15] |

Note: the **kernel driver** service (`EasyAntiCheat_EOSSys` or similar) does not exist in the registry at rest on a clean reference host — the `.sys` is loaded transiently via `NtLoadDriver` at game launch and torn down afterward. Only the user-mode service above is persistent.

## What it does not provide

- Driver (`\Device\EasyAntiCheat_EOS` creation requires a kernel driver — see `docs/02-kernel-driver.md`)
- TPM attestation — only stubs the status values; a real TPM quote requires `Microsoft Platform Crypto Provider` + a provisioned AIK
- EventLog subscription — the strings are documented in `docs/15-protocol-recreation.md` Part 5 but not reimplemented here
- Real crypto on the pipe frames — frames are echoed as success
- Chain to EOS backend — see `docs/15-protocol-recreation.md` Part 13

## Build + install

Build with the x86 toolchain to match the live service image (cycle 3 live-verified: `IMAGE_FILE_MACHINE` = `0x14C`, WOW64).

```cmd
rem Build (open "x86 Native Tools Command Prompt for VS" to match live WOW64 image)
cl /O2 /DUNICODE /D_UNICODE eac_service_emu.c /Fe:EasyAntiCheat_EOS.exe ^
   /link advapi32.lib kernel32.lib user32.lib

rem Install as Windows service (requires Administrator)
sc create EasyAntiCheat_EOS binPath= "%USERPROFILE%\path\to\EasyAntiCheat_EOS.exe" start= demand
sc description EasyAntiCheat_EOS "Provides security for online multiplayer games."

rem Also register install-time (writes registry baseline under WOW6432Node)
EasyAntiCheat_EOS.exe install 95e760e6a6a447c28dc50db3e78d060f

rem Start
sc start EasyAntiCheat_EOS
```

The live service additionally carries a non-default SCM SDDL ACE `(A;;RPWPRC;;;WD)` granting `Everyone` `SERVICE_START | SERVICE_STOP | READ_CONTROL`, which is why the Epic Launcher starts it without a UAC prompt. This stub does not apply that ACE; a defensive-research harness should leave the default SCM ACL in place (matching the live service is unnecessary for black-box pipe/event observation).

## Observability

When running, use Process Explorer / WinObj to verify:
- Service process has handles to all 3 named events
- `Global\EasyAntiCheat_EOSBin` appears in `\BaseNamedObjects\Global`
- `\Device\NamedPipe\EasyAntiCheat_EOS` appears in Named Pipes
- `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS` contains the `ErrRpt_*` values (live set includes `ErrRpt_LastInitInfo1` / `LastInitInfo2`; the full key-count is reconstructed, not corpus-verified)
- `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS\Attestation\QuoteKeyStatus` = `0x2`, `QuoteKeyStatusCode` = `0x0`

To probe the pipe from another process:

```c
HANDLE p = CreateFileW(L"\\\\.\\pipe\\EasyAntiCheat_EOS",
                      GENERIC_READ|GENERIC_WRITE, 0, NULL,
                      OPEN_EXISTING, 0, NULL);
/* Write any frame → service echoes success envelope. */
```

## Known limits

- Shared memory header uses speculative magic (`'EACS'`). Real magic is not byte-verified from current binaries. If you're driving an actual game process against this stub, patch the game side to accept the stub header, or recover the real magic by tracing what `bdll` writes into the mapping at runtime. Note that `bdll` is loaded unsigned from service ciphertext at runtime (cycle 2 META10 byte-verified), so static-disasm RVAs cited in prior community notes for its "ordinal 1" entry point are [unverified against current corpus — carried over from prior community notes].
- Pipe frame format assumes the reconstructed `{len,seq,opcode,flags,body}` layout from doc 05. Real opcodes are not byte-verified. The driver-side IPC that this pipe speculatively mirrors is in fact an IOCTL channel (`0x22E043`, `METHOD_NEITHER`, 40-byte record as both input and output; live-verified cycle 1 G010) — the pipe may be a parallel service↔agent surface, not a mirror of the kernel arbitrate channel. Treat the two surfaces independently.
- `QuoteKeyStatus=0x2` with `QuoteKeyStatusCode=0x0` matches the live registry (cycle 3), but server-side TPM attestation will reject without a real quote produced by `Microsoft Platform Crypto Provider` against a provisioned AIK.
- No part of this stub executes the usermode `Nt*VirtualMemory` hook surface the real agent installs (8 trampolines dispatching the arbitrate IOCTL; see `eac-emu-stub` for that side).

## See also

- `docs/15-protocol-recreation.md` — complete recreation dossier (byte-verified service internals)
- `docs/02-kernel-driver.md` — IOCTL surface for the driver side
- `docs/05-pipe-protocol.md` — pipe frame format
- `../eac-emu-stub/` — client-side agent replacement (ordinals + EOS SDK)
- `../eac-launcher-wrapper/` — launcher wrapper replacement (`a.dll` exports)
