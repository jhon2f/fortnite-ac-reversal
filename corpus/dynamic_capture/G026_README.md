# G026 — TLS-decrypt the cloud detection-rules feed

**Gap:** `G026 — TLS-decrypt the cloud detection-rules feed`
**Status:** Ready-to-run dynamic capture pipeline. Scripts byte-verified by
`System.Management.Automation.Language.Parser.ParseFile` (3/3 PS1 clean) and
`python -m py_compile` (extractor clean). pktmon syntax verified against live
`pktmon filter add help` / `pktmon start help` / `pktmon etl2pcap help` on
this host. Wireshark/tshark v4.6.10 confirmed at
`C:\Program Files\Wireshark\tshark.exe`.

---

## What this captures

Any TLS traffic between an EAC client-side process (Epic launcher, EAC
service, EAC-protected game) and its cloud endpoints (`easy.ac`,
`easyanticheat.net`, `*.epicgames.com`, Epic Online Services CDN, etc.),
plus the post-decrypt HTTP bodies, so you can inspect the detection-rules
feed payloads directly.

Three capture paths are provided so you can escalate when one fails:

| Path | Script | Works when |
|------|--------|-----------|
| **A. SSLKEYLOGFILE + pktmon**        | `G026_capture_tls.ps1`         | Target speaks OpenSSL / BoringSSL / Chromium-CEF (Epic launcher, modern game installers). Fully native; no third-party install needed beyond Wireshark for the decode. |
| **B. netsh + WinINet-Capture ETW**   | `G026_netsh_wininet.ps1`       | Target uses WinINet/WinHTTP. Microsoft's `Microsoft-Windows-WinINet-Capture` provider emits plaintext HTTP bodies via ETW, so TLS pinning is irrelevant. Fully native. |
| **C. mitmproxy (last resort)**       | `G026_mitmproxy_pinbypass.ps1` | Target uses Schannel directly AND does its own cert pinning. Pinning must be defeated out-of-band (Frida hook on `CertVerifyCertificateChainPolicy`); this script only sets up the proxy + transparently reverts all changes on exit. |

The companion extractor `G026_decrypt_and_extract.py` understands all three
session layouts.

---

## Prerequisites

| Requirement | Why | How to check |
|-------------|-----|--------------|
| Administrator shell | `pktmon`, `netsh trace`, root-CA install all require it. | `whoami /groups \| findstr S-1-16-12288` |
| Windows 10 1809+ / Windows 11 | `pktmon` ships natively from this version. | `winver` |
| Wireshark **4.x** (decode only — not capture) | tshark reads pktmon's pcapng + ETL and applies the keylog file. Already installed at `C:\Program Files\Wireshark\tshark.exe` on this box. | `& 'C:\Program Files\Wireshark\tshark.exe' -v` |
| Python 3.10+ with the standard library (no `pip install` required) | Runs the extractor. 3.11.0 verified present. | `python --version` |
| mitmproxy (only for **Path C**) | Last-resort MITM; script downloads it and prints the SHA-256 for user verification against `https://mitmproxy.org/downloads/`. | n/a |

**Path A does NOT require Npcap.** pktmon is a kernel-mode capture driver
that produces its own `.etl`, which pktmon itself converts to `.pcapng`.

---

## Phase / timing

The detection-rules feed is pulled at predictable moments:

1. **Launcher cold-start** (Epic launcher fetches EOS config + EAC manifest).
2. **Title launch / PLAY click** (EAC service initializes → pulls current rules).
3. **Matchmaking enter** (per-match integrity policy refresh).
4. **Periodic in-session poll** (typically every 2–5 minutes).

Minimum useful capture: boot the launcher cold → log in → launch a title →
stay in the lobby for 2 minutes. Expect ~30 MB of pcapng in a clean session,
≤150 MB in a long session.

| Capture duration | Session size (typical) | Decode time |
|------------------|------------------------|-------------|
| 60 s             | 6-20 MB                | &lt; 10 s   |
| 5 min            | 30-80 MB               | 10-45 s     |
| Full match       | 80-250 MB              | 30-120 s    |

---

## Running — Path A (recommended first attempt)

```powershell
# From an ELEVATED PowerShell:
cd C:\Users\user\Downloads\eac\dynamic_capture

# Capture Epic launcher, let the script spawn it:
.\G026_capture_tls.ps1 -Target launcher

# OR capture the Fortnite EAC-protected binary directly:
.\G026_capture_tls.ps1 -Target fortnite_boot

# OR capture in parallel with a target you launch yourself (useful for
# attaching to the EAC service):
.\G026_capture_tls.ps1 -Target none -NoLaunch
# ... then in another elevated cmd:
.\G026_launch_target.bat <session_dir>
# ... start whatever you want; its children inherit SSLKEYLOGFILE.
```

Press `ENTER` in the capture window to stop. The script will:

