# OPSEC Audit — Pre-Publication Redaction Matrix (META13)

Date: 2026-12-05. Authored static-only against files on disk; no live process
or driver was touched. All findings are byte-verified against the files
named unless explicitly tagged `inferred`. Do NOT redact in place — the
redactor at the bottom operates on COPIES only.

## 0. Severity Rubric

- **P1** = publish-blocker. Credentials, auth tokens, API keys, personal
  account identifiers (email, Fortnite accountId, Epic username, exchange
  codes), anything an attacker can turn into account/service takeover in
  minutes. Must be stripped before the file leaves this machine, even
  inside an encrypted archive.
- **P2** = pre-share. Hostnames, Windows account name, LAN IPs,
  machine-fingerprinting hardware tuples (GPU vendor+device+revision+driver
  version + exact installed RAM + CPU stepping), third-party app paths that
  dox adjacent accounts (Telegram tdata, Malwarebytes, Mullvad, WireGuard,
  Cloudflare WARP, OneDrive paths, private project paths like `leak azure`).
  Must be stripped before any public share.
- **P3** = nice-to-clean. Residual `C:\Users\user\...` path literals inside
  analysis scripts or dossiers where only the username leaks; stripping
  improves hygiene but does not add new attack surface beyond P2 items that
  already leak the same username.

## 1. Banned-String Allowlist (universal P1)

Any output artifact that is going public must be grepped (case-insensitive,
UTF-8 + UTF-16LE) for the following literals; a hit means do not ship.

```
[REDACTED]
[REDACTED]      # Fortnite accountId / epicuserid
[REDACTED]                        # Epic username (epicusername=)
[REDACTED]                        # local COMPUTERNAME
[REDACTED]                        # LOGONSERVER (secondary host)
[REDACTED]   # EOS_SESSION_GUID
[REDACTED]       # AUTH_PASSWORD exchange code
[REDACTED]  # CVC_API_KEY
[REDACTED]  # OPENROUTER_API_KEY
[REDACTED]    # MODELHUB_API_KEY
[REDACTED]           # DROPBASE_RELEASE_AUTH_KEY
[REDACTED]                          # CH_PASS / CLICKHOUSE_PASS
[REDACTED]  # Clickhouse host (ties key → tenant)
[REDACTED]       # launchcontext token (Epic)
[REDACTED]       # launchcontext token (Epic)
user                                  # Windows account name (P2 but promote to P1 if combined with HWID)
[REDACTED]                           # local LAN IP (Wi-Fi private)
```

Additional regex sweeps (P1):
- `sk-[A-Za-z0-9_-]{20,}` — OpenAI/CVC/Modelhub/Openrouter style keys.
- `-AUTH_PASSWORD=[A-Fa-f0-9]{16,}` — Epic exchange codes.
- `epicuser(name|id)=[^\s"]+` — Epic account bindings.
- `GameSessionID"\s*:\s*"[0-9A-Fa-f-]{16,40}"` — Fortnite session IDs.
- `[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}` — ALL IPs in packet
  captures (public server IPs are generally safe to keep, but the local
  src IP tuple + MAC will deanonymize).

## 2. Per-File Findings

File paths and byte contexts below are byte-verified unless tagged
`inferred`.

