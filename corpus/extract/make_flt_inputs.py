#!/usr/bin/env python3
"""Create controlled FLT callback argument images using WDK-verified x64 offsets."""

from __future__ import annotations

import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = 0x600000000000
SIZE = 0x20000
FLT_OBJECTS = BASE + 0x1000
CALLBACK_DATA = BASE + 0x2000
IOPB = BASE + 0x3000
FILE_OBJECT = BASE + 0x5000
INSTANCE = BASE + 0x6000
FILTER = BASE + 0x7000
VOLUME = BASE + 0x8000
THREAD = BASE + 0xB000


def make_input(major_function: int) -> bytes:
    data = bytearray(SIZE)
    # FLT_CALLBACK_DATA.Thread and Iopb at +0x08/+0x10.
    struct.pack_into("<Q", data, 0x2000 + 0x08, THREAD)
    struct.pack_into("<Q", data, 0x2000 + 0x10, IOPB)
    data[0x2000 + 0x50] = 1  # FLT_CALLBACK_DATA.RequestorMode = UserMode.
    # FLT_IO_PARAMETER_BLOCK fields verified by extract/tools/flt_layout_check.cpp.
    data[0x3000 + 0x04] = major_function
    struct.pack_into("<Q", data, 0x3000 + 0x08, FILE_OBJECT)
    struct.pack_into("<Q", data, 0x3000 + 0x10, INSTANCE)
    # FLT_RELATED_OBJECTS pointers.
    struct.pack_into("<Q", data, 0x1000 + 0x08, FILTER)
    struct.pack_into("<Q", data, 0x1000 + 0x10, VOLUME)
    struct.pack_into("<Q", data, 0x1000 + 0x18, INSTANCE)
    struct.pack_into("<Q", data, 0x1000 + 0x20, FILE_OBJECT)
    return bytes(data)


def make_named_create(file_name: str) -> bytes:
    data = bytearray(make_input(0))
    encoded = file_name.encode("utf-16le")
    buffer_address = BASE + 0xA000
    # FILE_OBJECT.FileName is a UNICODE_STRING at +0x58; Buffer is at +0x8.
    struct.pack_into("<HHQ", data, 0x5000 + 0x58, len(encoded), len(encoded), buffer_address)
    data[0xA000 : 0xA000 + len(encoded) + 2] = encoded + b"\x00\x00"
    return bytes(data)


def main() -> int:
    outputs = []
    cases = [
        ("create", 0, None),
        ("set_information", 6, None),
        ("create_clean_nul", 0, r"\DosDevices\NUL"),
        ("create_blacklist_winpmem", 0, r"\DosDevices\WinPmem"),
    ]
    for name, major, file_name in cases:
        path = ROOT / "extract" / f"flt_{name}_args.bin"
        path.write_bytes(make_input(major) if file_name is None else make_named_create(file_name))
        record = {
            "name": name,
            "path": str(path),
            "major_function": major,
            "size": SIZE,
            "flt_objects": f"0x{FLT_OBJECTS:X}",
            "callback_data": f"0x{CALLBACK_DATA:X}",
            "thread": f"0x{THREAD:X}",
            "iopb": f"0x{IOPB:X}",
        }
        if file_name is not None:
            record["file_name"] = file_name
        outputs.append(record)
    manifest = {
        "layout_source": "extract/tools/flt_layout_check.cpp compiled against WDK 10.0.26100.0",
        "environment": {
            "VMP_ARG0": f"0x{CALLBACK_DATA:X}",
            "VMP_ARG1": f"0x{FLT_OBJECTS:X}",
            "VMP_ARG2": f"0x{BASE + 0x9000:X}",
        },
        "outputs": outputs,
    }
    out = ROOT / "extract" / "flt_inputs.json"
    out.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"PASS wrote {len(outputs)} controlled FLT inputs; manifest={out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
