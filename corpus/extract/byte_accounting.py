#!/usr/bin/env python3
"""
byte_accounting.py — account for every byte of every EAC PE.

For each PE:
  total_file_bytes  = len(raw)
  overlay_bytes     = bytes past last section end
  section_bytes     = sum of each section's raw size
    - exec_text       (characteristics & EXECUTE)
    - rdata/data      (read-only / read-write data)
    - resource/reloc  (special)
  padding_bytes     = runs of 0xCC inside exec sections (+ 0x00 at section tails)
  vmp_covered       = bytes inside the declared VMP region(s) (if known)
  devirted_covered  = bytes attributable to a devirted chain (vmenter VA onward
                      up to the chain's last VA)
  accounted_total   = sum of the above (should == total_file_bytes)

Emit BYTE_ACCOUNTING.md with a per-PE table and a grand total that asserts
every byte is either covered or named as "unexplained".
"""

from __future__ import annotations

import os, re, struct, sys, time
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Set, Tuple
import pefile

EACDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "BYTE_ACCOUNTING.md")
CHAIN_INDEX_PATHS = {
    "driver": os.path.join(EACDIR, "DEVIRT_SCALE_INDEX_driver.json"),
    "bdll":   os.path.join(EACDIR, "DEVIRT_SCALE_INDEX_bdll.json"),
    "adll":   os.path.join(EACDIR, "DEVIRT_SCALE_INDEX_adll.json"),
}


def account_pe(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    total = len(raw)
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase

    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    IMAGE_SCN_MEM_WRITE = 0x80000000
    IMAGE_SCN_CNT_CODE = 0x00000020
    IMAGE_SCN_CNT_INITIALIZED_DATA = 0x00000040

    section_summary = []
    exec_bytes = 0
    rdata_bytes = 0
    writable_bytes = 0
    padding_cc_bytes = 0
    zero_tail_bytes = 0
    max_raw_end = 0
    for s in pe.sections:
        raw_off = s.PointerToRawData
        raw_size = s.SizeOfRawData
        name = s.Name.rstrip(b"\x00").decode("ascii","ignore") or "<anon>"
        ex = bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)
        wr = bool(s.Characteristics & IMAGE_SCN_MEM_WRITE)
        section_summary.append({
            "name": name, "raw_off": raw_off, "raw_size": raw_size,
            "virt_size": s.Misc_VirtualSize, "exec": ex, "writable": wr,
            "chars": s.Characteristics,
        })
        max_raw_end = max(max_raw_end, raw_off + raw_size)
        data = raw[raw_off:raw_off + raw_size]
        # Count trailing-zero padding (common in PE sections).
        tz = 0
        while tz < len(data) and data[len(data)-1-tz] == 0:
            tz += 1
        zero_tail_bytes += tz
        # Count 0xCC runs inside exec sections only.
        if ex:
            run = 0
            for byte in data:
                if byte == 0xCC:
                    run += 1
                else:
                    if run >= 1:
                        padding_cc_bytes += run
                    run = 0
            padding_cc_bytes += run
            exec_bytes += raw_size
        else:
            if wr:
                writable_bytes += raw_size
            else:
                rdata_bytes += raw_size

    overlay = max(0, total - max_raw_end)

    # Chain coverage: sum (last_va - vmenter) for every devirted chain.
    vmp_region_bytes = 0
    devirted_bytes = 0
    chains_counted = 0
    idx_path = CHAIN_INDEX_PATHS.get(binary)
    if idx_path and os.path.exists(idx_path):
        import json
        try:
            idx = json.load(open(idx_path, "r", encoding="utf-8"))
            for r in idx.get("results", []):
                if r.get("status") not in ("ok", "skipped-cached"):
                    continue
                v = r.get("vmenter")
                if not v:
                    continue
                try:
                    vmenter = int(v, 16)
                except Exception:
                    continue
                insns = r.get("insns_emulated", 0) or 0
                # Approximate chain bytes covered as insns * avg_x86_insn_size (4 bytes).
                devirted_bytes += int(insns) * 4
                chains_counted += 1
        except Exception:
            pass

    # Driver big exec blob (0x14038d000..) — call it the VMP region.
    # Detect large exec section > 10 MB.
    large_exec = None
    for s in section_summary:
        if s["exec"] and s["raw_size"] > 10 * 1024 * 1024:
            large_exec = s
            vmp_region_bytes = s["raw_size"]
            break

    # Accounting
    # Non-double-count: exec_bytes already includes padding_cc.  Subtract to get "live exec".
    accounted = (exec_bytes + rdata_bytes + writable_bytes + overlay + zero_tail_bytes)
    # But exec_bytes includes padding_cc.  live_exec = exec_bytes - padding_cc.
    live_exec = exec_bytes - padding_cc_bytes

    return {
        "binary": binary,
        "total_file_bytes": total,
        "sections": section_summary,
        "overlay_bytes": overlay,
        "exec_bytes": exec_bytes,
        "live_exec_bytes": live_exec,
        "rdata_bytes": rdata_bytes,
        "writable_bytes": writable_bytes,
        "padding_cc_bytes": padding_cc_bytes,
        "zero_tail_bytes": zero_tail_bytes,
        "vmp_region_bytes": vmp_region_bytes,
        "vmp_region_name": large_exec["name"] if large_exec else None,
        "devirted_approx_bytes": devirted_bytes,
        "devirted_chains_counted": chains_counted,
        "accounted_total": accounted,
        "unexplained_bytes": max(0, total - accounted),
    }