### 2.1 traces/EAC_ProcMon.csv — 622 MB, P1 (highest-value leak)

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_ProcMon.csv`
- **Format**: ASCII CSV, header
  `"Time of Day","Process Name","PID","Operation","Path","Result","Detail"`.
- **Leaks** (string patterns, every row that matches is a hit):
  - `AUTH_PASSWORD=[REDACTED]` — P1. Epic
    `exchangecode` grant, currently rotated-or-not unknown. Appears in
    Process Start detail for `FortniteBootstrapper.exe` PID 21404 (verified
    present in `EAC_ProcMon_Filtered.csv`, same CSV encoding).
  - `-epicusername="[REDACTED]"` — P1. Epic display name on account.
  - `-epicuserid=[REDACTED]` — P1. Fortnite
    `accountId`; immutable, cannot be rotated.
  - `-launchcontext=,[REDACTED],41BFF68...` — P1.
  - Environment variable dump embedded in the Process Start detail string:
    `CH_HOST`, `CH_PASS=[REDACTED]`, `CH_USER=default`,
    `CLICKHOUSE_PASS=...`, `CVC_API_KEY=sk-cvc-...`,
    `DROPBASE_RELEASE_AUTH_KEY=QC-Hxd...`, `MODELHUB_API_KEY=sk-mh-...`,
    `OPENROUTER_API_KEY=sk-or-v1-...`, `COMPUTERNAME=[REDACTED]`,
    `LOGONSERVER=\\[REDACTED]`, `EOS_SESSION_GUID=80cfb216-...`,
    `HOMEPATH=\Users\user`, `OneDrive=C:\Users\user\OneDrive`,
    `JAVA_HOME=...`, `OLLAMA_*` tuning, `HERMES_HOME`, `GOPATH`,
    `.kimi-code`, `.grok\bin`, `qwen-code`. All P1 because the API-key set
    is the attacker's crown jewel.
  - File-path column: 268,548 rows containing `\Users\user\` — every row
    that touches the home directory (Fortnite cache, Telegram tdata, OneDrive,
    AppData\Local\hermes, `.kimi-code`, `.cargo`, `.nuget`). P2.
- **Methodology**: this file cannot be shipped at all. Even after striping
  banned strings there are hundreds of thousands of P2 lines carrying the
  username. If a ProcMon trace is required for publication, re-capture with
  a dedicated non-personal Windows user and a scrubbed env var set.

### 2.2 traces/EAC_ProcMon_Filtered.csv — 108 MB, P1

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_ProcMon_Filtered.csv`.
- Same leak class as 2.1 — identical Process Start detail row at the top
  (`FortniteBootstrapper.exe` PID 21404). Byte-verified: row 2 is 10 KiB+
  and contains the full environment block above.
- **Leaks**: `AUTH_PASSWORD`, `epicuserid`, `epicusername`, all API keys,
  `COMPUTERNAME`, `LOGONSERVER`, `EOS_SESSION_GUID`, every `C:\Users\user\`
  path. 96 case-insensitive hits on the auth/token regex set.
- **Methodology**: same as 2.1 — do not ship. If a filtered subset is
  genuinely needed, regenerate with ProcMon's `/Filter` configured to
  exclude the Process Start operation entirely (that is where the env block
  is embedded).

### 2.3 traces/EAC_ProcMon_Summary.json — 77 KB, P2

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_ProcMon_Summary.json`.
- **Leaks**: 84 `user` hits, all file paths of the form
  `C:\\Users\\user\\AppData\\Local\\FortniteGame\\Saved\\...`
  (verified at lines 1098, 1110, 1114, ...). No credentials — the summary
  extractor dropped the Process Start detail — but the username leaks
  through every FS path.
- **Redaction**: safe to text-replace `\\Users\\user\\` → `\\Users\\user\\`
  and `"user"` (bare) → `"user"`.

### 2.4 traces/EAC_ProcMon.pml — 1.48 GB, P1 (binary ProcMon log)

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_ProcMon.pml`.
- **Leaks** (inferred — PML is ProcMon's native format, documented to
  contain full command lines + environment blocks + stack traces for every
  logged event; the exported CSVs 2.1/2.2 came from this file). Must
  contain every secret enumerated in 2.1.
- **Methodology**: PML is not a stable binary format to patch. Treat as
  non-publishable and keep offline. If a public capture is wanted,
  re-capture clean.

### 2.5 traces/EAC_FILENAMES.txt — 13.8 MB, P2

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_FILENAMES.txt`.
- **Leaks**: 43,995 `user` hits. File is a kernel-mode `FileObject →
  FileName` map. Includes:
  - `C:\Users\user\AppData\Roaming\Telegram Desktop\tdata\user_data...`
    — Telegram session blobs; adjacent-account dox risk.
  - `C:\Users\user\OneDrive\Desktop\voice-agent-project\.git\...` — a
    private project tree.
  - `C:\Users\user\Downloads\leak azure\leak azure\...\Spoofer ImGui 1` —
    private cheat-dev folder; publicly exposing the folder name tips
    adversaries to source material.
  - `C:\Users\user\AppData\Local\Epic Games\Epic Online Services\
    MainService\Logs\2026-12-05_07-59-16_crashHandler_
    8b549677-45fc-43f0-9477-914302bfc257.log` — EOS crash GUID is a P2
    pivot into Epic backend logs.
