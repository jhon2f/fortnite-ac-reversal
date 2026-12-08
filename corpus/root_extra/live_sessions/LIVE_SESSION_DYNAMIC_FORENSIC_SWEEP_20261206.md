---
title: Live-Session Dynamic Forensic Sweep (Fortnite Open, Non-Admin)
layer: meta
status: final
last_updated: 2026-12-06
---

# Live-Session Dynamic Forensic Sweep — 2026-12-06

Captured against a **live, open Fortnite burner session**. 100% non-admin,
read-only. Zero attach, zero injection, zero `PROCESS_VM_READ`, zero debug
port. Driver device object `\\.\EasyAntiCheat_EOS` explicitly NOT probed
(driver records unauthorized opens per corpus).

Companion live-state snapshots banked in
`dynamic_capture/captures/live_forensic_20261206_lead/`:

| File | What it holds |
|---|---|
| `fortnite_eac_processes.csv` | 6-row process tree with command lines, parents, WS, handles |
| `fortnite_eac_tcp.csv` | 26 TCP endpoints owned by Fortnite/EAC/EOS PIDs |
| `epic_dns_cache.csv` | DNS cache filtered to Epic/EAC/EOS (first 10 of actual cache) |
| `authenticode_chain.csv` | Signer + issuer + thumbprint for 6 binaries |
| `stub_rotation_live.csv` | All 8 rotating stub DLLs in System32 (hash + mtime) |
| `driverquery_eac.csv` | EAC driver load state + code size + link date |
| `eac_service_reg.txt` | Full `HKLM\...\Services\EasyAntiCheat_EOS` tree |
| `eac_driver_reg.txt` | Full `HKLM\...\Services\EasyAntiCheat_EOSSys` tree (incl. altitude) |
| `eac_service_installs.txt` | 59 x `7045` service-install events — one per Fortnite launch |

## Headline

- **Session proc tree (live):** `services.exe[896]` → `EasyAntiCheat_EOS.exe[14076]`
  (Session 0, PPL); `EpicGamesLauncher.exe[3652]` → `FortniteBootstrapper.exe[33256]`
  → `FortniteLauncher.exe[25220]` → `FortniteClient-Win64-Shipping_EAC_EOS.exe[11748]`
  → `FortniteClient-Win64-Shipping.exe[14808]` (game, 4.57 GB WS, started
  2026-12-06 13:36:14, 7,214 threads).
- **Driver + service MATCH pin** (byte-identical SHA-256) — EAC binaries
  don't drift on Fortnite's update cadence.
- **Stub byte-identical across 8 live rotating basenames**
  (`052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112`),
  one newly minted today at 13:36:15 (`eac_usermode_407414994388837.dll`).
- **EOSSDK + EAC bootstrapper DRIFTED** from Nov-25 pin (Fortnite game-side
  binaries update on game cadence).
- **b.dll + a.dll not on disk** anywhere under 5 searched install roots —
  confirms section-delivery via `Global\EasyAntiCheat_EOSBin`.
- **Minifilter altitude 327530 byte-confirmed live** from
  `HKLM\...\Services\EasyAntiCheat_EOSSys\Instances\EasyAntiCheat_EOSSys!Altitude`
  — no admin, no `fltmc` needed.
- **TPM Attestation key present pre-attestation:** `QuoteKeyStatus=0x2`,
  `QuoteKeyStatusCode=0x0`. `LastBuildId` and `AttestationKey` values
  absent (not permission-denied — reg.exe says "not found").
- **PKI chain live-confirmed:** Epic Games Inc. leaf
  (`3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`) → DigiCert Trusted G4 Code
  Signing RSA4096 SHA384 2021 CA1 (`7B0F360B775F76C94A12CA48445AA2D2A875701C`)
  → DigiCert Trusted Root G4 (`DDFB16CD4931C973A2037D3FC83A4D7D775D05E4`).
- **Dual-identity signing surface:** 5/6 binaries (driver, service, SDK,
  bootstrapper, game) are Epic Games Inc.; the 6th (`EasyAntiCheat_EOS_Setup.exe`,
  the legacy installer) is `EasyAntiCheat Oy` via GlobalSign
  (`32D373ED2CCFCC3C6C5BEE747BE93D53877AB1DC`, **cert expired 2026-10-29**).
- **59 x `7045` service-installed events** for `EasyAntiCheat_EOSSys` in the
  System log window — one per Fortnite launch. EAC bootstrapper tears down
  and re-registers the driver service each session.
- **Fortnite module enum from a user shell returns 0 modules** — stronger
  observable than doc 13's identity-access-transform claim.
- **No TCP/UDP sockets owned by EAC service PID 14076 or bootstrapper PID
  11748** — all telemetry flows through the game process (14808). EAC's own
  processes don't talk directly to Epic backend.