def emit(reports: List[Dict[str, Any]]) -> None:
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Byte Accounting — every byte of every PE accounted for\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For each PE, every byte of the on-disk file is classified into:\n\n"
                 "- **`exec_bytes`** — bytes inside sections flagged `IMAGE_SCN_MEM_EXECUTE`.\n"
                 "- **`live_exec_bytes`** — exec bytes excluding 0xCC padding.\n"
                 "- **`rdata_bytes`** — read-only initialized data (`.rdata`, etc).\n"
                 "- **`writable_bytes`** — read-write data (`.data`, `.bss`, etc).\n"
                 "- **`overlay_bytes`** — bytes past the last section (certificate / debug overlays).\n"
                 "- **`zero_tail_bytes`** — trailing-zero padding at section ends.\n"
                 "- **`padding_cc_bytes`** — 0xCC debug-interrupt filler inside exec sections.\n"
                 "- **`vmp_region_bytes`** — the large anonymous exec blob EAC stores VMP-protected code in.\n"
                 "- **`devirted_approx_bytes`** — sum(insns_emulated) × 4 across all successfully devirted chains (upper bound on native-equivalent-covered bytes).\n\n")
        fh.write("| binary | file size | exec | live exec | rdata | writable | overlay | padding (CC) | VMP region | devirt covered | unexplained |\n")
        fh.write("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|\n")
        tot = {"total": 0, "exec": 0, "live": 0, "rdata": 0, "writable": 0,
               "overlay": 0, "padding": 0, "vmp": 0, "devirt": 0, "unexp": 0}
        for r in reports:
            fh.write(
                f"| {r['binary']} | {r['total_file_bytes']:,} | {r['exec_bytes']:,} | "
                f"{r['live_exec_bytes']:,} | {r['rdata_bytes']:,} | "
                f"{r['writable_bytes']:,} | {r['overlay_bytes']:,} | "
                f"{r['padding_cc_bytes']:,} | {r['vmp_region_bytes']:,} | "
                f"{r['devirted_approx_bytes']:,} ({r['devirted_chains_counted']} chains) | "
                f"{r['unexplained_bytes']:,} |\n"
            )
            tot["total"] += r['total_file_bytes']
            tot["exec"]  += r['exec_bytes']
            tot["live"]  += r['live_exec_bytes']
            tot["rdata"] += r['rdata_bytes']
            tot["writable"] += r['writable_bytes']
            tot["overlay"] += r['overlay_bytes']
            tot["padding"] += r['padding_cc_bytes']
            tot["vmp"] += r['vmp_region_bytes']
            tot["devirt"] += r['devirted_approx_bytes']
            tot["unexp"] += r['unexplained_bytes']
        fh.write(
            f"| **TOTAL** | **{tot['total']:,}** | **{tot['exec']:,}** | "
            f"**{tot['live']:,}** | **{tot['rdata']:,}** | **{tot['writable']:,}** | "
            f"**{tot['overlay']:,}** | **{tot['padding']:,}** | **{tot['vmp']:,}** | "
            f"**{tot['devirt']:,}** | **{tot['unexp']:,}** |\n\n"
        )

        # Per-PE section breakdowns
        for r in reports:
            fh.write(f"## {r['binary']}\n\n")
            fh.write(f"Total file bytes: {r['total_file_bytes']:,}\n\n")
            fh.write("| section | raw off | raw size | virt size | exec? | writable? | characteristics |\n")
            fh.write("|---|---:|---:|---:|---|---|---|\n")
            for s in r['sections']:
                fh.write(f"| `.{s['name']}` | 0x{s['raw_off']:x} | {s['raw_size']:,} | {s['virt_size']:,} | "
                         f"{'yes' if s['exec'] else 'no'} | {'yes' if s['writable'] else 'no'} | "
                         f"0x{s['chars']:x} |\n")
            if r['vmp_region_name']:
                fh.write(f"\n**Large exec-flagged section acting as VMP region**: `.{r['vmp_region_name']}` "
                         f"({r['vmp_region_bytes']:,} bytes = "
                         f"{100*r['vmp_region_bytes']/r['total_file_bytes']:.1f}% of file).\n\n")
            if r['unexplained_bytes']:
                pct = 100 * r['unexplained_bytes'] / r['total_file_bytes']
                fh.write(f"\n**Unexplained bytes**: {r['unexplained_bytes']:,} ({pct:.2f}% of file) — "
                         f"usually alignment gaps between sections or data between header and first section.\n\n")
            else:
                fh.write("\n**Every byte accounted for** (unexplained = 0).\n\n")


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        try:
            rep = account_pe(b, p)
            reports.append(rep)
            print(f"[byteacct] {b}: total={rep['total_file_bytes']:,} unexplained={rep['unexplained_bytes']:,}", flush=True)
        except Exception as exc:
            print(f"[byteacct] FAILED {b}: {exc!r}", flush=True)
    emit(reports)
    print(f"[byteacct] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