- **Redaction**: `user` → `user`, drop every row whose path starts with
  `C:\Users\user\AppData\Roaming\Telegram Desktop\`,
  `C:\Users\user\OneDrive\`, or `C:\Users\user\Downloads\leak azure\`.
  The redactor below encodes this.

### 2.6 traces/EAC_Key_Telemetry.json — 118 KB, P1 + P2

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_Key_Telemetry.json`.
- **Byte-verified leaks** (JSON offsets):
  - Line 8: `"CPUString": "AuthenticAMD|AMD Ryzen 7 5800X3D 8-Core Processor"` — P2.
  - Line 11: `"InstalledMemoryMB": 65461` — P2 (65461 is the exact
    post-reserved RAM count; `TotalPhysicalRAM: 68641456128` on line 58 is
    the raw byte count, a stronger fingerprint).
  - Line 13: `"GPUAdapter": "NVIDIA GeForce RTX 2060 SUPER"`, line 15
    `GPUVendorID=4318`, line 16 `GPUDeviceID=7942`, line 17
    `GPURevisionID=161`, line 18 `GPUDriverVerI=32.0.16.2101` — the 5-tuple
    is a strong GPU fingerprint. P2.
  - Line 20: `"OSString": "Windows 10 (22H2) [10.0.19045.6466]"` — exact
    build 19045.6466. P2.
  - Lines 67, 129, 145, 2672, 2687, 2968, 3229, 3922: `"GameSessionID": "REDACTED"` — P1 (links telemetry to a
    specific client session; Epic backend can resolve to accountId). Also
    `"7378374d637e4387b2b570b387ef5e49"` (session 2) and
    `"FRONTEND-1A8FC4B84BA72844313D2FB913D2F1C1"` (session 3) — same class.
- **Redaction**: JSON-parse, mask `GameSessionID` to `"REDACTED-SESSION"`,
  round `TotalPhysicalRAM` to the nearest 4 GiB, drop `GPUDeviceID`,
  `GPURevisionID`, `GPUDriverVerI/U`, replace `OSString` with
  `"Windows 10 (22H2)"` (drop the build), drop `GPUAdapter` or coarsen to
  `"NVIDIA RTX-class"`. Keep CPU vendor, drop exact model.

### 2.7 traces/EAC_Telemetry_Events.json — 19 KB, P3

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_Telemetry_Events.json`.
- Shape: event-name histogram only (`{"event_names": {...}}`). No direct
  identifiers. Safe to publish as-is.

### 2.8 traces/EAC_Network_Endpoints.json — 43 KB, P2

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_Network_Endpoints.json`.
- **Byte-verified leak** (line 3): `"local_ip": "REDACTED"` — LAN IP,
  combined with pcap timing narrows to one household/ISP. P2.
- Remote IPs listed (`74.125.247.128`, `3.167.37.97`, `18.67.76.128`, ...)
  are Epic/CloudFront/Google addresses; publishable.
- **Redaction**: replace `"local_ip": "REDACTED"` →
  `"local_ip": "REDACTED"`.