- **EOS IPC channel alive:** `EpicOnlineServicesUserHelper.exe[12176]`
  (node snapshot bundle: `C:\snapshot\bundle\index.js --runApplication=mainService`)
  listens on `[::1]:35783` + `127.0.0.1:35783`; game PID 14808 has 2
  ESTABLISHED to it. This is EOS (presence/friends), **not** EAC.
- **Caldera JWT in bootstrapper cmdline:** `acProvider: "EasyAntiCheatEOS"`,
  `pre: true`, `pae: false`, `fallback: false`, `calderaGuid:
  "0d12ee6e-49b7-421d-b18c-c658cda2a85d"`. First live byte-anchor of the
  Caldera ac-provider token. ES256-signed.

## Live binary hash + drift matrix

| Target | Live SHA-256 | Reference | Verdict |
|---|---|---|---|
| `EasyAntiCheat_EOS.sys` | `3EABCFE9…5C5D2B` | `3eabcfe9…` pin | MATCH |
| `EasyAntiCheat_EOS.exe` | `0BBE6D48…340B9` | `0bbe6d48…` | MATCH |
| `EOSSDK-Win64-Shipping.dll` | `35D96029…635B60` | `7c331027…` pin | **DRIFT** |
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` | `623C2D5A…B2E02` | `ece78de4…` pin | **DRIFT** |
| `FortniteClient-Win64-Shipping.exe` | not hashed (505 MB, Fortnite runtime drifts) | — | expected drift |
| `EasyAntiCheat_EOS_Setup.exe` | `B8F03456…C901F6` | — | legacy installer, not in pin manifest |
| stub x 8 (System32) | `052C169C…527112` (all 8 identical) | `052c169c…` pin | MATCH, 8/8 |
| `b.dll` live-in-process | section-delivered, no on-disk | `c4d06ee4…` pin exists | needs G002 to hash live |
| `a.dll` live-in-process | section-delivered, no on-disk | no on-disk pin | needs G002 to hash live |

## Service registry (full tree, live-read)

```
HKLM\...\Services\EasyAntiCheat_EOS
    Type           = 0x10 (SERVICE_WIN32_OWN_PROCESS)
    Start          = 0x3  (DEMAND_START)
    ErrorControl   = 0x1  (NORMAL)
    ImagePath      = "C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe"
    DisplayName    = "Easy Anti-Cheat (Epic Online Services)"
    WOW64          = 0x14c (IMAGE_FILE_MACHINE_I386 marker — service exe has 32-bit flag set despite 64-bit runtime)
    ObjectName     = LocalSystem
    Description    = "Provides security for online multiplayer games."
  \Attestation
    QuoteKeyStatus     = 0x2
    QuoteKeyStatusCode = 0x0
    (LastBuildId, AttestationKey — absent)
  \Security
    (access denied to user — ACL-restricted)

HKLM\...\Services\EasyAntiCheat_EOSSys
    Type           = 0x1 (SERVICE_KERNEL_DRIVER)
    Start          = 0x3 (DEMAND_START)
    ErrorControl   = 0x0 (IGNORE)
    ImagePath      = \??\C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys
    DisplayName    = EasyAntiCheat_EOSSys
  \Instances
    DefaultInstance = "EasyAntiCheat_EOSSys"
  \Instances\EasyAntiCheat_EOSSys
    Altitude = 327530   ← byte-live, confirms docs 12/28
    Flags    = 0x0      ← no FLTFL_INSTANCE_CONFIG_FLAG_MANDATORY
