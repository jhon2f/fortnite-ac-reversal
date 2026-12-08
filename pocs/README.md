# pocs/ — EAC emulation + blinder PoCs

**Scope:** Five buildable PoCs that collectively stand up a drop-in replacement for the real EAC-EOS stack, or blind the real one from inside the kernel. Originally lived under `fortnite-ac-reversal-main/poc/` from an earlier research pass (Nov 2026). Content is Sam's own — not third-party. Repatriated here because PoCs deserve first-class placement, not archive burial.

**Companion docs** (older research pass, kept for context): `source_mds/older_pass/` — specifically `13-eac-emulation.md` for the emulator architecture, `12-cheat-detection.md` for the pre-flight error-code catalog, and `08-protection-stack.md` for what each DLL has to satisfy.

> **Note on broken in-PoC links:** Each PoC's `README.md` still references `../../docs/*.md`. After repatriation those docs live at `../../source_mds/older_pass/`. Adjust the relative path when following links.

---

## 1. `eac-blinder-integrated/` — v0.3 integrated kernel+usermode blinder (23 files)

The main deliverable. Combines `eac-kernel-blinder` (4 counter-hooks) + RAGE loader forensic scrub + DKOM self-hide + **response_faker** (local ban suppression), all in one `.sys` designed to be manual-mapped by the RAGE mapper or any BYOVD mapper (`LnvMSRIO.sys` / CVE-2025-8061).

**What response_faker intercepts (v0.3 addition):**

| EAC side-effect on ban decision | Interception point |
|-|-|
| Telemetry POST to `api.epicgames.dev` | `NtDeviceIoControlFile` hook drops AFD sends matching `/sdkevents`, `/eteventstream`, `AppID=EOSSDK.AntiCheatExt.*`, `AppID=easyanticheat` |
| `OnClientIntegrityViolated` → game disconnect | Pattern-scan agent dispatch, inline-hook short-circuit when violation flag set |
| `EOS_AntiCheatClient_PollStatus` returning ban | Deferred user-mode patch (via PsCreateProcess notify) → always returns `EOS_NOT_FOUND` |
| `ErrRpt_*` registry writes recording violation | `NtSetValueKey` hook rewrites to clean (QuoteKeyStatus→1, ErrRpt_GameState→0, GameCrash→0) |
| TPM quote request | Stub ready to extend (documented, not plugged) |

Active bitmask bit 6 (`0x40`) reports response_faker installed. Ships `rage_drv.sys` + `rage_drv_NULL.sys` + full `_do_build*.bat` chain + `strip_pdata.py` (pdata sanitizer).

Key source files: `main.c`, `nt_hooks.c`, `ob_callback.c`, `etwti.c`, `vad_filter.c`, `dkom_hide.c`, `forensic_scrub.c`, `response_faker.c`, `null_entry.c`, `loader_example.c`, `thread_test.c`, `utils.c`, `blinder.h`.

---

## 2. `eac-emu-stub/` — client-side DLL emulator (6 files)

Single-source stub replacement for `EasyAntiCheat_x64.dll` (classic) + byte-verified ordinal-only stub matching Nov 20 2026 `b.dll`. All functions return success. Game sees a passing EAC without any actual scans running.

| File | Role |
|-|-|
| `eac_emu_stub.c` | Public EOS AntiCheat Client interface + classic EAC client exports |
| `eac_emu_stub.def` | Exports with placeholder ordinals — swap in your target build's real ordinals |
| `b_dll_ordinals.c` | Byte-verified `b.dll` ordinal-only stub (5 unnamed ordinals at real RVAs) |
| `b_dll_ordinals.def` | 5× `NONAME` exports matching real agent's export table layout |
| `build.bat` | MSVC build script |

Pairs with `eac-service-emu` (service-side) + `eac-launcher-wrapper` (launcher-side) for a full emulated stack.

---

## 3. `eac-kernel-blinder/` — kernel-only blinder base layer (10 files)

v0.1 blinder — the hard-to-build-once piece. Once mapped into kernel memory, EAC's service/driver/scanner all keep running but every observation point is counter-hooked so scans come back clean.