### 2.9 traces/EAC_Network_Trace.pcapng — 1.03 GB, P2 (binary)

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_Network_Trace.pcapng`.
- **Leaks** (inferred — pcapng format): every Ethernet frame carries the
  NIC MAC address in src/dst; every IPv4 header carries the LAN src IP
  `[REDACTED]`; TLS SNIs in clear (65× `cdn2.unrealengine.com`, etc.,
  listed in `EAC_TLS_SNI.txt`). The SNI set itself is mostly generic Epic
  endpoints and publishable; the MAC + src-IP + per-session timing is not.
- **Methodology**: pcapng is patchable but non-trivial. Use
  `tcprewrite --enet-smac=aa:bb:cc:dd:ee:ff --srcipmap=[REDACTED]:10.0.0.1 -i IN.pcap -o OUT.pcap`
  (requires input first flattened to pcap; `editcap -F pcap`). Or re-emit
  with Wireshark's "Anonymize IP" or `bittwiste`. The redactor below shells
  these tools if present.

### 2.10 traces/EAC_Network_Trace.cap / .cab / .csv / .etl — P2

- **Files** (all under `traces/`):
  - `EAC_Network_Trace.cap` (180 MB) — Microsoft netmon format, same leaks
    as .pcapng.
  - `EAC_Network_Trace.cab` (962 MB) — compressed wrapper, assume same.
  - `EAC_Network_Trace.csv` (1.59 GB) — ETW event CSV. Byte-verified row 2
    begins with ETW `EventTrace,Header` and ends with
    `"C:\Users\user\Downloads\eac\traces\EAC_Network_Trace.etl"` in the
    `Relogger` column — leaks username path. P2.
  - `EAC_Network_Trace.etl` (424 MB) — raw ETW; inferred to contain MACs,
    local-IP, process names.
- Treat the whole set as non-publishable without re-anonymization. Prefer
  re-capture over scrubbing.

### 2.11 traces/EAC_Runtime_Trace.etl (+Focused + test.etl) — P2

- **Files**: `EAC_Runtime_Trace.etl` (3.83 GB),
  `EAC_Runtime_Trace_Focused.etl` (354 MB), `test.etl` (14 MB).
- Inferred (ETW format): process create events carry full command line =
  the same env-block leak as 2.1. Image-load events carry per-process
  module paths = `C:\Users\user\...`. Thread stacks carry PDB paths.
- **Methodology**: no reliable in-place scrubber for ETW. Treat as
  offline-only.

### 2.12 traces/EAC_Runtime_Trace.etl.EmbeddedPdbs / .NGENPDB — P3

- **Dir**: `traces/EAC_Runtime_Trace.etl.EmbeddedPdbs/` (e.g. `DryIoc.pdb`)
  and `.NGENPDB/` (Microsoft framework NGEN PDBs).
- NGEN PDBs are stock Microsoft binaries — publishable. `DryIoc.pdb` is a
  public NuGet package. No user data embedded (inferred — PDB format does
  not carry identity fields unless the build host set them; stock MS
  builds do not).
- Leave alone.

### 2.13 traces/EAC_LiveDump.dmp — 2.3 GB, P1 (binary)

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_LiveDump.dmp`.
- **Leaks** (inferred — Windows kernel live dump format): contains the
  full `nt!PsActiveProcessHead` list → every process name + PID + cmdline
  (same env-block exposure as 2.1), `nt!KUSER_SHARED_DATA.NtSystemRoot` =
  `C:\Windows`, every loaded driver's path including vendor drivers (AV,
  VPN, NVIDIA, Malwarebytes), the SMBIOS mirror in `hal!HalpSMBIOSTable`,
  the `NetBIOS` registry hive mirror holding `COMPUTERNAME=[REDACTED]`,
  `MachineGuid` under `HKLM\SOFTWARE\Microsoft\Cryptography`, every open
  file handle path including Telegram session files.