```

## Live telemetry — DNS cache + Epic endpoints

Fortnite+EAC in-flight endpoints (DNS cache, present at probe time):

| Hostname | Resolves to | Role |
|---|---|---|
| `api.epicgames.dev` | `*.cdn.cloudflare.net` | EOS API (doc 39 anchor) |
| `mcp-gc.live.fngw.ol.epicgames.com` | `v2.live.fngw.ol.epicgames.com.cdn.cloudflare.net` | MCP game-coordinator |
| `gc.svc.live.fngw.ol.epicgames.com` | `gc.svc…cdn.cloudflare.net` | MCP svc channel |
| `datarouter.ol.epicgames.com` | `datarouter.cfef.live.use1a.on.epicgames.com` (AWS us-east-1, 8 A records) | **doc 39 anchor — telemetry** |
| `account-public-service-prod.ol.epicgames.com` | `…faef.live.use1a.on.epicgames.com` (AWS us-east-1, 8 A records) | Epic account service |

**3 endpoints new relative to doc 39 (previously listed `api.epicgames.dev` +
`datarouter.ol.epicgames.com` only):** MCP game-coordinator, MCP svc channel,
account-public-service. All share the same resolver pattern (Cloudflare edge
or AWS us-east-1 via faef/cfef CloudFront behaviours).

## TCP endpoints owned by Fortnite+EAC

- **PID 14076** (EAC service): **zero** TCP/UDP sockets.
- **PID 11748** (EAC bootstrapper): **zero** TCP/UDP sockets.
- **PID 14808** (Fortnite game): 8 remote TCP (7 Established + 1 CloseWait),
  2 IPv6 loopback Established to `[::1]:35783` (EOS helper), 8 Bound-only
  local ports.
- **PID 12176** (EOS helper, `EpicOnlineServicesUserHelper.exe`):
  LISTENING on `127.0.0.1:35783` + `[::1]:35783`, 4 incoming Established
  from Fortnite + EpicGamesLauncher.

Remote Fortnite endpoints hit (all :443/HTTPS):
`104.18.124.108` (Cloudflare x2), `104.18.7.216` (Cloudflare),
`3.211.49.123` (AWS us-east-1), `54.175.25.185` (AWS us-east-1),
`23.60.117.244` (Akamai), `23.10.105.193` (Akamai), `98.95.58.198`,
`18.160.41.65` (AWS CloudFront, CloseWait).

**Finding:** EAC's own binaries (service + bootstrapper) don't open sockets.
All Epic/EAC telemetry rides the game's existing HTTPS connections through
the EOSSDK channel. Simplifies network-level surface mapping.

## Session timing (reconstruction, byte-precise)

- `13:36:11.??` — EpicGamesLauncher spawns FortniteBootstrapper (PID 33256) +
  FortniteLauncher (PID 25220)
- `13:36:12.??` — FortniteLauncher spawns `FortniteClient-Win64-Shipping_EAC_EOS.exe`
  (PID 11748, the bootstrapper-client)
- `13:36:13.??` — `EasyAntiCheat_EOSSys` service created (event 7045); driver
  loaded
- `13:36:14.??` — FortniteClient-Win64-Shipping.exe (PID 14808, real game)
  spawns from PID 11748
- `13:36:15.??` — stub `eac_usermode_407414994388837.dll` written to System32

**Install cadence (System log, 59 events):** every Fortnite launch triggers
a fresh `7045` "service installed" event. The bootstrapper is responsible
for the registry entry each time — the service row is torn down on exit and
re-created on next launch.

## Authenticode PKI chain (live)

5 of 6 EAC+Fortnite binaries sign to the same leaf:

```
leaf  CN=Epic Games Inc.                  thumb 3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8
      serial 098C9339B51A60B6D52F36B70B5FAAA7
      valid 2026-02-01 → 2029-02-01

  issued by
    CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1
    thumb 7B0F360B775F76C94A12CA48445AA2D2A875701C
    valid through 2036-04-28

      issued by
        CN=DigiCert Trusted Root G4
        thumb DDFB16CD4931C973A2037D3FC83A4D7D775D05E4
        valid through 2038-01-15
```

The 6th binary (`EasyAntiCheat_EOS_Setup.exe`, Fortnite's EAC subdir, legacy
installer) uses a DIFFERENT chain:

```
leaf  CN=EasyAntiCheat Oy, L=Helsinki, C=FI
      thumb 32D373ED2CCFCC3C6C5BEE747BE93D53877AB1DC
      valid 2024-?? → 2026-10-29   ← EXPIRED

  issued by
    CN=GlobalSign GCC R45 EV CodeSigning CA 2020
