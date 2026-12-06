#!/usr/bin/env python3
"""
driver_vmenter_catalog.py - Stage 89

Full VMENTER site catalog for EasyAntiCheat_EOS.sys.

Scans every executable section for the VMP VMENTER pattern:
    48 8d a4 24 40 fe ff ff        ; lea rsp, [rsp - 0x1c0]   (primary pre-stack)
    (padding insns ...)
    e8 <rel32>                      ; call rel32              (dispatcher)

and the stack-delta variants (-0x180, -0x200), looking for the call opcode
within 32 bytes.

For each hit:
  * decode absolute call target
  * resolve enclosing function via pdata
  * group by call target (= dispatcher entry point)

Classifies each unique dispatcher as:
  * PRIMARY  = 0x14038d063   (Stage 79)
  * ALT      = 0x14038d2b0   (Stage 8)
  * OTHER    = new discovery

Emits:
  C:/Users/user/Downloads/eac/DRIVER_VMENTER_CATALOG.md
"""

from __future__ import annotations

import json
import os
import struct
from collections import Counter, defaultdict

import pefile


DRIVER = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
PDATA  = r"C:/Users/user/Downloads/eac/extract/driver/pdata_funcs.json"
OUT_MD = r"C:/Users/user/Downloads/eac/DRIVER_VMENTER_CATALOG.md"

IMAGE_BASE = 0x140000000

PRIMARY_DISPATCHER = 0x14038d063
ALT_DISPATCHER     = 0x14038d2b0

# Stack-delta variants of  lea rsp, [rsp - N]
#   48 8d a4 24 <disp32-little-endian>
#   N = 0x1c0 -> disp = -0x1c0 = 0xffffffff_fffffe40 -> little = 40 fe ff ff
#   N = 0x180 -> disp = -0x180 = 0xffffffff_fffffe80 -> little = 80 fe ff ff
#   N = 0x200 -> disp = -0x200 = 0xffffffff_fffffe00 -> little = 00 fe ff ff
LEA_VARIANTS = [
    (0x1c0, b"\x48\x8d\xa4\x24\x40\xfe\xff\xff"),
    (0x180, b"\x48\x8d\xa4\x24\x80\xfe\xff\xff"),
    (0x200, b"\x48\x8d\xa4\x24\x00\xfe\xff\xff"),
]

MAX_WINDOW = 32  # scan up to 32 bytes after lea for the call opcode


# ---------------------------------------------------------------------------
# PE helpers
# ---------------------------------------------------------------------------

def load_pe():
    pe = pefile.PE(DRIVER, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    raw = open(DRIVER, "rb").read()
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    sections = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode("ascii", errors="replace") or "(unnamed)"
        va = base + s.VirtualAddress
        vsize = max(s.Misc_VirtualSize, s.SizeOfRawData)
        raw_s = s.PointerToRawData
        raw_e = s.PointerToRawData + s.SizeOfRawData
        exec_ = bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)
        sections.append(dict(name=name, va=va, vsize=vsize,
                             raw=raw[raw_s:raw_e],
                             raw_s=raw_s, raw_e=raw_e,
                             exec=exec_))
    return pe, base, sections, raw


def off_to_va(sections, off):
    for s in sections:
        if s["raw_s"] <= off < s["raw_e"]:
            return s["va"] + (off - s["raw_s"])
    return 0


def va_to_off(sections, va):
    for s in sections:
        if s["va"] <= va < s["va"] + s["vsize"]:
            return s["raw_s"] + (va - s["va"])
    return -1


def read_bytes_va(sections, va, n):
    off = va_to_off(sections, va)
    if off < 0:
        return b""
    for s in sections:
        if s["raw_s"] <= off < s["raw_e"]:
            start = off - s["raw_s"]
            return s["raw"][start:start + n]
    return b""


# ---------------------------------------------------------------------------
# pdata function lookup
# ---------------------------------------------------------------------------

def load_pdata_funcs():
    if not os.path.exists(PDATA):
        return []
    j = json.load(open(PDATA, "r", encoding="utf-8"))
    out = []
    for f in j.get("functions", []):
        out.append((IMAGE_BASE + f["begin_rva"], IMAGE_BASE + f["end_rva"]))
    out.sort()
    return out