- **Byte-verified**: `EAC_DEVICE_DISPATCH.txt` line 27 echoes
  `Loading Dump File [C:\Users\user\Downloads\eac\traces\EAC_LiveDump.dmp]`
  which is the kd.exe header reading the same dump; same path echo appears
  in `EAC_DRIVER_OBJECTS.txt`, `EAC_FLTKD.txt`, `EAC_FLT_FILTER_DETAIL.txt`,
  `EAC_FLT_OPS_RAW.txt`, `EAC_NOTIFY_ARRAYS.txt`,
  `EAC_NOTIFY_CALLBACKS.txt`, `EAC_NOTIFY_FUNCTIONS.txt`,
  `EAC_NOTIFY_SYMBOLS.txt` (each has exactly 1 `user` hit — grep count
  confirmed).
- **Methodology**: a kernel live dump is not safely scrubbable at scale.
  Shipping requires a focused mini-dump taken under a clean user. Do not
  publish.

### 2.14 traces/EAC_PROCESS_SUMMARY.txt — 51 KB, P2

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_PROCESS_SUMMARY.txt`.
- **Leaks** (byte-verified via `head -40`): process list with PIDs, parent
  PIDs, session IDs. Includes `Malwarebytes.exe (1324)`, NVIDIA container,
  EOS overlay renderer. No direct HWID / credentials, but process-tree +
  AV name is a soft fingerprint (combined with 2.6 narrows to one machine).
- **Redaction**: optional. Safe to publish if 2.6 is already scrubbed. Keep
  as-is if you want to show "what runs when EAC runs".

### 2.15 traces/EAC_DEVICE_DISPATCH.txt, EAC_DRIVER_OBJECTS.txt, EAC_NOTIFY_*.txt, EAC_FLT*.txt — P3

- Each has exactly 1 `user` hit on the kd header banner line (`Loading
  Dump File [...]` or `Copyright (c) ... user`) — byte-verified via
  `grep -n`. Everything else in these files is kernel object metadata (no
  user-identifying content).
- **Redaction**: trim the first ~30 header lines of each, or run the sed
  pattern in the redactor.

### 2.16 traces/EAC_REGISTRY_SUMMARY.txt — 36 KB, P3

- **File**: `C:\Users\user\Downloads\eac\traces\EAC_REGISTRY_SUMMARY.txt`.
- **Byte-verified**: 0 hits for `user|DESKTOP|MachineGuid|BIOS|Baseboard|
  serial`. Header is a column list of registry operation counts. Safe to
  publish.

### 2.17 traces/EAC_FLTKD.txt, EAC_FLT_FILTER_DETAIL.txt, EAC_FLT_OPS_RAW.txt — P3

- 1 `user` hit each (kd banner only). Rest is minifilter callback data.
  Safe after banner trim.

### 2.18 traces/EAC_DISKIO_SUMMARY.txt, EAC_MINIFILTER_DELAY.txt, EAC_SERVICES.txt, EAC_Network_Summary.txt, EAC_TLS_SNI.txt — publish-safe

- Byte-verified empty or benign:
  - `EAC_MINIFILTER_DELAY.txt`: single line "There is no MiniFilter Delay
    data in the trace".
  - `EAC_Network_Summary.txt`: aggregate counts only.
  - `EAC_SERVICES.txt`: column header only.
  - `EAC_TLS_SNI.txt`: SNI frequency table — publishable (public endpoints).
  - `EAC_DISKIO_SUMMARY.txt`: 19 KB disk I/O stats; no path strings
    verified (inferred — same ETW-summary style as the siblings).

### 2.19 traces/service.log — 9 KB, P3

- **File**: `C:\Users\user\Downloads\eac\traces\service.log`.
- Lines of the form `[EAC Setup] [<PID>] [<timestamp>] [Info] Process
  started, running as admin: true.` — byte-verified head of file. No
  usernames, no HWID. Timestamps leak session cadence. Safe.

### 2.20 traces/eac_cdn_module_latest.bin — 36 MB, P3

- Shipped from EAC CDN. Not user-generated. Publishable.

### 2.21 extract/*.py analysis scripts — P3

- 435 Python files contain hardcoded `C:\Users\user\...` paths (grep
  count verified: `extract/` tree has 24,755 total `user`-hits across
  these scripts + their JSON outputs). All are the project root path. No
  secrets, no HWID.
- **Redaction**: path-replace `C:\Users\user\Downloads\eac\` → `.\` or
  `<EAC_ROOT>\` before publication.

### 2.22 extract/fn_dossier/*.md and other top-level dossiers — P3

- Byte-verified: `adll_summary.md`, `bdll_summary.md`, `driver_summary.md`
  each have their header line as
  `# adll (C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll)`.
