#!/usr/bin/env python3
"""
G027_diff_runs.py
-----------------
Diff two captures produced by G027_capture_run.ps1 (one labeled HVCI_ON, one
HVCI_OFF) and emit a human-readable markdown report. Answers the gap:

    "Does EAC behave differently when HVCI is on vs off? Does Secure Boot
     matter?"

Inputs (positional):
    python G027_diff_runs.py <run_dir_A> <run_dir_B> [--out <report.md>]

Each run_dir must contain the files G027_capture_run.ps1 writes:
    security_state_pre.json / _post.json
    drivers_pre.csv / _post.csv
    fltmc_filters_pre.txt / _post.txt  (unused by diff but accepted)
    eac_modules.csv
    trace.xml                           (tracerpt-decoded ETW)
    run_meta.json
    evt_post_*.evtx                     (not parsed here -- wevtutil qe is
                                         better than evtx libs, see README)
    eac_logs/                           (recursive text files)

What's compared and how:

  [ HVCI STATE ]
      Reads Win32_DeviceGuard verdict from both snapshots. If the two runs are
      not in opposite HVCI states, the diff is called invalid and the script
      refuses to pretend otherwise.

  [ DRIVERS ]
      Set-diff by Module Name across drivers_post.csv. Rows unique to one run
      are listed, plus rows where the Image Path differs. EAC's driver names
      (EasyAntiCheat*.sys, the rotating stub) are highlighted.

  [ EAC MODULES ]
      Set-diff by (ProcessName, ModuleName) across eac_modules.csv. Shows
      which DLLs load into the EAC processes in run A but not in run B.

  [ ETW EVENTS ]
      Groups events by (Provider, EventID). Shows counts per bucket. Lists
      buckets unique to one run and buckets where the count differs by >= 2.
      CodeIntegrity EIDs are highlighted (3023/3033/3077 are the HVCI-era
      block events; 3089/3090 are the signature-check completions).

  [ EAC LOG DIFF ]
      For each log file present in both runs with the same relative path,
      strips volatile prefixes (timestamps, PIDs) and emits a unified diff
      of the remainder. New-only / removed-only lines surface here. These
      are the EAC-reported HVCI messages.

  [ SECURE BOOT ]
      Reported from both snapshots; if different, called out. If identical,
      stated as "common to both runs" so the maintainer knows what the A/B ISOLATED
      (HVCI only) vs. what it did NOT isolate.

Dependencies:  pure Python 3.8+, stdlib only. No pefile, capstone, pandas.
"""

from __future__ import annotations

import argparse
import csv
import difflib
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

# tracerpt emits events in this namespace.
ETW_NS = {"e": "http://schemas.microsoft.com/win/2004/08/events/event"}

CI_EID_MEANING = {
    3023: "code integrity could not verify driver (not signed properly)",
    3033: "code integrity could not verify binary (not signed by valid authority)",
    3077: "HVCI determined that a page would violate CI policy and refused to map it",
    3089: "signature verification completed",
    3090: "signature verification successful",
    3099: "boot time CI policy loaded",
    5038: "code integrity: image hash does not match the hash in the CI catalog",
    6281: "code integrity: page hashes failed",
}

EAC_SIG_RE = re.compile(
    r"(easyanticheat|eac_usermode_|BEService|FortniteClient[-A-Za-z0-9_]*_EAC|anticheat)",
    re.IGNORECASE,
)

# Timestamps and PIDs change every run; strip them so the content diff is
# meaningful. Covers common log formats emitted by EAC and its launcher.
VOLATILE_PATTERNS = [
    re.compile(r"\d{4}[-/]\d{2}[-/]\d{2}[ T]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?"),
    re.compile(r"\d{2}:\d{2}:\d{2}\.\d{3,}"),
    re.compile(r"\bpid[:=]\s*\d+", re.IGNORECASE),
    re.compile(r"\btid[:=]\s*\d+", re.IGNORECASE),
    re.compile(r"0x[0-9A-Fa-f]{6,}"),
    re.compile(r"thread\s+\d+", re.IGNORECASE),
    re.compile(r"process\s+\d+", re.IGNORECASE),
]