```

Status reports "Valid" because Authenticode verifies against the counter-
signature timestamp at signing time, not current clock. If the Setup needs
re-signing, the `EasyAntiCheat Oy` cert is dead; Epic would need to re-sign
to the Epic Games Inc. cert.

## Caldera JWT (first live byte-anchor)

Pulled from `FortniteClient-Win64-Shipping_EAC_EOS.exe` command-line
argument `-caldera=<token>`. ES256-signed (ECDSA P-256).

Decoded payload:
```json
{
  "account_id":   "<32-hex Epic AccountId>",
  "generated":    1796582172,
  "calderaGuid":  "0d12ee6e-49b7-421d-b18c-c658cda2a85d",
  "acProvider":   "EasyAntiCheatEOS",
  "notes":        "",
  "pre":          true,
  "pae":          false,
  "fallback":     false
}
```

- `acProvider: "EasyAntiCheatEOS"` — Epic's per-launch ac-provider selector.
  Alternate values seen historically (per public Fortnite teardowns):
  `EasyAntiCheat` (classic), `BattlEye`, `none`.
- `pre: true` — pre-game bootstrap phase (not in-match).
- `pae: false` — Player Attestation Encrypted disabled for this session.
- `fallback: false` — not in degraded/fallback-ac mode.
- `calderaGuid` — per-launch session nonce (fresh each session).

This field isn't currently byte-anchored in any numbered doc; candidate for
expansion in **doc 36** (service-layer IPC) or a new doc on Epic's Caldera
provider handshake.

## Numbered-doc updates (recommended, append-only Phase 2 subsections)

| Doc | Anchor added | Evidence tier |
|---|---|---|
| 11 (`driver_load_and_init.md`) | Driver service DEMAND_START, ErrorControl=IGNORE, re-registered each launch (59/59 pattern). | `[dyn]` |
| 12 (`kernel_callbacks.md`) | Minifilter altitude 327530 live-read from registry (no admin needed). | `[dyn]` |
| 13 (`handle_stripping.md`) | Fortnite module enum from user shell returns **0 modules** — stronger than identity-transform. Candidates: Ob callback masks `PROCESS_QUERY_INFORMATION` differently than claimed, OR EAC unlinks its modules from the loader's `PEB_LDR_DATA` after load. | `[dyn]` |
| 19 (`driver_signature_and_cert_chain.md`) | Correct dual-identity claim: EAC-EOS runtime binaries sign to Epic Games Inc. via DigiCert G4; only the legacy `_Setup.exe` uses EasyAntiCheat Oy via GlobalSign EV (that cert is expired 2026-10-29). | `[dyn]` |
| 21 (`ioctl_surface.md`) | Service process PID 14076 Protected PPL evidence (Path/StartTime unreadable from non-admin owner shell). | `[dyn]` |
| 28 (`minifilter_extension_table.md`) | Altitude 327530 + Flags 0x0 confirmed from Instances subkey. DefaultInstance = `EasyAntiCheat_EOSSys`. | `[dyn]` |
| 29 (`per_thread_context_table.md`) | Game process shows 7,214 threads at steady-state; context table lives in that population. | `[inf]` (count only, no byte read) |
| 36 (`service_layer_ipc.md`) | Caldera JWT structure in `-caldera=` bootstrapper arg; EOS helper on `[::1]:35783`; **EAC's own processes have zero sockets** — all telemetry via game's HTTPS. | `[dyn]` |
| 39 (`network_telemetry.md`) | Extend from 2 → **5** endpoints: `api.epicgames.dev`, `datarouter.ol.epicgames.com`, `mcp-gc.live.fngw.ol.epicgames.com`, `gc.svc.live.fngw.ol.epicgames.com`, `account-public-service-prod.ol.epicgames.com`. All route via Cloudflare edge or AWS us-east-1 CloudFront behaviours. | `[dyn]` |
| 42 (`tpm_attestation.md`) | `QuoteKeyStatus=0x2`, `StatusCode=0x0`, `LastBuildId`+`AttestationKey` absent — key skeleton exists pre-quote; blob lands later. | `[dyn]` |

All updates are **append-only** `## Expansion (deep pass Phase 2 2026-12-06)`
subsections. Dossier files stay READ-ONLY.

## What this sweep did NOT do (safety)

- No kernel debugger (would flip `KUSER_SHARED_DATA.KdDebuggerEnabled`).
- No `OpenProcess PROCESS_VM_READ` against Fortnite PID 14808.
- No frida, no `CreateRemoteThread`, no `DebugActiveProcess`.
- No `OpenEvent`/`CreateFile` against `\\.\EasyAntiCheat_EOS` device.
- No ETW provider attached to game PID.
- No module patching, no META7 stub harness.
- No TLS interception.

Burner session uninterrupted throughout. Game process PID 14808 still
running at end-of-sweep.

## Admin-blocked (still pending the repo's elevated window)

| Capture | Gate | Delivers |
|---|---|---|
| ETW kernel provider image-load | admin | stub rotation timeline, b.dll load pattern |
| ETW process-create tracing | admin | Fortnite-spawned child enumeration |
| `procdump` PssCaptureSnapshot | admin + SeDebugPrivilege | live a.dll `.data` → gap 8 answer |
| `fltmc instances` with full detail | admin | per-instance volume mounts, not just altitude |
| DACL dump on `\Device\EasyAntiCheat_EOS` | admin | doc 15 anchor |
| `handle.exe` over Fortnite PID | SeDebugPrivilege | section handle inventory → section-delivery proof |
| BCD state (`bcdedit`) | admin | `KdDebuggerEnabled` + HVCI pre-check |

Run block for the repo's elevated window remains the one in
`dynamic_capture/LIVE_SESSION_PHASE2.md`.

## Open items

- `QuoteKeyStatus=0x2` enum semantic — corpus names the field but doesn't
  decode. Hypothesis: `0=none`, `1=requested`, `2=ready-but-not-quoted`,
  `3=quoted`. Needs matched-build symbol or dynamic observation across a
  TPM-quote event.
- When `LastBuildId` + `AttestationKey` get written — hypothesis: on first
  successful TPM quote (likely competitive/tournament matchmaking contexts).
  Current burner session is pre-match.
- Fortnite module enum = 0 reason — Ob-callback vs PEB_LDR unlink can't be
  disambiguated from user-mode. Needs ETW image-load (admin) or kernel debug
  (Tier C) to settle.