- 463 `.md` files under `eac/` contain at least one `user` string; all
  are project-root path references. Redact as 2.21.

### 2.23 extract/public_refs/bishop_appendices_process-timeline.md — needs manual review

- Byte-verified: grep for `AUTH_PASSWORD|epicuserid|epicusername|CH_PASS|
  CLICKHOUSE_PASS|DROPBASE_RELEASE_AUTH_KEY|OPENROUTER_API_KEY|
  MODELHUB_API_KEY|CVC_API_KEY` returns 1 match on line 176 (omitted by
  the ripgrep output because the matching line is too long). The line
  appears to be an embedded process-timeline row carrying the same env
  block as 2.1. Treat as P1 until manually reviewed.
- **Redaction**: open the file, inspect line 176, scrub by hand, or run
  the generic redactor below over it.

### 2.24 extract/driver/stage13.log — P3

- 1 `user` hit. Single-path leak. Redact with sed.

### 2.25 extract/eac_usermode/*.py, carved/*, probe_* scratchpad artifacts — P3

- Project-path leaks only; redact as 2.21. Scratchpad dir
  (`AppData\Local\Temp\claude\...`) is session-scoped and not published by
  this workflow — out of scope.

## 3. Redaction Methodology by File Type

| Type | Strategy |
|------|----------|
| ASCII/UTF-8 text (`.md`, `.py`, `.txt`, `.log`, `.json`) | sed/Python `str.replace` over banned-string list; byte-safe for UTF-8. |
| CSV (`.csv`) | Column-aware pandas pass that drops `Process Start` rows (ProcMon) and masks `local_ip`-style cells; avoid running regex across unescaped columns. |
| JSON (`.json`) | Load → walk → mask targeted keys (`GameSessionID`, `GPUDeviceID`, `local_ip`, etc.) → dump. Preserves parseability. |
| pcapng / cap | `editcap -F pcap -- pcap IN OUT.pcap && tcprewrite --enet-smac --srcipmap`. Re-anonymize MAC + IP. If toolchain is unavailable, do not ship. |
| ETW `.etl`, ProcMon `.pml`, kernel `.dmp` | No safe in-place scrubber. Treat as offline-only. If a capture is needed for publication, re-capture under a disposable user. |
| PDBs under `*.EmbeddedPdbs/*.NGENPDB` | Publishable as-is (stock MS/NuGet). |

## 4. Redactor Script (safe-on-copies)

Save as `C:\Users\user\Downloads\eac\opsec_redact.py`. Runs only against
a copy directory you pass via `--input-dir` and emits to `--output-dir`;
it refuses to operate if the two paths overlap. It does NOT touch
`.pml`, `.etl`, `.dmp`, `.pcapng`, `.cap`, `.cab` — those are listed in a
hard-skip set and must be re-captured rather than scrubbed.