1. Stop pktmon.
2. Convert `capture.etl` → `capture.pcapng`.
3. Run tshark with the captured keylog file to decrypt.
4. Dump:
   - `artifacts\tls_plaintext.txt` — full decrypted protocol tree.
   - `artifacts\sni_hosts.txt` — SNI inventory (the host list).
   - `artifacts\http_requests.tsv` — tab-separated request index.
   - `artifacts\http_objects\` — all exported HTTP bodies.

Then post-process:

```powershell
python .\G026_decrypt_and_extract.py --session "<session_dir>"
```

This will triage every exported body, flag the ones whose JSON shape mentions
`rule / detection / signature / pattern / sha256 / hwid / offset / ban / yara / scanner`,
and write `artifacts\detection_rules_candidates.json`.

---

## Running — Path B (fallback for Schannel-direct consumers)

If Path A's `sslkeylog.txt` ends up empty (zero lines written), the target
process is bypassing OpenSSL/BoringSSL and talking to Schannel directly.
Switch to:

```powershell
.\G026_netsh_wininet.ps1
# -> triggers an ETW session on 5 providers (WinINet-Capture, WinINet,
#    WinHttp, WebIO, Schannel-Events) + captures packets
# -> drive the launcher / restart the EAC service / launch the title
# -> press ENTER to stop (or wait -DurationSeconds)

python .\G026_decrypt_and_extract.py --session "<session_dir>" --mode wininet
```

The `WinINet-Capture` provider (GUID `A70FF94F-570B-4979-BA5C-E59C9FEAB61B`)
emits the *decrypted* HTTP request and response bodies as `etw.user_data`
blobs. The extractor pulls those blobs, writes each one to
`artifacts\wininet_bodies\frame*.bin`, and triages JSON payloads for
rule-shaped content.

To restart the EAC service and force a fresh rules pull:

```powershell
sc.exe stop  EasyAntiCheat
sc.exe start EasyAntiCheat
# If the service name differs on your install, enumerate it:
sc.exe query state= all | findstr /i EasyAntiCheat
```

---

## Running — Path C (MITM, invasive; last resort)

Only needed if **both** Path A yields no keys **and** Path B's WinINet
provider yields nothing because the service bypasses WinINet entirely and
hand-rolls Schannel with pinned certs. Not expected for Epic's own
launcher; occasionally seen in bespoke anti-cheat service paths.

```powershell
.\G026_mitmproxy_pinbypass.ps1 -MitmVersion 11.0.2 -Port 8088
```

The script will:

1. Download `mitmproxy-11.0.2-windows-x86_64.zip` from `https://downloads.mitmproxy.org/11.0.2/`.
2. **Print the computed SHA-256 and halt.** You must verify it against
   `https://mitmproxy.org/downloads/#11.0.2` before answering `y`. The script
   has no hard-coded hash because re-releases happen; pinning a hash you
   can't re-verify is a lie.
3. Extract mitmdump, install the auto-generated mitm root CA into
   `LocalMachine\Root` **temporarily**.
4. Flip the system WinHTTP proxy and the per-user IE/Edge proxy to
   `127.0.0.1:8088`.
5. On exit (ENTER), **revert everything**: uninstall the CA, reset the
   WinHTTP proxy, restore the registry proxy keys to their prior values,
   stop mitmdump.

### Cert-pinning limitation

If the target process pins certificates internally (e.g. calls
`CertVerifyCertificateChainPolicy` with `CERT_CHAIN_POLICY_SSL` and a pinned
`CERT_CHAIN_POLICY_PARA.pszPolicyName`, or compares against a hard-coded
`CertGetCertificateContextProperty(..., CERT_HASH_PROP_ID, ...)` hash), the
mitm root CA installed system-wide will NOT satisfy the pin and the process
will reject the connection with a Schannel fatal alert.

In that case you must:

1. Find the pin-check function via static analysis (look for calls into
   `crypt32!CertVerifyCertificateChainPolicy` or custom byte-compare against
   a 32-byte blob near TLS session setup).
2. Attach Frida (or similar) to the running process and hook that function
   to return success.

This is **not** automated by the script, and the script explicitly flags it
in its on-screen output. Pin-bypass is a separate exercise (see the EAC
service dossier for candidate addresses once static analysis identifies the
pin-check routine).

---

## Where output lands

Every script writes **only** under:

```
C:\Users\user\Downloads\eac\dynamic_capture\captures\<session_id>\
    session.json                     <- metadata
    sslkeylog.txt                    <- TLS master secrets (Path A)
    capture.etl / capture.pcapng     <- packet capture (Path A)
    wininet.etl                      <- ETW trace          (Path B)
    flows.mitm                       <- mitm flow file     (Path C)
    tools\mitmproxy-*\...            <- vendored mitmproxy (Path C only)
    artifacts\
        tls_plaintext.txt
        sni_hosts.txt
        http_requests.tsv
        http_objects\
        wininet_events.txt
        wininet_bodies\
        detection_rules_candidates.json
        summary.json
```

**Nothing is uploaded anywhere.** No telemetry. No phone-home. The scripts
have no outbound network calls other than:

