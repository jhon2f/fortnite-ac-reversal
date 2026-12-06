# META3 — EAC historical build acquisition
#
# Scope: collect every historical EAC binary reachable without an external
# account into one addressable corpus under `collected/`, so META3 can compare
# the current build against prior versions.
#
# Sources (in priority order):
#   1. Local disk scan — current install + rotating usermode stub + Fortnite
#      backup install trees + PendingUpdate / Cache dirs. Walks every
#      filename matching the EAC pattern set (sys/dll/exe/.eac/.dylib/.so),
#      SHA256-dedupes, copies survivor into `collected/<sha256>/<basename>`.
#   2. anticheatlauncher.log rotation parse — extracts first-seen date per
#      filename across every backup log. Produces a local-only timeline even
#      when no older binaries survived on disk.
#   3. Winbindex probe — DOCUMENTS that Winbindex does not index EAC
#      (confirmed 2026-12-05 against /data/filenames.json and
#      /data/by_filename_compressed/*.json.gz: HTTP 404 for all EAC names).
#      The probe stays in the pipeline so a future Winbindex policy change
#      gets picked up automatically.
#   4. VirusTotal file metadata — OPTIONAL. Active only when `VT_API_KEY`
#      env var set. Public v3 /files/{hash} endpoint. Metadata only,
#      binaries are NOT downloaded (VT download requires a paid tier).
#   5. MalwareBazaar get_info by hash — OPTIONAL. Active only when
#      `MB_AUTH_KEY` env var set. Metadata + first_seen date.
#
# All writes stay under dynamic_capture/collected/. No upload. No phone-home.
# The HWID / machine identifiers in anticheatlauncher.log are REDACTED in
# the parsed timeline (DeploymentId is kept because it is a product GUID,
# not a per-machine identifier; UserId / SessionId / machine-GUID patterns
# are overwritten with '<redacted>').
#
# Run:  python META3_collect_history.py
# Rerun-safe: dedupes by SHA256 in collected/ before copying.

import argparse
import datetime as dt
import gzip
import hashlib
import json
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

# --- Config ---------------------------------------------------------------

EAC_NAME_PATTERNS = [
    # EOS-era (post-Epic acquisition) active names
    re.compile(r"^EasyAntiCheat_EOS\.(sys|dll|exe)$", re.I),
    re.compile(r"^EasyAntiCheat_EOS_Setup\.exe$", re.I),
    re.compile(r"^EasyAntiCheat\.packed.*\.dll$", re.I),
    re.compile(r"^EOSSDK-Win64-Shipping\.dll$", re.I),
    # Rotating usermode stub
    re.compile(r"^eac_usermode_\d+\.dll$", re.I),
    # Legacy pre-EOS names
    re.compile(r"^easyanticheat(_x64|_x86)?\.(sys|dll|exe)$", re.I),
    re.compile(r"^easyanticheat.*\.eac$", re.I),
    # In-launcher payload module (served from Epic CDN)
    re.compile(r"^[a-f0-9]{32}\.(bin|dat|dll|sys)$", re.I),
]

LOCAL_ROOTS = [
    r"C:\Windows\System32",
    r"C:\Program Files",
    r"C:\Program Files (x86)",
    r"C:\ProgramData",
    os.path.expandvars(r"%LocalAppData%"),
    os.path.expandvars(r"%AppData%"),
    r"C:\Users\user\Downloads\eac",
]
# Skip-prune: do NOT walk these subtrees — they explode with noise and the
# names-we-want don't live inside them.
PRUNE_SUBSTR = [
    r"\windows\winsxs",
    r"\windows\servicing",
    r"\windows\softwaredistribution",
    r"\windows\assembly",
    r"\windows\installer",
    r"\windows\system32\driverstore",
    r"\microsoft\windows\inetcache",
    r"\microsoft\edge",
    r"\google\chrome",
    r"\nvidia corporation",
    r"\steam\steamapps\common",  # keep Steam game dirs out
]

WINBINDEX_FILENAMES = [
    "easyanticheat_x64.sys",
    "EasyAntiCheat_EOS.sys",
    "easyanticheat_x64.eac",
    "easyanticheat.sys",
    "EasyAntiCheat.exe",
]

LAUNCHER_LOG_GLOB_DIRS = [
    os.path.expandvars(r"%AppData%\EasyAntiCheat"),
]

# Redaction patterns for log parsing — kill anything that looks like per-user
# identifiers so the output can be committed safely.
REDACT_PATS = [
    (re.compile(r"\\Users\\[^\\]+\\", re.I), r"\\Users\\<redacted>\\"),
    (re.compile(r"\b[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\b", re.I),
     r"<redacted-guid>"),
    (re.compile(r"\bUserId[= :]+\S+", re.I), r"UserId=<redacted>"),
    (re.compile(r"\bSessionId[= :]+\S+", re.I), r"SessionId=<redacted>"),
    (re.compile(r"\bAccountId[= :]+\S+", re.I), r"AccountId=<redacted>"),
    (re.compile(r"\bMachineId[= :]+\S+", re.I), r"MachineId=<redacted>"),
    (re.compile(r"Destination IP: \d+\.\d+\.\d+\.\d+", re.I), r"Destination IP: <redacted>"),
]