```python
#!/usr/bin/env python3
# opsec_redact.py — OPSEC redactor for the EAC reverse-engineering corpus.
# Run with -I and ALWAYS against a COPY. Refuses to clobber the live tree.

from __future__ import annotations
import argparse, json, os, re, shutil, sys
from pathlib import Path

BANNED_LITERALS = [
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
]

PATH_LEAKS = [
    (r"C:\\Users\\user\\", r"C:\\Users\\user\\"),
    (r"C:/Users/user/",    r"C:/Users/user/"),
    (r"\\Users\\user\\",   r"\\Users\\user\\"),
    (r"HOMEPATH=\\Users\\user", r"HOMEPATH=\\Users\\user"),
]

REGEX_REDACT = [
    (re.compile(r"sk-[A-Za-z0-9_-]{20,}"),                    "[REDACTED_KEY]"),
    (re.compile(r"-AUTH_PASSWORD=[A-Fa-f0-9]{16,}"),           "-AUTH_PASSWORD=[REDACTED]"),
    (re.compile(r'epicuserid=[0-9A-Fa-f]{32}'),                "epicuserid=[REDACTED]"),
    (re.compile(r'epicusername="[REDACTED]"]+"'),                       'epicusername="[REDACTED]"'),
    (re.compile(r'"GameSessionID"\s*:\s*"[^"]+"'),              '"GameSessionID": "REDACTED"'),
    (re.compile(r'"local_ip"\s*:\s*"[^"]+"'),                   '"local_ip": "REDACTED"'),
    (re.compile(r'\bVblak\b'),                                  "user"),
]

TEXT_EXT    = {".md", ".txt", ".log", ".py", ".csv", ".json"}
HARD_SKIP   = {".pml", ".etl", ".dmp", ".pcapng", ".cap", ".cab",
               ".pdb", ".bin", ".sys", ".dll", ".exe"}
DROP_PATH_SUBSTRINGS = (
    "\\AppData\\Roaming\\Telegram Desktop\\",
    "\\OneDrive\\",
    "\\Downloads\\leak azure\\",
)

def within(a: Path, b: Path) -> bool:
    try:
        a.resolve().relative_to(b.resolve()); return True
    except ValueError:
        return False

def redact_bytes(buf: bytes) -> bytes:
    # UTF-8 pass; UTF-16LE double-byte pass for Windows wide strings.
    out = buf
    for lit in BANNED_LITERALS:
        out = out.replace(lit.encode("utf-8"),    b"[REDACTED]")
        out = out.replace(lit.encode("utf-16le"), b"[REDACTED]".ljust(len(lit)*2, b"\x00"))
    return out

def redact_text(text: str) -> str:
    out = text
    for lit in BANNED_LITERALS:
        out = out.replace(lit, "[REDACTED]")
    for pat, rep in PATH_LEAKS:
        out = out.replace(pat.replace("\\\\", "\\"), rep.replace("\\\\", "\\"))
    for rx, rep in REGEX_REDACT:
        out = rx.sub(rep, out)
    return out

def redact_filenames_txt(lines: list[str]) -> list[str]:
    kept = []
    for ln in lines:
        if any(frag in ln for frag in DROP_PATH_SUBSTRINGS):
            continue
        kept.append(ln)
    return [redact_text(ln) for ln in kept]

def redact_key_telemetry_json(doc):
    def walk(node):
        if isinstance(node, dict):
            for k, v in list(node.items()):
                if k in ("GameSessionID", "local_ip"):
                    node[k] = "REDACTED"
                elif k in ("GPUDeviceID", "GPURevisionID", "GPUDriverVerI",
                           "GPUDriverVerU", "GPUVendorID"):
                    node[k] = 0
                elif k == "GPUAdapter":
                    node[k] = "GPU-REDACTED"
                elif k in ("CPUString", "CPUBrand"):
                    node[k] = node[k].split("|")[0] if "|" in str(node[k]) else "CPU-REDACTED"
                elif k == "OSString":
                    node[k] = "Windows 10 (22H2)"
                elif k == "TotalPhysicalRAM" and isinstance(v, int):
                    gib = 1 << 30; node[k] = (v // (4*gib)) * (4*gib)
                elif k == "InstalledMemoryMB" and isinstance(v, int):
                    node[k] = (v // 4096) * 4096
                else:
                    walk(v)
        elif isinstance(node, list):
            for item in node: walk(item)
    walk(doc); return doc

def process_file(src: Path, dst: Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    ext = src.suffix.lower()
    if ext in HARD_SKIP:
        print(f"[skip-binary] {src}")
        return
    if ext not in TEXT_EXT:
        shutil.copy2(src, dst); return
    if src.name == "EAC_FILENAMES.txt":
        with src.open("r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
        lines = redact_filenames_txt(lines)
        dst.write_text("".join(lines), encoding="utf-8")
        return
    if src.name == "EAC_Key_Telemetry.json":
        doc = json.loads(src.read_text(encoding="utf-8"))
        doc = redact_key_telemetry_json(doc)
        dst.write_text(json.dumps(doc, indent=2), encoding="utf-8")
        return
    if src.name in ("EAC_ProcMon.csv", "EAC_ProcMon_Filtered.csv"):
        # These are known non-shippable; copy a stub note instead.
        dst.write_text(
            "REDACTOR-REFUSED: EAC_ProcMon*.csv carries a full process "
            "environment block in the Process Start detail column "
            "(AUTH_PASSWORD, CVC_API_KEY, OPENROUTER_API_KEY, "
            "COMPUTERNAME, et al). Re-capture under a clean Windows user "
            "rather than scrubbing in place.\n",
            encoding="utf-8")
        return
    try:
        text = src.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        # Fall back to byte replace for odd encodings.
        dst.write_bytes(redact_bytes(src.read_bytes())); return
    dst.write_text(redact_text(text), encoding="utf-8")

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input-dir",  required=True, type=Path)
    ap.add_argument("--output-dir", required=True, type=Path)
    ns = ap.parse_args()
    if not ns.input_dir.exists():
        print("input-dir missing", file=sys.stderr); return 2
    if within(ns.output_dir, ns.input_dir) or within(ns.input_dir, ns.output_dir):
        print("REFUSED: input and output paths overlap. Use a disjoint copy.",
              file=sys.stderr); return 2
    ns.output_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for root, dirs, files in os.walk(ns.input_dir):
        for name in files:
            src = Path(root) / name
            rel = src.relative_to(ns.input_dir)
            dst = ns.output_dir / rel
            process_file(src, dst); count += 1
    print(f"[done] {count} files processed into {ns.output_dir}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

Invocation (ALWAYS against a copy — the script refuses overlapping paths):

```
python -I C:\Users\user\Downloads\eac\opsec_redact.py ^
  --input-dir  D:\eac_copy ^
  --output-dir D:\eac_redacted
