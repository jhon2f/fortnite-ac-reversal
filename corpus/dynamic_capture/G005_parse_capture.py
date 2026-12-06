#!/usr/bin/env python3
"""
G005_parse_capture.py
---------------------
Reads a kd capture log produced by G005_capture.wdbg, groups hits by
IOCTL, and emits a semantic shape summary for each handler.

Per-IOCTL output:
  - Hit count
  - Return NTSTATUS distribution (status -> count)
  - InputBufferLength distribution and max
  - OutputBufferLength distribution and max
  - Per-offset statistics for the Type3InputBuffer across all hits:
      - Number of distinct byte values seen -> classifies offset as
        {const, tag, counter, pointer-lo, pointer-hi, variable}
      - The constant byte (if const)
      - The dominant discriminator byte (if tag, 2-4 distinct values)
  - Same stats for UserBuffer (output).
  - A C-struct skeleton that annotates every observed offset with its
    classification.

Entry format (produced by G005_capture.wdbg):
    ================ ENTER IOCTL=0x22E007 ================
    <timestamp line>
    HDR ioctl=0x22E007 rva=0xC79C0 caller_rip=<ptr> irp=<ptr> irpsp=<ptr>
    IOS ioctl_code=<u32> input_len=<u32> output_len=<u32> type3ib=<ptr> ub=<ptr>
    [T3IB bytes]
    <kd `db` lines>
    [UserBuffer bytes]
    <kd `db` lines>
    RA target=<ptr>
    ================ EXIT IOCTL=0x22E007 ================
    EXIT ioctl=0x22E007 ntstatus=0x<ntstatus>
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


HDR_RE = re.compile(r"HDR ioctl=(0x[0-9A-Fa-f]+) rva=(0x[0-9A-Fa-f]+) caller_rip=([0-9A-Fa-f`]+) irp=([0-9A-Fa-f`]+) irpsp=([0-9A-Fa-f`]+)")
IOS_RE = re.compile(r"IOS ioctl_code=([0-9A-Fa-f`]+) input_len=([0-9A-Fa-f`]+) output_len=([0-9A-Fa-f`]+) type3ib=([0-9A-Fa-f`]+) ub=([0-9A-Fa-f`]+)")
EXIT_RE = re.compile(r"EXIT ioctl=(0x[0-9A-Fa-f]+) ntstatus=0x([0-9A-Fa-f`]+)")
ENTER_RE = re.compile(r"================ ENTER IOCTL=(0x[0-9A-Fa-f]+) ================")
T3IB_RE = re.compile(r"^\[T3IB bytes\]\s*$")
UB_RE = re.compile(r"^\[UserBuffer bytes\]\s*$")

# kd `db` output line example:
# ffff8e0a`a4b7f038  48 00 00 00 00 00 00 00-00 00 00 00 00 00 00 00  H...............
DB_LINE_RE = re.compile(
    r"^([0-9A-Fa-f`]+)\s+((?:[0-9A-Fa-f?]{2}[-\s]+){1,16})\s"
)


def unhex(s: str) -> int:
    """Parse WinDbg's `nnnn`nnnn` hex-with-backtick form."""
    return int(s.replace("`", ""), 16)


def parse_db_block(lines):
    """Yield (offset_from_block_start, byte_value_or_None) tuples."""
    base = None
    for ln in lines:
        m = DB_LINE_RE.match(ln)
        if not m:
            continue
        addr = unhex(m.group(1))
        if base is None:
            base = addr
        raw = m.group(2).replace("-", " ").split()
        for i, b in enumerate(raw):
            if b == "??":
                yield (addr - base + i, None)
            else:
                yield (addr - base + i, int(b, 16))


def classify_offset(values: Counter) -> dict:
    """Return a dict describing what this offset looks like across hits."""
    distinct = [v for v in values if v is not None]
    n_distinct = len(set(distinct))
    n_total = sum(values.values())
    null_frac = (values.get(None, 0) / n_total) if n_total else 0.0
    if n_total == 0:
        return {"class": "no-data"}
    if n_distinct == 0:
        return {"class": "unmapped", "null_frac": null_frac}
    if n_distinct == 1:
        return {
            "class": "const",
            "value": distinct[0],
            "null_frac": null_frac,
        }
    if n_distinct <= 4:
        return {
            "class": "tag",
            "values": sorted(set(distinct)),
            "distribution": {int(k): v for k, v in values.items() if k is not None},
            "null_frac": null_frac,
        }
    if n_distinct < 0.25 * n_total:
        return {
            "class": "enum-like",
            "n_distinct": n_distinct,
            "null_frac": null_frac,
        }
    return {
        "class": "variable",
        "n_distinct": n_distinct,
        "null_frac": null_frac,
    }