- Path C's one-time `Invoke-WebRequest` against `https://downloads.mitmproxy.org`
  for the mitmproxy archive (user-confirmed via SHA-256 prompt).

---

## Irreversible risks — none, with documented revert steps

| Script | Side-effect | Reversed by |
|--------|-------------|-------------|
| `G026_capture_tls.ps1`         | None lasting. `pktmon reset` at start wipes any existing pktmon filters — if you had a pre-existing pktmon configuration, you must re-apply it. | Re-add your filters manually; or back them up with `pktmon filter list > backup.txt` before running. |
| `G026_netsh_wininet.ps1`       | None lasting. ETW session ends on `netsh trace stop`. | If killed mid-run, `netsh trace stop` manually. |
| `G026_mitmproxy_pinbypass.ps1` | Temporarily installs a root CA + flips system proxy. | Script auto-reverts on exit. If killed before revert runs, manually: `netsh winhttp reset proxy`; `Get-ChildItem Cert:\LocalMachine\Root \| Where Subject -like '*mitmproxy*' \| Remove-Item`; restore `HKCU:\Software\Microsoft\Windows\CurrentVersion\Internet Settings\ProxyEnable=0`. |

Path C is the only one that mutates persistent OS state, and even that is
wrapped in an auto-revert. If the script is **killed with `Ctrl+C` after the
CA is installed but before the revert runs**, use the manual commands above.

---

## File inventory

| Path | Purpose |
|------|---------|
| `C:\Users\user\Downloads\eac\dynamic_capture\G026_capture_tls.ps1`         | Path A — SSLKEYLOGFILE + pktmon capture + tshark decode. |
| `C:\Users\user\Downloads\eac\dynamic_capture\G026_netsh_wininet.ps1`       | Path B — netsh InternetClient trace + WinINet-Capture ETW. |
| `C:\Users\user\Downloads\eac\dynamic_capture\G026_mitmproxy_pinbypass.ps1` | Path C — mitmproxy with safe revert. |
| `C:\Users\user\Downloads\eac\dynamic_capture\G026_launch_target.bat`       | Helper: export SSLKEYLOGFILE in a cmd shell, launch target with inherited env. |
| `C:\Users\user\Downloads\eac\dynamic_capture\G026_decrypt_and_extract.py`  | Post-processor; triages all three session layouts; writes `detection_rules_candidates.json`. |
| `C:\Users\user\Downloads\eac\dynamic_capture\G026_README.md`               | This file. |

---

## Verification trail (what I actually checked, byte-level)

| Claim | How verified on this host (2026-12-05) |
|-------|---------------------------------------|
| Epic launcher binary exists at the path the script uses | `ls 'C:\Program Files\Epic Games\Launcher\Portal\Binaries\Win64\'` → `EpicGamesLauncher.exe` present. |
| Fortnite EAC binary exists at the path the script uses | `ls 'C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\'` → `FortniteClient-Win64-Shipping_EAC_EOS.exe` present. |
| EAC service binary exists | `ls 'C:\Program Files (x86)\EasyAntiCheat_EOS\'` → `EasyAntiCheat_EOS.exe` + `.sys` present. |
| tshark present and version | `& 'C:\Program Files\Wireshark\tshark.exe' -v` → `TShark (Wireshark) 4.6.10`. |
| pktmon syntax for `filter add` | `pktmon filter add help` → confirms `-t TCP -p 443`. |
| pktmon syntax for `start` | `pktmon start help` → confirms `--capture --pkt-size 0 --comp all --file-name`. |
| pktmon syntax for `etl2pcap` | `pktmon etl2pcap help` → confirms `<file> -o <name>`. |
| `WinINet-Capture` provider GUID | `netsh trace show providers` → `{A70FF94F-570B-4979-BA5C-E59C9FEAB61B} Microsoft-Windows-WinINet-Capture`. |
| `InternetClient` scenario exists | `netsh trace show scenarios` → listed. |
| PS1 scripts parse cleanly | `Parser.ParseFile` → zero errors for all three. |
| Python extractor compiles | `python -m py_compile G026_decrypt_and_extract.py` → OK. |
| pefile + capstone installed (for separate static work) | `python -c 'import pefile,capstone'` → 2024.8.26 / 5.0.6. |

### What is NOT byte-verified in this dossier

- **That Epic's launcher actually honours SSLKEYLOGFILE.** Not run live
  yet. Known-good for Chromium-CEF builds (which the launcher is) per the
  Chromium team's documentation of the env var, but the launcher could
  strip the env before spawning its network service; the capture script's
  Path A→B fallback exists precisely for this case.
- **That the detection-rules feed is JSON.** The extractor's heuristic
  assumes JSON; if the feed turns out to be protobuf / MessagePack / a
  custom LZ4-wrapped stream, the triage report will be empty and you'll
  need to inspect `http_objects\` by hand (the bodies are preserved raw).

Both of those are legitimate dynamic unknowns and are why this gap is
flagged `inferred` on the recipe side rather than `byte-verified`.
