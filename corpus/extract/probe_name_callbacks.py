#!/usr/bin/env python3
"""Recover current-build protected name-policy callback return predicates."""
from __future__ import annotations

import hashlib
import json
import os
import re
import struct
import subprocess
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import CS_OP_IMM

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
VMPLIFT = ROOT / "extract" / "tools" / "VMPLift" / "build" / "vmp-lift.exe"
OUT_DIR = ROOT / "extract" / "name_callback_matrix"
TABLE_RVA = 0x3276F0
RECORD_STRIDE = 0x90
EXTENSIONS = [
    "bmp", "png", "zip", "7z", "pptx", "dll", "exe", "lnk", "doc", "docx",
    "jpg", "jpeg", "mpg", "mp4", "avi", "ppt", "xlsx", "xls", "gz", "db",
    "py", "pyc", "c", "cpp", "h", "hpp", "js", "html", "htm", "bat", "cmd",
    "txt", "hta", "vbe", "vbs", "wsf", "wsc", "wsh", "scr", "msi", "",
]
CALLBACKS = {
    "common": {"vmenter": 0x1403FAC0C, "stub": 0x140247665, "helper": 0x1400AA3DD},
    "db": {"vmenter": 0x1404764B2, "stub": 0x1402476A0, "helper": 0x1400AA488},
    "txt": {"vmenter": 0x14039F2CF, "stub": 0x1402476D8, "helper": 0x1400AA816},
    "empty": {"vmenter": 0x1403C7ADA, "stub": 0x140247713, "helper": 0x1400AB5CC},
}
FLAG_VALUES = (0, 1, 2, 4, 8, 0xA, 0x10, 0x18, 0x20, 0xFFFF)
COUNTER_VALUES = (0, 1, 0x80000000, 0xFFFFFFFF)


def verify_current_table() -> list[dict]:
    pe = pefile.PE(str(DRIVER))
    base = pe.OPTIONAL_HEADER.ImageBase
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    records = []
    for index, extension in enumerate(EXTENSIONS):
        rva = TABLE_RVA + index * RECORD_STRIDE
        record = pe.get_data(rva, RECORD_STRIDE)
        assert record[:20] == hashlib.sha1(extension.encode("utf-16le")).digest(), extension
        callback = struct.unpack_from("<Q", record, 0x18)[0]
        records.append({"index": index, "extension": extension, "rva": rva, "callback": callback})

    for callback in CALLBACKS.values():
        stub = callback["stub"]
        instruction = next(md.disasm(pe.get_data(stub - base, 16), stub, 1))
        assert instruction.mnemonic == "jmp"
        assert instruction.operands[0].type == CS_OP_IMM
        assert instruction.operands[0].imm == callback["vmenter"]
    assert sum(record["callback"] == CALLBACKS["common"]["stub"] for record in records) == 7
    assert next(record for record in records if record["extension"] == "db")["callback"] == CALLBACKS["db"]["stub"]
    assert next(record for record in records if record["extension"] == "txt")["callback"] == CALLBACKS["txt"]["stub"]
    assert records[40]["callback"] == CALLBACKS["empty"]["stub"]
    return records


