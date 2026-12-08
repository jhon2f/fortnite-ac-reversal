#!/usr/bin/env python
# G020_parse_resolver_hits.py
#
# Reduce the raw JSONL stream from G020_hook_resolver_frida.py to the two
# summaries that actually answer the gap:
#
#   1. caller-module histogram         -- which modules call 0x180001659
#      and how often. The whitelist decision keys off callerModule (or the
#      RIP being inside the stub itself, which = "trusted internal").
#
#   2. per-API NTSTATUS table          -- for each of the 8 hooked Nt*
#      APIs, how often the trampoline returned STATUS_SUCCESS (0x00000000)
#      vs. a denial (STATUS_ACCESS_DENIED 0xC0000022 / STATUS_INVALID_PARAMETER
#      0xC000000D / other non-zero). Combined with the caller module, this
#      gives the maintainer the live allow/deny matrix per (module, api).
#
# Usage
#   python G020_parse_resolver_hits.py captures\eac_resolver_hits_<pid>_<ts>.jsonl
#   python G020_parse_resolver_hits.py captures\*.jsonl   # multi-file
#
# Output (to stdout + CSV next to the input)
#   <input>.caller_hist.csv
#   <input>.api_status.csv

from __future__ import annotations

import csv
import glob
import json
import pathlib
import sys
from collections import Counter, defaultdict

NTSTATUS_LABELS = {
    0x00000000: "STATUS_SUCCESS",
    0xC0000022: "STATUS_ACCESS_DENIED",
    0xC000000D: "STATUS_INVALID_PARAMETER",
    0xC0000005: "STATUS_ACCESS_VIOLATION",
    0xC0000018: "STATUS_CONFLICTING_ADDRESSES",
    0xC00000F0: "STATUS_INVALID_ADDRESS",
    0xC000001C: "STATUS_INVALID_SYSTEM_SERVICE",
}

def label_status(ntstatus: int) -> str:
    u = ntstatus & 0xFFFFFFFF
    if u in NTSTATUS_LABELS:
        return NTSTATUS_LABELS[u]
    if u >= 0x80000000:
        return f"NTSTATUS_{u:08X}"
    return "STATUS_SUCCESS_ALIKE"

def process_file(path: pathlib.Path):
    caller_hist: Counter[str] = Counter()
    caller_rva_sample: dict[str, set[int]] = defaultdict(set)
    api_status: dict[tuple[str,str], int] = defaultdict(int)
    api_by_caller: dict[tuple[str,str,str], int] = defaultdict(int)
    module_info = None

    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            k = row.get("kind")
            if k == "module":
                module_info = row
            elif k == "resolver":
                mod = row.get("callerModule", "<unknown>")
                caller_hist[mod] += 1
                try:
                    caller_rva_sample[mod].add(int(row.get("callerRva", 0)))
                except (TypeError, ValueError):
                    pass
            elif k == "trampoline":
                api = row.get("api", "<unknown>")
                st  = label_status(row.get("ntstatus", 0))
                api_status[(api, st)] += 1
                mod = row.get("callerModule", "<unknown>")
                api_by_caller[(api, mod, st)] += 1

    base = path
    caller_csv = base.with_name(base.stem + ".caller_hist.csv")
    status_csv = base.with_name(base.stem + ".api_status.csv")
    matrix_csv = base.with_name(base.stem + ".api_by_caller.csv")

    with caller_csv.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["caller_module", "call_count", "distinct_rvas_sample"])
        for mod, n in caller_hist.most_common():
            rvas = sorted(caller_rva_sample[mod])[:8]
            rva_str = ";".join(f"0x{r:x}" for r in rvas)
            w.writerow([mod, n, rva_str])

    with status_csv.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["api", "ntstatus", "hit_count"])
        for (api, st), n in sorted(api_status.items(),
                                   key=lambda x: (x[0][0], -x[1])):
            w.writerow([api, st, n])

    with matrix_csv.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["api", "caller_module", "ntstatus", "hit_count"])
        for (api, mod, st), n in sorted(api_by_caller.items(),
                                        key=lambda x: (x[0][0], x[0][1], -x[1])):
            w.writerow([api, mod, st, n])

    print(f"[{path.name}]")
    if module_info:
        print(f"  stub        : {module_info.get('name')}")
        print(f"  stub base   : {module_info.get('base')}")
        print(f"  resolver    : {module_info.get('resolver')}")
    print(f"  caller hist : {caller_csv}")
    print(f"  api status  : {status_csv}")
    print(f"  cross matrix: {matrix_csv}")
    print(f"  resolver hits: {sum(caller_hist.values())}")
    print(f"  trampoline hits: {sum(api_status.values())}")

def main():
    if len(sys.argv) < 2:
        sys.exit("usage: G020_parse_resolver_hits.py <jsonl> [more.jsonl ...]")
    for pattern in sys.argv[1:]:
        for p in sorted(glob.glob(pattern)):
            process_file(pathlib.Path(p))

if __name__ == "__main__":
    main()
