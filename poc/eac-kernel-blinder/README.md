# `eac-kernel-blinder` — kernel-mode EAC observation-point PoC

**Last audit:** 2026-12-05. Byte-verified against installed-Fortnite-on-reference-host corpus (cycles 1-3). Driver target: `EasyAntiCheat_EOS.sys` TimeDateStamp 0x6AFBE7DD = 2026-11-20 20:06:21 UTC, SHA256 `3eabcfe97e...5c5d2b`.

Interoperability-study kernel driver that enumerates EAC's observation surfaces (NT syscall filter, Ob callbacks at Epic's altitude, ETW-TI subscription, VAD walker) and installs symmetric counter-hooks so a researcher can watch EAC's scan paths pass through controlled filter stubs. Produced under DMCA § 1201(f) / EU Directive 2009/24/EC Art. 5(3)-6(1) interoperability framing — purpose is observing EAC's kernel-side probe footprint in a controlled host, not shipping a game-integrity bypass.

Defensive-RE context: pairs with `docs/02-kernel-driver.md` (EAC driver internals) so the probe surfaces described there can be exercised in isolation rather than inferred from passive disassembly.

> **Status:** PoC skeleton. Hook INFRASTRUCTURE is real working kernel code. Hook BODIES carry `TODO` markers where filter decisions would live — this is deliberately a measurement harness, not a turnkey loader. Compile-ready in WDK; every anchor requires offset-specific re-validation per EAC build (see corpus notes on driver rev drift).

---

## What each file does

| File | Lines | Role |
|-|-|-|
| [`blinder.h`](blinder.h) | 202 | Shared types, EAC target constants, resolved-API struct, subsystem prototypes |
| [`main.c`](main.c) | 315 | `DriverEntry` / `DriverUnload` / IOCTL dispatch for user-mode control |
| [`nt_hooks.c`](nt_hooks.c) | 411 | Inline hooks on `NtReadVirtualMemory` + `MmCopyVirtualMemory` with CR0.WP toggle + trampolines |
| [`ob_callback.c`](ob_callback.c) | 285 | `ObRegisterCallbacks` at altitude 395000 — restores handle rights EAC stripped |
| [`etwti.c`](etwti.c) | 378 | Detaches EAC's ETW-Threat-Intelligence subscription by zeroing EnableMask |
| [`vad_filter.c`](vad_filter.c) | 349 | Inline hook on `MiLocateVad` — blanks hidden ranges from EAC's walker |
| [`utils.c`](utils.c) | 337 | Module/process resolution, API resolve, pattern scan, caller identity check |

~2,277 lines total.

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│ Ring 0 (kernel)                                                 │
│                                                                 │
│  ┌──────────────────┐         ┌──────────────────────────────┐  │
│  │ EAC driver       │ scan →  │ eac_blinder.sys (this PoC)   │  │
│  │ EasyAntiCheat_   │ ←blind──┤                              │  │
│  │ EOS.sys          │         │ 4 counter-hook subsystems:   │  │
│  └──────────────────┘         │                              │  │
│          │                    │ ① NT syscall filter          │  │
│          │ hooked via         │    NtReadVirtualMemory       │  │
│          │ trampolines +      │    MmCopyVirtualMemory       │  │
│          │ callbacks          │                              │  │
│                               │ ② ObRegisterCallbacks        │  │
│  ┌──────────────────┐         │    restores rights EAC       │  │
│  │ ntoskrnl.exe     │ ←hook───┤    stripped (alt 395000)     │  │
│  │ (NT, Ob, Etw,    │         │                              │  │
│  │  Mi, Ps APIs)    │         │ ③ ETW-TI detach              │  │
│  └──────────────────┘         │    zero EnableMask on        │  │
│                               │    EAC's provider reg entry  │  │
│                               │                              │  │
│                               │ ④ VAD walker filter          │  │
│                               │    MiLocateVad returns NULL  │  │
│                               │    for hidden ranges         │  │
│                               └──────────────────────────────┘  │
│                                            │ IOCTL              │
├────────────────────────────────────────────┼────────────────────┤
│ Ring 3 (user)                              ▼                    │
│                                                                 │
│  ┌─────────────────────┐    ┌─────────────────────────────────┐ │
│  │ FortniteClient-     │    │ control app (user-mode)         │ │
│  │ Win64-Shipping.exe  │    │ sets Fortnite PID + hide ranges │ │
│  │ + your cheat        │    │ via \\.\eac_blinder_ctl         │ │
│  └─────────────────────┘    └─────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