def emit_struct_skeleton(ioctl: str, min_struct_size: int, offset_stats: dict, kind: str = "in") -> str:
    tag = ioctl[2:].lower() if ioctl.lower().startswith("0x") else ioctl.lower()
    lines = [f"struct ioctl_{tag}_{kind} {{"]
    sorted_offs = sorted(offset_stats.keys())
    last_emitted = 0
    for off in sorted_offs:
        info = offset_stats[off]
        if off > last_emitted:
            lines.append(f"    uint8_t  pad_{last_emitted:X}[0x{off-last_emitted:X}];")
        cls = info["class"]
        if cls == "const":
            lines.append(f"    uint8_t  off_{off:X}_const; // value=0x{info['value']:02X}")
        elif cls == "tag":
            vals = ", ".join(f"0x{v:02X}" for v in info["values"])
            lines.append(f"    uint8_t  off_{off:X}_tag;   // values={{{vals}}}")
        elif cls == "enum-like":
            lines.append(f"    uint8_t  off_{off:X}_enum;  // n_distinct={info['n_distinct']}")
        elif cls == "variable":
            lines.append(f"    uint8_t  off_{off:X}_var;   // n_distinct={info['n_distinct']}")
        elif cls == "unmapped":
            lines.append(f"    uint8_t  off_{off:X}_unmap; // all hits were ?? (unprobed?)")
        else:
            lines.append(f"    uint8_t  off_{off:X}_?;")
        last_emitted = off + 1
    if min_struct_size and last_emitted < min_struct_size:
        lines.append(f"    uint8_t  pad_{last_emitted:X}[0x{min_struct_size-last_emitted:X}];")
    lines.append(f"}}; // sizeof >= 0x{max(last_emitted, min_struct_size):X}")
    return "\n".join(lines)


def parse_log(log_path: Path):
    text = log_path.read_text(encoding="utf-8", errors="replace").splitlines()
    i = 0
    hits = []
    while i < len(text):
        m = ENTER_RE.search(text[i])
        if not m:
            i += 1
            continue
        ioctl = m.group(1).lower()
        hit = {"ioctl": ioctl, "t3ib": {}, "ub": {}, "ntstatus": None,
               "input_len": None, "output_len": None, "caller_rip": None}
        i += 1
        t3ib_lines, ub_lines = [], []
        collecting = None
        while i < len(text):
            ln = text[i]
            if "ENTER IOCTL=" in ln:
                # Next hit started without a clean EXIT; finalize what we have.
                break
            if T3IB_RE.match(ln):
                collecting = "t3ib"
                i += 1
                continue
            if UB_RE.match(ln):
                collecting = "ub"
                i += 1
                continue
            hm = HDR_RE.search(ln)
            if hm:
                hit["caller_rip"] = unhex(hm.group(3))
                collecting = None
            iom = IOS_RE.search(ln)
            if iom:
                hit["input_len"] = unhex(iom.group(2))
                hit["output_len"] = unhex(iom.group(3))
                collecting = None
            if ln.startswith("RA target="):
                collecting = None
            em = EXIT_RE.search(ln)
            if em and em.group(1).lower() == ioctl:
                hit["ntstatus"] = unhex(em.group(2))
                i += 1
                break
            if "EXIT IOCTL=" in ln:
                collecting = None
                i += 1
                continue
            if collecting == "t3ib" and DB_LINE_RE.match(ln):
                t3ib_lines.append(ln)
            elif collecting == "ub" and DB_LINE_RE.match(ln):
                ub_lines.append(ln)
            i += 1
        for off, b in parse_db_block(t3ib_lines):
            hit["t3ib"][off] = b
        for off, b in parse_db_block(ub_lines):
            hit["ub"][off] = b
        hits.append(hit)
    return hits


