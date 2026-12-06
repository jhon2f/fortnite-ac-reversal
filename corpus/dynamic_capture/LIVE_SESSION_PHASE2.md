---
title: Phase 2 — Live Session Command Sheet (burner, Fortnite already open)
layer: meta
status: final
last_updated: 2026-12-06
---

# Phase 2 — Live Session Command Sheet

Tight, ordered command block for running Tier A + Tier B dynamic
capture against the **currently open burner Fortnite session**.
Tier C (kernel debug, `bcdedit /debug on`) is explicitly deferred.
Reason: enabling kernel debug flips
`KUSER_SHARED_DATA.KdDebuggerEnabled`, which EAC's pre-flight reads
(byte-verified in `EAC_COMPLETE_DETECTION_MAP.md`). We don't take
that cost mid-session.

## Pre-flight (DONE this pass — snapshot banked, extended 2026-12-06)

- Live-state probe ran twice: `captures/live_state_20261205_223715.txt`
  (initial, EOSSDK + bootstrapper + stub only) + fresh 2026-12-06 run
  with the extended drift section covering driver + service + b.dll + a.dll.
- Live Fortnite: `FortniteClient-Win64-Shipping` **PID 13792** (4.8-5.2 GB working set, real game).
- EAC bootstrapper child: `FortniteClient-Win64-Shipping_EAC_EOS` **PID 21692**.
- EAC service: `EasyAntiCheat_EOS` **PID 22684** (session-0 svc, protected).
- Driver: `EasyAntiCheat_EOSSys` STATE **RUNNING** (kernel).
- Build drift verdicts:
  - **EOSSDK** + **bootstrapper** DRIFT from Nov-25 pin (Fortnite updated).
  - **Stub** byte-identical across all 8 rotating basenames (`052c169c…`).
  - **Driver** MATCH at `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys` (`3eabcfe9…`) — docs 11-29's runtime VAs remain valid.
  - **Service** MATCH at same path (`0bbe6d48…`) — collected copy exists.
  - **b.dll** & **a.dll** not standalone on disk — section-delivered via `Global\EasyAntiCheat_EOSBin`; live hash requires G002 PssCaptureSnapshot against Fortnite PID.

**What drift changes for Phase 2:**

| Harness | Target | Drift impact | Tier-A/B decision |
|---|---|---|---|
| G020 ETW image-load | kernel ETW provider | 0 | safe |
| G021 ETW stub rotation | kernel ETW provider | 0 | safe |
| G028 DACL dump | `\Device\EasyAntiCheat_EOS` object | 0 (service object, not file-offset) | safe |
| G002 a.dll dump | `EasyAntiCheat.packed.dll` live mapping | diff target is live a.dll vs on-disk packed DLL — both drift together, diff is still valid | safe |
| G020 frida resolver hook | stub resolver `+0x1659` + 8 Nt* trampolines | **0 — stub is byte-identical** | safe |
| G017 EOS SDK trace | EOSSDK exports | exports resolved by name (`Module.getExportByName`), not RVA | safe |
| G024 procmon | system-wide filesystem/registry | 0 | safe |

## Execute block (Sam — one elevated PowerShell window)

```powershell
# One-time setup
cd 'C:\Users\user\Downloads\eac\dynamic_capture'

# --- Tier A (kernel-passive, zero EAC-visible surface) -----------------------

# A1. ETW image-load capture (idle 3-5 min of gameplay covers mid-session loads)
.\G020_capture_image_load_etw.ps1 -Action Start
# Play Fortnite 3-5 min (idle lobby is fine; combat is better for stub rotation)
.\G020_capture_image_load_etw.ps1 -Action Stop

# A2. ETW stub-rotation cadence (longer window = better stats; 15-60 min)
.\G021_capture_stub_rotation.ps1 -Action Start
# Keep playing / idle Fortnite. Rotation events happen on session boundaries.
.\G021_capture_stub_rotation.ps1 -Action Stop

# A3. DACL snapshot on the live EAC device object (no wait needed, service is RUNNING)
.\G028_wait_and_capture.ps1 -NoWait

# --- Tier B (brief attach, snapshot-based — acceptable on burner) ------------

# B0. ONE-TIME ONLY: pre-stage procdump offline (skip if tools\procdump64.exe already exists)
#     See the "Pre-stage procdump" section below for the exact commands.

# B1. Live a.dll dump via PssCaptureSnapshot (no debugger attach, no pause)
#     Target defaults to FortniteClient-Win64-Shipping.exe.
#     Produces: adll_live_<stamp>.dmp + .image.bin + .diff.txt
#     If probe says a.dll DRIFT: see "G002 reference decision rule" below first.
.\G002_capture_adll_live.ps1
```

