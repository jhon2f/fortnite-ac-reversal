#!/usr/bin/env python3
"""Sweep the observed 32-bit adll export argument at arg0+0 through VMPLift."""

from __future__ import annotations

import json
import os
import re
import struct
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VMP_LIFT = ROOT / "extract" / "tools" / "VMPLift" / "build" / "vmp-lift.exe"
DLL = ROOT / "EasyAntiCheat.packed (1).dll"
MINGW = Path(
    r"C:\Users\user\AppData\Local\Microsoft\WinGet\Packages\BrechtSanders.WinLibs.POSIX.UCRT_Microsoft.Winget.Source_8wekyb3d8bbwe\mingw64\bin"
)
OUTPUT = ROOT / "extract" / "adll_export_input_matrix.json"
EXPORTS = {"a": 0x18221CE3B, "e": 0x182223386}
VALUES = (0, 1, 2, 0x7FFFFFFF, 0xFFFFFFFF)


def main() -> int:
    rows = []
    for export, vmenter in EXPORTS.items():
        for value in VALUES:
            tag = f"{export}_{value:08x}"
            input_path = ROOT / "extract" / f"adll_input_{tag}.bin"
            data = bytearray(0x20000)
            struct.pack_into("<I", data, 0x1000, value)
            input_path.write_bytes(data)
            log_path = ROOT / "extract" / f"vmplift_adll_input_{tag}.log"
            env = os.environ.copy()
            env["PATH"] = str(MINGW) + os.pathsep + env.get("PATH", "")
            env["VMP_ARG0"] = "0x600000001000"
            env["VMP_INIT_IMAGE"] = str(input_path)
            command = [
                str(VMP_LIFT),
                "devirt",
                str(DLL),
                "--vmenter",
                str(hex(vmenter)),
                "--max-handlers",
                "100",
                "--mode",
                "chain",
                "--out-dir",
                str(ROOT / "extract" / f"vmplift_adll_input_{tag}"),
            ]
            result = subprocess.run(
                command,
                cwd=ROOT,
                env=env,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=120,
            )
            log_path.write_text(result.stdout + result.stderr, encoding="utf-8")
            text = log_path.read_text(encoding="utf-8", errors="replace")
            returns = re.findall(r"\[vm_return\].*?rax=0x([0-9a-f]+)", text)
            argument_reads = re.findall(
                r"\[argument_read\] reader=0x([0-9a-f]+) offset=0x([0-9a-f]+) size=(\d+)",
                text,
            )
            steps = re.findall(r"vip trace steps:\s*(\d+)", text)
            faults = re.findall(r"\[sem\] emu stop at (.*)", text)
            rows.append(
                {
                    "export": export,
                    "value": f"0x{value:08X}",
                    "process_returncode": result.returncode,
                    "vm_returns": returns,
                    "argument_reads": [
                        {"reader": f"0x{int(reader, 16):X}", "offset": f"0x{int(offset, 16):X}", "size": int(size)}
                        for reader, offset, size in argument_reads
                    ],
                    "vip_steps": [int(step) for step in steps],
                    "faults": faults,
                    "log": str(log_path),
                }
            )
            print(
                f"{export} arg=0x{value:08X} rc={result.returncode} "
                f"returns={returns} steps={steps} faults={len(faults)}",
                flush=True,
            )
    OUTPUT.write_text(json.dumps({"rows": rows}, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")
    return 0 if all(row["process_returncode"] == 0 for row in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