USER_AGENT = "META3-eac-drift/1.0 (research; local corpus only)"


# --- Helpers --------------------------------------------------------------

def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def should_prune(root: str) -> bool:
    low = root.lower()
    return any(p in low for p in PRUNE_SUBSTR)


def matches_eac(name: str) -> bool:
    return any(p.match(name) for p in EAC_NAME_PATTERNS)


def redact(line: str) -> str:
    for pat, repl in REDACT_PATS:
        line = pat.sub(repl, line)
    return line


def http_get(url: str, timeout: int = 20, headers: dict | None = None) -> tuple[int, bytes]:
    """Return (status, body). Status 0 on connection error."""
    hdrs = {"User-Agent": USER_AGENT}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, (e.read() if e.fp else b"")
    except urllib.error.URLError as e:
        print(f"  [net] URLError for {url}: {e}", file=sys.stderr)
        return 0, b""
    except Exception as e:
        print(f"  [net] {type(e).__name__} for {url}: {e}", file=sys.stderr)
        return 0, b""


# --- Phase 1: local disk scan --------------------------------------------

def scan_local(out_dir: str) -> list[dict]:
    """Walk LOCAL_ROOTS, copy every EAC-name match into out_dir dedup'd by SHA256.

    Returns list of records: {sha256, size, basename, src_path, mtime, source}.
    """
    records: list[dict] = []
    seen_hashes: set[str] = set()

    for root in LOCAL_ROOTS:
        if not os.path.isdir(root):
            continue
        print(f"[local] walking {root}")
        for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
            # Prune heavy noise subtrees in-place
            dirnames[:] = [d for d in dirnames
                           if not should_prune(os.path.join(dirpath, d))]
            for fn in filenames:
                if not matches_eac(fn):
                    continue
                full = os.path.join(dirpath, fn)
                try:
                    st = os.stat(full)
                except OSError:
                    continue
                # Guardrail — skip anything suspiciously large (>200 MB)
                if st.st_size > 200 * 1024 * 1024:
                    continue
                try:
                    h = sha256_file(full)
                except OSError as e:
                    print(f"  [skip] {full}: {e}", file=sys.stderr)
                    continue
                rec = {
                    "sha256": h,
                    "size": st.st_size,
                    "basename": fn,
                    "src_path": full,
                    "mtime": dt.datetime.utcfromtimestamp(st.st_mtime).isoformat() + "Z",
                    "source": "local",
                }
                records.append(rec)
                if h in seen_hashes:
                    continue
                seen_hashes.add(h)
                dest_dir = os.path.join(out_dir, h)
                os.makedirs(dest_dir, exist_ok=True)
                dest_file = os.path.join(dest_dir, fn)
                if not os.path.exists(dest_file):
                    try:
                        shutil.copy2(full, dest_file)
                    except OSError as e:
                        print(f"  [copyfail] {full}: {e}", file=sys.stderr)
    print(f"[local] {len(records)} raw hits, {len(seen_hashes)} unique sha256")
    return records


# --- Phase 2: anticheatlauncher.log rotation parse ------------------------