def fn_containing(fns, va):
    lo, hi = 0, len(fns)
    while lo < hi:
        mid = (lo + hi) // 2
        if fns[mid][0] <= va:
            lo = mid + 1
        else:
            hi = mid
    i = lo - 1
    if i >= 0 and fns[i][0] <= va < fns[i][1]:
        return fns[i]
    return None


# ---------------------------------------------------------------------------
# Scan
# ---------------------------------------------------------------------------

def find_vmenter_sites(sections):
    """
    Yield dicts: {lea_va, call_va, target, delta}
    """
    hits = []
    for s in sections:
        if not s["exec"]:
            continue
        buf = s["raw"]
        for (delta, pat) in LEA_VARIANTS:
            start = 0
            while True:
                i = buf.find(pat, start)
                if i < 0:
                    break
                start = i + 1
                lea_va = s["va"] + i
                lea_end = i + len(pat)
                # Look for e8 <rel32> within MAX_WINDOW bytes (0..MAX_WINDOW)
                wmax = min(len(buf), lea_end + MAX_WINDOW)
                found = False
                j = lea_end
                while j < wmax - 4:
                    if buf[j] == 0xe8:
                        rel = struct.unpack_from("<i", buf, j + 1)[0]
                        call_va = s["va"] + j
                        target = (call_va + 5 + rel) & 0xffffffffffffffff
                        # Only consider targets inside the image
                        hits.append(dict(
                            lea_va=lea_va,
                            call_va=call_va,
                            target=target,
                            delta=delta,
                        ))
                        found = True
                        break
                    # Also honor near jmp e9 rel32 as sometimes seen (treat
                    # same)? Task says only call rel32 - keep strict.
                    j += 1
                # We only count one call per lea, the first in window.
    return hits


def classify(target):
    if target == PRIMARY_DISPATCHER:
        return "PRIMARY"
    if target == ALT_DISPATCHER:
        return "ALT"
    return "OTHER"


# ---------------------------------------------------------------------------
# Dispatcher head bytes
# ---------------------------------------------------------------------------