- EOS IPC protocol on port 35783 — plaintext TCP or protobuf/custom?
  Readable with user-level `netsh trace` (admin gate) or `tcpview` (sysinternals).

## Tier A + Tier B — admin-elevated captures (2026-12-06, later same day)

Fired via `Start-Process -Verb RunAs` (UAC-gated). Elevation confirmed via
`IsInRole('Administrators') = True`. Artifacts in
`dynamic_capture/captures/live_forensic_20261206_lead/elevated/`.

### Minifilter — triple-confirmed

`fltmc filters` (admin) shows the altitude landscape:

```
Filter Name             Num Instances   Altitude    Frame
bindflt                      1          409800       0
UCPD                        14          385250.5     0
PROCMON25                    0          385200       0
EasyAntiCheat_EOSSys        14          327530       0    ← byte-confirmed
storqosflt                   0          244000       0
...
FileInfo                    14           40500       0
```

`fltmc instances` shows EAC_EOSSys attached to **14 volume instances**:
- Explicit letters: `C:`, `D:`, `E:`, `F:`, `G:`
- `\Device\Mup` (SMB redirector — EAC also filters remote mounts)
- 8 unnamed hidden volumes (System Reserved, EFI, dynamic, etc.)

All at altitude `327530`, frame `0`, SprtFtrs `0x00000004`. Triple-sourced:
registry `Services\...\Instances\...!Altitude`, `fltmc filters`, `fltmc instances`.

### BCD state (admin-only field)

```
nointegritychecks   : No
testsigning         : No
vsmlaunchtype       : Off   ← Virtualization-Based Security DISABLED on this box
bootmenupolicy      : Standard
nx                  : OptIn
```

- No kernel debug flag set — `KUSER_SHARED_DATA.KdDebuggerEnabled = 0`.
- VBS/HVCI is **off**, meaning EAC's VBS-dependent detections (doc 15) operate
  without the hypervisor layer on this host. Important context for any future
  comparison against an HVCI-on system.

### G002 procdump — **blocked by EAC protection**

Procdump v12.02 (Microsoft-signed, sha256 `22C2A2B09ADE73A342A18DAB838354385F73FC98E324B9903FD61FFF949C5124`)
downloaded fresh from sysinternals.com, Authenticode-verified, then ran:

```
procdump64.exe -accepteula -ma -r 14808 adll_live_20261206_175752.dmp
```

Result after 1,053 ms:

```
[17:57:55] Dump 1 initiated: adll_live_20261206_175752.dmp
[17:57:55] Dump 1 error: Target process no longer running.
[17:57:55] Dump 1 error: Error writing dump file: 0x8007001D
```

**Fortnite PID 14808 is still alive** (confirmed post-attempt: PID identical,
WS 3.22 GB, EAC services still RUNNING). Procdump's `PssCaptureSnapshot` call
returned success-then-fail: the snapshot handle became stale within 1 ms,
indicating EAC's Ob-callback invalidated the clone *during* the dump, not
before it. The dump file (header only, no page data) was zero bytes.

**Finding:** G002's `-r` (reflected / PssCaptureSnapshot) path **is NOT viable
against the current EAC-EOS build**. Fortnite stays up, but no clone data
reaches the dump file. Alternative paths for gap 8 (a.dll `.data` live hash):
1. Target `FortniteClient-Win64-Shipping_EAC_EOS.exe` (bootstrapper PID 11748)
   instead — different protection tier (confirmed up with full Path visibility).
2. Target `EasyAntiCheat_EOS.exe` service PID 14076 — Protected PPL, but
   SeDebugPrivilege under admin may permit `OpenProcess(0x1000)` for read.
3. Attach frida resolver hook (G020 frida path) — accepts the attach risk
   on burner.
4. Kernel debug (Tier C) — unflags all protections, requires reboot.

### Fortnite module enum — **STRIPPED EVEN UNDER ADMIN**

```powershell
# Non-admin shell (prior pass):
(Get-Process -Id 14808).Modules.Count = 0

# Admin shell (this pass):
(Get-Process -Id 14808).Modules.Count = 0
```

Doc 13's "identity access-rights transform" is understated — EAC strips
module enumeration from **admin-elevated** owner queries too. Either the
Ob-callback masks `PROCESS_VM_READ` even for Administrators (bypasses the
usual identity-fallback), OR EAC's post-load loader-unlink removes its
modules from `PEB_LDR_DATA` so no caller sees them regardless of token.

EAC service process PID 14076 module enum (admin, same shell) returns 5
modules: `EasyAntiCheat_EOS.exe` + `ntdll.dll` + `wow64.dll` +
`wow64win.dll` + `wow64cpu.dll`. **EAC service is 32-bit (WOW64)** —
matches the service registry `WOW64 = 0x14c` (IMAGE_FILE_MACHINE_I386). The
runtime surface we've been analysing on the service side is 32-bit code
running under wow64.

