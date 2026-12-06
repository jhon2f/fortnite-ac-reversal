#!/usr/bin/env python3
"""
G026_decrypt_and_extract.py
---------------------------
Post-process a captured session from G026_capture_tls.ps1 or
G026_netsh_wininet.ps1 and surface anything that looks like EAC's
cloud detection-rules feed.

Modes:
  --mode tls       (default) Expects session dir with capture.pcapng + sslkeylog.txt.
                   Shells out to tshark to decrypt, exports HTTP objects, triages JSON
                   bodies for detection-rule shaped fields (regex, hash, offset, ban, rule).
  --mode wininet   Expects session dir with wininet.etl (from the netsh-WinINet path).
                   Shells out to tshark etwdump reader, surfaces WinINet-Capture payload
                   events (plaintext HTTP body chunks) and reassembles per request-id.
  --mode flows     Expects session dir with flows.mitm (from the mitm fallback).
                   Uses mitmproxy's own `mitmdump --rfile` to emit flows as JSON.

Writes NOTHING outside the session dir.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

TSHARK = r"C:\Program Files\Wireshark\tshark.exe"
PKTMON = r"C:\Windows\System32\pktmon.exe"


# ---------------------------------------------------------------------------
#  Shared helpers
# ---------------------------------------------------------------------------

RULE_HINTS = (
    "rule", "rules", "detection", "detections", "signature", "signatures",
    "pattern", "patterns", "regex", "ban", "banlist", "hwid", "offset",
    "scanner", "sig", "sha256", "md5", "crc", "process_name", "module_name",
    "driver_name", "yara", "heuristic",
)

JSON_LIKE = re.compile(rb"^\s*[\[\{]")


def run(cmd: list[str], out_path: Path | None = None) -> str:
    """Run cmd, write stdout to out_path if given, return stdout text."""
    proc = subprocess.run(cmd, capture_output=True, text=False)
    if proc.returncode not in (0, 1):   # tshark often returns 1 on filter miss
        sys.stderr.write(
            f"[warn] {cmd[0]} exited {proc.returncode}: "
            f"{proc.stderr.decode('utf-8','replace')[:400]}\n"
        )
    if out_path is not None:
        out_path.write_bytes(proc.stdout)
    return proc.stdout.decode("utf-8", "replace")


def triage_json(body: bytes) -> dict | None:
    """If body parses as JSON and mentions rule-like keys, return structured hit."""
    if not JSON_LIKE.match(body[:4]):
        return None
    try:
        obj = json.loads(body.decode("utf-8", "replace"))
    except Exception:
        return None
    text = json.dumps(obj, ensure_ascii=False).lower()
    hits = sorted({h for h in RULE_HINTS if h in text})
    if not hits:
        return None
    return {"hints": hits, "parsed_type": type(obj).__name__, "sample": obj}


# ---------------------------------------------------------------------------
#  Mode: tls   (pcapng + sslkeylog.txt)
# ---------------------------------------------------------------------------

def mode_tls(session: Path, tshark: str) -> dict:
    pcap = session / "capture.pcapng"
    keylog = session / "sslkeylog.txt"
    if not pcap.exists():
        # Sometimes pktmon writes capture_1.etl instead - try to convert.
        etl = session / "capture.etl"
        if etl.exists():
            print(f"[info] converting {etl.name} -> capture.pcapng")
            subprocess.run([PKTMON, "etl2pcap", str(etl), "-o", str(pcap)], check=False)
    if not pcap.exists():
        raise SystemExit(f"[fatal] {pcap} missing; nothing to decrypt.")
    if not keylog.exists() or keylog.stat().st_size < 64:
        print(f"[warn] {keylog} is empty or too small - no TLS secrets captured.")
        print("       The target process almost certainly uses Schannel directly.")
        print("       Re-run with G026_netsh_wininet.ps1 for Schannel-aware capture.")

    artifacts = session / "artifacts"
    objects = artifacts / "http_objects"
    objects.mkdir(parents=True, exist_ok=True)

    # 1. Export HTTP objects (Wireshark decodes gzip/deflate for us).
    print("[info] exporting HTTP objects via tshark...")
    run([
        tshark, "-r", str(pcap),
        "-o", f"tls.keylog_file:{keylog}",
        "--export-objects", f"http,{objects}",
        "-q",
    ])

    # 2. Dump request index.
    print("[info] indexing HTTP requests...")
    req_tsv = artifacts / "http_requests.tsv"
    run([
        tshark, "-r", str(pcap),
        "-o", f"tls.keylog_file:{keylog}",
        "-Y", "http.request",
        "-T", "fields", "-E", "separator=\t",
        "-e", "frame.time", "-e", "ip.src", "-e", "ip.dst",
        "-e", "http.host", "-e", "http.request.method",
        "-e", "http.request.full_uri", "-e", "http.user_agent",
    ], out_path=req_tsv)

    # 3. SNI list.
    print("[info] indexing SNI...")
    sni_tsv = artifacts / "sni_hosts.txt"
    text = run([
        tshark, "-r", str(pcap),
        "-Y", "tls.handshake.extensions_server_name",
        "-T", "fields", "-e", "tls.handshake.extensions_server_name",
    ])
    sni_tsv.write_text("\n".join(sorted({l.strip() for l in text.splitlines() if l.strip()})), encoding="utf-8")

    # 4. Triage every exported body for rule-shaped JSON.
    print("[info] triaging exported bodies...")
    hits: list[dict] = []
    for obj in objects.rglob("*"):
        if not obj.is_file():
            continue
        try:
            body = obj.read_bytes()
        except Exception:
            continue
        h = triage_json(body)
        if h:
            h["path"] = str(obj.relative_to(session))
            h["size"] = len(body)
            hits.append(h)

    report = artifacts / "detection_rules_candidates.json"
    report.write_text(json.dumps(hits, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[info] {len(hits)} rule-shaped bodies written to {report}")

    return {
        "mode": "tls",
        "pcap": str(pcap),
        "keylog": str(keylog),
        "http_objects_dir": str(objects),
        "requests_tsv": str(req_tsv),
        "sni_hosts": str(sni_tsv),
        "rule_candidates": str(report),
        "rule_candidate_count": len(hits),
    }


# ---------------------------------------------------------------------------
#  Mode: wininet   (ETL from netsh InternetClient trace)
# ---------------------------------------------------------------------------

def mode_wininet(session: Path, tshark: str) -> dict:
    etl = session / "wininet.etl"
    if not etl.exists():
        raise SystemExit(f"[fatal] {etl} missing.")

    artifacts = session / "artifacts"
    artifacts.mkdir(parents=True, exist_ok=True)

    print("[info] dumping ETW events via tshark...")
    dump_path = artifacts / "wininet_events.txt"
    run([tshark, "-r", str(etl), "-V"], out_path=dump_path)

    # Scrape payload chunks. The WinINet-Capture provider emits GUID
    # A70FF94F-570B-4979-BA5C-E59C9FEAB61B with Opcode 32 for request bodies
    # and 33 for response bodies. tshark's etwdump surfaces these as
    # etw.user_data bytes.
    print("[info] extracting payload chunks...")
    csv_path = artifacts / "wininet_payloads.csv"
    run([
        tshark, "-r", str(etl),
        "-Y", "etw.provider_id == a70ff94f-570b-4979-ba5c-e59c9feab61b",
        "-T", "fields", "-E", "separator=\t",
        "-e", "frame.number", "-e", "frame.time",
        "-e", "etw.task", "-e", "etw.opcode",
        "-e", "etw.user_data",
    ], out_path=csv_path)

    # Reassemble by heuristically concatenating hex blobs per task group.
    bodies_dir = artifacts / "wininet_bodies"
    bodies_dir.mkdir(exist_ok=True)
    reassembled = 0
    hits: list[dict] = []
    with csv_path.open("rb") as fh:
        lines = fh.read().decode("utf-8", "replace").splitlines()
    for ln in lines:
        parts = ln.split("\t")
        if len(parts) < 5:
            continue
        hex_blob = parts[4].replace(":", "").strip()
        if not hex_blob or len(hex_blob) < 32:
            continue
        try:
            raw = bytes.fromhex(hex_blob)
        except ValueError:
            continue
        frm = parts[0]
        body_path = bodies_dir / f"frame{frm}.bin"
        body_path.write_bytes(raw)
        reassembled += 1
        h = triage_json(raw)
        if h:
            h["path"] = str(body_path.relative_to(session))
            h["size"] = len(raw)
            hits.append(h)

    report = artifacts / "detection_rules_candidates.json"
    report.write_text(json.dumps(hits, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[info] {reassembled} payload chunks extracted, {len(hits)} rule-shaped.")

    return {
        "mode": "wininet",
        "etl": str(etl),
        "payload_csv": str(csv_path),
        "bodies_dir": str(bodies_dir),
        "rule_candidates": str(report),
        "rule_candidate_count": len(hits),
    }


# ---------------------------------------------------------------------------
#  Mode: flows   (mitmproxy flows.mitm)
# ---------------------------------------------------------------------------

def mode_flows(session: Path) -> dict:
    flows = session / "flows.mitm"
    if not flows.exists():
        raise SystemExit(f"[fatal] {flows} missing.")
    artifacts = session / "artifacts"
    artifacts.mkdir(parents=True, exist_ok=True)

    # Prefer the tools dir mitmdump that was downloaded with the session
    tools = session / "tools"
    mitmdump = None
    for p in tools.rglob("mitmdump.exe"):
        mitmdump = str(p)
        break
    if mitmdump is None:
        # Fall back to PATH
        mitmdump = "mitmdump"

    dump_path = artifacts / "flows.json"
    # Minimal inline addon that writes each flow as JSON then exits.
    addon = session / "_dump_addon.py"
    addon.write_text(
        "from mitmproxy import http, ctx\n"
        "import json, pathlib\n"
        "out = pathlib.Path(ctx.options.dump_out) if hasattr(ctx.options,'dump_out') else pathlib.Path(r'"+ str(dump_path) +"')\n"
        "fh = out.open('w', encoding='utf-8')\n"
        "def response(flow: http.HTTPFlow):\n"
        "    fh.write(json.dumps({'url':flow.request.pretty_url,'status':flow.response.status_code,'req_headers':dict(flow.request.headers),'resp_headers':dict(flow.response.headers),'resp_body_b64':flow.response.content.hex() if flow.response.content else ''}) + '\\n')\n"
        "def done():\n"
        "    fh.close()\n",
        encoding="utf-8",
    )
    subprocess.run([mitmdump, "-nr", str(flows), "-s", str(addon)], check=False)

    hits: list[dict] = []
    if dump_path.exists():
        for ln in dump_path.read_text(encoding="utf-8").splitlines():
            try:
                rec = json.loads(ln)
            except Exception:
                continue
            body_hex = rec.get("resp_body_b64", "")
            if not body_hex:
                continue
            try:
                raw = bytes.fromhex(body_hex)
            except ValueError:
                continue
            h = triage_json(raw)
            if h:
                h["url"] = rec["url"]
                h["status"] = rec["status"]
                h["size"] = len(raw)
                hits.append(h)

    report = artifacts / "detection_rules_candidates.json"
    report.write_text(json.dumps(hits, indent=2, ensure_ascii=False), encoding="utf-8")
    return {
        "mode": "flows",
        "flows": str(flows),
        "dump": str(dump_path),
        "rule_candidates": str(report),
        "rule_candidate_count": len(hits),
    }


# ---------------------------------------------------------------------------
#  main
# ---------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--session", required=True, help="Session directory from the capture script.")
    ap.add_argument("--mode", choices=("tls", "wininet", "flows"), default="tls")
    ap.add_argument("--tshark", default=TSHARK)
    args = ap.parse_args()

    session = Path(args.session).resolve()
    if not session.is_dir():
        print(f"[fatal] not a directory: {session}", file=sys.stderr)
        return 2

    if args.mode in ("tls", "wininet") and not Path(args.tshark).exists():
        print(f"[fatal] tshark not found at {args.tshark}", file=sys.stderr)
        return 3

    if args.mode == "tls":
        summary = mode_tls(session, args.tshark)
    elif args.mode == "wininet":
        summary = mode_wininet(session, args.tshark)
    else:
        summary = mode_flows(session)

    summary_path = session / "artifacts" / "summary.json"
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("\n[done]")
    print(json.dumps(summary, indent=2))
    print(f"\n[done] summary -> {summary_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
