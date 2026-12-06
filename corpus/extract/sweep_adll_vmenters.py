#!/usr/bin/env python3
"""Sweep adll VMENTER candidates and watch for blob/plaintext writes."""
from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat.packed (1).dll"
VMPLIFT = ROOT / "extract" / "tools" / "VMPLift" / "build" / "vmp-lift.exe"
OUT_DIR = ROOT / "extract" / "adll_vmenter_sweep"
BLOB_START = 0x180103000
BLOB_END = 0x181640B2B


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    mingw = os.environ.get(
        "VMPLIFT_MINGW_BIN",
        r"C:\Users\user\AppData\Local\Microsoft\WinGet\Packages\BrechtSanders.WinLibs.POSIX.UCRT_Microsoft.Winget.Source_8wekyb3d8bbwe\mingw64\bin",
    )
    env["PATH"] = mingw + ";" + env["PATH"]
    scan = subprocess.run([str(VMPLIFT), "scan", str(DRIVER)], cwd=ROOT, env=env,
                          capture_output=True, text=True, check=True)
    scan_text = re.sub(r"\x1b\[[0-9;]*m", "", scan.stdout)
    candidates = sorted(set(int(value, 16) for value in
                            re.findall(r"^\s*\d+\s+(0x[0-9A-Fa-f]+)\s+", scan_text,
                                       flags=re.MULTILINE)
                            if int(value, 16) >= 0x180000000))
    assert len(candidates) == 26, (len(candidates), candidates)

    rows = []
    for vmenter in candidates:
        stem = f"{vmenter:X}"
        log_path = OUT_DIR / f"{stem}.log"
        out_path = OUT_DIR / stem
        with log_path.open("w", encoding="utf-8") as log:
            subprocess.run([
                str(VMPLIFT), "devirt", str(DRIVER), "--vmenter", hex(vmenter),
                "--max-handlers", "128", "--mode", "chain", "--out-dir", str(out_path),
                "--no-llvm", "--no-pseudo-c",
            ], cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
        text = log_path.read_text(encoding="utf-8", errors="replace")
        writes = [int(value, 16) for value in
                  re.findall(r"\[adll_nonstack_write\].*?addr=(0x[0-9a-f]+)", text)]
        returns = [int(value, 16) for value in
                   re.findall(r"\[vm_return\].*?rax=(0x[0-9a-f]+)", text)]
        errors = re.findall(r"\[sem\] emu stop.*", text)
        summary_path = out_path / "summary.json"
        summary = json.loads(summary_path.read_text()) if summary_path.exists() else {}
        row = {
            "vmenter": vmenter,
            "vip_steps": summary.get("vip_steps"),
            "write_count": len(writes),
            "write_addresses": sorted(set(writes)),
            "blob_writes": [addr for addr in writes if BLOB_START <= addr <= BLOB_END],
            "returns": returns,
            "errors": errors,
        }
        rows.append(row)
        print(f"{vmenter:#x}: writes={len(writes)} blob_writes={len(row['blob_writes'])} returns={[hex(x) for x in returns]} errors={len(errors)}")

    payload = {"candidate_count": len(rows), "rows": rows}
    (ROOT / "extract" / "adll_vmenter_sweep.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# adll VMENTER Candidate Sweep",
        "",
        "All 26 scanner candidates were run with the corrected adll dispatcher",
        "layout. Each run records non-stack writes, native returns, and emulator",
        "faults. Synthetic inputs are unchanged; this is a coverage probe, not a",
        "claim that every candidate is naturally reachable.",
        "",
        "| VMENTER | VIP steps | Non-stack writes | Blob writes | Native returns | Faults |",
        "|---:|---:|---:|---:|---|---:|",
    ]
    for row in rows:
        lines.append(
            f"| `0x{row['vmenter']:X}` | {row['vip_steps']} | {row['write_count']} | "
            f"{len(row['blob_writes'])} | {', '.join(hex(x) for x in row['returns']) or '—'} | "
            f"{len(row['errors'])} |"
        )
    lines += [
        "",
        "Machine output: `extract/adll_vmenter_sweep.json`. Logs: `extract/adll_vmenter_sweep/`.",
        "Reproduce: `python extract/sweep_adll_vmenters.py`.",
        "",
    ]
    (ROOT / "ADLL_VMENTER_SWEEP.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] swept {len(rows)} candidates; wrote ADLL_VMENTER_SWEEP.md")


if __name__ == "__main__":
    main()