| File | Lines | Role |
|-|-:|-|
| `blinder.h` | 202 | Shared types, EAC target constants, resolved-API struct, subsystem prototypes |
| `main.c` | 315 | `DriverEntry` / `DriverUnload` / IOCTL dispatch for user-mode control |
| `nt_hooks.c` | 411 | Inline hooks on `NtReadVirtualMemory` + `MmCopyVirtualMemory` with CR0.WP toggle + trampolines |
| `ob_callback.c` | 285 | `ObRegisterCallbacks` at altitude `395000` — restores handle rights EAC stripped |
| `etwti.c` | 378 | Detaches EAC's ETW-TI subscription by zeroing `EnableMask` |
| `vad_filter.c` | 349 | Inline hook on `MiLocateVad` — blanks hidden ranges from EAC's walker |
| `utils.c` | — | Helper routines |
| `loader_example.c` | — | Reference mapping flow |
| `build.bat` | — | WDK build |

Hook infrastructure is working kernel code; hook bodies mark filter decisions with `TODO` — plug filter policy per target build's offsets.

---

## 4. `eac-launcher-wrapper/` — `a.dll` replacement (4 files)

Replaces `EasyAntiCheat.packed (1).dll` (internal name `a.dll`) — the pre-flight + game-launch DLL. Bypasses the pre-launch environment-check gauntlet (62 `launcher_error.error_*` keys — see `FORTNITE_EAC_COMPLETE.md §6`).

**Byte-verified ordinal map (Nov 20 2026 build):**
```
ord 1 'a'  RVA 0xC7837   — status getter
ord 2 'b'  RVA 0xC7892   — error getter
ord 3 'c'  RVA 0xC78C1   — install/register
ord 4 'd'  RVA 0x2DDB2   — native CPUID / pre-flight entry (heavy)
ord 5 'e'  RVA 0xC78F3   — uninstall/start
```

Files: `eac_launcher_wrapper.c`, `eac_launcher_wrapper.def`, `build.bat`, `README.md`.

---

## 5. `eac-service-emu/` — service-side emulator skeleton (3 files)

Stands up the on-host service stack the agent + game expect. Companion to `eac-emu-stub`.

| Surface | Object |
|-|-|
| Windows service | `EasyAntiCheat_EOSSys` |
| Pipe server | `\\.\pipe\EasyAntiCheat_EOS` |
| Shared memory | `Global\EasyAntiCheat_EOSBin` (64 KB) |
| Named events | `EOSEventDriver` / `EOSEventGame` / `EOSEventModule` |
| Registry | 23× `HKLM\Software\EasyAntiCheat_EOS\ErrRpt_*` |
| TPM stubs | `HKLM\SYSTEM\...\EasyAntiCheat_EOS\Attestation\QuoteKey*` |
| CLI verbs | `install`, `uninstall`, `repair`, `verify-and-install`, `verify-installation`, `qa-factory-reset` |

Files: `eac_service_emu.c`, `build.bat`, `README.md`.

---

## Stack composition

Three composition modes depending on goal:

| Goal | Build chain |
|-|-|
| **Full emulation** (fake EAC, no real one running) | `eac-service-emu` + `eac-launcher-wrapper` + `eac-emu-stub` |
| **Blinding** (real EAC running, scans neutered) | `eac-kernel-blinder` (v0.1) or `eac-blinder-integrated` (v0.3, preferred) |
| **Hybrid** | `eac-blinder-integrated` + optional selective user-mode stub swaps |

For blinding, `eac-blinder-integrated` is the current-recommended build for Fortnite. For emulation, all three emulator components need to come up in order: service → launcher-wrapper → agent stub.

## Build environment

- Kernel pieces: WDK (Windows Driver Kit), MSVC 2019+, test-signing OR BYOVD manual-mapper (VBS/HVCI disabled or exploited — see `FORTNITE_EAC_COMPLETE.md §22 hd2mem bypass` for the toggle recipe)
- User-mode pieces: MSVC 2019+, plain `cl.exe` + `link.exe` via `build.bat`
- Offset tuning: every PoC has at least one byte-pattern or RVA constant that must be re-derived per EAC build. Offsets in current source are pinned to Nov 20 2026 driver + Feb 2026 `b.dll` + Nov 20 2026 `a.dll`.
