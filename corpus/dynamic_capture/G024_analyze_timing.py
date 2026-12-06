#!/usr/bin/env python3
# ============================================================================
# G024_analyze_timing.py
#
# Post-process the ProcMon CSV produced by G024_capture_procmon.ps1.
#
#   usage: python G024_analyze_timing.py --csv <path> --out <dir>
#                                         [--min-count 10] [--top 50]
#
# What we do:
#   1. Stream-parse the CSV (csv.DictReader) - never load it whole.
#   2. Keep only rows whose Process Name / Path matches the same EAC-scoped
#      semantics as the .pmc (defensive: applies even if capture was unfiltered).
#   3. Group events into "patterns": (Process Name, Operation, path_bucket)
#      where path_bucket collapses rotating / random path fragments
#      (eac_usermode_<rand>.dll -> eac_usermode_*.dll,
#       \Device\Harddisk0\DR0 -> \Device\Harddisk0\DR0,
#       numeric-only path tails -> N,
#       PIDs in NamedPipe paths -> {PID}).
#   4. For each pattern compute inter-event deltas (ms), then:
#        - count, total duration
#        - mean, median, p10, p90, stddev of delta (ms)
#        - coefficient of variation (stddev / mean) - low cv means periodic
#        - is_heartbeat flag: cv <= 0.30 AND count >= min_count AND mean >= 10 ms
#        - is_burst    flag: cv >= 1.5  AND count >= min_count
#        - inferred_frequency_hz (when heartbeat)
#   5. Produce:
#        G024_result_summary.json   - top-level metrics
#        G024_result_patterns.csv   - one row per pattern, sorted by count desc
#        G024_result_report.txt     - human-readable top-N report
#
# Design notes:
#   - Pure stdlib. No pandas / numpy. Runs on vanilla Python 3.8+.
#   - ProcMon CSV columns (default v3.9x+ layout):
#       "Time of Day","Process Name","PID","Operation","Path","Result","Detail"
#     We tolerate shuffled columns via DictReader.
#   - "Time of Day" is HH:MM:SS.fffffff (7-digit fractional seconds, local
#     time). We parse to a monotonically-increasing microsecond timestamp,
#     stitching across midnight if the field wraps.
# ============================================================================

import argparse
import csv
import json
import math
import os
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path


# -----------------------------------------------------------------------------
# 1. CLI
# -----------------------------------------------------------------------------

def parse_args():
    ap = argparse.ArgumentParser(description="Analyze EAC ProcMon capture for scan cadence.")
    ap.add_argument("--csv", required=True, help="path to ProcMon CSV export")
    ap.add_argument("--out", required=True, help="output directory")
    ap.add_argument("--min-count", type=int, default=10,
                    help="minimum events per pattern to consider (default 10)")
    ap.add_argument("--top", type=int, default=50,
                    help="top-N patterns to include in the text report (default 50)")
    return ap.parse_args()


# -----------------------------------------------------------------------------
# 2. row-level EAC filter (same semantics as the .pmc)
# -----------------------------------------------------------------------------

PNAME_KEEP = {
    "EasyAntiCheat_EOS.exe",
    "FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "FortniteClient-Win64-Shipping.exe",
    "FortniteLauncher.exe",
    "EpicGamesLauncher.exe",
    "EpicWebHelper.exe",
    "lsass.exe",
    "services.exe",
    "System",
}
PATH_KEEP_SUBSTR = (
    "EasyAntiCheat_EOS",
    "EasyAntiCheat",
    "eac_usermode",
    "EOSSDK",
    "\\Services\\EasyAntiCheat_EOS",
    "\\EasyAntiCheat_EOS\\",
)
PNAME_DROP = {"Procmon.exe", "Procmon64.exe", "Procexp.exe", "Procexp64.exe"}
OP_DROP    = {"Thread Profile", "Load Image", "Process Profiling"}
PATH_DROP_SUFFIX = (".pf", "pagefile.sys", "swapfile.sys")


def row_passes(pname, op, path):
    if pname in PNAME_DROP:
        return False
    if op in OP_DROP:
        return False
    if path:
        for sfx in PATH_DROP_SUFFIX:
            if path.endswith(sfx):
                return False
    if pname in PNAME_KEEP:
        return True
    if path:
        for sub in PATH_KEEP_SUBSTR:
            if sub in path:
                return True
    return False


# -----------------------------------------------------------------------------
# 3. path bucketing (collapse random/rotating components)
# -----------------------------------------------------------------------------

