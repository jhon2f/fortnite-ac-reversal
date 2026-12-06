# META9 — Active server-policy probe

## Gap

**META9 (dynamic-only).** EAC's `SystemConfigSanctionCheck` ready-up
phase is gated on a server-pushed config/policy blob that the service
and launcher fetch at runtime. Static reverse of the four binaries
(`EasyAntiCheat_EOS.sys`, `EasyAntiCheat_EOS.exe`,
`EasyAntiCheat.packed (1).dll`, `EasyAntiCheat_EOS.dll`) hits an
inherent ceiling at ~70-80%:

- The CDN endpoint `modules-cdn.eac-prod.on.epicgames.com` is **not**
  present as plaintext in any of the four binaries — it is assembled
  at runtime (confirmed in `EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md`
  §31S l.3).
- The signed module bytes at
  `%APPDATA%\EasyAntiCheat\prod-fn\<deployment>\easyanticheat_x64.eac`
  and the companion `.metadata` blob are delivered by that endpoint at
  runtime.
- The b.dll error catalog contains `error_system_configuration` (byte-
  verified at `EasyAntiCheat_EOS.dll .rdata + 0x3036a6`) — the agent-
  side counterpart of Fortnite's
  `EAntiCheatReadyUpErrors::SystemConfigSanctionNotMet`. Which exact
  system-config field each row of the server policy maps to (Secure
  Boot? HVCI? TPM? Kernel DMA Protection? regional allowlist?) is not
  observable from the binary alone.

This recipe closes that gap by capturing the blob live.

## Files in this recipe

| File | Role |
|---|---|
| `META9_capture_policy_probe.ps1` | Elevated capture orchestrator — four parallel taps |
| `META9_extract_policy_blob.py`   | Offline post-processor — turns the raw taps into a Markdown dossier |
| `META9_run.bat`                  | One-click UAC-elevated entry point |
| `META9_README.md`                | This file |

## What the capture does, tap by tap

### Tap 1 — Schannel-bypass plaintext (primary source for service traffic)

`netsh trace start scenario=InternetClient` with these providers:

| GUID | Provider | Why |
|---|---|---|
| `{A70FF94F-570B-4979-BA5C-E59C9FEAB61B}` | WinINet-Capture | Emits HTTP request/response **bodies in plaintext** before Schannel encrypts them. This is the only reliable way to see the EAC service's HTTPS traffic — it does its own cert pinning via `CertVerifyCertificateChainPolicy`, so mitmproxy-style approaches fail without a Frida hook, which is out of scope here. |
| `{43D1A55C-76D6-4F7E-995C-64C711E5CAFE}` | WinINet | Request/response metadata, timing |
| `{7D44233D-3055-4B9C-BA64-0D47CA40A232}` | WinHttp | Alternate HTTP stack (service uses this via libcurl + Schannel) |
| `{50B3E73C-9370-461D-BB9F-26F32D68887D}` | WebIO | Low-level HTTP I/O events |
| `{91CC1150-71AA-47E2-AE18-C96E61736B6F}` | Schannel-Events | Handshake metadata — used to cross-reference which TLS session each HTTP body belongs to |

### Tap 2 — Ciphertext backup (pktmon TCP/UDP 443) + SSLKEYLOGFILE

`pktmon` captures the raw encrypted packets on TCP 443 and UDP 443
(QUIC). In parallel, `SSLKEYLOGFILE` is set in the current shell so
any child process that honours it (Epic Games Launcher's CEF
runtime, libcurl-OpenSSL, Go, Node, modern Python-requests) writes
TLS master secrets to a session-scoped log. `tshark` later combines
the pcap and the keylog to decrypt what it can. The EAC service
specifically does **not** honour `SSLKEYLOGFILE` — it uses Schannel
directly — so tap #1 is the fallback for its traffic. This tap is
primarily for correlation and for peer traffic (Epic launcher
telemetry, EOS SDK).

### Tap 3 — Filesystem delta (ground-truth capture of the policy blob)

Before the probe, `META9_capture_policy_probe.ps1` snapshots:

- `%APPDATA%\EasyAntiCheat\<ProductId>\<DeploymentId>\easyanticheat_x64.eac`
- `%APPDATA%\EasyAntiCheat\<ProductId>\<DeploymentId>\easyanticheat_x64.eac.metadata`

into `<session>\baseline\`, with SHA-256 for each. After the probe
the same files are snapshotted into `<session>\post_run\`. Any byte
difference is server-pushed content. The `.metadata` blob is small
and typically carries the policy — `META9_extract_policy_blob.py`
runs a full triage on it (type sniff, JSON parse, policy-marker
scan).

### Tap 4 — Phase-anchor log tail

The EAC bootstrapper writes
`%APPDATA%\EasyAntiCheat\<ProductId>\<DeploymentId>\anticheatlauncher.log`.
Format verified against a live log on this host:

```
[09:24:06:460] [Windows] [EAC Bootstrapper] [Info] Connecting to URL:
  https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/<deployment>/win64
[09:24:07:126] [Windows] [EAC Bootstrapper] [Info] Connect result:
  No error (0) Response Code: 200 Destination IP: 13.35.78.13
[09:24:09:785] [Windows] [EAC Bootstrapper] [Info] Launcher finished with: 301,
  'Easy Anti-Cheat successfully loaded in-game'.
```

These lines are the ground-truth anchor that a policy/module fetch
happened. The script tails the log in a background job, writes each
match into `phase_anchors.csv`, and uses the `module_loaded` anchor
to auto-close the capture window ~15 s later (controlled by
`-PostAnchorWait`).

## Prerequisites

- **Administrator privileges** required by both `netsh trace` and
  `pktmon`. Run `META9_run.bat` (it UAC-elevates automatically) or
  launch PowerShell as Administrator and run the `.ps1` directly.
- **Windows 11 native tools** that must be present:
  - `netsh.exe` (System32) — always present
  - `pktmon.exe` (System32) — always present on Win10 1809+
  - `powershell.exe` — always present
- **Optional**: `tshark.exe` at
  `C:\Program Files\Wireshark\tshark.exe`. Install from
  <https://www.wireshark.org/download.html> if absent. Without it the
  raw `.etl` files are still captured; run
  `META9_extract_policy_blob.py` later once tshark is installed.
- **EAC deployment must exist on disk**. For Fortnite that means the
  game has been launched at least once, so
  `%APPDATA%\EasyAntiCheat\prod-fn\<deployment>\` is populated. On
  this host that is:
  `%APPDATA%\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\`.
- **An EAC-protected title** to launch during the capture window
  (Fortnite is the canonical test case). The probe is read-only — it
  does not modify, patch, hook, or inject into the game or EAC.

### No third-party tools beyond optional tshark

No Frida, no Triton, no mitmproxy are used by this recipe. Every tool
invoked is a Windows-native binary from `System32` or a signed
Wireshark release. This is deliberate — the EAC service pins certs
internally, so a mitmproxy-style path would also need in-process
hooking, which is out of scope for a **capture** recipe.

## How to run

### Fastest path (one-click)

1. Make sure Fortnite is **not** running.
2. Double-click `META9_run.bat` (it UAC-elevates).
3. The capture window prints `*** CAPTURE ACTIVE ***`. Switch to
   Epic Games Launcher and click PLAY on Fortnite.
4. Wait for the anti-cheat splash → the game window → ready-up. The
   capture window auto-stops ~15 seconds after it sees the launcher's
   `successfully loaded in-game` message. It then runs tshark and
   writes artifacts.
5. Run the extractor:
   ```
   python C:\Users\user\Downloads\eac\dynamic_capture\META9_extract_policy_blob.py --session "C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>_META9"
   ```
   It prints the artifact paths and writes
   `artifacts\META9_policy_report.md` + `META9_summary.json`.

### Manual path (full control)

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File ^
    "C:\Users\user\Downloads\eac\dynamic_capture\META9_capture_policy_probe.ps1" ^
    -DeploymentId 62a9473a2dca46b29ccf17577fcf42d7 ^
    -DurationSeconds 120 ^
    -NoAutoStop
```

