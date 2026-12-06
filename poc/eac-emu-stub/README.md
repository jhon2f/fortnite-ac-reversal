# eac-emu-stub — EAC client-side emulation PoC

**Last audit:** 2026-12-05. Byte-verified against installed-Fortnite-on-reference-host corpus (cycles 1-3). Current target: Fortnite shipping build with EAC-EOS driver `TimeDateStamp` 0x6AFBE7DD (2026-11-20 20:06:21 UTC) and `FortniteClient-Win64-Shipping_EAC_EOS.exe` signed 2026-11-26.

Single-source stub replacement for the classic `EasyAntiCheat_x64.dll` integration surface. Satisfies a game's EAC integration contract without running anti-cheat checks. Note: current Fortnite ships the EOS variant (`EasyAntiCheat_EOS.sys` + EOS SDK), so the classic `_x64.dll` filename is a legacy integration target — see `../../docs/13-eac-emulation.md` for how the classic vs. EOS contracts differ.

**Full context + architecture + limits:** [`../../docs/13-eac-emulation.md`](../../docs/13-eac-emulation.md).

---

## Files

| File | Purpose |
|-|-|
| [`eac_emu_stub.c`](eac_emu_stub.c) | The stub itself. ~200 lines of C. Implements the public EOS AntiCheat Client interface + classic EAC client exports. All functions return success. |
| [`eac_emu_stub.def`](eac_emu_stub.def) | Module definition — exports with placeholder ordinals. Replace classic-EAC ordinals with ones lifted from your target build's real `EasyAntiCheat_x64.dll`. |
| [`b_dll_ordinals.c`](b_dll_ordinals.c) | Ordinal-only stub matching the current-generation Fortnite EAC agent `b.dll` export table (5 unnamed ordinals at RVAs recorded from a local reverse of the shipping agent; agent is loaded by the usermode service from ciphertext at runtime — per cycle 2 toolchain fingerprint, b.dll ships unsigned and section-name-stripped). Build standalone to produce a `b.dll` replacement. |
| [`b_dll_ordinals.def`](b_dll_ordinals.def) | `.def` for the ordinal-only stub — produces a DLL with 5 `NONAME` exports matching the real agent's export table layout. |
| [`build.bat`](build.bat) | MSVC build script. |

## Companion PoCs

The stub in this directory replaces the client-side EOS SDK DLL. For complete on-host emulation:

- [`../eac-service-emu/`](../eac-service-emu/) — service emulator for the user-mode `EasyAntiCheat_EOS` service (WIN32_OWN_PROCESS, 32-bit WOW64, DEMAND_START, LocalSystem; non-PPL; SCM SDDL grants Everyone `SERVICE_START|SERVICE_STOP|READ_CONTROL` — explains Epic Launcher's no-UAC start). Driver service `EasyAntiCheat_EOSSys` is **not** registered at rest — it's loaded transiently via `NtLoadDriver` at game launch, per cycle 3 live state. Pipe server, named events, shared memory, and `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS` `ErrRpt_*` registry surface (byte-confirmed anchors: `ErrRpt_LastInitInfo1` = last driver kernel VA, `ErrRpt_LastInitInfo2` = loaded image size, `Attestation\QuoteKeyStatus`, `QuoteKeyStatusCode`; total-key count carried from community notes, not independently byte-enumerated).
- [`../eac-launcher-wrapper/`](../eac-launcher-wrapper/) — replacement for `a.dll` (launcher wrapper) with 5 named exports `a,b,c,d,e`. Per cycle 2 toolchain fingerprint, the real `a.dll` is post-stripped (null RSDS GUID, section names stripped) and the launcher PE itself shows a 20d 18h signing delay vs. its PE `TimeDateStamp` — anomaly flagged.

All three PoCs together recreate the on-host stack. Server-side gate (Epic + EAC backend) still rejects — see [`../../docs/15-protocol-recreation.md`](../../docs/15-protocol-recreation.md) for the hard limit.

---

## Build

### Requirements

- Windows + Visual Studio (or VS Build Tools) 2019 or newer.
- Open a **Developer Command Prompt for VS** so `cl.exe`, `link.exe`, `dumpbin.exe` are on `PATH`.

### Run

```bat
cd poc\eac-emu-stub
build.bat
```

Output: `EasyAntiCheat_x64.dll` in the same directory.

### Manual build (if you don't want the batch file)

```bat
cl /nologo /LD /O2 /W3 /DWIN32_LEAN_AND_MEAN ^
   eac_emu_stub.c ^
   /Fe:EasyAntiCheat_x64.dll ^
   /link /DEF:eac_emu_stub.def
```

Verify exports:

```bat
dumpbin /exports EasyAntiCheat_x64.dll
```

---

## Install

**Research / modding / private-server use only.** Does not enable playing on Epic's live Fortnite servers.

1. Back up the real DLL:
   ```
   cd FortniteGame\Binaries\Win64\EasyAntiCheat
   ren EasyAntiCheat_x64.dll EasyAntiCheat_x64.dll.bak
   ```
2. Copy the stub in:
   ```
   copy <path>\poc\eac-emu-stub\EasyAntiCheat_x64.dll .
   ```
3. Launch via `FortniteClient-Win64-Shipping.exe` **directly**, **not** `FortniteClient-Win64-Shipping_EAC_EOS.exe` (the latter is the EAC-wrapped launcher; its byte-verified SHA256 is `ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b`, signed 2026-11-26).

---

## Customizing for a target build

Per-build ordinal matching:

1. Open the real `EasyAntiCheat_x64.dll` for your target Fortnite build in CFF Explorer.
2. Dump its export table (sorted by ordinal).
3. Open the target Fortnite's `FortniteClient-Win64-Shipping.exe`'s IAT.
4. Find the imports from `EasyAntiCheat_x64.dll` — positional with the exports above.
5. Update [`eac_emu_stub.def`](eac_emu_stub.def) ordinals to match.
6. If the game uses functions not in this stub, add thin wrappers to [`eac_emu_stub.c`](eac_emu_stub.c) returning success.
7. Rebuild.

---

## Known limits (short version — long version in the doc)

- Current-build Fortnite (shipping cert: "Epic Games Inc.", THP `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`, serial `098C9339B51A60B6D52F36B70B5FAAA7`, NotBefore 2026-02-02, NotAfter 2029-02-01; chain terminates at DigiCert Trusted Root G4; one HSM-backed EV CS key signs all 6 Epic PEs) performs integrity verification on the EAC init callback before dispatching to the agent. A stub can't satisfy that verification, so `FortniteClient-Win64-Shipping_EAC_EOS.exe` exits at startup. The exact algorithm used by this build is not re-derived in the current corpus — the previously circulated "Ed25519 on init callback" phrasing is [unverified against current corpus — carried over from prior community notes].
- Any live-server session is rejected regardless because Epic's backend verifies session signatures the stub can't produce.
- The kernel driver still loads if the EAC service triggers it (via transient `NtLoadDriver` at launch — not registered at rest). This stub operates at the DLL layer only. The driver is a minifilter registered at `FLT_REGISTRATION` VA 0x140311e00 (Size 0x70, Version 0x203); its advertised custom `IRP_MJ 0xFF` pre-op at `0x1402480e4` is a decoy (6,464-line devirt shows zero FLT-ABI touches — FltMgr never dispatches MJ=0xFF in V203). See cycle 2 G009 dossier.

See [`../../docs/13-eac-emulation.md`](../../docs/13-eac-emulation.md) for the full private-server stack that works around these.

---

## Not a cheat

This PoC:

- Does not provide cheat capability.
- Does not bypass server-side correlation.
- Does not disable EAC's kernel driver.
- Does not include backend emulation.

It's research / modding / private-server client-side scaffolding. Nothing more.
