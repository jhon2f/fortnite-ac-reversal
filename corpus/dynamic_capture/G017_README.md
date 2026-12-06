# G017 — EOSSDK IAT hook: catalog Fortnite ↔ EAC API contract

**Goal.** At runtime, hook every `EOS_AntiCheat*` export in
`EOSSDK-Win64-Shipping.dll` loaded inside Fortnite and record the
arguments Fortnite passes to each one. The resulting `.jsonl` is the
byte-verified Fortnite-side half of the EAC API contract — complementary
to the static reverse of `EasyAntiCheat_EOS.dll` already in this repo.

Static reverse can only prove *which* symbols exist in EOSSDK. It cannot
prove **which ones Fortnite actually calls, in what order, with what
option-struct bytes, and from which call site inside
`FortniteClient-Win64-Shipping.exe`**. This dynamic capture closes that
gap.

---

## What the kit contains

| File | Role |
|---|---|
| `G017_eossdk_anticheat_trace.js` | Frida agent (JavaScript). Injected into the game. Enumerates exports, installs `Interceptor.attach` onEnter handlers, snaps 6 args per call, dumps a one-shot backtrace on first call of each API. |
| `G017_capture.py`                | Python controller. Attaches to Fortnite, loads the agent, sinks every `send()` message to a `.jsonl` file. |
| `G017_capture.ps1`               | Windows-native orchestrator. Resolves Python, auto-installs `frida` on first run, waits for Fortnite, hands off to the controller. |
| `G017_capture.bat`               | Double-click entry point. Delegates to the `.ps1`. |

All outputs land in `C:\Users\user\Downloads\eac\dynamic_capture\`. No
network traffic apart from first-run `pip install frida frida-tools`
against PyPI.

---

## Scope — what is byte-verified in advance

Static scan of `EOSSDK-Win64-Shipping.dll` (via `pefile`,
`DIRECTORY_ENTRY_EXPORT`) confirms exactly **57 export symbols** match
the capture scope:

* `EOS_AntiCheatClient_*` — **27** symbols
  (BeginSession, EndSession, PollStatus, ProtectMessage,
  UnprotectMessage, Register/Unregister/ReceiveMessage to Peer and
  Server, AddNotify* / RemoveNotify* pairs for 5 notification channels,
  GetModuleBuildId, GetSystemConfig, GetSystemRequirementStatus,
  Get/SetPersistentSetting, GetProtectMessageOutputLength,
  AddExternalIntegrityCatalog, Reserved02)
* `EOS_AntiCheatServer_*` — **28** symbols
  (BeginSession, EndSession, ProtectMessage, UnprotectMessage,
  RegisterClient, UnregisterClient, SetClientDetails,
  SetClientNetworkState, SetGameSessionId, RegisterEvent, LogEvent,
  LogGameRound{Start,End}, LogPlayer{Spawn,Despawn,Revive,Tick,
  TakeDamage,UseAbility,UseWeapon}, Add/Remove notify pairs for
  ClientActionRequired / ClientAuthStatusChanged / MessageToClient,
  ReceiveMessageFromClient, GetProtectMessageOutputLength)
* `EOS_Platform_GetAntiCheatClientInterface`,
  `EOS_Platform_GetAntiCheatServerInterface` — the 2 Platform accessors
  that return the opaque interface handle Fortnite then threads through
  every `EOS_AntiCheat*` call. Hooking them pins down the `EOS_HPlatform
  -> EOS_HAntiCheatClient` mapping without guessing.

The agent enumerates live at inject time, so if Epic ships new
`EOS_AntiCheat*` exports they are picked up automatically — no manual
list maintenance.

---

## Prerequisites

1. **Windows 11 x64** (or Windows 10 1809+).
2. **Python 3.9+** on PATH or the launcher `py.exe`.
   If missing, install from <https://www.python.org/downloads/windows/>.
3. **Fortnite installed** at the default path:
   `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
   (confirmed present on this machine).
4. **Administrator PowerShell** when running the orchestrator. Fortnite
   runs under EAC's kernel-protected process tree; Frida needs equal
   privilege to attach.
5. **No prior Frida install required** — the `.ps1` runs
   `python -m pip install frida frida-tools` on first run. Frida 17.x
   is a pure pip install, no kernel driver.