def strip_volatile(line: str) -> str:
    out = line
    for pat in VOLATILE_PATTERNS:
        out = pat.sub("<VOL>", out)
    return out.strip()


# ---------- loaders ---------------------------------------------------------


def load_meta(run_dir: Path) -> dict:
    p = run_dir / "run_meta.json"
    if not p.exists():
        raise FileNotFoundError(f"missing run_meta.json in {run_dir}")
    return json.loads(p.read_text(encoding="utf-8"))


def load_snapshot(run_dir: Path, which: str) -> dict:
    p = run_dir / f"security_state_{which}.json"
    if not p.exists():
        raise FileNotFoundError(f"missing security_state_{which}.json in {run_dir}")
    return json.loads(p.read_text(encoding="utf-8-sig"))


def load_drivers(run_dir: Path, which: str) -> List[dict]:
    p = run_dir / f"drivers_{which}.csv"
    if not p.exists():
        return []
    # driverquery emits ANSI by default; our capture piped to UTF-8 but defend
    # against BOM / mixed encoding.
    for enc in ("utf-8-sig", "utf-8", "latin-1"):
        try:
            text = p.read_text(encoding=enc)
            break
        except UnicodeDecodeError:
            continue
    rows: List[dict] = []
    reader = csv.DictReader(text.splitlines())
    for row in reader:
        rows.append({k.strip(): (v or "").strip() for k, v in row.items() if k is not None})
    return rows


def load_eac_modules(run_dir: Path) -> List[dict]:
    p = run_dir / "eac_modules.csv"
    if not p.exists():
        return []
    text = p.read_text(encoding="utf-8-sig")
    return list(csv.DictReader(text.splitlines()))


def iter_etw_events(run_dir: Path) -> Iterable[Tuple[str, str, Optional[int], str]]:
    """
    Yield (Provider, EventID, ProcessID, TimeCreated) for every event in
    trace.xml. tracerpt -of XML emits a single <Events>...</Events> root; we
    stream-parse so we don't buffer multi-GB files.
    """
    p = run_dir / "trace.xml"
    if not p.exists():
        return
    # ElementTree iterparse handles multi-root XML poorly if tracerpt split
    # the file; defend by wrapping in a synthetic root when needed.
    with p.open("rb") as fh:
        head = fh.read(256)
    wrap = b"<Events>" not in head and b"<Event " in head
    ctx = (
        ET.iterparse(p, events=("end",))
        if not wrap
        else _iterparse_wrapped(p)
    )
    for _ev, el in ctx:
        tag = el.tag
        if tag.endswith("}Event") or tag == "Event":
            sys_el = el.find("e:System", ETW_NS) if "}" in tag else el.find("System")
            if sys_el is None:
                el.clear()
                continue
            prov_el = sys_el.find("e:Provider", ETW_NS) if "}" in tag else sys_el.find("Provider")
            eid_el  = sys_el.find("e:EventID", ETW_NS)  if "}" in tag else sys_el.find("EventID")
            exe_el  = sys_el.find("e:Execution", ETW_NS) if "}" in tag else sys_el.find("Execution")
            time_el = sys_el.find("e:TimeCreated", ETW_NS) if "}" in tag else sys_el.find("TimeCreated")
            prov = ""
            if prov_el is not None:
                prov = prov_el.attrib.get("Name") or prov_el.attrib.get("Guid") or ""
            eid = (eid_el.text or "").strip() if eid_el is not None else ""
            pid: Optional[int] = None
            if exe_el is not None:
                pid_txt = exe_el.attrib.get("ProcessID")
                if pid_txt and pid_txt.isdigit():
                    pid = int(pid_txt)
            tcreated = ""
            if time_el is not None:
                tcreated = time_el.attrib.get("SystemTime", "")
            yield (prov, eid, pid, tcreated)
            el.clear()


def _iterparse_wrapped(path: Path):
    # Wrap the file in a synthetic <Events> element so ElementTree sees a
    # single root even if tracerpt did not emit one.
    data = b"<Events>\n" + path.read_bytes() + b"\n</Events>\n"
    import io
    return ET.iterparse(io.BytesIO(data), events=("end",))