```

## 5. Hard-Skip Summary

Do not attempt to publish, scrub, or share the following without a
re-capture under a clean user:

- `traces/EAC_LiveDump.dmp` (2.3 GB kernel live dump)
- `traces/EAC_ProcMon.pml` (1.48 GB)
- `traces/EAC_ProcMon.csv`, `EAC_ProcMon_Filtered.csv`
- `traces/EAC_Runtime_Trace.etl`, `EAC_Runtime_Trace_Focused.etl`, `test.etl`
- `traces/EAC_Network_Trace.pcapng`, `.cap`, `.csv`, `.cab`, `.etl`

## 6. Verification Checklist Before Any Public Share

1. Run `opsec_redact.py` on a copy; diff the output tree size against the
   banned literal set with `grep -R -f banned.txt redacted/` (expect zero
   hits).
2. UTF-16LE sweep: `python -c "import sys; d=open(sys.argv[1],'rb').read();
   import re; [print(m) for m in re.finditer(b'V\x00b\x00l\x00a\x00k\x00',
   d)]"`.
3. Confirm `EAC_Key_Telemetry.json` has `"GameSessionID": "REDACTED"` on
   every match and `"local_ip": "REDACTED"` in
   `EAC_Network_Endpoints.json`.
4. Open `bishop_appendices_process-timeline.md` line 176 by hand — the
   long-line match from section 2.23 must be inspected and cleared.
5. All hard-skip binaries in section 5 must be excluded from any archive
   that leaves this machine.