6. **Development account only.** See *Risks* below.

### Dependency provenance

| Package | Source | How it is fetched |
|---|---|---|
| `frida` | PyPI → <https://pypi.org/project/frida/> | `pip install frida` (installer verifies PyPI TLS + wheel hash on Python 3.11+) |
| `frida-tools` | PyPI → <https://pypi.org/project/frida-tools/> | `pip install frida-tools` |

No standalone binary download, no manual sha256 check needed — pip's own
transport security is the integrity boundary. If Sam's org policy
forbids pip-from-PyPI, download the wheel directly and `pip install
frida-*.whl`; the wheel is signed by the Frida maintainers.

---

## Run — the tested pattern

```powershell
# Open an ADMIN PowerShell, then:
cd C:\Users\user\Downloads\eac\dynamic_capture

# One-shot: waits up to 5 min for Fortnite, auto-installs Frida if needed
powershell -ExecutionPolicy Bypass -File .\G017_capture.ps1
```

Or straight Python:

```powershell
# Admin PowerShell, Fortnite already launched past the EAC splash
python G017_capture.py
# -> prints: [G017] attaching to pid=NNNNN name='FortniteClient-Win64-Shipping_EAC_EOS.exe'
# -> prints: [G017] hooks live: 57
# -> prints: [G017] first-call: EOS_Platform_GetAntiCheatClientInterface ...
```

### Target-process selection logic

The controller picks a target in this priority order:

1. `--pid N`              — explicit PID
2. `--process NAME`       — explicit process name
3. `FortniteClient-Win64-Shipping_EAC_EOS.exe` — the EAC-launched variant that loads EOSSDK
4. `FortniteClient-Win64-Shipping.exe` — fallback for non-EAC dev launches
5. `FortniteLauncher.exe` — last-resort fallback

Game-process naming rotates with Fortnite updates; the three names in
the priority list cover every variant seen on this machine in 2026.

### Stopping capture

`Ctrl+C` in the controller console. Clean shutdown:

* unloads the agent (restores original bytes under every hook)
* detaches the Frida session
* flushes and closes the `.jsonl`
* prints final counters

### Output

`C:\Users\user\Downloads\eac\dynamic_capture\G017_capture_YYYYMMDD_HHMMSS.jsonl`

One event per line, JSON. Event types:

| `evt` | When | Key fields |
|---|---|---|
| `enum`      | Once at agent load  | `module`, `base`, `size`, `targets_total`, `targets[]` |
| `ready`     | Once after hooks installed | `hooks_installed` |
| `hook_fail` | Per failed `Interceptor.attach` | `api`, `err` |
| `call`      | Per intercepted call (rate-limited; see below) | `api`, `callN`, `ts`, `tid`, `addr`, `args[6]`, `bt` (first call only) |
| `fatal`     | Agent self-abort    | `msg` |
| `agent_error` | Frida-side JS exception | `message` |

Each arg record:
```json
{"reg":"rcx","raw":"0x7ff6abc01234","as_u32":2,"as_u64":"140717...","deref64":"02000000....128bytes hex"}
```
`reg` is the Windows x64 register (or `[rsp+0x28]` for stack-passed).
`as_u32` is the arg interpreted as an inline immediate (useful for
`ApiVersion`, which is the first field of every `EOS_*_Options` struct).
`deref64` is the first 128 bytes at the pointed-to address (hex) —
that's where the actual option-struct bytes live.

---

## How long to run

Guidance per capture goal:

| Goal | Run for | Expected lines in .jsonl |
|---|---|---|
| **Bootstrap-only** (interface handoff, config query, session begin) | ~60 s from Fortnite main menu | ~100-300 |
| **Full match** (bootstrap + lobby + match + end) | one match end-to-end, ~15 min | 1 000 - 5 000 |
| **Session cycle** (two matches back-to-back to catch Begin/End pair twice) | ~30 min | 2 000 - 10 000 |

Volume model: the agent logs **every call for the first 10 invocations
per API** (FIRST_N=10), then **1-in-100** thereafter (SAMPLE_EVERY=100).
57 APIs × 10 first-calls = 570 events baseline. Hot paths
(`ProtectMessage`, `ReceiveMessageFromServer`) run at packet rate (~30-
60 Hz) during a match → ~50-100 additional sampled events per minute
per hot API. Average payload ≈ 900 bytes/event (deref64 is 256 ASCII
hex bytes + overhead). Expect ~1-5 MB `.jsonl` per full match.