_EAC_STUB_RE  = re.compile(r"eac_usermode_\d+\.dll", re.IGNORECASE)
_NUM_TAIL_RE  = re.compile(r"\\\d{4,}(?=\\|$)")             # \12345(\...|$)
_PIPE_PID_RE  = re.compile(r"(\\\\\.\\pipe\\[^\\]+?)_\d+$", re.IGNORECASE)
_GUID_RE      = re.compile(r"\{[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-"
                           r"[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}\}")
_HEX_LONG_RE  = re.compile(r"\b[0-9A-Fa-f]{16,}\b")
_TMP_RAND_RE  = re.compile(r"[A-Za-z0-9]{8,}\.tmp$")


def bucket_path(path):
    if not path:
        return ""
    p = path
    p = _EAC_STUB_RE.sub("eac_usermode_*.dll", p)
    p = _NUM_TAIL_RE.sub(r"\\N", p)
    p = _PIPE_PID_RE.sub(r"\1_{PID}", p)
    p = _GUID_RE.sub("{GUID}", p)
    p = _HEX_LONG_RE.sub("{HEX}", p)
    p = _TMP_RAND_RE.sub("{RAND}.tmp", p)
    return p


# -----------------------------------------------------------------------------
# 4. CSV iteration + monotonic timestamp
# -----------------------------------------------------------------------------

_TIME_RE = re.compile(r"^\s*(\d{1,2}):(\d{2}):(\d{2})\.(\d+)(\s*[AP]M)?\s*$")


class TimeStitcher:
    """Convert ProcMon 'Time of Day' (HH:MM:SS.fff[fffff]) into monotonically
    increasing microseconds-since-capture-start. Handles midnight wrap."""

    def __init__(self):
        self.last_us = None
        self.wrap_offset_us = 0

    def parse(self, s):
        m = _TIME_RE.match(s)
        if not m:
            return None
        h, mnt, sec, frac, ampm = m.groups()
        h = int(h); mnt = int(mnt); sec = int(sec)
        if ampm:
            ampm = ampm.strip().upper()
            if ampm == "PM" and h < 12: h += 12
            if ampm == "AM" and h == 12: h = 0
        # fractional -> microseconds, pad / truncate to 6 digits
        if len(frac) < 6:
            frac = frac.ljust(6, "0")
        elif len(frac) > 6:
            frac = frac[:6]
        us_of_day = ((h * 3600 + mnt * 60 + sec) * 1_000_000) + int(frac)

        stitched = us_of_day + self.wrap_offset_us
        if self.last_us is not None and stitched + 1 < self.last_us:
            # went backwards -> we crossed midnight
            self.wrap_offset_us += 86_400_000_000
            stitched = us_of_day + self.wrap_offset_us
        self.last_us = stitched
        return stitched


# -----------------------------------------------------------------------------
# 5. per-pattern delta statistics
# -----------------------------------------------------------------------------

def stats(deltas_us, min_count):
    n = len(deltas_us)
    if n == 0:
        return None
    mean_ms   = statistics.fmean(deltas_us) / 1000.0
    median_ms = statistics.median(deltas_us) / 1000.0
    if n >= 2:
        stdev_ms = statistics.pstdev(deltas_us) / 1000.0
    else:
        stdev_ms = 0.0
    cv = (stdev_ms / mean_ms) if mean_ms > 0 else float("inf")
    # p10/p90
    s = sorted(deltas_us)
    p10_ms = s[int(0.10 * (n - 1))] / 1000.0
    p90_ms = s[int(0.90 * (n - 1))] / 1000.0
    is_heartbeat = (n >= min_count) and (cv <= 0.30) and (mean_ms >= 10.0)
    is_burst     = (n >= min_count) and (cv >= 1.5)
    freq_hz = (1000.0 / mean_ms) if (is_heartbeat and mean_ms > 0) else None
    return {
        "count": n + 1,  # events = deltas + 1
        "delta_count": n,
        "mean_ms": round(mean_ms, 3),
        "median_ms": round(median_ms, 3),
        "p10_ms": round(p10_ms, 3),
        "p90_ms": round(p90_ms, 3),
        "stdev_ms": round(stdev_ms, 3),
        "cv": round(cv, 3),
        "is_heartbeat": is_heartbeat,
        "is_burst": is_burst,
        "inferred_freq_hz": round(freq_hz, 3) if freq_hz else None,
    }