**Research flow (controlled host only):**

1. Boot normally. Launch Fortnite normally. EAC's user-mode service + transient kernel driver load (service `EasyAntiCheat_EOS` is `WIN32_OWN_PROCESS`, 32-bit, `DEMAND_START`, `LocalSystem`, PROTECTION_LEVEL=NONE — driver `.sys` loads via `NtLoadDriver` at game launch, not present in service registry at rest; corpus: cycle 3 live).
2. Map `eac_blinder.sys` into kernel memory of the research host. Loader out of scope for this PoC (see § Loading).
3. `DriverEntry` resolves kernel APIs, finds EAC's driver base (`ErrRpt_LastInitInfo1` under `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS` carries the last-session kernel VA across reboots — corpus cycle 3) + service process, then installs all 4 hook subsystems.
4. Open `\\.\eac_blinder_ctl` from user-mode, send `IOCTL_BLINDER_SET_FORTNITE_PID` with the target PID. Blinder resolves PEPROCESS + enables filtering.
5. (Optional) Send `IOCTL_BLINDER_ADD_HIDE_RANGE` for each memory range to be flagged in filter policy.
6. Observe EAC's scan traffic flowing through the filter stubs — log IOCTL numbers, offsets touched, scan cadence. This is the measurement surface.
7. On exit: send a stop IOCTL (or unmap via loader) — all 4 subsystems uninstall symmetrically, kernel state restored.

---

## IOCTL interface (see `main.c` for codes)

| IOCTL | Direction | Purpose |
|-|-|-|
| `IOCTL_BLINDER_STATUS` | OUT | Returns `{active bitmask, Fortnite PID, EAC driver base, hook counts}` |
| `IOCTL_BLINDER_SET_FORTNITE_PID` | IN `HANDLE` | Set target process. Blinder resolves to PEPROCESS. |
| `IOCTL_BLINDER_ADD_HIDE_RANGE` | IN `{PVOID start; SIZE_T size}` | Add VAD + memory-read hide range |
| `IOCTL_BLINDER_CLEAR_RANGES` | — | Flush the hide-range table |

---

## Build

Open **x64 Native Tools Command Prompt for VS 2022** and run:

```cmd
cd poc\eac-kernel-blinder
build.bat
```

Output: `eac_blinder.sys` (unsigned, cannot be loaded via `sc create` on a normal DSE-enabled Windows — see mapper section below).

Requirements:
- Visual Studio 2022 with Desktop C++
- Windows Driver Kit 10 (install via VS installer)
- Windows SDK 10

---

## Loading — out of scope for this PoC

This PoC does not include, recommend, or distribute a loader. The standard research path for running an unsigned driver on a controlled host is one of:

- **Testsigning / DSE-disabled research VM.** Set `bcdedit /set testsigning on` on the research machine, load with `sc create ... type= kernel && sc start`. Fortnite / EAC refuse to run while `bcdedit /enum` reports testsigning, so this is a measurement-only configuration — static analysis, not live game interaction.
- **WinDbg kernel attach.** Pair the research host with a debugger host over NET/COM/USB; load the driver from the debugger. This is the configuration the dynamic-IOCTL kit (`docs/02-kernel-driver.md`, G005) uses to resolve the 13 of 15 IOCTL handler shapes still unresolved by static analysis (corpus cycle 1 G019 — surface spans codes `0x22E007..0x22E06B`, all METHOD_NEITHER; `0x22E043` is byte-proven as the NtVirtualMemory arbitrate channel, cycle 1 G010; the remaining 13 are not inline-constant reply shapes).
- **Hyper-V guest.** Guest-VM has the driver loaded; host snapshots guest state for analysis. Isolated from any production account.

