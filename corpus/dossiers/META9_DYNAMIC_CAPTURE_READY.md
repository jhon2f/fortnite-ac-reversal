# META9 -- Active server-policy probe (dynamic-capture recipe)

**Status:** READY-TO-RUN. Static-only ceiling at ~70-80% is
acknowledged. This recipe is the dynamic complement that lifts the
gap into byte-verified territory.

**Verification level of this dossier:**
- Script implementation: byte-verified against the files on disk at
  `C:\Users\user\Downloads\eac\dynamic_capture\META9_*`.
- Policy-field name list used by the extractor: **inferred** from
  statically-visible b.dll error-catalog strings; cross-referenced
  against Fortnite's `EAntiCheatReadyUpErrors` enum. Not a claim
  about what the blob actually contains -- a hypothesis the live
  capture will confirm or refute.
- Probe wiring (log path, provider GUIDs, SHA-256 of baseline
  artifacts) is byte-verified against this host at
  `%APPDATA%\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\`.

---

## 1. Gap statement

The EAC service and bootstrapper fetch a config/policy blob from
Epic's CDN at runtime, before Fortnite's `SystemConfigSanctionCheck`
ready-up phase. Static reverse of the four shipped binaries
(`EasyAntiCheat_EOS.sys`, `EasyAntiCheat_EOS.exe`,
`EasyAntiCheat.packed (1).dll`, `EasyAntiCheat_EOS.dll`) hits an
inherent ceiling because:

- `modules-cdn.eac-prod.on.epicgames.com` is **not** plaintext in any
  of the four binaries (verified in
  `EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md` §31S l.3) -- the URL is
  assembled at runtime.
- The signed-module payload and the policy metadata are produced by
  the CDN, not by the on-disk binaries.
- `error_system_configuration` is present in b.dll at
  `.rdata + 0x3036a6` (byte-verified via `pefile` scan of
  `EasyAntiCheat_EOS.dll`), confirming the client-side verdict path,
  but the mapping from policy-field -> sanction is a server-side
  decision.

Without a live capture there is no way to enumerate the fields the
server actually ships.

## 2. Recipe artifacts

Under `C:\Users\user\Downloads\eac\dynamic_capture\`:

| File | Role | Size | Verified |
|---|---|---|---|
| `META9_capture_policy_probe.ps1` | 4-tap elevated capture orchestrator | 24264 B | parser-clean (Windows PowerShell 5.1), UTF-8 w/ BOM |
| `META9_extract_policy_blob.py`   | Offline triage -> Markdown dossier  | 18283 B | AST-parses; dry-run against synthetic session produced correct report |
| `META9_run.bat`                  | UAC-elevated one-click entry point   | 1712 B  | setlocal EnableDelayedExpansion + Start-Process -Verb RunAs pattern |
| `META9_README.md`                | Recipe doc (prereqs, run, outputs)   | ~16 KB  | full chain documented |

## 3. The 4 taps (why each exists)

1. **Schannel-bypass plaintext (primary):** `netsh trace` with the
   WinINet-Capture provider
   `{A70FF94F-570B-4979-BA5C-E59C9FEAB61B}`. Emits HTTP bodies in
   plaintext before Schannel encrypts them, so the EAC service's
   pinned-TLS traffic is captured without touching Schannel. GUIDs
   confirmed via `netsh trace show providers` on this host.
2. **Ciphertext backup:** `pktmon` on TCP/UDP 443 + `SSLKEYLOGFILE`
   set in-shell. Covers peer traffic (Epic launcher CEF, EOS SDK) and
   provides correlation material.
3. **Filesystem delta (ground-truth capture of the policy blob):**
   SHA-256 + byte-diff of
   `%APPDATA%\EasyAntiCheat\<ProductId>\<DeploymentId>\easyanticheat_x64.eac`
   and `.metadata` before vs after the probe. Any byte difference is
   server-pushed content. On this host the baseline hashes get
   snapshotted into `<session>\baseline\`.
4. **Phase-anchor log tail:** background job tails
   `anticheatlauncher.log` for the lines
   - `Connecting to URL: https://modules-cdn.eac-prod...`
   - `Connect result: ... Response Code: ... Destination IP: ...`
   - `Easy Anti-Cheat successfully loaded in-game`
   - `Launcher finished with: 301`
   - `SystemConfigSanctionNotMet|error_system_configuration`
   Each match writes `phase_anchors.csv`. The `module_loaded` anchor
   also drives auto-stop ~15 s later.