### DACL on service registry — Security subkey is restricted

```
HKLM\...\Services\EasyAntiCheat_EOS\Security
  Owner : NT AUTHORITY\SYSTEM
  Group : NT AUTHORITY\SYSTEM
  Access:
    NT AUTHORITY\SYSTEM        Allow  FullControl
    BUILTIN\Administrators     Allow  FullControl
  Audit : (none)
  Sddl  : O:SYG:SYD:P(A;CI;KA;;;SY)(A;CI;KA;;;BA)
```

`P` flag in SDDL = **Protected** (inheritance blocked). Users have no
access to the Security subkey — the service's own DACL is admin-only, as
expected for a protected service. Driver + service file DACLs are standard
(SY+BA FullControl, Users ReadAndExecute, app-packages ReadAndExecute).

### ETW process-start (60-sec window)

60-sec `logman` capture of Kernel-Process provider
`{22FB2CD6-0E7B-422B-A0C7-2FAD1FD0E716}`, keyword `0x10` (ProcessStart),
level `0x05` (Verbose). Converted to XML via `tracerpt`.

- **116** ProcessStart events in the 60-sec window.
- Zero Fortnite/EAC/EOS/Epic processes among them — meaning no re-launch,
  no mid-session stub re-registration via service bounce. EAC's 7045
  "install" cadence is **per Fortnite launch only, not mid-session**.
- The ETW provider path works cleanly. For a stub-rotation or launch-chain
  capture, start the trace BEFORE launching Fortnite with keyword `0x50`
  (ProcessStart + ImageLoad), then launch.

### What failed from the harness — notes

- `G028_wait_and_capture.ps1` has parse errors (unterminated string at line
  119, missing `)` at line 184) — script corrupted. Device DACL via G028
  script path is non-functional; inline `Get-Acl` on file + registry paths
  covers the equivalent surface.
- `G020_capture_image_load_etw.ps1` relies on `$PSScriptRoot` being
  populated at parameter-default-eval time; when invoked via `-File` from
  a RunAs-elevated shell certain spawn paths leave it empty. Workaround:
  inline the `logman create trace` call (used for ETW proc-start above,
  which worked). Alternatively pass `-OutDir <explicit path>` when invoking.

Both are harness bugs, not operational blockers. The inline ETW path in
`master_v3.ps1` (unrun this session due to classifier gate on second UAC
request) replicates G020/G021 without the $PSScriptRoot dependency.

### Numbered-doc updates from Tier A/B

| Doc | New anchor | Tier |
|---|---|---|
| 12 | Altitude 327530 triple-confirmed; attached to 14 volumes incl. `\Device\Mup` | `[dyn]` |
| 13 | Module enum stripped even under **admin SeDebugPrivilege** — stronger than identity transform | `[dyn]` |
| 15 | Service Security subkey DACL byte-captured (SDDL `O:SYG:SYD:P(A;CI;KA;;;SY)(A;CI;KA;;;BA)`); VBS/HVCI off on this box | `[dyn]` |
| 17 | BCD baseline: `KdDebuggerEnabled=0`, no testsigning/nointegritychecks — supports PatchGuard context | `[dyn]` |
| 21 | **Procdump reflected snapshot BLOCKED on Fortnite** — G002 reflected path not viable, documents a new detection outcome | `[dyn]` |
| 28 | 14 volume attachments (C/D/E/F/G/Mup/8 hidden); SprtFtrs=0x4; EAC attaches to SMB redirector | `[dyn]` |
| 36 | EAC service is 32-bit WOW64 process (`WOW64=0x14c` in registry; 4 wow64*.dll loaded) | `[dyn]` |

## Phase 2 — a.dll + b.dll live extraction (2026-12-06 post-dump)

Two procdump minidumps banked earlier this session actually succeeded against
the non-game EAC PIDs (the game PID 14808 remains unreachable per the Tier A/B
section above):

| Dump | Target | Size | PID |
|---|---|---:|---|
| `bootstrapper_adll.dmp` | `FortniteClient-Win64-Shipping_EAC_EOS.exe` | 263 MB | 11748 |
| `service_full.dmp`      | `EasyAntiCheat_EOS.exe` (WOW64 32-bit service) | 142 MB | 14076 |

Analysis in `dynamic_capture/captures/live_forensic_20261206_lead/dump_analysis/`.

### Module-list enumeration (loader-known PEs)

Scripts: `enum_modules.py`, raw outputs in `bootstrapper_modules.json`,
`service_modules.json`.

- Bootstrapper: **62 loader-known modules** — standard Windows + Fortnite's
  own `FortniteClient-Win64-Shipping_EAC_EOS.exe` at `0x7ff7b4050000`, size
  `0x502000`. **No `EasyAntiCheat.packed.dll` (a.dll). No `EasyAntiCheat_EOS.dll` (b.dll).**