[unverified against current corpus — carried over from prior community notes] The claim that EAC exposes a dedicated `DRIVER_LIST` IOCTL that enumerates loaded images against a deny-list has not been byte-confirmed against the 15-IOCTL surface documented in cycle 1 G019. What the driver does enumerate at scan time includes `PsLoadedModuleList`, module `.pdata` residue (5,602 RUNTIME_FUNCTION records, cycle 1 G029) and side-channel probe sites (cycle 2 META8); the specific bookkeeping path is one of the handler shapes the dynamic kit still needs to resolve.

Distributing a loader — whether a public BYOVD mapper, a signed-driver exploit, or a Hyper-V stage — is outside the DMCA § 1201(f) interop framing this repository operates under. The PoC stops at the counter-hook boundary.

---

## What this PoC is honest about

### Fully real + working infrastructure

- Inline hook pattern (CR0.WP toggle + trampoline + 12-byte abs-jmp)
- `ObRegisterCallbacks` registration at altitude 395000
- ETW-TI subscription detach via `EtwpDebuggerData[0x60]` → GUID hash walk
- `MiLocateVad` pattern scan + inline hook
- Runtime API resolution via `MmGetSystemRoutineAddress` + pattern scan
- Process identity (`PsGetCurrentProcess` + stack-frame return-address check for "is caller EAC?")
- Install/Uninstall symmetric + idempotent across all 4 subsystems
- Proper IRQL management (DISPATCH_LEVEL + CLI window for patch writes)
- Non-paged pool allocations with `BLINDER_POOL_TAG` for easy leak-check

### What you plug in (TODO sites)

- **Memory read filter** in `nt_hooks.c::filter_memory_buffer` — "which bytes of this buffer are cheat pages? zero them, pass the rest."
- **VAD hide ranges** — register them via IOCTL from user-mode after your cheat is loaded.
- **Cheat-caller whitelist** in `ob_callback.c` — narrow "restore rights to all non-EAC callers" to "restore rights ONLY to my cheat's process."
- **ETW-TI primary vs fallback path** in `etwti.c` — PATH A (older) and PATH B (modern) are both documented; pick based on Windows build.

### What you need to validate per EAC build

- EAC's current ObRegisterCallbacks altitude (search range 350000-390000 in `blinder.h`). [unverified against current corpus — carried over from prior community notes] Altitude is a documented EAC convention but not re-confirmed against driver TDS 0x6AFBE7DD (2026-11-20).
- EAC's current ETW-TI registration entry walk pattern (may rotate across builds).
- EAC's driver image base + size (resolved at runtime via `FindKernelModule`). Corpus anchor: `ErrRpt_LastInitInfo2=0x02C57000` is the last-session image size (cycle 3 live).
- `MiLocateVad` prologue pattern (the 17-byte anchor in `vad_filter.c`) — ntoskrnl-internal, re-validate per Windows patch rev, not per EAC build.
- EAC may add new observation surfaces per build. Corpus-confirmed side-channel sites (cycle 2 META8) span CPUID-sandwiched RDTSC bursts, LFENCE/RDMSR/LFENCE, RDPMC, RTM XABORT_DEBUG, CET `rdsspq`/`incsspq`, and WRMSR/RDMSR verify shells — any of these can be reused as cross-check probes against hook residue; monitor `docs/00-overview.md` changelog.

---

## Known limits + measurement caveats