def head_disasm(sections, va, n=0x40):
    """Return hex of first n bytes of dispatcher at va."""
    b = read_bytes_va(sections, va, n)
    return b.hex()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    pe, base, sections, raw = load_pe()
    fns = load_pdata_funcs()

    hits = find_vmenter_sites(sections)
    # dedup by (lea_va): a given lea should only produce one site, but the
    # overlapping scanner should not have duplicates. Guard anyway.
    seen = set()
    sites = []
    for h in hits:
        if h["lea_va"] in seen:
            continue
        seen.add(h["lea_va"])
        sites.append(h)

    # Enclosing fn
    for h in sites:
        fn = fn_containing(fns, h["lea_va"])
        h["fn_start"] = fn[0] if fn else None
        h["fn_end"]   = fn[1] if fn else None

    # Group by dispatcher target
    by_target = defaultdict(list)
    for h in sites:
        by_target[h["target"]].append(h)

    total = len(sites)
    unique_targets = len(by_target)

    primary_hits = len(by_target.get(PRIMARY_DISPATCHER, []))
    alt_hits     = len(by_target.get(ALT_DISPATCHER, []))

    # New dispatchers = anything not primary / alt.
    new_targets = [t for t in by_target if t not in (PRIMARY_DISPATCHER, ALT_DISPATCHER)]

    # Delta distribution
    delta_counter = Counter(h["delta"] for h in sites)

    # Write markdown
    lines = []
    lines.append("# EAC driver - full VMENTER site catalog (Stage 89)\n")
    lines.append(f"Driver          : `{os.path.basename(DRIVER)}`")
    lines.append(f"ImageBase       : `0x{base:x}`")
    lines.append(f"Scan pattern    : `lea rsp, [rsp - N] ; e8 rel32`  "
                 f"(N in 0x1c0, 0x180, 0x200)")
    lines.append(f"Scan window     : call opcode within {MAX_WINDOW} bytes "
                 "of lea's end")
    lines.append("")
    lines.append(f"Total VMENTER sites        : **{total}**")
    lines.append(f"Unique dispatcher targets  : **{unique_targets}**")
    lines.append(f"PRIMARY  (0x{PRIMARY_DISPATCHER:x}) sites : **{primary_hits}**")
    lines.append(f"ALT      (0x{ALT_DISPATCHER:x}) sites : **{alt_hits}**")
    lines.append(f"NEW dispatcher targets     : **{len(new_targets)}**")
    lines.append("")
    lines.append("## Stack-delta distribution")
    lines.append("")
    lines.append("| Stack delta | Count |")
    lines.append("|---:|---:|")
    for d in sorted(delta_counter):
        lines.append(f"| 0x{d:x} | {delta_counter[d]} |")
    lines.append("")

    # --- Per-dispatcher fanout ------------------------------------------
    lines.append("## Per-dispatcher caller fanout\n")
    lines.append("| Dispatcher target | Class | Call sites | Head bytes (first 0x20) |")
    lines.append("|---|---|---:|---|")
    for tgt, lst in sorted(by_target.items(), key=lambda kv: -len(kv[1])):
        cls = classify(tgt)
        head = head_disasm(sections, tgt, 0x20)
        lines.append(f"| `0x{tgt:x}` | {cls} | {len(lst)} | `{head}` |")
    lines.append("")

    # --- New dispatcher discoveries (details) ---------------------------
    if new_targets:
        lines.append("## NEW dispatcher discoveries\n")
        lines.append("| Dispatcher | Caller count | Head 0x80 bytes |")
        lines.append("|---|---:|---|")
        for tgt in sorted(new_targets, key=lambda t: -len(by_target[t])):
            cnt = len(by_target[tgt])
            head = head_disasm(sections, tgt, 0x80)
            lines.append(f"| `0x{tgt:x}` | {cnt} | `{head}` |")
        lines.append("")

    # --- Full site table ------------------------------------------------
    lines.append("## Full VMENTER site table\n")
    lines.append("| enclosing_fn | lea_va (call_site) | call_va | dispatcher_target | class | delta |")
    lines.append("|---|---|---|---|---|---:|")
    # Stable order by lea_va
    for h in sorted(sites, key=lambda h: h["lea_va"]):
        fn = (f"0x{h['fn_start']:x}" if h["fn_start"] is not None else "-")
        cls = classify(h["target"])
        lines.append(
            f"| `{fn}` | `0x{h['lea_va']:x}` | `0x{h['call_va']:x}` | "
            f"`0x{h['target']:x}` | {cls} | 0x{h['delta']:x} |"
        )

    # Trim huge table to a reasonable size per stage convention?  Keep all.
    md = "\n".join(lines) + "\n"
    with open(OUT_MD, "w", encoding="utf-8") as fp:
        fp.write(md)

    # Second most called dispatcher
    tgt_sorted = sorted(by_target.items(), key=lambda kv: -len(kv[1]))
    second = None
    if len(tgt_sorted) >= 2:
        second = tgt_sorted[1]

    print(f"[ok] sites        : {total}")
    print(f"[ok] unique       : {unique_targets}")
    print(f"[ok] primary hits : {primary_hits}")
    print(f"[ok] alt hits     : {alt_hits}")
    print(f"[ok] new count    : {len(new_targets)}")
    print(f"[ok] deltas       : {dict(delta_counter)}")
    print(f"[ok] -> {OUT_MD}")
    if second:
        print(f"[ok] second_most  : 0x{second[0]:x} ({len(second[1])})")

    # Stash counts for the outer workflow to pick up (printed for grep)
    print("[counts]", json.dumps({
        "vmenter_sites_total": total,
        "unique_dispatchers": unique_targets,
        "primary_dispatcher_count": primary_hits,
        "alt_dispatcher_count": alt_hits,
        "new_dispatcher_count": len(new_targets),
        "second_most_called_dispatcher": (
            f"0x{second[0]:x}" if second else None
        ),
        "second_most_called_dispatcher_count": (
            len(second[1]) if second else 0
        ),
        "delta_counts": {f"0x{k:x}": v for k, v in delta_counter.items()},
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