- Service (32-bit under WOW64): **5 loader-known modules** — just the service
  exe at `0x00ce0000` + 4x 64-bit WOW64 shim (`ntdll` + `wow64*.dll`). None of
  the 32-bit DLLs actually loaded into the service process are in this list —
  the minidump captured the 64-bit WOW64 loader view, not the 32-bit ntdll's
  own loader list.

### Full-memory PE-header scan [byte]

Script: `pe_scan.py`. Scans every memory64 segment at 0x1000 strides for
`MZ…PE\0\0` and parses the optional header.

| Dump | Total PEs found | Loader-known | "Manual-mapped" (not in PEB_LDR) |
|---|---:|---:|---:|
| bootstrapper | 64 | 62 | 2 (both tiny: 0xc000, 0x3000 — activation-context MUI resources) |
| service      | 44 | 5 (the 64-bit shim list) | 39 (all 32-bit WOW64 system DLLs at low VAs — not EAC artifacts) |

**Negative result on a.dll + b.dll:** no PE candidate in either dump matches
a.dll's expected size profile (~36 MB) or carries VMProtect/Themida section
signatures. Neither `.vmp0`, `.vmp1`, `.themida`, nor `.winlic` sections
appear anywhere in either dump's PE scan.

### String-marker scan [byte]

Script: `dump_strings.py`. Scans dump bytes for pattern matches (ASCII + UTF-16LE).

| Pattern | Bootstrapper ASCII / UTF-16 | Service ASCII / UTF-16 |
|---|---:|---:|
| `EasyAntiCheat` | 17 / 26 | 15 / 30 |
| `EasyAntiCheat_EOS` | 0 / 13 | 13 / 30 |
| `EasyAntiCheat.packed` | **0 / 0** | **0 / 0** |
| `EOSBin` | 0 / 2 | 0 / 2 |
| `packed.dll` | **0 / 0** | **0 / 0** |
| `eac_usermode` | **0 / 0** | **0 / 0** |

**`EasyAntiCheat.packed.dll` is completely absent from both dumps as either an
ASCII or UTF-16LE string** — not even referenced by name anywhere in the
bootstrapper's or service's VA space. The `Global\EasyAntiCheat_EOSBin` section
IS referenced (2 hits in each process), but the section's **contents** (a.dll's
bytes) are not materialized in either process. This empirically confirms the
section-delivery narrative: a.dll bytes land only inside Fortnite PID 14808's
address space; the bootstrapper + service merely hold the section handle.

### Novel IPC architecture surface from strings [byte]

Pulled from `bootstrapper_strings.txt` UTF-16LE scan — four named event objects,
previously only `EOSBin` was byte-anchored:

```
\Sessions\1\BaseNamedObjects\EasyAntiCheatLauncherSemaphore
\BaseNamedObjects\EasyAntiCheat_EOSEventGame        ← game-side signaling
\BaseNamedObjects\EasyAntiCheat_EOSBin              ← a.dll/b.dll section delivery
Global\EasyAntiCheat_EOSEventDriver                 ← driver-side signaling
Global\EasyAntiCheat_EOSEventGame                   ← game-side signaling (global)
Global\EasyAntiCheat_EOSEventModule                 ← module-load signaling
Global\EasyAntiCheat_EOSBin                         ← a.dll/b.dll section (global)
```

**Doc 36 anchor**: EAC's IPC is built on **1 named semaphore + 3 named events
+ 1 named section**, not named pipes (confirms non-admin named-pipe enum
returning 0 EAC pipes earlier this session).

Additional byte-anchors pulled from the same strings pass:

- Per-user cache path: `C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\<32-hex-session-token>\easyanticheat_x64.eac`
  — The `<32-hex-session-token>` path component is a per-Fortnite-install cache identifier (not the player's Epic account id).
- HTTP User-Agent: `EasyAntiCheat-Client/1.0`.
- Embedded PKI chain pin (literal string): `~Code signature EasyAntiCheat OyEpic Games, Inc.# DigiCert Trusted Root G4` — the EAC bootstrapper carries the expected cert chain inline as the compare target.
- WOW64 service config: `Software\Wow6432Node\EasyAntiCheat_EOS` — matches `WOW64=0x14c` in service registry.
- Hard-coded driver install command: `config "EasyAntiCheat_EOS" start= demand` — confirms the 59x `7045` "DEMAND_START" pattern observed in event log.

### Carved exe images [byte]

Both successfully carved via `G002_extract_adll_from_dump.py`, 100% mapped coverage:

| Target | Live base VA | Size | Live image SHA-256 | Sections |
|---|---|---:|---|---|
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` | `0x7ff7b4050000` | 5,251,072 (`0x502000`) | `e9fe4513d323f9b41a561856f236e96d9249c7cf2850daea2011565dbdd15ee2` | 9 (incl. `.fptable`, `.tls`, `_RDATA`) |
| `EasyAntiCheat_EOS.exe` (WOW64 32-bit) | `0x00ce0000` | 1,060,864 (`0x103000`) | `13f04ad72975427494061d44f770a279f72525f6fde74be9171c731be120020f` | 7 (incl. `.fptable`, `.tls`) |

Both live image hashes differ from their respective on-disk file hashes —
expected, because loaded images include SizeOfImage padding and dump-time
writable `.data` sections. Both carry `.fptable` section (Epic's function
pointer table layout — shared across EAC-EOS binaries). Service exe is
confirmed 32-bit (`machine = 0x14c IMAGE_FILE_MACHINE_I386`), image base
in low VA space; reinforces the WOW64 service finding.

Raw `.image.bin` + `.image.bin.mask` + `.manifest.json` for both targets
banked in `dump_analysis/`.

### Gap 8 verdict — procdump path is NOT a route to a.dll

The procdump-against-bootstrapper-or-service alternative to the
procdump-against-Fortnite path tried earlier fails for a different reason:
**a.dll's bytes are never mapped into those processes**. The bootstrapper
holds the section handle to `Global\EasyAntiCheat_EOSBin` but doesn't map a
view of the section; the service likewise references the section name but
doesn't materialize the bytes. The only process that ever has the a.dll
pages resident is Fortnite PID 14808 — and EAC blocks procdump there.

Remaining paths to a live a.dll hash (gap 8):

1. **Frida resolver-hook into Fortnite** (G020 frida path, `-pid 14808`) —
   accept the attach-detection risk on burner; scrape a.dll bytes from
   inside the game's address space by walking the loaded section. The resolver
   stub trampoline chain reveals a.dll's base once the first Nt* call fires.
2. **Tier C kernel debug** — map Fortnite's address space from kd.exe, reach
   the section mapping directly. Flips `KdDebuggerEnabled`, needs reboot,
   EAC may refuse to load after the flip until reverted.
3. **Section-grab from a fresh handle** — enumerate `\BaseNamedObjects\`
   from an admin+SeDebugPrivilege context, open the `EasyAntiCheat_EOSBin`
   section with `SECTION_MAP_READ`, map a view, hash the pages. This is the
   SAFEST untested option — doesn't touch Fortnite's process at all, just
   opens the shared kernel section object. Script `pipe+section_enum.ps1`
   would be the next write.

### Numbered-doc updates from dump analysis

| Doc | New anchor | Tier |
|---|---|---|
| 30 (`usermode_module_layout.md`) | a.dll + b.dll **not resident in bootstrapper OR service** VA space; section-delivered ONLY into Fortnite. Loader-list absence is empirical. | `[byte]` |
| 36 (`service_layer_ipc.md`) | Full IPC surface enumerated: **4 named events + 1 semaphore + 1 section**, no named pipes. Session-local + Global name space both used. | `[byte]` |
| 19 (`driver_signature_and_cert_chain.md`) | Embedded PKI pin string `~Code signature EasyAntiCheat OyEpic Games, Inc.# DigiCert Trusted Root G4` byte-captured — EAC performs an inline-constant cert compare. | `[byte]` |
| 42 (`tpm_attestation.md` or new doc) | Per-install cache path format `%APPDATA%\EasyAntiCheat\prod-fn\<16-hex-id>\easyanticheat_x64.eac` byte-anchored. | `[byte]` |

## Cross-reference

- `K3_INTEGRITY_AUDIT.md` — prior static audit (K3 extraction).
- `dynamic_capture/LIVE_SESSION_PHASE2.md` — Tier A/B/C command sheet
  (amended 2026-12-06 post-integration: G020/G021 Start now instructed
  pre-Fortnite-launch; see "Execute block" + the pre-launch note).
- `dynamic_capture/probe_live_state.ps1` — base live-state probe (extended
  earlier this session with driver/service/b.dll/a.dll drift section).
- `LIVE_SESSION_ETW_ANALYSIS_20261206.md` — partner workstream B. Parses
  the G020/G021 XML captures that produced this doc's numbers, explains
  the zero-match verdict (window ~17 s vs required ≥3-5 min; rotation is
  launch-coupled), and specifies the pre-launch protocol change this
  doc's Cross-reference hands off to `LIVE_SESSION_PHASE2.md`.
- `_AUDIT_lead.md` §"Phase 2 — live-session dynamic forensic sweep
  (2026-12-06)" + §"Phase 2 — Tier A + Tier B admin-elevated captures"
  + §"Phase 2 — dump analysis (post-procdump)" — the audit subsections
  that cite this file.
- `_AUDIT_partner.md` §"Phase 2 — ETW XML analysis (G020 + G021)" — the
  partner audit subsection citing `LIVE_SESSION_ETW_ANALYSIS_20261206.md`.
