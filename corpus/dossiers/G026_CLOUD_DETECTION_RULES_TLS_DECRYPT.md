# G026 — TLS-decrypt the cloud detection-rules feed

**Status.** Dynamic capture pipeline shipped. Three paths, companion
extractor, launch helper, README. All scripts parse-verified. Awaiting a
live run on Sam's box for `[byte-verified]` promotion.

**Gap.** `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` — G026: capture and
decrypt the TLS traffic between the EAC service / Epic launcher and its
cloud (`easy.ac`, `easyanticheat.net`, `*.epicgames.com`) so we can
inspect the detection-rules feed payloads directly. Static reverse cannot
answer this — the rule set does not live in the on-disk binaries; it is
pulled from the cloud at runtime.

**Classification before run.** `[inferred]` — recipe exists, has not yet
emitted a decrypted body. Promotes to `[byte-verified]` once a session
produces a non-empty `artifacts\detection_rules_candidates.json` with at
least one hit where the parsed JSON contains rule-shaped keys
(`rule / detection / signature / pattern / sha256 / hwid / offset / ban / yara / scanner`).

---

## Targets considered (and why)

| Role | Binary | Path | Transport assumption |
|------|--------|------|---------------------|
| Launcher | `EpicGamesLauncher.exe` | `C:\Program Files\Epic Games\Launcher\Portal\Binaries\Win64\EpicGamesLauncher.exe` | Chromium-CEF; expected to honour `SSLKEYLOGFILE`. |
| EOS SDK runtime | `EOSSDK-Win64-Shipping.dll` | same dir | Linked by the launcher; TLS via the host process. |
| EAC service | `EasyAntiCheat_EOS.exe` | `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe` | Likely Schannel-direct → **Path A will miss this**; use Path B (WinINet-Capture ETW). |
| EAC kernel driver | `EasyAntiCheat_EOS.sys` | same dir | Never talks network directly (IOCTL out to its user-mode service). |
| Protected game (sample) | `FortniteClient-Win64-Shipping_EAC_EOS.exe` | `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\...` | Loads EAC usermode stubs; outbound TLS funnelled through the service in most phases. |
| Usermode-stub rotator | `eac_usermode_<nonce>.dll` | `C:\Windows\System32\` (currently 5 copies observed: `167843594496242`, `2969293106727`, `359545614811`, `458736112379`, `485212454814`) | Loaded by protected games; does not open sockets of its own. |

The pipeline covers all of them because the capture happens at the NIC
(`pktmon`) and at the WinINet/WinHTTP provider level (`netsh trace`),
both of which observe traffic regardless of which user-mode process
emits it.

---

## Pipeline shipped

Files, all under `C:\Users\user\Downloads\eac\dynamic_capture\`:

| File | Role | Verification |
|------|------|--------------|
| `G026_capture_tls.ps1` | Path A: `SSLKEYLOGFILE` + `pktmon` kernel capture + `tshark` decode + HTTP export. | `Parser.ParseFile` → zero errors. |
| `G026_netsh_wininet.ps1` | Path B: `netsh trace scenario=InternetClient` with `Microsoft-Windows-WinINet-Capture` provider (GUID `A70FF94F-570B-4979-BA5C-E59C9FEAB61B`) — captures plaintext HTTP via ETW regardless of TLS pinning. | `Parser.ParseFile` → zero errors. Provider GUID confirmed via `netsh trace show providers`. |
| `G026_mitmproxy_pinbypass.ps1` | Path C: download mitmproxy with user SHA-256 verification → install root CA temporarily → flip system proxy → fully auto-revert on exit. | `Parser.ParseFile` → zero errors. |
| `G026_launch_target.bat` | Helper: export `SSLKEYLOGFILE` in a cmd shell, launch target so children inherit the env var. | n/a (plain batch). |
| `G026_decrypt_and_extract.py` | Post-processor; triages all three session layouts; writes `detection_rules_candidates.json`. | `python -m py_compile` → OK. `--help` renders. |
| `G026_README.md` | Operator doc with prerequisites, phase/timing, risk/revert table, byte-level verification trail. | n/a (doc). |

---

## Decision tree at run time

```
run Path A (G026_capture_tls.ps1 -Target launcher)
  |
  +-- sslkeylog.txt > 0 bytes?
  |     YES -> tshark decrypts, extractor finds rule-shaped JSON -> DONE
  |     NO  -> target is Schannel-direct; go to Path B
  |
  v