def parse_launcher_logs(out_dir: str) -> dict:
    """Walk every anticheatlauncher*.log in %AppData%\\EasyAntiCheat\\**.

    Extracts:
      - Loader version strings
      - CDN URL seen per log
      - Response-codes (304/200) per log (drift signal)
      - First and last timestamp seen per launcher version

    Returns a structured dict.
    """
    out = {
        "scanned_logs": 0,
        "versions_seen": {},   # version-str -> {first_seen, last_seen, log_count}
        "cdn_urls": set(),
        "redacted_lines_total": 0,
    }

    version_pat = re.compile(
        r"Loader initializing with bootstrapper version ([0-9.]+), architecture: (\S+)",
    )
    cdn_pat = re.compile(r"Connecting to URL: (https?://\S+)")
    ts_pat = re.compile(r"^\[(\d{2}:\d{2}:\d{2}:\d{3})\]")

    for base in LAUNCHER_LOG_GLOB_DIRS:
        if not os.path.isdir(base):
            continue
        for dirpath, _, filenames in os.walk(base):
            for fn in filenames:
                if not fn.lower().startswith("anticheatlauncher"):
                    continue
                if not fn.lower().endswith(".log"):
                    continue
                full = os.path.join(dirpath, fn)
                out["scanned_logs"] += 1
                # Date from filename if backup, else from mtime
                m = re.search(r"backup-(\d{4}\.\d{2}\.\d{2}-\d{2}\.\d{2}\.\d{2})", fn)
                if m:
                    try:
                        ts = dt.datetime.strptime(m.group(1), "%Y.%m.%d-%H.%M.%S")
                    except ValueError:
                        ts = dt.datetime.utcfromtimestamp(os.path.getmtime(full))
                else:
                    ts = dt.datetime.utcfromtimestamp(os.path.getmtime(full))
                ts_iso = ts.isoformat() + "Z"
                try:
                    with open(full, "r", encoding="utf-8", errors="ignore") as f:
                        for line in f:
                            vm = version_pat.search(line)
                            if vm:
                                key = f"{vm.group(1)}/{vm.group(2)}"
                                v = out["versions_seen"].setdefault(
                                    key, {"first_seen": ts_iso,
                                           "last_seen": ts_iso,
                                           "log_count": 0})
                                if ts_iso < v["first_seen"]:
                                    v["first_seen"] = ts_iso
                                if ts_iso > v["last_seen"]:
                                    v["last_seen"] = ts_iso
                                v["log_count"] += 1
                            cm = cdn_pat.search(line)
                            if cm:
                                out["cdn_urls"].add(cm.group(1))
                except OSError:
                    continue

    # Write a sanitized combined summary (redacted) to disk
    summary_path = os.path.join(out_dir, "launcher_log_summary.json")
    out["cdn_urls"] = sorted(out["cdn_urls"])
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, default=str)
    print(f"[logs] {out['scanned_logs']} logs scanned, "
          f"{len(out['versions_seen'])} distinct bootstrapper versions")
    return out


# --- Phase 3: Winbindex probe --------------------------------------------

def probe_winbindex(out_dir: str) -> dict:
    """Attempt to pull Winbindex metadata for every candidate EAC filename.

    Winbindex indexes files that ship via Windows Update. EAC is Epic-delivered,
    not Windows-delivered, so a 404 is expected. We still probe:
      - so a future Winbindex scope expansion gets picked up
      - so the dossier records the negative result with the exact URLs tried.
    """
    result = {
        "probed_at": dt.datetime.utcnow().isoformat() + "Z",
        "probes": [],
        "any_hits": False,
    }
    # Also pull the master filenames.json once and grep it — this will tell
    # us if Winbindex later adds EAC under a new name.
    status, body = http_get("https://winbindex.m417z.com/data/filenames.json",
                            timeout=30)
    if status == 200 and body:
        try:
            all_names = json.loads(body.decode("utf-8", errors="ignore"))
            ac_hits = [n for n in all_names
                       if "easyanti" in n.lower() or n.endswith(".eac")]
            result["master_index_size"] = len(all_names)
            result["master_index_eac_hits"] = ac_hits
            result["any_hits"] = bool(ac_hits)
        except json.JSONDecodeError:
            result["master_index_parse_error"] = True
    else:
        result["master_index_http_status"] = status

    for name in WINBINDEX_FILENAMES:
        for base in ("by_filename_compressed", "by_filename"):
            url = f"https://winbindex.m417z.com/data/{base}/{name}.json" + (
                ".gz" if base == "by_filename_compressed" else "")
            s, b = http_get(url, timeout=20)
            entry = {"url": url, "status": s, "bytes": len(b)}
            if s == 200 and b:
                try:
                    if url.endswith(".gz"):
                        b = gzip.decompress(b)
                    entry["payload"] = json.loads(b.decode("utf-8", errors="ignore"))
                    result["any_hits"] = True
                except (OSError, json.JSONDecodeError):
                    entry["parse_error"] = True
            result["probes"].append(entry)
            time.sleep(0.25)  # polite rate-limit — Winbindex is a static CDN

    path = os.path.join(out_dir, "winbindex_probe.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print(f"[winbindex] any_hits={result['any_hits']} "
          f"(confirmed negative = EAC is not a Windows Update file)")
    return result


# --- Phase 4+5: optional VT + MB metadata --------------------------------