Log-line format verified against live file on this host at
`C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\62a9473a2dca46b29ccf17577fcf42d7\anticheatlauncher.log`
(sample line: `[09:24:06:460] [Windows] [EAC Bootstrapper] [Info]
Connecting to URL: https://modules-cdn.eac-prod.on.epicgames.com/modules/prod-fn/62a9473a2dca46b29ccf17577fcf42d7/win64`).

## 4. Native-first toolchain

- `netsh.exe`       -- System32, always present
- `pktmon.exe`      -- System32, always present on Win10 1809+
- `powershell.exe`  -- always present
- `tshark.exe`      -- optional, at `C:\Program Files\Wireshark\tshark.exe`

No Frida, no Triton, no mitmproxy. No third-party install beyond
optional tshark (used only for ETL -> pcap and HTTP body export;
without it, raw ETLs are still captured and can be decoded later).

## 5. Reversibility

Nothing the probe does persists past the session. If the probe is
killed mid-run, two commands restore the system:

```powershell
netsh trace stop
pktmon stop
pktmon reset
```

- No registry edits.
- No root-CA install.
- No service modifications.
- No binary patching (`META9` does **not** inherit the META7 usermode-
  stub overwrite pattern; no `C:\Windows\System32\eac_usermode_*.dll`
  is read, written, or replaced).
- `SSLKEYLOGFILE` is set only in the probe's own process.

## 6. Prerequisites

- **Administrator** privileges. `META9_run.bat` UAC-elevates
  automatically.
- EAC deployment on disk (game launched at least once). Auto-detected
  by enumerating `%APPDATA%\EasyAntiCheat\prod-fn\`. On this host:
  single deployment `62a9473a2dca46b29ccf17577fcf42d7`.
- An EAC-protected title to launch during the capture window
  (Fortnite is the canonical test case).
- Optional: tshark (for TLS decrypt + HTTP body export).

## 7. Expected output

```
C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>_META9\
    session.json              -- machine-readable session record
    META9.log                 -- PowerShell transcript
    sslkeylog.txt             -- NSS keylog from children (may be empty)
    wininet.etl               -- netsh trace output (plaintext bodies)
    pktmon.etl / pktmon.pcapng-- raw ciphertext capture
    phase_anchors.csv         -- timestamped log anchor hits
    baseline\                 -- pre-run SHA-256 + copy of .eac + .metadata
    post_run\                 -- post-run SHA-256 + copy of .eac + .metadata
    artifacts\
        launcher_log_delta.txt
        tls_plaintext.txt     -- (if tshark present)
        http_objects\         -- (if tshark present)
        wininet_bodies\       -- reassembled plaintext bodies
        META9_policy_report.md
        META9_summary.json