run Path B (G026_netsh_wininet.ps1)
  |
  +-- wininet.etl contains payload events from {A70FF94F-...}?
  |     YES -> extractor reassembles bodies, triage runs -> DONE
  |     NO  -> target bypasses WinINet AND pins certs; go to Path C
  |
  v
run Path C (G026_mitmproxy_pinbypass.ps1)
  |
  +-- target connects through 127.0.0.1:8088?
        YES, cert accepted -> flows.mitm contains plaintext -> DONE
        YES, cert rejected -> internal pin-check; need Frida hook on
                              CertVerifyCertificateChainPolicy
                              (out of scope; documented, not automated)
```

---

## Known-good known-bad heuristics

**Known good (should work first try):** Epic launcher cold-boot. CEF
respects `SSLKEYLOGFILE`; the launcher has no reason to strip it before
spawning the renderer. Expect `sslkeylog.txt` to fill within the first 30 s
of launcher start with several hundred CLIENT_HANDSHAKE_TRAFFIC_SECRET /
SERVER_HANDSHAKE_TRAFFIC_SECRET lines.

**Known bad:** the EAC service itself. Static analysis indicates calls to
`WinHttpOpen` / `WinHttpConnect` / `WinHttpSendRequest` in
`EasyAntiCheat_EOS.exe` (not yet byte-dumped — follow-up gap). Those go
through Schannel, which never writes to `SSLKEYLOGFILE`. Path B is the
correct path for the service.

---

## What the extractor looks for

`G026_decrypt_and_extract.py`'s triage tests every decoded body against:

```python
RULE_HINTS = (
    "rule", "rules", "detection", "detections", "signature", "signatures",
    "pattern", "patterns", "regex", "ban", "banlist", "hwid", "offset",
    "scanner", "sig", "sha256", "md5", "crc", "process_name", "module_name",
    "driver_name", "yara", "heuristic",
)
```

A body counts as a rule-feed candidate when it parses as JSON (top-level
`[` or `{`) **and** its lowercased serialisation mentions at least one of
these tokens. False positives on unrelated telemetry JSON are expected
and acceptable — the output is a candidate list for human review, not an
authoritative classifier.

---

## Output structure (one session)

```
captures\20261205_HHMMSS\
  session.json                             metadata (PID, times, paths)
  sslkeylog.txt                            NSS key log (Path A)
  capture.etl / capture.pcapng             pktmon output (Path A)
  wininet.etl                              ETW trace    (Path B)
  flows.mitm + tools\mitmproxy-*\...       mitm output  (Path C)
  G026.log                                 PowerShell transcript
  artifacts\
    tls_plaintext.txt                      full decoded protocol tree
    sni_hosts.txt                          deduplicated SNI list
    http_requests.tsv                      indexed request table
    http_objects\<proto>_<host>\<n>_<...>  tshark-exported bodies
    wininet_events.txt                     ETW event dump
    wininet_bodies\frame<N>.bin            reassembled WinINet payloads
    detection_rules_candidates.json        triage output (the deliverable)
    summary.json                           extractor summary
```

The key deliverables for the gap are:

1. `sni_hosts.txt` — closes the sub-question "which cloud endpoints does
   EAC actually talk to?"
2. `http_requests.tsv` — closes "when and in what order does the service
   pull the rules?"
3. `detection_rules_candidates.json` — the detection-rules feed itself,
   when a run finds it.

---

## Reversibility and safety

- **Path A** (`G026_capture_tls.ps1`): no persistent OS mutation. `pktmon
  reset` at start wipes pre-existing pktmon filters — documented in the
  README; back up with `pktmon filter list > backup.txt` first if you
  care.
- **Path B** (`G026_netsh_wininet.ps1`): no persistent OS mutation. ETW
  session dies on `netsh trace stop` (auto on exit, manual recovery
  possible).
- **Path C** (`G026_mitmproxy_pinbypass.ps1`): installs a root CA +
  flips system proxy — **but auto-reverts on exit**, including
  catastrophic exit if the user handles the revert block manually with
  the exact commands in the README.

All three scripts write **only** under
`C:\Users\user\Downloads\eac\dynamic_capture\captures\` and make zero
outbound network calls except Path C's single `Invoke-WebRequest` for
the mitmproxy archive (user-confirmed by SHA-256 prompt).

---

## Verification trail

Live, byte-level checks that were done on this host (2026-12-05) to
ground the scripts' assumptions:

| Claim | Evidence |
|-------|---------|
| Epic launcher exists at the hard-coded path | `ls 'C:\Program Files\Epic Games\Launcher\Portal\Binaries\Win64\'` → `EpicGamesLauncher.exe` (plus `EOSSDK-Win64-Shipping.dll`). |
| Fortnite EAC binary exists at the hard-coded path | `ls 'C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\'` → `FortniteClient-Win64-Shipping_EAC_EOS.exe`, `FortniteBootstrapper.exe`. |
| EAC service binaries exist | `ls 'C:\Program Files (x86)\EasyAntiCheat_EOS\'` → `EasyAntiCheat_EOS.exe` + `.sys`. |
| EAC usermode stub rotation present | `ls 'C:\Windows\System32\eac_usermode_*.dll'` → 5 files listed. |
| tshark present + version | `& 'C:\Program Files\Wireshark\tshark.exe' -v` → `TShark (Wireshark) 4.6.10`. |
| Npcap NOT installed (hence pktmon-first design) | `tshark -D` → `Unable to load Npcap (wpcap.dll); you will not be able to capture packets.` Script sidesteps this by using pktmon for capture. |
| pktmon `filter add` syntax I used is valid | `pktmon filter add help` → lists `-t { TCP ... } -p <port>`. |
| pktmon `start` flags I used are valid | `pktmon start help` → lists `--capture --pkt-size <n> --comp {all,nics,...} --file-name`. |
| pktmon `etl2pcap` command exists | `pktmon etl2pcap help` → `<file> -o <name>`. |
| `Microsoft-Windows-WinINet-Capture` provider GUID | `netsh trace show providers` → `{A70FF94F-570B-4979-BA5C-E59C9FEAB61B} Microsoft-Windows-WinINet-Capture`. |
| `InternetClient` scenario exists | `netsh trace show scenarios` → listed. |
| Other provider GUIDs used (WinINet, WinHttp, WebIO, Schannel-Events) | all enumerated via `netsh trace show providers`. |
| All three PS1 scripts parse | `System.Management.Automation.Language.Parser.ParseFile` → zero errors. |
| Extractor compiles + exposes expected args | `python -m py_compile …` OK; `--help` prints `--session/--mode/--tshark`. |
| pefile + capstone installed on this host | `python -c 'import pefile,capstone'` → 2024.8.26 / 5.0.6 (for cross-reference static work when the triage output needs it). |

### Not byte-verified (deliberately flagged)

- **Epic launcher honours `SSLKEYLOGFILE`.** Inherited from
  Chromium-CEF documentation. The launcher could strip the env var
  before spawning its network-service child; Path B exists for this
  case.
- **The detection-rules feed is JSON.** Triage presumes JSON. If the
  feed is protobuf / MessagePack / LZ4-wrapped custom, the triage
  report is empty and the raw bodies in `http_objects\` must be
  decoded manually.
- **The EAC service uses WinHTTP (not raw Schannel).** Strongly
  suggested by import-table hits during static work but not yet
  byte-cited from `EasyAntiCheat_EOS.exe`. If false, Path B's
  `WinINet-Capture` provider will stay silent and Path C becomes
  mandatory.

These three unknowns are precisely why this gap is a **dynamic-only**
closable, not a static one.