To raise or lower the ceiling, edit the two constants at the top of
`G017_eossdk_anticheat_trace.js`:

```javascript
const FIRST_N        = 10;    // dump every call for the first N per API
const SAMPLE_EVERY   = 100;   // after that, 1-in-N
```

Set `SAMPLE_EVERY = 1` to log every single call (expect 50-200 MB per
match; recommended only for a single short sanity run).

---

## Risks — and reversal

**No file is modified. No driver is installed. No registry key is
touched. No network traffic leaves the box apart from the first-run
`pip install` against PyPI.** All capture state lives in process memory
until it is streamed to the `.jsonl` under `dynamic_capture\`.

### The one real risk: EAC bans

Frida's `Interceptor.attach` patches 5 bytes at each hooked EOSSDK
export (long jump to a trampoline). EAC's integrity scanner has a
non-trivial probability of noticing and flagging the account. Operate
on a **separate Epic/Fortnite account whose ban you can tolerate**.
This tool is a research probe, not a stealth cheat.

### Reversal — how to undo

| Side effect | Reversal |
|---|---|
| In-process hooks in Fortnite | `Ctrl+C` the controller, or kill Fortnite. Frida unloads the agent and restores the original bytes under every hooked export. Process exit also wipes all hook state. |
| `.jsonl` files under `dynamic_capture\` | `Remove-Item` manually — they are plain files, nothing locks them. |
| Installed `frida`/`frida-tools` pip packages | `python -m pip uninstall frida frida-tools` |
| EAC flag on account | **Not reversible by this tool.** This is why a disposable account is a prerequisite, not a suggestion. |

No kernel-mode action is taken, no service is registered, nothing
persists across a reboot. There is no META7-class state here.

---

## Containment

* `G017_capture.py` refuses to write outside `dynamic_capture\` — the
  `--out` path is resolved and compared against the script's directory
  at startup; escape attempt aborts the run.
* Zero network transmission of captured data. All `send()` from the
  agent is in-process over Frida's control channel to the Python
  controller and ends at the local `.jsonl`.
* No HWID collection, no process list dump, no screenshot — only the
  `EOS_AntiCheat*` call stream for the pinned module.

---

## What to do with the output

The `.jsonl` is the raw dynamic trace. Pair it with the existing
static evidence in this repo:

* `EOSSDK_ANTICHEAT_INTERNALS_CRACKED.md` — static-reversed internals
* `EOSSDK_ANTICHEATSERVER_VTABLE_SEMANTIC.md` — server vtable mapping
* `EOSSDK_ADDNOTIFY_FULL_TRACE.md` — notification-channel static trace

A follow-up consolidation pass can join on `api` to produce the full
Fortnite ↔ EAC contract: for every `EOS_AntiCheat*` symbol, the
**static signature** (from EOSSDK disasm) × **runtime caller** (from
the backtrace in the first-call `bt` field) × **runtime option-struct
bytes** (from the `deref64` field) × **invocation frequency** (from the
`callN` counter at end of capture).

---

## Known limitations

* `Interceptor.attach` runs onEnter — we capture **input** args. To
  capture **return values** (e.g. the `EOS_EResult` enum each API
  returns), extend the agent with `onLeave(retval) { send(...) }`.
  Deliberately omitted here to halve the volume of the first baseline
  run; the ask is call-site cataloging, not result enumeration.
* Stack-passed args (arg indices 4+) are read as pointer-sized values
  from `[rsp+0x28]` upward, which matches the Windows x64 convention.
  Variadic-style trailing floats or doubles are **not** rebuilt.
* `deref64` reads 128 bytes unconditionally. Short option structs
  (e.g. `EOS_AntiCheatClient_PollStatusOptions` is 8 bytes) have the
  tail as unrelated adjacent memory — ignore everything past the
  struct size, which the static EOSSDK dossiers already document.
* Frida 17's inline hooks are ~24-byte trampolines; they do not race
  with multi-byte NX pages but **can** race with an in-flight EAC
  integrity sweep of EOSSDK code. If a sweep fires during hook
  installation, agent load may fail — re-run.