def run_probe(callback: str, vmenter: int, field: int, size: int, value: int) -> int:
    env = os.environ.copy()
    mingw = os.environ.get(
        "VMPLIFT_MINGW_BIN",
        r"C:\Users\user\AppData\Local\Microsoft\WinGet\Packages\BrechtSanders.WinLibs.POSIX.UCRT_Microsoft.Winget.Source_8wekyb3d8bbwe\mingw64\bin",
    )
    env["PATH"] = mingw + ";" + env["PATH"]
    env.update({
        "VMP_ARG0": "0x600000001000",
        "VMP_ARG1": "0x10116",
        "VMP_ARG2": "0x600000011000",
        "VMP_ARG3": "0x600000012000",
        "VMP_INIT_OFFSET": hex(field),
        "VMP_INIT_VALUE": hex(value),
        "VMP_INIT_SIZE": str(size),
    })
    log_path = OUT_DIR / f"{callback}_{field:X}_{value:X}.log"
    with log_path.open("w", encoding="utf-8") as log:
        subprocess.run([
            str(VMPLIFT), "devirt", str(DRIVER), "--vmenter", hex(vmenter),
            "--max-handlers", "256", "--mode", "chain",
            "--out-dir", str(OUT_DIR / "out"), "--no-llvm", "--no-pseudo-c",
        ], cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
    text = log_path.read_text(encoding="utf-8", errors="replace")
    match = re.search(
        r"\[vm_return\] entry=0x(?!140001000)[^ ]+ site=\S+ rax=(0x[0-9a-f]+)",
        text,
    )
    if not match:
        raise RuntimeError(f"No native return in {log_path}")
    return int(match.group(1), 16)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    records = verify_current_table()
    results = []
    for callback, metadata in CALLBACKS.items():
        for field, size, values in ((0x1002, 2, FLAG_VALUES), (0x11010, 4, COUNTER_VALUES)):
            for value in values:
                result = run_probe(callback, metadata["vmenter"], field, size, value)
                results.append({
                    "callback": callback, "field": field, "size": size,
                    "value": value, "return": result,
                })
                print(f"{callback} field={field:#x} value={value:#x} -> {result}")

    for result in results:
        callback = result["callback"]
        if result["field"] == 0x1002 and callback != "empty":
            expected = 1 if result["value"] & 8 else 2
        else:
            expected = 2
        assert result["return"] == expected, result

    (ROOT / "extract" / "name_callback_field_results.json").write_text(
        json.dumps(results, indent=2) + "\n", encoding="utf-8")

    common_extensions = [e for e in EXTENSIONS if e in {"png", "zip", "jpg", "jpeg", "mp4", "avi", "gz"}]
    lines = [
        "# Current Name-Policy Protected Callbacks",
        "",
        "Driver SHA256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`",
        "",
        "## Current-build table and targets",
        "",
        "The older public delegate RVAs do not apply to this build. The current",
        "41-record table is reacquired at RVA `0x3276F0`, stride `0x90`; every",
        "record's SHA1(UTF-16LE extension) is recomputed and matched.",
        "",
        "| Delegate class | Current stub | Current VMENTER | Native helper | Extensions |",
        "|---|---:|---:|---:|---|",
        f"| common | `0x140247665` | `0x1403FAC0C` | `0x1400AA3DD` | {', '.join(common_extensions)} |",
        "| db | `0x1402476A0` | `0x1404764B2` | `0x1400AA488` | `db` |",
        "| txt | `0x1402476D8` | `0x14039F2CF` | `0x1400AA816` | `txt` |",
        "| empty | `0x140247713` | `0x1403C7ADA` | `0x1400AB5CC` | no extension |",
        "",
        "Native classes verified directly in the current table:",
        "",
        "- `0x1400AA3CE` — `bmp`, `dll`, `exe`, `lnk`; returns 1 iff mapped access",
        "  intersects `0x10116`, otherwise 2.",
        "- `0x1400AA482` — 27 rows return 1 unconditionally: `7z`, `pptx`, `doc`,",
        "  `docx`, `mpg`, `ppt`, `xlsx`, `xls`, `py`, `pyc`, `c`, `cpp`, `h`, `hpp`,",
        "  `js`, `html`, `htm`, `bat`, `cmd`, `hta`, `vbe`, `vbs`, `wsf`, `wsc`,",
        "  `wsh`, `scr`, `msi`.",
        "",
        "## Recovered return predicates",
        "",
        "All runs use mapped native objects for all four argument positions and",
        "mapped access `0x10116`. The native helpers execute; no skipped helper",
        "return is used as evidence.",
        "",
        "| Callback | Result 1 | Result 2 |",
        "|---|---|---|",
        "| common, db, txt | `NameInfo.NamesParsed & 0x8` | bit clear |",
        "| empty | not observed | every tested input |",
        "",
        "Outer dataflow proves arg0 is the original NameInfo pointer: R15=R8 at entry,",
        "saved at `[rsp+0x38]`, then passed via RSI/RCX at `0x1400ACD21`. Therefore",
        "`word(arg0+2)` is the WDK `NamesParsed` field, not an unknown flags word.",
        "Arg1 is normalized access, arg2 is record+0x20; arg3 is the outer sixth",
        "native argument and its higher-level type is not assumed.",
        "",
        "Tested flag values: `0,1,2,4,8,0xA,0x10,0x18,0x20,0xFFFF`.",
        "Adjacent bits `4/0x10/0x20` return 2; `0x18` returns 1, proving the `0x8`",
        "mask rather than a loose nonzero test. Changing mapped access `0` vs",
        "`0x10116` did not alter these callback returns.",
        "",
        "The dword at `arg3+0x10` is read and incremented, but initial values",
        "`0,1,0x80000000,0xFFFFFFFF` do not change the callback result.",
        "",
        "## Resolved outer consumer and current record layout",
        "",
        "For the recovered FLT caller, callback 1 passes the concrete keyed gate and",
        "produces outer result 1; result 2 does not. The helper is `0x1400AD108`, and",
        "outer result 1 satisfies the native FLT ACCESS_DENIED predicate. See",
        "`NAME_POLICY_OUTER_CURRENT.md` and `FLT_CONTROLLED_PREOP_BASELINE.md`. This",
        "is static/captured-key proof, not a live activation claim.",
        "",
        "`extract/verify_name_policy_records.py` verifies all 41 current callback",
        "assignments and helper-relative record mutations (61/61 checks). Current",
        "record fields include callback +0x18, read/mutation counters +0x28/+0x2C,",
        "deny-helper count +0x34, retained name fields +0x38/+0x3A/+0x40, snapshot",
        "area +0x48, process-age field +0x88, and original access +0x8C. Outer R14",
        "is the record base; helper RDI=record+0x20. Counter increments are exactly 1",
        "for the recovered FLT key. Machine results: `extract/name_policy_records_current.json`.",
        "",
        "## Reproduce",
        "",
        "`python extract/probe_name_callbacks.py` runs all 56 cases and asserts the",
        "predicate for every result. Logs: `extract/name_callback_matrix/`; machine",
        "results: `extract/name_callback_field_results.json`. Run",
        "`python extract/verify_name_policy_records.py` for the current record/layout proof.",
        "",
    ]
    (ROOT / "NAME_POLICY_PROTECTED_CALLBACKS.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] {len(results)} cases passed; verified {len(records)} current table records")
    print("[+] wrote NAME_POLICY_PROTECTED_CALLBACKS.md")


if __name__ == "__main__":
    main()