### Script parameters

`META9_capture_policy_probe.ps1`:

| Param | Default | Purpose |
|---|---|---|
| `-CaptureRoot`     | `C:\Users\user\Downloads\eac\dynamic_capture\captures` | Where sessions land |
| `-EacCacheRoot`    | `%APPDATA%\EasyAntiCheat`                                 | Where to find the deployment dir |
| `-ProductId`       | `prod-fn`                                                 | Fortnite's product id |
| `-DeploymentId`    | auto-detected                                             | Override if multiple deployments present |
| `-DurationSeconds` | `0` (= run until anchor or ENTER)                         | Hard capture cap |
| `-PostAnchorWait`  | `15` s                                                    | Seconds to keep capturing after `module_loaded` |
| `-NoAutoStop`      | off                                                       | Ignore the auto-stop anchor |
| `-SkipPktmon`      | off                                                       | Drop the ciphertext tap |
| `-SkipNetsh`       | off                                                       | Drop the plaintext tap |

## How long it takes

- Capture window itself: typically **10-30 seconds** of real time.
  The probe starts the taps, you click PLAY in the launcher, the
  bootstrapper fetches the module from CDN (observed ~678 ms on this
  host for the 36 MiB payload), and the `module_loaded` anchor fires.
  The script auto-stops 15 s after that unless `-NoAutoStop` is set.
- Teardown: `netsh trace stop` writes the ETL and typically takes
  **10-30 seconds**. `pktmon stop` is instant.
- tshark decrypt pass: proportional to pcap size. For a ~2 min capture
  of Fortnite boot, expect ~20-60 seconds of post-processing.
- Total wall-clock: usually **under 2 minutes** for the capture phase,
  plus however long you spend watching Fortnite reach ready-up.

## Where output lands

```
C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>_META9\
    session.json                      -- machine-readable session record
    META9.log                         -- PowerShell transcript
    sslkeylog.txt                     -- NSS keylog from children (may be empty for Schannel-only consumers)
    wininet.etl                       -- netsh trace output
    pktmon.etl                        -- pktmon raw capture
    pktmon.pcapng                     -- pktmon ETL after etl2pcap
    netsh_start.log / netsh_stop.log  -- netsh console transcripts
    etl2pcap.log                      -- pktmon etl2pcap transcript
    phase_anchors.csv                 -- timestamped launcher-log anchor hits
    baseline\
        easyanticheat_x64.eac            (pre-run snapshot)
        easyanticheat_x64.eac.metadata   (pre-run snapshot)
    post_run\
        easyanticheat_x64.eac            (post-run snapshot)
        easyanticheat_x64.eac.metadata   (post-run snapshot)
    artifacts\
        launcher_log_delta.txt           -- just the new log lines
        tls_plaintext.txt                -- tshark -V decrypt dump (keylog consumers only)
        http_objects\                    -- tshark --export-objects http
        http_requests.tsv                -- request index
        sni_hosts.txt                    -- SNI inventory
        wininet_events.txt               -- tshark etwdump -V
        wininet_payloads.tsv             -- just the WinINet-Capture user_data blobs
        wininet_bodies\                  -- reassembled plaintext bodies (from extractor)
        META9_policy_report.md           -- extractor's final dossier
        META9_summary.json               -- extractor's machine-readable summary
```

## What the script does NOT do (safety contract)

- No binary patching. META9 is read-only.
- No service tampering. `EasyAntiCheat_EOS` service is not stopped,
  restarted, reconfigured, or hooked.
- No kernel-driver changes. `EasyAntiCheat_EOS.sys` is untouched.
- No root-CA install. No mitmproxy. No cert store modification.
- No proxy registry edits (`HKCU:\...\Internet Settings` is
  untouched).
- No stub-rotation patch (META9 does **not** inherit the META7
  usermode-stub overwrite pattern — no `C:\Windows\System32\eac_usermode_*.dll`
  is read, written, or replaced). The one-liner "if META7-like, add a
  reversal step" in the task spec therefore has nothing to reverse on
  this gap.