# ---------- diff cores ------------------------------------------------------


def verdict_summary(snap: dict) -> dict:
    """Pull the pre-digested verdict block the snapshot script writes."""
    v = snap.get("verdict") or {}
    return {
        "VBS_Running":          v.get("VBS_Running"),
        "HVCI_Running":         v.get("HVCI_Running"),
        "CG_Running":           v.get("CG_Running"),
        "SMM_Running":          v.get("SMM_Running"),
        "SecureBoot":           v.get("SecureBoot"),
        "HypervisorLaunchType": v.get("HypervisorLaunchType"),
    }


def diff_drivers(a_rows: List[dict], b_rows: List[dict]) -> Dict[str, List[dict]]:
    def idx(rows: List[dict]) -> Dict[str, dict]:
        out: Dict[str, dict] = {}
        for r in rows:
            name = (r.get("Module Name") or r.get("Module") or "").lower()
            if name:
                out[name] = r
        return out
    a_idx, b_idx = idx(a_rows), idx(b_rows)
    only_a = [a_idx[k] for k in sorted(set(a_idx) - set(b_idx))]
    only_b = [b_idx[k] for k in sorted(set(b_idx) - set(a_idx))]
    changed: List[dict] = []
    for k in sorted(set(a_idx) & set(b_idx)):
        ra, rb = a_idx[k], b_idx[k]
        if (ra.get("Image Path") or "") != (rb.get("Image Path") or ""):
            changed.append({"module": k, "a_path": ra.get("Image Path"), "b_path": rb.get("Image Path")})
        elif (ra.get("State") or "") != (rb.get("State") or ""):
            changed.append({"module": k, "a_state": ra.get("State"), "b_state": rb.get("State")})
    return {"only_a": only_a, "only_b": only_b, "changed": changed}


def diff_eac_modules(a: List[dict], b: List[dict]) -> Dict[str, List[Tuple[str, str]]]:
    def keyset(rows: List[dict]) -> set:
        s = set()
        for r in rows:
            proc = (r.get("ProcessName") or "").lower()
            mod  = (r.get("ModuleName") or "").lower()
            if proc and mod:
                s.add((proc, mod))
        return s
    ka, kb = keyset(a), keyset(b)
    return {
        "only_a": sorted(ka - kb),
        "only_b": sorted(kb - ka),
        "common_count": len(ka & kb),
    }


def summarize_etw(run_dir: Path) -> Dict[Tuple[str, str], int]:
    counts: Dict[Tuple[str, str], int] = {}
    for prov, eid, _pid, _t in iter_etw_events(run_dir):
        key = (prov, eid)
        counts[key] = counts.get(key, 0) + 1
    return counts


def diff_etw(a_counts: Dict[Tuple[str, str], int],
             b_counts: Dict[Tuple[str, str], int]) -> Dict[str, List[dict]]:
    only_a: List[dict] = []
    only_b: List[dict] = []
    changed: List[dict] = []
    for k in sorted(set(a_counts) | set(b_counts)):
        ac = a_counts.get(k, 0)
        bc = b_counts.get(k, 0)
        prov, eid = k
        if ac and not bc:
            only_a.append({"provider": prov, "event_id": eid, "count_a": ac})
        elif bc and not ac:
            only_b.append({"provider": prov, "event_id": eid, "count_b": bc})
        elif abs(ac - bc) >= 2:
            changed.append({"provider": prov, "event_id": eid, "count_a": ac, "count_b": bc})
    return {"only_a": only_a, "only_b": only_b, "changed": changed}


