# Host kick linkage — static and live-capture surface

**Date:** 2026-12-05  
**Result:** no host-function mapping recovered. Static packed-image and live-read
boundaries are now measured instead of inferred.

## Current on-disk Fortnite image

`C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping.exe`

- Size: 505,088,672 bytes.
- SHA-256: `451F6188B6027544D38CA5D8C580EA83719EE8E6D93E463CF5CBF0D5E1428AD9`.
- Image base: `0x140000000`; entry-point RVA: `0`.
- Import and delay-import directory sizes: both zero.
- Four sections, all with empty names. Current characteristics are three
  read/write sections (`0xC0000000`) and one read/execute section
  (`0x60000000`), not four RWX sections.

ASCII and UTF-16LE searches found zero occurrences of:

```text
PartyKickPlayerCheating  Core.PlayerKicked  PlayerKicked  KickReason
ClientWasKicked          PartyKick          PlayerCheating
KickPlayer               Cheating           Core.Player
```

This confirms that direct static string-to-code xrefs are unavailable in this
packed image. It does not prove that the running unpacked process lacks these
strings.

## Other Fortnite binaries

A read-only scan covered 66 EXE/DLL files under Fortnite's `Binaries\Win64`
(607,175,488 bytes total). The only searched hit was UTF-16LE `KickReason` in the
current EOSSDK, at VA `0x181BC70B8`, SHA-256
`35D960292E1C4D379D744913EF19169ACA3BF479683FB104CFCD270079635B60`.

For that EOSSDK string:

- Zero direct RIP-relative `lea` references were found by the existing Capstone
  scanner.
- Zero absolute 64-bit VA and zero 32-bit RVA references exist in the file.
- `KickReason` occurs once as a string.

These are bounded direct-reference checks, not proof against every computed or
runtime reference. They provide no join to `PartyKickPlayerCheating` or
`Core.PlayerKicked`.

## Live capture result

Fortnite was running and `OpenProcess(PROCESS_QUERY_INFORMATION|PROCESS_VM_READ)`
returned a handle. Subsequent operations established:

1. `K32EnumProcessModulesEx` fails with **Win32 5** and returns zero required
   bytes, including with a fixed 8,192-byte buffer.
2. `VirtualQueryEx` can enumerate the address space.
3. Across committed allocation-base regions, **8,964/8,964**
   `ReadProcessMemory` attempts fail with **Win32 5**. No MZ/PE header was read.
4. No runtime image or host-kick mapping was produced.

The existing `META2_dump.py` previously converted the first module-enumeration
failure into the misleading `Fortnite module not visible in own PID` message. It
now reports `K32EnumProcessModulesEx sizing failed, winerr=5`; this corrected
failure path was rerun and verified. No injection, process write, debugger
attach, or driver/service change was performed.

## Boundary

The client kick event remains documented by decrypted telemetry. Recovering its
host function now requires a readable unpacked process capture or another
same-epoch runtime artifact. Repeating static string scans or the same denied
read path is not useful. See `BAN_KICK_CLIENT_VISIBLE_MAP.md` for what the kick
record does and does not establish.