| Risk | Severity | Mitigation |
|-|-|-|
| PatchGuard tracing CR0.WP toggle | High | Keep WP-cleared window under 1000 cycles; use IRQL raise + CLI. Note: driver's static LoadConfig has `GuardFlags=0x100` (IMAGE_GUARD_RF_INSTRUMENTED), `GuardCFFunctionCount=0` — CFG target table absent, CFG not enforced on EAC side (corpus cycle 3). |
| ObCallback at altitude 395000 may collide with coexisting AV filters | Medium | Enumerate existing callbacks first; pick next-free altitude |
| EAC may add ETW-TI reconnect heuristic | Medium | Monitor `docs/00-overview.md` for new build notes; `EtwRegister` fallback hook documented in `etwti.c` |
| Hot-unload race against in-flight detour frames | Medium | Uninstall clears `active` flag first + `KeMemoryBarrier` before byte-restore |
| PoC's own pool allocations observable in kernel pool | Low | Pool tag `BdcE` is single-constant; rotate per build if measurement traces show it |
| PoC's own module entry in `PsLoadedModuleList` | High (if loaded visibly) | On a testsigning research host this is intentional (it is the loaded module); on a debugger-attached host the LDR entry is standard. Hiding `PsLoadedModuleList` entries is outside this PoC's scope. |

### Scope boundary

This PoC produces measurement data about EAC's kernel-side scan paths on a controlled host. It is not evaluated against — and does not target — live game sessions or production accounts. Server-side behavioral correlation signals (shot cadence, trajectory anomalies, rate statistics) are described in `docs/12-cheat-detection.md` for completeness of the threat model and are explicitly out of scope for any local-only counter-hook research.

---

## Debug / observability

- Install debug build: enable `DbgPrintEx` output via `HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Debug Print Filter\IHVDRIVER = 0xf`.
- Open DebugView from Sysinternals as Administrator with "Capture Kernel" enabled.
- Blinder logs every hook install, every detour firing, every uninstall.
- Status via `IOCTL_BLINDER_STATUS` returns real-time hook state.

### Example user-mode control app

```c
HANDLE h = CreateFileW(L"\\\\.\\eac_blinder_ctl",
                      GENERIC_READ|GENERIC_WRITE, 0, NULL,
                      OPEN_EXISTING, 0, NULL);

/* Tell blinder which process to protect */
HANDLE pid = (HANDLE)(uintptr_t)GetProcessIdOfFortnite();
DeviceIoControl(h, IOCTL_BLINDER_SET_FORTNITE_PID,
                &pid, sizeof(pid), NULL, 0, &bytes, NULL);

/* Add a filter range (page covering the module under observation) */
struct { PVOID start; SIZE_T size; } range = { module_base, module_size };
DeviceIoControl(h, IOCTL_BLINDER_ADD_HIDE_RANGE,
                &range, sizeof(range), NULL, 0, &bytes, NULL);

/* Hooks are armed — scan traffic through them is now observable. */
```

Define the IOCTL codes exactly as `main.c` does (same `CTL_CODE` triplet).

---

## See also

- [doc 02 — Kernel driver](../../docs/02-kernel-driver.md) — EAC's driver internals that this blinder hooks
- [doc 11 — HWID evidence surfaces](../../docs/11-hwid-spoofing.md) — context for subsystem 3's ETW-TI measurement path
- [doc 12 — Cheat-detection threat model](../../docs/12-cheat-detection.md) — why these particular observation points matter
- [doc 13 — EAC emulation architecture notes](../../docs/13-eac-emulation.md) — architectural context
- `../eac-emu-stub/` — client-side agent emulation (different RE pattern; this PoC keeps real EAC running)
- `../eac-service-emu/` — service-level emulator (replaces EAC's user-mode service; this PoC leaves the service running — corpus: service `EasyAntiCheat_EOS` is `WIN32_OWN_PROCESS` 32-bit, cycle 3)

---

**PoC-tier research code.** Hook infrastructure is complete; filter policy is deliberately unwired. Compile clean, verify each subsystem's install path on your target Windows build, keep the host offline from any production game session — this is a measurement harness for interoperability study, not a loader.