def diff_eac_logs(run_a: Path, run_b: Path, max_per_file: int = 60) -> List[dict]:
    """
    Walk eac_logs/ in both runs. For every file that exists in both runs with
    the same relative path, emit the first `max_per_file` unified-diff lines
    with volatile tokens stripped. Files unique to one run are listed
    separately.
    """
    a_root = run_a / "eac_logs"
    b_root = run_b / "eac_logs"
    results: List[dict] = []

    def walk(root: Path) -> Dict[str, Path]:
        out: Dict[str, Path] = {}
        if not root.exists():
            return out
        for p in root.rglob("*"):
            if p.is_file():
                out[str(p.relative_to(root)).replace("\\", "/")] = p
        return out

    a_map = walk(a_root)
    b_map = walk(b_root)
    common = sorted(set(a_map) & set(b_map))
    only_a = sorted(set(a_map) - set(b_map))
    only_b = sorted(set(b_map) - set(a_map))

    for rel in common:
        try:
            a_lines = [strip_volatile(l) for l in a_map[rel].read_text(encoding="utf-8", errors="replace").splitlines()]
            b_lines = [strip_volatile(l) for l in b_map[rel].read_text(encoding="utf-8", errors="replace").splitlines()]
        except Exception as ex:
            results.append({"rel": rel, "error": str(ex)})
            continue
        udiff = list(difflib.unified_diff(a_lines, b_lines, fromfile=f"A/{rel}", tofile=f"B/{rel}", n=1))
        if not udiff:
            continue
        results.append({"rel": rel, "diff": udiff[:max_per_file], "truncated": len(udiff) > max_per_file})
    return [{"only_a": only_a, "only_b": only_b}] + results


# ---------- rendering -------------------------------------------------------


def hvci_mode_tag(verdict: dict) -> str:
    hv = verdict.get("HVCI_Running")
    if hv is True:  return "HVCI_ON"
    if hv is False: return "HVCI_OFF"
    return "HVCI_UNKNOWN"


def md_table(rows: List[dict], cols: List[str]) -> str:
    if not rows:
        return "_(none)_\n"
    out = ["| " + " | ".join(cols) + " |",
           "| " + " | ".join("---" for _ in cols) + " |"]
    for r in rows:
        out.append("| " + " | ".join(str(r.get(c, "")).replace("|", "\\|") for c in cols) + " |")
    return "\n".join(out) + "\n"