## Pre-stage procdump (one-time, before first B1 run)

G002's first run fetches procdump from sysinternals and Authenticode-verifies
it (expected signer: `O=Microsoft Corporation`). If the burner is air-gapped
or you prefer to pre-cache the binary so B1 skips the network call forever:

```powershell
cd 'C:\Users\user\Downloads\eac\dynamic_capture'
New-Item -ItemType Directory -Path tools -Force | Out-Null
Invoke-WebRequest -Uri 'https://download.sysinternals.com/files/Procdump.zip' `
    -OutFile tools\Procdump.zip
Expand-Archive -LiteralPath tools\Procdump.zip -DestinationPath tools -Force
Remove-Item tools\Procdump.zip -Force
Get-AuthenticodeSignature tools\procdump64.exe |
    Select-Object Status, @{N='Signer';E={$_.SignerCertificate.Subject}}
# Expect:  Status=Valid    Signer contains "O=Microsoft Corporation"
```

Once `tools\procdump64.exe` exists and verifies clean, every subsequent G002
run uses the cached copy. Zero network calls, zero re-fetching.

## G002 reference decision rule (live-vs-Nov-20)

The default `-OnDiskReference` for G002 is
`C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll` — mtime Nov 20,
5 days older than the Nov-25 pin. The extended `probe_live_state.ps1` prints
the live a.dll hash and a MATCH/DRIFT verdict in its
`=== Live hash of driver + service + b.dll + a.dll ===` section.

- **MATCH** (hash identical): run `G002_capture_adll_live.ps1` unchanged.
  The resulting diff is pure runtime delta → direct Gap-8 answer.
- **DRIFT** (hash differs) OR **a.dll not on disk** (section-delivered,
  the current observed case): copy the live a.dll to a fresh reference
  path before running G002, then re-point `-OnDiskReference`:

  ```powershell
  # Section-delivered case: the only live a.dll is in-process. B1 itself
  # dumps the live mapping — the reference comparison is less informative
  # because the "on-disk" side has no matching file. Run G002 anyway to
  # bank the .dmp + .image.bin; the diff fails gracefully (reference missing)
  # and the dump artifacts are still usable for symbol analysis.

  # Alternate (standalone-on-disk case, if a.dll appears in a future build):
  $live = (Get-ChildItem 'C:\Program Files*\EasyAntiCheat*\',
                         'C:\Program Files\Epic Games\Fortnite' `
      -Recurse -Filter 'EasyAntiCheat.packed*.dll' `
      -ErrorAction SilentlyContinue | Select-Object -First 1).FullName
  if ($live) {
      $stamp = Get-Date -Format 'yyyyMMdd'
      Copy-Item $live "C:\Users\user\Downloads\eac\binaries\EasyAntiCheat.packed_live_$stamp.dll"
      .\G002_capture_adll_live.ps1 -OnDiskReference `
          "C:\Users\user\Downloads\eac\binaries\EasyAntiCheat.packed_live_$stamp.dll"
  }
  ```

As of 2026-12-06 probe: **a.dll is section-delivered** (not found under 5
searched install roots). Running G002 unchanged captures the in-memory
mapping, which is what Gap 8 (code-vs-data inside `.data`) actually needs;
the on-disk diff will report "reference missing" but the dump + carved
image are the primary deliverable.

## Execute block (optional, Tier B frida — RISK: brief user-mode attach)

Only run this after A1-A3 + B1 have landed clean. Frida uses
`CreateRemoteThread`-ish injection which EAC can observe. Burner
is the right place for it, but kick-on-attach is possible.

```powershell
# B2. Frida: hook stub resolver + the 8 Nt* trampolines, record allow/deny
#     Requires frida 17.26.x in the project venv.
cd 'C:\Users\user\Downloads\eac\dynamic_capture'
python G020_hook_resolver_frida.py --pid 13792

# B3. Frida: EOS-SDK AntiCheat API trace (55 exports resolved by name)
.\G017_capture.ps1 -Pid 13792
```

## Verification (Sam runs, shortest form)

```powershell
cd 'C:\Users\user\Downloads\eac\dynamic_capture'
Get-ChildItem captures\ -Filter '*.csv' | Sort LastWriteTime -desc | Select -First 8 | Format-Table Name,Length,LastWriteTime
Get-ChildItem captures\ -Filter '*.json' | Sort LastWriteTime -desc | Select -First 8 | Format-Table Name,Length,LastWriteTime
Get-Content captures\stub_rotation_*.txt | Select -First 60
```

Expected after Tier A:
- `eac_image_loads_*.csv` — non-empty (even 1 row = provider is wired)
- `stub_rotation_*.json` — populated with inter-birth intervals
- `G028_dacl_*.txt` — DACL / integrity-level dump

Expected after Tier B:
- `adll_live_<stamp>.dmp` (few hundred MB), `.image.bin` (a.dll
  SizeOfImage ≈ 1-2 MB), `.diff.txt` (top-N differing bytes)
- (B2) `*.api_status.csv` with exactly 8 rows (one per Nt* API),
  `*.caller_hist.csv` with caller-RIP distribution
- (B3) `G017_*.jsonl` — per-call EOS AntiCheat API traces

## My side (lead, no admin needed) — runs on completion

Once Sam says "done", I ingest the CSVs/JSONs into the numbered docs:

| Gap | Harness output | Numbered doc updated |
|---|---|---|
| 5 (b.dll init path) | `G020_*.api_status.csv` + `*.caller_hist.csv` | 30 (partner range — lead flags to partner) |
| 7 (callback attribution) | `stub_rotation_*.json`, `G028_dacl_*.txt`, `fltmc` out | 12 + 29 |
| 8 (a.dll .data nature) | `adll_live_*.diff.txt` | 30 (partner range) |
| stub rotation cadence | `stub_rotation_*.json` statistics | 31 (partner range) |
| resolver trust | `G020_*.caller_hist.csv` | 31 (partner range) |

Writes are append-only `## Expansion (deep pass Phase 2 2026-12-05)` subsections. Dossier files remain READ-ONLY.

## Risks and the "if captures look wrong" fallback

- **ETW rows = 0 after Stop** — provider was wired but no matching
  events fired in-window. Expected on a quiet session; extend window
  or play through a match boundary.
- **Fortnite kicks mid-run** — EAC caught something. Captures written
  incrementally; the partial `.etl` + `.csv` still parse. Note the
  kick in your next message; I'll read the partial.
- **procdump fails on PID 13792** — EAC has been observed to deny
  `PROCESS_VM_READ` on the game PID. Fallback: target
  `EasyAntiCheat_EOS.exe` (PID 22684, service) instead — which is
  what EAC guards less because it's its own trust-tier.
- **frida fails to attach** — EAC caught it. Expected to be possible.
  Kill the frida process and continue with A1-A3 output only.

## What this sheet does NOT do

- No kernel debugger (`kd.exe`, `windbg`) — would flip
  `KdDebuggerEnabled` and change EAC's pre-flight.
- No `bcdedit /debug on` — same reason.
- No hvci toggle (`G027_toggle_hvci.ps1`) — perturbs posture, separate
  experiment on a clean reboot.
- No `remove_mitm.ps1` — not touching TLS interception; libcurl +
  Schannel + pinned-public-key defeats casual MITM anyway.
- No `META7_patch_stub.py` — that's a stub-level modification
  harness, out of scope for discovery capture.