- No outbound network connections from the script itself. It observes
  traffic the game + launcher + service generate; it never originates
  traffic.
- No upload of captured material anywhere. Everything is local-only
  under `C:\Users\user\Downloads\eac\dynamic_capture\captures\`.

## Reversibility / disaster recovery

Nothing the probe does persists past the capture window — but if the
PowerShell process is killed before cleanup runs, you can restore the
system by hand with two commands in an elevated shell:

```powershell
netsh trace stop
pktmon stop
pktmon reset
```

That is a complete restore. There is no on-disk state to undo (no
registry, no services, no file replacement). The `SSLKEYLOGFILE`
environment variable is set only inside the capture script's own
process and dies with it.

## Verification posture (what counts as byte-verified)

- **Byte-verified:** the launcher-log delta content, filesystem-delta
  SHAs, raw ETL / pcap bytes, extracted HTTP body bytes.
- **Byte-verified at capture layer, inferred at schema layer:** the
  policy-marker name list used by the extractor is derived from static
  b.dll strings (`error_system_configuration`, etc.) and Fortnite's
  `EAntiCheatReadyUpErrors` enum. It is a working hypothesis for
  *which* fields the blob may expose; the extractor flags matches but
  does not claim a schema. Any schema claim stays **inferred** until a
  decoded blob is captured and demonstrably carries that field.
- The `.metadata` blob's internal format (JSON? TLV? signed envelope?)
  is unknown from static analysis alone and is reported as observed by
  the extractor — JSON if it parses, binary with policy-marker hits if
  it doesn't, plain `binary` otherwise.

## Expected classes of finding

1. **Null result:** `signed_eac_changed=false` and
   `metadata_changed=false`. The deployment cache was already up to
   date — the CDN returned 304 Not Modified or the launcher used its
   local cache. The log delta will still show a `Connecting to URL`
   line and a `Connect result: ... Response Code: 304` anchor,
   confirming the probe fired. The response body is empty by design;
   the "policy" in this case is the cached `.metadata` blob already
   snapshotted. Re-run after clearing the cache dir to force a fresh
   pull.
2. **Module refresh only:** `signed_eac_changed=true`,
   `metadata_changed=true`. The server pushed a new signed module AND
   an updated metadata blob. The metadata triage is the primary output.
3. **Metadata refresh only:** `signed_eac_changed=false`,
   `metadata_changed=true`. Policy update without a module rebuild —
   the cleanest observation of the policy delta.
4. **Readyup sanction fired:** `readyup_error` anchor appears. The
   launcher log + telemetry HTTP body will carry the specific sanction
   name (`error_system_configuration`, etc.) — cross-reference against
   the launcher state at that moment.

## Cross-reference anchors for future readers

- Related gap close: `G026_*` (TLS decryption recipe — this script
  builds on `G026_capture_tls.ps1`'s pktmon + SSLKEYLOGFILE core and
  `G026_netsh_wininet.ps1`'s WinINet-Capture provider set).
- Related dossier: `EAC_MASTER_DOSSIER.md §16.2` (`SystemConfigSanctionNotMet`
  server-pushed policy claim).
- Related dossier: `FULL_EAC_DUMP_NOV22_2026.md §14` (b.dll
  `error_system_configuration` sighting).
- Related dossier: `ANTICHEATLAUNCHER_LOG_CATALOG.md §20` (Connecting
  to URL log event).
- Related dossier: `MASTER_VERIFICATION_STATUS.md` (byte-verified
  claim index).

## Gap-close outcome (after one real run)

The script produces a byte-verified evidence package. The extractor
then emits `META9_policy_report.md` that either:

- confirms the policy blob's schema (fields visible in at least one of
  the three evidence streams), closing META9 to >90%, OR
- reports a null result with an exact reason (304, cache hit, service
  did not reach ready-up), keeping META9 at the 70-80% static ceiling
  but explaining exactly why.

Either outcome is a byte-verified result, not speculation.