def render_report(run_a: Path, run_b: Path) -> str:
    meta_a  = load_meta(run_a)
    meta_b  = load_meta(run_b)
    snap_a  = load_snapshot(run_a, "pre")
    snap_b  = load_snapshot(run_b, "pre")
    verdict_a = verdict_summary(snap_a)
    verdict_b = verdict_summary(snap_b)

    lbl_a = hvci_mode_tag(verdict_a)
    lbl_b = hvci_mode_tag(verdict_b)

    lines: List[str] = []
    lines.append(f"# G027 HVCI A/B diff report")
    lines.append("")
    lines.append(f"- Run A: `{run_a}`  label={meta_a.get('run_label')}  measured={lbl_a}")
    lines.append(f"- Run B: `{run_b}`  label={meta_b.get('run_label')}  measured={lbl_b}")
    lines.append("")

    if lbl_a == lbl_b:
        lines.append("> **WARNING**: both runs measured the same HVCI state. This diff")
        lines.append("> is NOT a valid HVCI A/B test. Verify the host actually booted into")
        lines.append("> the HVCI mode the label claims before trusting any downstream delta.")
        lines.append("")

    # ----- host posture
    lines.append("## Host security posture")
    lines.append("")
    posture_rows = []
    for k in ("VBS_Running", "HVCI_Running", "CG_Running", "SMM_Running",
              "SecureBoot", "HypervisorLaunchType"):
        posture_rows.append({"metric": k, "A": verdict_a.get(k), "B": verdict_b.get(k)})
    lines.append(md_table(posture_rows, ["metric", "A", "B"]))

    sb_a = verdict_a.get("SecureBoot")
    sb_b = verdict_b.get("SecureBoot")
    if sb_a == sb_b:
        lines.append(f"**Secure Boot held constant across both runs: {sb_a}.** ")
        lines.append("Any observed behavioral delta below is explainable by HVCI")
        lines.append("alone, not by Secure Boot. See the Secure Boot test matrix")
        lines.append("in G027_README.md for the second-order experiment.")
    else:
        lines.append(f"**Secure Boot differs**: A={sb_a}  B={sb_b}. This diff")
        lines.append("mixes two variables; results are not clean HVCI isolation.")
    lines.append("")

    # ----- drivers
    lines.append("## Loaded driver delta (driverquery /v post-game)")
    lines.append("")
    a_drv = load_drivers(run_a, "post")
    b_drv = load_drivers(run_b, "post")
    ddiff = diff_drivers(a_drv, b_drv)

    only_a_eac = [r for r in ddiff["only_a"] if EAC_SIG_RE.search((r.get("Module Name") or "") + (r.get("Image Path") or ""))]
    only_b_eac = [r for r in ddiff["only_b"] if EAC_SIG_RE.search((r.get("Module Name") or "") + (r.get("Image Path") or ""))]

    lines.append(f"- Only in A ({lbl_a}): {len(ddiff['only_a'])}  (EAC-matched: {len(only_a_eac)})")
    lines.append(f"- Only in B ({lbl_b}): {len(ddiff['only_b'])}  (EAC-matched: {len(only_b_eac)})")
    lines.append(f"- Image path changed between runs: {len(ddiff['changed'])}")
    lines.append("")
    if only_a_eac:
        lines.append(f"### EAC-adjacent drivers unique to {lbl_a}")
        lines.append(md_table(only_a_eac, ["Module Name", "Display Name", "Image Path", "State"]))
    if only_b_eac:
        lines.append(f"### EAC-adjacent drivers unique to {lbl_b}")
        lines.append(md_table(only_b_eac, ["Module Name", "Display Name", "Image Path", "State"]))
    if ddiff["changed"]:
        lines.append("### Drivers whose image path or state differs")
        lines.append(md_table(ddiff["changed"][:40], ["module", "a_path", "b_path", "a_state", "b_state"]))
    lines.append("")

    # ----- EAC modules
    lines.append("## EAC process modules delta (Process.Modules)")
    lines.append("")
    emd = diff_eac_modules(load_eac_modules(run_a), load_eac_modules(run_b))
    lines.append(f"- Common (proc,module) tuples: {emd['common_count']}")
    lines.append(f"- Only in A ({lbl_a}): {len(emd['only_a'])}")
    lines.append(f"- Only in B ({lbl_b}): {len(emd['only_b'])}")
    lines.append("")
    if emd["only_a"]:
        lines.append(f"### Modules unique to {lbl_a}")
        lines.append("```")
        for proc, mod in emd["only_a"][:200]:
            lines.append(f"{proc:40s}  {mod}")
        if len(emd["only_a"]) > 200:
            lines.append(f"... ({len(emd['only_a']) - 200} more)")
        lines.append("```")
    if emd["only_b"]:
        lines.append(f"### Modules unique to {lbl_b}")
        lines.append("```")
        for proc, mod in emd["only_b"][:200]:
            lines.append(f"{proc:40s}  {mod}")
        if len(emd["only_b"]) > 200:
            lines.append(f"... ({len(emd['only_b']) - 200} more)")
        lines.append("```")
    lines.append("")

    # ----- ETW
    lines.append("## ETW event delta (per-provider, per-eventid)")
    lines.append("")
    a_counts = summarize_etw(run_a)
    b_counts = summarize_etw(run_b)
    etdiff = diff_etw(a_counts, b_counts)

    def eid_annot(prov: str, eid: str) -> str:
        if "CodeIntegrity" in prov:
            try:
                m = CI_EID_MEANING.get(int(eid))
                if m:
                    return f"  _[{m}]_"
            except ValueError:
                pass
        return ""

    lines.append(f"- Buckets unique to {lbl_a}: {len(etdiff['only_a'])}")
    lines.append(f"- Buckets unique to {lbl_b}: {len(etdiff['only_b'])}")
    lines.append(f"- Buckets where count differs by >= 2: {len(etdiff['changed'])}")
    lines.append("")
    if etdiff["only_a"]:
        lines.append(f"### Events present only in {lbl_a}")
        for r in etdiff["only_a"][:80]:
            lines.append(f"- `{r['provider']}` EID {r['event_id']} x {r['count_a']}{eid_annot(r['provider'], r['event_id'])}")
    if etdiff["only_b"]:
        lines.append(f"### Events present only in {lbl_b}")
        for r in etdiff["only_b"][:80]:
            lines.append(f"- `{r['provider']}` EID {r['event_id']} x {r['count_b']}{eid_annot(r['provider'], r['event_id'])}")
    if etdiff["changed"]:
        lines.append("### Count delta (|A - B| >= 2)")
        for r in sorted(etdiff["changed"], key=lambda x: abs(x["count_a"] - x["count_b"]), reverse=True)[:60]:
            lines.append(f"- `{r['provider']}` EID {r['event_id']}: A={r['count_a']}  B={r['count_b']}{eid_annot(r['provider'], r['event_id'])}")
    lines.append("")

    # ----- EAC logs
    lines.append("## EAC log file delta")
    lines.append("")
    ldiffs = diff_eac_logs(run_a, run_b)
    # first element is the unique-files summary; rest are per-file diffs
    summary = ldiffs[0] if ldiffs else {"only_a": [], "only_b": []}
    lines.append(f"- Files only in A: {len(summary.get('only_a', []))}")
    for p in summary.get("only_a", [])[:20]:
        lines.append(f"    - `{p}`")
    lines.append(f"- Files only in B: {len(summary.get('only_b', []))}")
    for p in summary.get("only_b", [])[:20]:
        lines.append(f"    - `{p}`")
    lines.append("")

    per_file = [d for d in ldiffs[1:] if "diff" in d and d["diff"]]
    lines.append(f"- Files with content delta: {len(per_file)}")
    lines.append("")
    for d in per_file[:12]:
        lines.append(f"### `eac_logs/{d['rel']}`")
        lines.append("```diff")
        for ln in d["diff"]:
            lines.append(ln.rstrip())
        if d.get("truncated"):
            lines.append("... (diff truncated)")
        lines.append("```")
    lines.append("")

    lines.append("## Verdict")
    lines.append("")
    hvci_delta = (lbl_a == "HVCI_ON" and lbl_b == "HVCI_OFF") or (lbl_a == "HVCI_OFF" and lbl_b == "HVCI_ON")
    if not hvci_delta:
        lines.append("Inconclusive -- both runs were in the same HVCI mode. Re-capture.")
    else:
        signals = []
        if emd["only_a"] or emd["only_b"]:
            signals.append("EAC-process module set differs")
        if etdiff["only_a"] or etdiff["only_b"] or etdiff["changed"]:
            signals.append("ETW event population differs")
        if ddiff["only_a"] or ddiff["only_b"] or ddiff["changed"]:
            signals.append("Loaded driver set differs")
        if per_file:
            signals.append("EAC-written log content differs")
        if signals:
            lines.append(f"**EAC behavior differs between HVCI_ON and HVCI_OFF.** Signals:")
            for s in signals:
                lines.append(f"- {s}")
        else:
            lines.append("No observable EAC behavioral delta between HVCI_ON and HVCI_OFF")
            lines.append("across driver loads, ETW events, and EAC log output.")
    lines.append("")
    lines.append("---")
    lines.append(f"Generated by G027_diff_runs.py at {Path(__file__).name}.")

    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Diff two G027 capture runs.")
    ap.add_argument("run_a", help="Path to first run directory (any HVCI state)")
    ap.add_argument("run_b", help="Path to second run directory (opposite HVCI state)")
    ap.add_argument("--out", default=None,
                    help="Write markdown report to this path. Default: <run_a>\\..\\G027_diff_<ts>.md")
    args = ap.parse_args()

    run_a = Path(args.run_a).resolve()
    run_b = Path(args.run_b).resolve()
    if not run_a.is_dir():
        print(f"error: {run_a} is not a directory", file=sys.stderr)
        return 2
    if not run_b.is_dir():
        print(f"error: {run_b} is not a directory", file=sys.stderr)
        return 2

    report = render_report(run_a, run_b)

    out_path: Path
    if args.out:
        out_path = Path(args.out).resolve()
    else:
        from datetime import datetime
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = run_a.parent / f"G027_diff_{ts}.md"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(report, encoding="utf-8")
    print(f"[G027] report -> {out_path}")
    print(f"[G027] {len(report)} bytes, {report.count(chr(10))} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