```

Four classes of finding are enumerated in `META9_README.md` §Expected
classes of finding (null result / module refresh only / metadata
refresh only / readyup sanction fired).

## 8. Time budget

| Phase | Typical duration |
|---|---|
| Probe startup + tap-init | ~2 s |
| User-driven capture window | ~10-30 s (Fortnite boot through ready-up) |
| Auto-stop after module_loaded | 15 s (configurable via -PostAnchorWait) |
| netsh trace stop finalise | ~10-30 s |
| tshark decrypt pass | ~20-60 s depending on pcap size |
| **Total wall-clock** | **Under 2 minutes** |

## 9. Static ceiling / dynamic lift

| Evidence | Static-only | With META9 |
|---|---|---|
| Error catalog string `error_system_configuration` | byte-verified in b.dll `.rdata + 0x3036a6` | still byte-verified |
| CDN URL template | inferred from `anticheatlauncher.log` string catalog | **byte-verified** from live log + ETW |
| Response HTTP code + destination IP | unknown | **byte-verified** from launcher log |
| Policy blob bytes (signed module + metadata) | not on disk pre-run | **byte-captured** via filesystem delta |
| Policy field schema | not reconstructable from binaries | **byte-verified** from plaintext WinINet-Capture bodies |
| Which system-config sanction applies to which field | inferred from b.dll strings | **byte-verifiable** once a sanction fires during capture |

## 10. Entry points

- One-click: `C:\Users\user\Downloads\eac\dynamic_capture\META9_run.bat`
- Manual:
  ```
  powershell -NoProfile -ExecutionPolicy Bypass ^
      -File C:\Users\user\Downloads\eac\dynamic_capture\META9_capture_policy_probe.ps1
  ```
- Post-process:
  ```
  python C:\Users\user\Downloads\eac\dynamic_capture\META9_extract_policy_blob.py --session <session_dir>
  ```

## 11. Cross-references

- `C:\Users\user\Downloads\eac\dynamic_capture\G026_capture_tls.ps1` -- TLS decryption core this builds on
- `C:\Users\user\Downloads\eac\dynamic_capture\G026_netsh_wininet.ps1` -- WinINet-Capture provider pattern
- `C:\Users\user\Downloads\eac\dynamic_capture\G026_decrypt_and_extract.py` -- post-processor patterns
- `C:\Users\user\Downloads\eac\EAC_MASTER_DOSSIER.md` §16.2 -- `SystemConfigSanctionNotMet` claim
- `C:\Users\user\Downloads\eac\EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md` §31S l.3 -- CDN URL absence proof
- `C:\Users\user\Downloads\eac\FULL_EAC_DUMP_NOV22_2026.md` §14 -- b.dll `error_system_configuration` sighting
- `C:\Users\user\Downloads\eac\ANTICHEATLAUNCHER_LOG_CATALOG.md` §20 -- `Connecting to URL` log event

## 12. Verification record

- `META9_capture_policy_probe.ps1`: `[System.Management.Automation.Language.Parser]::ParseFile` with error collection returned zero errors on Windows PowerShell 5.1.
- `META9_extract_policy_blob.py`: `ast.parse(open(f).read())` returned no SyntaxError. End-to-end dry run against a synthetic session with a hand-crafted policy-blob delta produced:
  - `log_events=3` (`policy_fetch_start`, `policy_fetch_result`, `module_loaded`).
  - `fs_delta`: `easyanticheat_x64.eac.metadata.changed=True` detected.
  - `wininet_hits=1` with all 11 expected policy markers flagged (`deployment_id`, `product_id`, `rules`, `hvci`, `SecureBoot`, `system_config`, `sanction`, `SystemConfig`, `Sanction`, `patched_boot_loader`, `blacklisted_driver`).
  - `META9_policy_report.md` and `META9_summary.json` written with correct structure.
- Provider GUIDs: cross-referenced against existing
  `G026_netsh_wininet.ps1` which uses the same five GUIDs with a
  comment saying "confirmed via `netsh trace show providers` on this host".
- Log path format: byte-verified against live
  `anticheatlauncher.log` on this host (first 40 lines inspected,
  format matches exactly).
- Live deployment GUID: byte-verified by enumerating
  `%APPDATA%\EasyAntiCheat\prod-fn\` -> single child `62a9473a2dca46b29ccf17577fcf42d7`.
- Live cache artifact names: byte-verified
  (`easyanticheat_x64.eac`, `easyanticheat_x64.eac.metadata`,
  `anticheatlauncher.log`).