def summarize(hits, handlers_meta):
    by_ioctl = defaultdict(list)
    for h in hits:
        by_ioctl[h["ioctl"]].append(h)

    out = {}
    meta_by_ioctl = {h["ioctl"].lower(): h for h in handlers_meta["handlers"]}

    for ioctl, group in sorted(by_ioctl.items()):
        meta = meta_by_ioctl.get(ioctl, {})
        n = len(group)

        status_hist = Counter(h["ntstatus"] for h in group if h["ntstatus"] is not None)
        input_lens = Counter(h["input_len"] for h in group if h["input_len"] is not None)
        output_lens = Counter(h["output_len"] for h in group if h["output_len"] is not None)

        # Per-offset byte stats across T3IB.
        t3ib_offsets: dict[int, Counter] = defaultdict(Counter)
        for h in group:
            for off, b in h["t3ib"].items():
                t3ib_offsets[off][b] += 1
        ub_offsets: dict[int, Counter] = defaultdict(Counter)
        for h in group:
            for off, b in h["ub"].items():
                ub_offsets[off][b] += 1

        t3ib_classified = {off: classify_offset(c) for off, c in t3ib_offsets.items()}
        ub_classified = {off: classify_offset(c) for off, c in ub_offsets.items()}

        min_size = meta.get("static_min_struct", 0)
        skel_in = emit_struct_skeleton(ioctl, min_size, t3ib_classified, kind="in")
        skel_out = emit_struct_skeleton(ioctl, 0, ub_classified, kind="out") if ub_classified else ""

        out[ioctl] = {
            "handler_va": meta.get("handler_va", "?"),
            "rva": meta.get("rva", "?"),
            "hit_count": n,
            "ntstatus_hist": {f"0x{k:08X}": v for k, v in status_hist.most_common()},
            "input_len_hist": {f"0x{k:X}": v for k, v in input_lens.most_common()},
            "output_len_hist": {f"0x{k:X}": v for k, v in output_lens.most_common()},
            "t3ib_offsets": {
                f"0x{k:X}": classify_offset(t3ib_offsets[k]) for k in sorted(t3ib_offsets)
            },
            "ub_offsets": {
                f"0x{k:X}": classify_offset(ub_offsets[k]) for k in sorted(ub_offsets)
            },
            "struct_skeleton_input": skel_in,
            "struct_skeleton_output": skel_out,
        }
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--log", default=r"C:\Users\user\Downloads\eac\dynamic_capture\G005_capture.log",
                    help="Path to kd capture log")
    ap.add_argument("--handlers", default=str(Path(__file__).resolve().parent / "G005_handlers.json"),
                    help="Handler metadata (G005_handlers.json)")
    ap.add_argument("--out", default=r"C:\Users\user\Downloads\eac\dynamic_capture\G005_summary.json",
                    help="Output summary JSON")
    ap.add_argument("--md", default=r"C:\Users\user\Downloads\eac\dynamic_capture\G005_summary.md",
                    help="Output human-readable Markdown report")
    args = ap.parse_args()

    log = Path(args.log)
    if not log.exists():
        print(f"ERROR: log not found: {log}", file=sys.stderr)
        return 2

    meta = json.loads(Path(args.handlers).read_text(encoding="utf-8"))
    hits = parse_log(log)
    print(f"[G005] Parsed {len(hits)} hits from {log}")
    summary = summarize(hits, meta)

    Path(args.out).write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"[G005] JSON summary: {args.out}")

    md_lines = ["# G005 — IOCTL dynamic capture summary\n",
                f"- Source log: `{log}`",
                f"- Total hits: {len(hits)}\n"]
    for ioctl, s in summary.items():
        md_lines.append(f"\n## IOCTL `{ioctl}`  (handler `{s['handler_va']}`)")
        md_lines.append(f"- Hit count: **{s['hit_count']}**")
        md_lines.append(f"- NTSTATUS distribution: `{s['ntstatus_hist']}`")
        md_lines.append(f"- InputBufferLength: `{s['input_len_hist']}`")
        md_lines.append(f"- OutputBufferLength: `{s['output_len_hist']}`")
        md_lines.append("\n### Input struct skeleton (byte-observed)\n")
        md_lines.append("```c")
        md_lines.append(s["struct_skeleton_input"])
        md_lines.append("```")
        if s["struct_skeleton_output"]:
            md_lines.append("\n### Output struct skeleton (byte-observed)\n")
            md_lines.append("```c")
            md_lines.append(s["struct_skeleton_output"])
            md_lines.append("```")
    Path(args.md).write_text("\n".join(md_lines), encoding="utf-8")
    print(f"[G005] Markdown report: {args.md}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