# -----------------------------------------------------------------------------
# 6. driver
# -----------------------------------------------------------------------------

def guess_cols(fieldnames):
    """Map ProcMon column variants to canonical keys."""
    mp = {}
    for fn in fieldnames or []:
        k = fn.strip().lower()
        if k in ("time of day", "time"):             mp["time"] = fn
        elif k in ("process name",):                  mp["pname"] = fn
        elif k == "pid":                              mp["pid"] = fn
        elif k == "operation":                        mp["op"] = fn
        elif k == "path":                             mp["path"] = fn
        elif k == "result":                           mp["result"] = fn
        elif k == "detail":                           mp["detail"] = fn
    need = ("time", "pname", "op", "path")
    missing = [n for n in need if n not in mp]
    if missing:
        raise RuntimeError(
            f"ProcMon CSV missing expected column(s): {missing}. "
            f"Saw: {fieldnames}"
        )
    return mp


def main():
    args = parse_args()
    csv_path = Path(args.csv)
    out_dir  = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    if not csv_path.exists():
        sys.exit(f"[G024] CSV not found: {csv_path}")

    print(f"[G024] analyzing {csv_path}")
    size_mb = csv_path.stat().st_size / (1024 * 1024)
    print(f"[G024]   size    : {size_mb:.1f} MB")

    # Per-pattern timestamp lists, in capture order.
    # key = (process_name, operation, bucketed_path)
    # value = list of absolute microsecond timestamps.
    series = defaultdict(list)
    stitcher = TimeStitcher()
    total_rows = 0
    kept_rows  = 0
    first_us   = None
    last_us    = None

    # ProcMon writes UTF-16 LE with BOM when you do /SaveAs <foo>.csv.
    # Try utf-16 first, fall back to utf-8-sig.
    try:
        with open(csv_path, "r", encoding="utf-16", newline="") as f:
            first_byte = f.read(1)
            if first_byte == "":
                raise UnicodeError("empty utf-16 read, trying utf-8")
        enc = "utf-16"
    except UnicodeError:
        enc = "utf-8-sig"
    print(f"[G024]   encoding: {enc}")

    with open(csv_path, "r", encoding=enc, newline="") as f:
        reader = csv.DictReader(f)
        cols = guess_cols(reader.fieldnames)
        for row in reader:
            total_rows += 1
            pname = (row.get(cols["pname"]) or "").strip()
            op    = (row.get(cols["op"])    or "").strip()
            path  = (row.get(cols["path"])  or "").strip()

            if not row_passes(pname, op, path):
                continue

            t_us = stitcher.parse(row.get(cols["time"]) or "")
            if t_us is None:
                continue

            if first_us is None:
                first_us = t_us
            last_us = t_us

            key = (pname, op, bucket_path(path))
            series[key].append(t_us)
            kept_rows += 1

    print(f"[G024]   rows    : total={total_rows}  kept={kept_rows}")
    if kept_rows == 0:
        sys.exit("[G024] no rows survived the EAC filter. Capture empty / wrong scope?")

    duration_s = (last_us - first_us) / 1_000_000.0 if (first_us and last_us) else 0.0

    # --- compute per-pattern stats ---
    rows_out = []
    for (pname, op, bpath), ts in series.items():
        if len(ts) < 2:
            # single sighting; still record, delta stats absent
            rows_out.append({
                "process": pname, "operation": op, "path_bucket": bpath,
                "count": len(ts), "delta_count": 0,
                "mean_ms": None, "median_ms": None,
                "p10_ms": None, "p90_ms": None,
                "stdev_ms": None, "cv": None,
                "is_heartbeat": False, "is_burst": False,
                "inferred_freq_hz": None,
                "first_offset_s": round((ts[0] - first_us) / 1_000_000.0, 3),
                "last_offset_s":  round((ts[-1] - first_us) / 1_000_000.0, 3),
            })
            continue
        deltas = [ts[i+1] - ts[i] for i in range(len(ts) - 1)]
        st = stats(deltas, args.min_count)
        rows_out.append({
            "process": pname, "operation": op, "path_bucket": bpath,
            **st,
            "first_offset_s": round((ts[0] - first_us) / 1_000_000.0, 3),
            "last_offset_s":  round((ts[-1] - first_us) / 1_000_000.0, 3),
        })

    # --- write patterns CSV ---
    rows_out.sort(key=lambda r: r["count"], reverse=True)
    pat_csv = out_dir / "G024_result_patterns.csv"
    with open(pat_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_out[0].keys()))
        w.writeheader()
        for r in rows_out:
            w.writerow(r)
    print(f"[G024]   wrote   : {pat_csv}  ({len(rows_out)} patterns)")

    # --- aggregate summary JSON ---
    heartbeats = [r for r in rows_out if r.get("is_heartbeat")]
    bursts     = [r for r in rows_out if r.get("is_burst")]
    per_proc = defaultdict(lambda: {"events": 0, "patterns": 0})
    for r in rows_out:
        per_proc[r["process"]]["events"]   += r["count"]
        per_proc[r["process"]]["patterns"] += 1

    summary = {
        "gap": "G024",
        "csv_path": str(csv_path),
        "csv_encoding": enc,
        "rows_total": total_rows,
        "rows_kept":  kept_rows,
        "duration_s": round(duration_s, 3),
        "pattern_count": len(rows_out),
        "heartbeat_count": len(heartbeats),
        "burst_count": len(bursts),
        "per_process": {k: v for k, v in per_proc.items()},
        "top_heartbeats": [
            {
                "process": h["process"], "operation": h["operation"],
                "path_bucket": h["path_bucket"],
                "count": h["count"],
                "mean_ms": h["mean_ms"], "median_ms": h["median_ms"],
                "cv": h["cv"], "freq_hz": h["inferred_freq_hz"],
            }
            for h in sorted(heartbeats, key=lambda r: r["count"], reverse=True)[:20]
        ],
    }
    sum_json = out_dir / "G024_result_summary.json"
    sum_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"[G024]   wrote   : {sum_json}")

    # --- human-readable report ---
    report_path = out_dir / "G024_result_report.txt"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("G024 - EAC heartbeat / scan-interval report\n")
        f.write("=" * 68 + "\n")
        f.write(f"source CSV          : {csv_path}\n")
        f.write(f"capture duration    : {duration_s:.1f} s\n")
        f.write(f"rows total / kept   : {total_rows} / {kept_rows}\n")
        f.write(f"patterns            : {len(rows_out)}\n")
        f.write(f"heartbeat patterns  : {len(heartbeats)}\n")
        f.write(f"burst patterns      : {len(bursts)}\n")
        f.write("\n")
        f.write("Per-process event counts\n")
        f.write("-" * 68 + "\n")
        for proc, d in sorted(per_proc.items(), key=lambda kv: -kv[1]["events"]):
            f.write(f"  {proc:<48s}  evt={d['events']:>7d}  pat={d['patterns']:>4d}\n")

        f.write("\n")
        f.write(f"Top {args.top} patterns by event count\n")
        f.write("-" * 68 + "\n")
        f.write(f"{'cnt':>7}  {'mean(ms)':>10}  {'cv':>6}  {'freq(Hz)':>9}  "
                f"flags   {'proc':<32}  {'op':<24}  path\n")
        for r in rows_out[:args.top]:
            flags = []
            if r.get("is_heartbeat"): flags.append("HB")
            if r.get("is_burst"):     flags.append("BR")
            flagstr = ",".join(flags) if flags else "-"
            mean = r["mean_ms"] if r["mean_ms"] is not None else 0
            cv   = r["cv"]      if r["cv"]      is not None else 0
            freq = r["inferred_freq_hz"] if r.get("inferred_freq_hz") else 0
            path = r["path_bucket"] or "(no path)"
            if len(path) > 70:
                path = "..." + path[-67:]
            f.write(f"{r['count']:>7d}  {mean:>10.3f}  {cv:>6.3f}  "
                    f"{freq:>9.3f}  {flagstr:<6}  "
                    f"{r['process'][:32]:<32}  {r['operation'][:24]:<24}  {path}\n")

        if heartbeats:
            f.write("\n")
            f.write(f"Detected heartbeats (cv <= 0.30, >= {args.min_count} events, mean >= 10 ms)\n")
            f.write("-" * 68 + "\n")
            for h in sorted(heartbeats, key=lambda r: r["mean_ms"]):
                f.write(f"  freq={h['inferred_freq_hz']:>7.3f} Hz   "
                        f"period={h['mean_ms']:>10.3f} ms   "
                        f"cv={h['cv']:.3f}   cnt={h['count']:>6}   "
                        f"proc={h['process']}  op={h['operation']}  "
                        f"path={h['path_bucket'][:80]}\n")
    print(f"[G024]   wrote   : {report_path}")

    print("[G024] done.")


if __name__ == "__main__":
    main()
