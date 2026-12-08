# pocs/

Five compilable PoCs that collectively stand up a drop-in replacement for
the real EAC-EOS stack, or blind the real one from inside the kernel. Plus
three helper kits — a named-object decrypt, a hash-dispatch call-site
enumerator, and the TLS pin static-xref harness.

### Sample-pin reconciliation (2026-12-05 review round 3)

The dates on the pinned samples come from three different sources and
earlier drafts of this doc mixed them silently. Explicit mapping:

| Sample | PE `TimeDateStamp` (authoritative) | File-system mtime | Source used in PoC |
|-|-|-|-|
| `EasyAntiCheat_EOS.sys` | `0x6AFBE7DD` = **2026-11-17 05:36:29 UTC** | ~2026-11-20 22:26 | **Nov 17 2026 build** (TDS is the ground truth) |
| `a.dll` | **2026-11-17 13:34:50 UTC** | 2026-11-20 | Nov 17 2026 build |
| `b.dll` | **2026-11-17 13:40:14 UTC** | 2026-11-20 | Nov 17 2026 build **for the Nov pin**; a **Feb 2026 b.dll** sample was also used by `pocs/eac-emu-stub/b_dll_ordinals.c` for the ordinal-RVA layout anchor, since the five NONAME exports have been structurally stable since Feb 2026 and were first validated against the Feb sample — the Nov-17 PE re-validates the same five RVAs. |

Prior drafts that said "Nov 20 2026 driver / b.dll / a.dll" conflated
the file-system mtime with the PE timestamp; the PE TimeDateStamp is
ground truth. **The current pin for every PoC below is the Nov 17 2026
PE build** (file-system mtime ~Nov 20 2026). The Feb 2026 b.dll is a
secondary historical reference used only to establish RVA-layout
stability across builds. Offsets rotate per build; re-derive from
your own sample before trusting any claim.

| Dir | What | Build toolchain |
|-|-|-|
| [`eac-emu-stub/`](eac-emu-stub/) | Drop-in `EasyAntiCheat_x64.dll` stub, 5-ordinal shape at byte-verified RVAs | MSVC 14.51.36231 |
| [`eac-service-emu/`](eac-service-emu/) | Service emulator — pipe server, 3 named events, 64 KB shared memory, `ErrRpt_*` seed, TPM stubs, setup CLI | MSVC 14.51.36231 |
| [`eac-launcher-wrapper/`](eac-launcher-wrapper/) | Launcher wrapper `a.dll` replacement — 5 named exports `a,b,c,d,e` at byte-verified RVAs | MSVC 14.51.36231 |
| [`eac-kernel-blinder/`](eac-kernel-blinder/) | Kernel driver that neuters the EAC driver's callback surface | MSVC 14.51.36231 + WDK 10.0.26100.0 |
| [`eac-blinder-integrated/`](eac-blinder-integrated/) | Loader-integrated blinder v0.3 with `response_faker` (local ban suppression) | MSVC 14.51.36231 + WDK 10.0.26100.0 |
| [`adll_namedobj/`](adll_namedobj/) | Static decrypt harness for the launcher's four named-object probes at `adll @ 0x18009bd6d..0x18009bea2` | Python 3.11 |
| [`hash_dispatch/`](hash_dispatch/) | Call-site CSVs for the 1,176 driver murmur-fmix64 M1 sites + 1,973 b.dll splitmix64-M2 sites | Python 3.11 |
| [`tls_pin/`](tls_pin/) | TLS pin static-xref harness + setup-wrapper caller walker | Python 3.11 |

## Composition modes

Three ways the pieces fit together depending on what you want:

| Goal | Build chain |
|-|-|
| **Full emulation** — fake EAC, no real one running | `eac-service-emu` + `eac-launcher-wrapper` + `eac-emu-stub` |
| **Blinding** — real EAC running, scans neutered | `eac-kernel-blinder` (v0.1) or `eac-blinder-integrated` (v0.3, preferred) |
| **Hybrid** | `eac-blinder-integrated` + selective user-mode stub swaps |

For emulation all three emulator components must come up in order:
service → launcher-wrapper → agent stub. For blinding,
`eac-blinder-integrated` is the current-recommended build for Fortnite.

## What `response_faker` intercepts (v0.3)

The integrated blinder adds a `response_faker` layer that intercepts five
EAC ban side-effects locally:

| EAC side-effect on ban decision | Interception point |
|-|-|
| Telemetry POST to `api.epicgames.dev` | `NtDeviceIoControlFile` hook drops AFD sends matching `/sdkevents`, `/eteventstream`, `AppID=EOSSDK.AntiCheatExt.*`, `AppID=easyanticheat` |
| `OnClientIntegrityViolated` → game disconnect | Pattern-scan agent dispatch, inline-hook short-circuit when violation flag set |
| `EOS_AntiCheatClient_PollStatus` returning ban | Deferred user-mode patch (via `PsCreateProcess` notify) → always returns `EOS_NOT_FOUND` |
| `ErrRpt_*` registry writes recording violation | `NtSetValueKey` hook rewrites to clean (`QuoteKeyStatus=1`, `ErrRpt_GameState=0`, `GameCrash=0`) |
| TPM quote request | Stub ready to extend (documented, not plugged) |

The active bitmask bit 6 (`0x40`) reports the response faker as installed.

## Server-side

None of these bypass server-side session signing. See
[`docs/60_eac_emulation_reality.md`](../docs/60_eac_emulation_reality.md) Part 2 for
the signature-chain analysis. The emulator track lets you run Fortnite
against a stand-in local EAC; the server will still refuse the
handshake because `game.bin` is signed by the private CA. The blinder
track suppresses local effects of a ban decision; the server-side
record of the decision is not touched.

## Build environment

- Kernel pieces: WDK 10.0.26100.0, MSVC 14.51.36231+, test-signing OR a
  byovd manual-map path (VBS / HVCI disabled or exploited — see
  `../external_research/hd2mem-bypass-pattern/README.md` for the toggle
  recipe).
- User-mode pieces: MSVC 14.51.36231+, plain `cl.exe` + `link.exe` via
  `build.bat`.
- Python helpers: Python 3.11 + `capstone` + `pefile` for the static
  harnesses.

Offset tuning: every PoC has at least one byte-pattern or RVA constant
that must be re-derived per EAC build. Current pins in source are the
Nov 17 2026 PE-build driver + a.dll + b.dll (see Sample-pin reconciliation above).
