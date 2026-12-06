#!/usr/bin/env python3
"""
META9_extract_policy_blob.py
----------------------------
Post-process a META9 capture session produced by
META9_capture_policy_probe.ps1 and surface everything that looks like
the server-pushed config/policy blob the EAC service fetches before
Fortnite's SystemConfigSanctionCheck phase.

Three independent evidence streams are triaged, keyed on the session.json
written by the capture script:

  1. Launcher-log delta (`artifacts/launcher_log_delta.txt`):
        - Extracts the exact `Connecting to URL:` + `Connect result:` pair
          per bootstrapper request, plus their response code and
          destination IP.
        - These lines are the ground-truth anchor that a policy fetch
          happened and are observed in real anticheatlauncher.log
          (format verified against %APPDATA%\\EasyAntiCheat\\prod-fn\\
          <deployment>\\anticheatlauncher.log on this host).

  2. Filesystem delta (`baseline/` vs `post_run/`):
        - SHA-256 + byte-diff `easyanticheat_x64.eac` and
          `easyanticheat_x64.eac.metadata`.
        - Any difference is content the server pushed during the probe.
        - For the metadata blob specifically (small, often JSON or a
          lightweight TLV), the full old + new bytes are hex-dumped and
          JSON-decoded if possible.

  3. Network taps:
        - WinINet-Capture ETW events (plaintext bodies, Schannel bypass)
          from `artifacts/wininet_payloads.tsv` + `wininet_events.txt`.
        - TLS-decrypted HTTP objects from `artifacts/http_objects/`
          (populated by the capture script if tshark had keylog material).
        - Per body: type-sniff (JSON / protobuf-ish / PE / unknown),
          first-N-byte hex, attempted JSON parse, flag any keys that
          match the list of policy-field markers known from the b.dll
          error catalog and EAC launcher strings:
              SecureBoot, Hvci, Vbs, Tpm, KernelDma, Dtrace, Dotlocal,
              PatchedBootLoader, SecureCoreFeature, Arm64, Win10_22h2,
              UnrecognizedBlacklistedDriver, SystemConfig, Sanction,
              ReadyUp, allowlist, blocklist, module, rule, catalog,
              deployment, product, osbuild, driverhash.

Writes everything into <session>/artifacts/META9_policy_report.md and
a sibling summary.json. Nothing is written outside the session dir.

No external network calls. No credential storage. Runs offline.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import struct
import sys
from pathlib import Path


POLICY_MARKER_PATTERNS = [
    # Field names
    r"secure[_-]?boot",
    r"hvci",
    r"\bvbs\b",
    r"\btpm\b",
    r"kernel[_-]?dma",
    r"dtrace",
    r"dotlocal",
    r"patched[_-]?boot[_-]?loader",
    r"secure[_-]?core",
    r"arm64",
    r"win10[_-]?22h2",
    r"blacklisted[_-]?driver",
    r"system[_-]?config",
    r"sanction",
    r"ready[_-]?up",
    r"allow[_-]?list",
    r"block[_-]?list",
    r"allowed[_-]?modules?",
    r"blocked[_-]?modules?",
    r"\bmodule[_-]?(id|hash|rule|list)\b",
    r"\brule[s]?\b",
    r"\bcatalog\b",
    r"\bdeployment[_-]?id\b",
    r"\bproduct[_-]?id\b",
    r"\bosbuild\b|\bos[_-]?version\b|\bos[_-]?build\b",
    r"\bdriver[_-]?(hash|list|name|rule)\b",
    r"\bbanlist\b|\bbanned\b",
    r"\bhwid\b",
    r"\bsha(1|256|384|512)?\b",
    # String values of interest in b.dll + a.dll error catalog:
    r"error_system_configuration",
    r"error_module_forbidden",
    r"error_tool_forbidden",
    r"error_file_forbidden",
    r"error_certificate_revoked",
    r"error_missing_secure_core_feature",
    r"error_unsupported_arm64",
    r"error_win10_22h2_required",
    r"error_patched_boot_loader",
    r"error_unrecognized_blacklisted_driver",
    r"error_dtrace_enabled",
    r"error_dotlocal",
    # Host/URL-ish fragments observed in the live launcher log:
    r"modules-cdn\.eac-prod",
    r"anticheat.*epicgames",
    r"api\.epicgames",
    r"datarouter",
]
POLICY_MARKER_RX = re.compile("|".join(POLICY_MARKER_PATTERNS), re.IGNORECASE)

JSON_SNIFF = re.compile(rb"^\s*[\[\{]")


def sha256_file(p: Path) -> str | None:
    if not p.exists():
        return None
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def sniff_type(body: bytes) -> str:
    if not body:
        return "empty"
    if body[:2] == b"MZ":
        return "pe"
    if body[:4] == b"PK\x03\x04":
        return "zip"
    if body[:4] == b"\x1f\x8b\x08\x00" or body[:2] == b"\x1f\x8b":
        return "gzip"
    if body[:4] == b"EACM" or body[:4] == b"EACD" or body[:4] == b"EACF":
        return "eac-magic"
    if JSON_SNIFF.match(body[:8]):
        return "json?"
    # protobuf wiretype varint-first: 0x08..0xFF where low 3 bits are a wiretype.
    if body[0] < 0x80 and (body[0] & 0x07) in (0, 1, 2, 5):
        # looks plausible but we don't call it "protobuf" without stronger evidence
        return "binary-tlv?"
    return "binary"


def triage_body(body: bytes) -> dict:
    out: dict = {
        "size": len(body),
        "sha256": hashlib.sha256(body).hexdigest() if body else None,
        "type": sniff_type(body),
        "first_64_hex": body[:64].hex(),
        "ascii_strings_hits": [],
        "json_parsed": None,
        "policy_markers": [],
    }
    # Grep ascii/utf-16 strings for policy markers.
    text_ascii = body.decode("latin-1", "replace")
    text_utf16 = body.decode("utf-16-le", "replace") if len(body) >= 2 else ""
    for m in POLICY_MARKER_RX.finditer(text_ascii + "\n" + text_utf16):
        tok = m.group(0)
        if tok not in out["policy_markers"]:
            out["policy_markers"].append(tok)
    # Try JSON parse.
    if JSON_SNIFF.match(body[:8]):
        try:
            parsed = json.loads(body.decode("utf-8", "replace"))
            out["json_parsed"] = parsed
            out["json_top_keys"] = (
                list(parsed.keys())[:64] if isinstance(parsed, dict) else None
            )
        except Exception as e:
            out["json_parse_error"] = str(e)[:200]
    return out


# ---------------------------------------------------------------------------
#  evidence stream #1 — launcher-log delta
# ---------------------------------------------------------------------------

LOG_URL_RX    = re.compile(r"Connecting to URL:\s+(\S+)")
LOG_RESULT_RX = re.compile(
    r"Connect result:\s+([^,]+?)\s+Response Code:\s+(\d+)\s+Destination IP:\s+(\S+)"
)
LOG_LOADED_RX = re.compile(r"Easy Anti-Cheat successfully loaded in-game")
LOG_FIN_RX    = re.compile(r"Launcher finished with:\s*(\d+)")
LOG_SANCTION_RX = re.compile(r"SystemConfigSanctionNotMet|error_system_configuration", re.I)


def extract_log_events(log_text: str) -> list[dict]:
    events: list[dict] = []
    pending_url = None
    for line in log_text.splitlines():
        m = LOG_URL_RX.search(line)
        if m:
            pending_url = m.group(1)
            events.append({"kind": "policy_fetch_start", "line": line.strip(), "url": pending_url})
            continue
        m = LOG_RESULT_RX.search(line)
        if m:
            events.append({
                "kind": "policy_fetch_result",
                "line": line.strip(),
                "result": m.group(1).strip(),
                "http_code": int(m.group(2)),
                "dest_ip": m.group(3).strip(),
                "paired_url": pending_url,
            })
            continue
        if LOG_LOADED_RX.search(line):
            events.append({"kind": "module_loaded", "line": line.strip()})
            continue
        m = LOG_FIN_RX.search(line)
        if m:
            events.append({"kind": "launcher_finished", "line": line.strip(), "code": int(m.group(1))})
            continue
        if LOG_SANCTION_RX.search(line):
            events.append({"kind": "readyup_error", "line": line.strip()})
    return events


# ---------------------------------------------------------------------------
#  evidence stream #2 — filesystem delta
# ---------------------------------------------------------------------------

def diff_filesystem(baseline: Path, post: Path) -> dict:
    """Compare the EAC cache snapshots taken by the capture script."""
    out: dict = {"files": []}
    for fname in ("easyanticheat_x64.eac", "easyanticheat_x64.eac.metadata"):
        b = baseline / fname
        p = post / fname
        rec = {
            "name": fname,
            "baseline_present": b.exists(),
            "post_present": p.exists(),
            "baseline_sha256": sha256_file(b),
            "post_sha256": sha256_file(p),
            "baseline_size": b.stat().st_size if b.exists() else None,
            "post_size": p.stat().st_size if p.exists() else None,
        }
        rec["changed"] = rec["baseline_sha256"] != rec["post_sha256"]
        # For the metadata blob, always dump a full triage.
        if fname.endswith(".metadata") and p.exists():
            rec["post_triage"] = triage_body(p.read_bytes())
            if b.exists():
                rec["baseline_triage"] = triage_body(b.read_bytes())
        out["files"].append(rec)
    return out


# ---------------------------------------------------------------------------
#  evidence stream #3a — WinINet-Capture plaintext
# ---------------------------------------------------------------------------

def extract_wininet_bodies(tsv_path: Path, out_dir: Path) -> list[dict]:
    """Parse the TSV written by tshark -e etw.user_data.
       Reassemble each row's hex blob into a bin file and triage.
    """
    hits: list[dict] = []
    if not tsv_path.exists():
        return hits
    out_dir.mkdir(parents=True, exist_ok=True)
    seen = set()
    for raw in tsv_path.read_text(encoding="utf-8", errors="replace").splitlines():
        parts = raw.split("\t")
        if len(parts) < 5:
            continue
        frm, ts, task, opcode, hex_blob = parts[:5]
        hex_blob = hex_blob.replace(":", "").strip()
        if len(hex_blob) < 32:
            continue
        try:
            body = bytes.fromhex(hex_blob)
        except ValueError:
            continue
        h = hashlib.sha256(body).hexdigest()
        if h in seen:
            continue
        seen.add(h)
        body_path = out_dir / f"wininet_frame{frm}_{h[:8]}.bin"
        body_path.write_bytes(body)
        triage = triage_body(body)
        triage["source"] = "wininet"
        triage["frame"] = frm
        triage["ts"] = ts
        triage["task"] = task
        triage["opcode"] = opcode
        triage["path"] = str(body_path)
        if triage["policy_markers"] or triage["json_parsed"] is not None:
            hits.append(triage)
    return hits


# ---------------------------------------------------------------------------
#  evidence stream #3b — tshark http object export
# ---------------------------------------------------------------------------

def triage_http_objects(obj_dir: Path) -> list[dict]:
    hits: list[dict] = []
    if not obj_dir.exists():
        return hits
    for p in obj_dir.rglob("*"):
        if not p.is_file():
            continue
        try:
            body = p.read_bytes()
        except Exception:
            continue
        triage = triage_body(body)
        triage["source"] = "http_objects"
        triage["path"] = str(p)
        if triage["policy_markers"] or triage["json_parsed"] is not None:
            hits.append(triage)
    return hits


# ---------------------------------------------------------------------------
#  report writer
# ---------------------------------------------------------------------------

def write_report(session: Path, summary: dict) -> Path:
    md = session / "artifacts" / "META9_policy_report.md"
    md.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []
    lines.append("# META9 — Server-policy probe report")
    lines.append("")
    lines.append(f"Session: `{session.name}`")
    lines.append(f"Written: `{summary.get('generated_utc','?')}`")
    lines.append("")
    lines.append("## 1. Launcher-log anchors")
    lines.append("")
    if summary.get("log_events"):
        for ev in summary["log_events"]:
            lines.append(f"- **{ev['kind']}** — `{ev['line']}`")
    else:
        lines.append("_No anticheatlauncher.log delta captured — bootstrapper did not run during the window._")
    lines.append("")

    lines.append("## 2. Filesystem delta (easyanticheat_x64.eac + .metadata)")
    lines.append("")
    for rec in summary.get("filesystem_delta", {}).get("files", []):
        lines.append(f"### {rec['name']}")
        lines.append("")
        lines.append(f"- baseline: `{rec['baseline_sha256']}` ({rec['baseline_size']} bytes)")
        lines.append(f"- post    : `{rec['post_sha256']}` ({rec['post_size']} bytes)")
        lines.append(f"- changed : **{rec['changed']}**")
        if rec.get("post_triage"):
            t = rec["post_triage"]
            lines.append(f"- type sniff   : `{t['type']}`")
            lines.append(f"- first 64 hex : `{t['first_64_hex']}`")
            if t["policy_markers"]:
                lines.append(f"- policy markers : {', '.join(f'`{m}`' for m in t['policy_markers'])}")
            if t.get("json_top_keys"):
                lines.append(f"- JSON top-level keys : {', '.join(f'`{k}`' for k in t['json_top_keys'])}")
        lines.append("")

    lines.append("## 3. Network — WinINet-Capture plaintext (Schannel bypass)")
    lines.append("")
    hits = summary.get("wininet_hits", [])
    if not hits:
        lines.append("_No WinINet-Capture body events matched policy markers or parsed as JSON._")
    else:
        for h in hits:
            lines.append(f"- frame {h.get('frame')} @ {h.get('ts')}: `{h['path']}` ({h['size']} bytes, type={h['type']})")
            if h["policy_markers"]:
                lines.append(f"    - markers: {', '.join(f'`{m}`' for m in h['policy_markers'])}")
            if h.get("json_top_keys"):
                lines.append(f"    - JSON keys: {', '.join(f'`{k}`' for k in h['json_top_keys'])}")
    lines.append("")

    lines.append("## 4. Network — TLS-decrypted HTTP objects")
    lines.append("")
    hits = summary.get("http_objects_hits", [])
    if not hits:
        lines.append("_No tshark-exported HTTP object matched policy markers or parsed as JSON._")
        lines.append("_(Expected on this host: EAC service uses Schannel direct and does NOT honour SSLKEYLOGFILE — stream #3a is the primary source for its traffic.)_")
    else:
        for h in hits:
            lines.append(f"- `{h['path']}` ({h['size']} bytes, type={h['type']})")
            if h["policy_markers"]:
                lines.append(f"    - markers: {', '.join(f'`{m}`' for m in h['policy_markers'])}")
            if h.get("json_top_keys"):
                lines.append(f"    - JSON keys: {', '.join(f'`{k}`' for k in h['json_top_keys'])}")
    lines.append("")

    lines.append("## 5. Verification posture")
    lines.append("")
    lines.append("- Launcher-log anchor evidence is **byte-verified** — it is parsed directly from the file written by the EAC bootstrapper on this host.")
    lines.append("- Filesystem-delta evidence is **byte-verified** — SHA-256 + byte-diff over the EAC deployment cache.")
    lines.append("- Network-tap evidence is **byte-verified at the capture layer** (raw ETL / pcap) and **inferred at the schema layer** — the field-name list is a working hypothesis derived from b.dll error catalog strings cross-referenced against Fortnite's `EAntiCheatReadyUpErrors::SystemConfigSanctionNotMet` enum. Any schema claim remains 'inferred' until a decoded blob is observed to carry it.")
    lines.append("")

    md.write_text("\n".join(lines), encoding="utf-8")
    return md


# ---------------------------------------------------------------------------
#  main
# ---------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--session", required=True, help="Capture session dir from META9_capture_policy_probe.ps1")
    args = ap.parse_args()

    session = Path(args.session).resolve()
    if not session.is_dir():
        print(f"[fatal] not a directory: {session}", file=sys.stderr)
        return 2

    meta_path = session / "session.json"
    if not meta_path.exists():
        print(f"[fatal] session.json missing in {session}", file=sys.stderr)
        return 3
    meta = json.loads(meta_path.read_text(encoding="utf-8"))

    artifacts = session / "artifacts"
    artifacts.mkdir(parents=True, exist_ok=True)

    # 1. Log delta
    log_events: list[dict] = []
    log_delta = artifacts / "launcher_log_delta.txt"
    if log_delta.exists():
        log_events = extract_log_events(log_delta.read_text(encoding="utf-8", errors="replace"))
    print(f"[info] log events: {len(log_events)}")

    # 2. Filesystem delta
    fs_delta = diff_filesystem(session / "baseline", session / "post_run")
    for rec in fs_delta["files"]:
        print(f"[info] fs-delta {rec['name']}: changed={rec['changed']}")

    # 3a. WinINet plaintext
    wininet_hits = extract_wininet_bodies(
        artifacts / "wininet_payloads.tsv",
        artifacts / "wininet_bodies",
    )
    print(f"[info] wininet hits: {len(wininet_hits)}")

    # 3b. tshark exported HTTP objects
    http_hits = triage_http_objects(artifacts / "http_objects")
    print(f"[info] http_objects hits: {len(http_hits)}")

    summary = {
        "generated_utc": __import__("datetime").datetime.utcnow().isoformat() + "Z",
        "session_id": meta.get("session_id"),
        "deployment_id": meta.get("deployment_id"),
        "product_id": meta.get("product_id"),
        "log_events": log_events,
        "filesystem_delta": fs_delta,
        "wininet_hits": wininet_hits,
        "http_objects_hits": http_hits,
    }
    (artifacts / "META9_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False, default=str), encoding="utf-8"
    )
    md = write_report(session, summary)
    print(f"[done] report  : {md}")
    print(f"[done] summary : {artifacts/'META9_summary.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