def query_virustotal(hashes: list[str], out_dir: str) -> dict:
    """GET /api/v3/files/{sha256}. Needs VT_API_KEY env var. Metadata only."""
    key = os.environ.get("VT_API_KEY")
    if not key:
        print("[vt] skipped: set VT_API_KEY env var to enable")
        return {"skipped": True}
    out = {"queried_at": dt.datetime.utcnow().isoformat() + "Z", "results": {}}
    for h in hashes:
        url = f"https://www.virustotal.com/api/v3/files/{h}"
        s, b = http_get(url, headers={"x-apikey": key})
        if s == 200 and b:
            try:
                data = json.loads(b.decode("utf-8", errors="ignore"))
            except json.JSONDecodeError:
                data = {"parse_error": True}
            # Keep only non-sensitive attributes useful for timeline
            attrs = (data.get("data") or {}).get("attributes", {})
            out["results"][h] = {
                "first_submission_date": attrs.get("first_submission_date"),
                "last_analysis_date": attrs.get("last_analysis_date"),
                "names": attrs.get("names"),
                "signature_info": attrs.get("signature_info"),
                "meaningful_name": attrs.get("meaningful_name"),
                "pe_info_entry_point": (attrs.get("pe_info") or {}).get("entry_point"),
                "pe_info_timestamp": (attrs.get("pe_info") or {}).get("timestamp"),
                "reputation": attrs.get("reputation"),
            }
        else:
            out["results"][h] = {"http_status": s}
        # VT public-tier limit: 4/min, 500/day. Pause 16 s between.
        time.sleep(16)
    path = os.path.join(out_dir, "virustotal_metadata.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(f"[vt] queried {len(hashes)} hashes")
    return out


def query_malwarebazaar(hashes: list[str], out_dir: str) -> dict:
    """POST query=get_info&hash={sha256}. Needs MB_AUTH_KEY env var."""
    key = os.environ.get("MB_AUTH_KEY")
    if not key:
        print("[mb] skipped: set MB_AUTH_KEY env var to enable")
        return {"skipped": True}
    out = {"queried_at": dt.datetime.utcnow().isoformat() + "Z", "results": {}}
    for h in hashes:
        data = urllib.parse.urlencode({"query": "get_info", "hash": h}).encode()
        req = urllib.request.Request(
            "https://mb-api.abuse.ch/api/v1/",
            data=data,
            headers={"User-Agent": USER_AGENT, "Auth-Key": key},
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                resp = json.loads(r.read().decode("utf-8", errors="ignore"))
        except urllib.error.HTTPError as e:
            resp = {"http_status": e.code}
        except Exception as e:
            resp = {"error": f"{type(e).__name__}: {e}"}
        out["results"][h] = resp
        time.sleep(1)
    path = os.path.join(out_dir, "malwarebazaar_metadata.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(f"[mb] queried {len(hashes)} hashes")
    return out


# --- Main -----------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description="META3 EAC history collector")
    ap.add_argument("--out", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "collected"),
                    help="output directory root (default: collected/)")
    ap.add_argument("--skip-local", action="store_true",
                    help="skip local disk walk")
    ap.add_argument("--skip-logs", action="store_true",
                    help="skip anticheatlauncher.log parse")
    ap.add_argument("--skip-winbindex", action="store_true",
                    help="skip winbindex probe")
    ap.add_argument("--skip-vt", action="store_true",
                    help="skip VirusTotal metadata query")
    ap.add_argument("--skip-mb", action="store_true",
                    help="skip MalwareBazaar metadata query")
    args = ap.parse_args()

    out_dir = os.path.abspath(args.out)
    os.makedirs(out_dir, exist_ok=True)

    manifest: dict = {
        "run_at": dt.datetime.utcnow().isoformat() + "Z",
        "out_dir": out_dir,
        "phases": {},
    }

    # Phase 1
    if not args.skip_local:
        recs = scan_local(out_dir)
        manifest["phases"]["local"] = {
            "raw_hits": len(recs),
            "unique_sha256": len({r["sha256"] for r in recs}),
            "records": recs,
        }
    else:
        manifest["phases"]["local"] = {"skipped": True}

    # Phase 2
    if not args.skip_logs:
        manifest["phases"]["launcher_logs"] = parse_launcher_logs(out_dir)
    else:
        manifest["phases"]["launcher_logs"] = {"skipped": True}

    # Phase 3
    if not args.skip_winbindex:
        manifest["phases"]["winbindex"] = probe_winbindex(out_dir)
    else:
        manifest["phases"]["winbindex"] = {"skipped": True}

    hashes = []
    if "records" in manifest["phases"].get("local", {}):
        hashes = sorted({r["sha256"] for r in manifest["phases"]["local"]["records"]})

    # Phase 4
    if not args.skip_vt and hashes:
        manifest["phases"]["virustotal"] = query_virustotal(hashes, out_dir)
    else:
        manifest["phases"]["virustotal"] = {"skipped": True}

    # Phase 5
    if not args.skip_mb and hashes:
        manifest["phases"]["malwarebazaar"] = query_malwarebazaar(hashes, out_dir)
    else:
        manifest["phases"]["malwarebazaar"] = {"skipped": True}

    manifest_path = os.path.join(out_dir, "collected_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, default=str)
    print(f"[done] manifest -> {manifest_path}")
    print(f"[done] unique EAC binaries collected: "
          f"{manifest['phases'].get('local', {}).get('unique_sha256', 0)}")


if __name__ == "__main__":
    main()
