#!/usr/bin/env python3
"""Verify current name-policy callback partition and record-relative mutations."""
from __future__ import annotations

import hashlib
import json
import struct
from pathlib import Path

import pefile
from capstone import CS_ARCH_X86, CS_MODE_64, Cs

from probe_flt_name_policy_chain import OUTER_SECOND
from probe_flt_native_deny import eac_hash

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
OUT = ROOT / "extract" / "name_policy_records_current.json"
EXPECTED_SHA256 = "3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B"
TABLE = 0x3276F0
STRIDE = 0x90
EXTENSIONS = [
    "bmp", "png", "zip", "7z", "pptx", "dll", "exe", "lnk", "doc", "docx",
    "jpg", "jpeg", "mpg", "mp4", "avi", "ppt", "xlsx", "xls", "gz", "db",
    "py", "pyc", "c", "cpp", "h", "hpp", "js", "html", "htm", "bat", "cmd",
    "txt", "hta", "vbe", "vbs", "wsf", "wsc", "wsh", "scr", "msi", "",
]
NATIVE_ACCESS = 0x1400AA3CE
NATIVE_ALWAYS = 0x1400AA482
PROTECTED = {
    "common": 0x140247665,
    "db": 0x1402476A0,
    "txt": 0x1402476D8,
    "empty": 0x140247713,
}
EXPECTED_CLASSES = {
    NATIVE_ACCESS: ["bmp", "dll", "exe", "lnk"],
    NATIVE_ALWAYS: ["7z", "pptx", "doc", "docx", "mpg", "ppt", "xlsx", "xls",
                    "py", "pyc", "c", "cpp", "h", "hpp", "js", "html", "htm",
                    "bat", "cmd", "hta", "vbe", "vbs", "wsf", "wsc", "wsh", "scr", "msi"],
    PROTECTED["common"]: ["png", "zip", "jpg", "jpeg", "mp4", "avi", "gz"],
    PROTECTED["db"]: ["db"],
    PROTECTED["txt"]: ["txt"],
    PROTECTED["empty"]: [""],
}


def main() -> None:
    raw = DRIVER.read_bytes()
    digest = hashlib.sha256(raw).hexdigest().upper()
    assert digest == EXPECTED_SHA256
    pe = pefile.PE(data=raw)
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    text = {}
    for begin, end in ((0xAA3CE, 0xAA48A), (0xAC77B, 0xAD108), (0xAD108, 0xAD875)):
        for insn in md.disasm(pe.get_data(begin, end - begin), pe.OPTIONAL_HEADER.ImageBase + begin):
            text[insn.address] = f"{insn.mnemonic} {insn.op_str}".strip()

    classes = {callback: [] for callback in EXPECTED_CLASSES}
    rows = []
    for index, extension in enumerate(EXTENSIONS):
        rva = TABLE + index * STRIDE
        record = pe.get_data(rva, STRIDE)
        assert record[:20] == hashlib.sha1(extension.encode("utf-16le")).digest()
        callback = struct.unpack_from("<Q", record, 0x18)[0]
        assert callback in classes, (extension, hex(callback))
        classes[callback].append(extension)
        rows.append({"index": index, "extension": extension,
                     "record_rva": f"0x{rva:X}", "callback": f"0x{callback:X}"})
    assert classes == EXPECTED_CLASSES

    expected = {
        0x1400AA3CE: "and edx, 0x10116",
        0x1400AA482: "mov eax, 1",
        0x1400AC7D3: "mov r15, r8",
        0x1400ACAE8: "mov qword ptr [rsp + 0x38], r15",
        0x1400ACCFD: "mov rsi, qword ptr [rsp + 0x38]",
        0x1400ACD21: "mov rcx, rsi",
        0x1400ACD27: "mov r9, qword ptr [rsp + 0x180]",
        0x1400ACC42: "lea r13, [r14 + 0x20]",
        0x1400ACCF1: "add dword ptr [r14 + 0x28], eax",
        0x1400ACD11: "add dword ptr [r14 + 0x2c], eax",
        0x1400ACD2F: "call qword ptr [r14 + 0x18]",
        0x1400ACEB5: "mov rdx, r13",
        0x1400AD2BE: "add dword ptr [rdi + 0x14], r15d",
        0x1400AD2E6: "mov word ptr [rdi + 0x18], 0",
        0x1400AD2EC: "lea rcx, [rdi + 0x28]",
        0x1400AD341: "mov word ptr [rdi + 0x18], ax",
        0x1400AD345: "mov rcx, qword ptr [rdi + 0x20]",
        0x1400AD5B0: "mov dword ptr [rdi + 0x68], eax",
        0x1400AD6D7: "mov dword ptr [rdi + 0x6c], eax",
    }
    for address, expected_text in expected.items():
        assert text.get(address) == expected_text, (hex(address), text.get(address))

    key = eac_hash(OUTER_SECOND)
    counter_increment = (((key & 0xFFFFFFFF) * 0xA531E5BA) & 0xFFFFFFFF) ^ 0x0F599197
    assert counter_increment == 1

    report = {
        "driver_sha256": digest,
        "table_rva": f"0x{TABLE:X}",
        "record_stride": f"0x{STRIDE:X}",
        "record_count": len(rows),
        "callback_partition": [
            {
                "callback": f"0x{callback:X}",
                "class": ("native_access" if callback == NATIVE_ACCESS else
                          "native_always_1" if callback == NATIVE_ALWAYS else
                          next(name for name, value in PROTECTED.items() if value == callback)),
                "extensions": names,
            }
            for callback, names in classes.items()
        ],
        "counter_increment_for_flt_key": counter_increment,
        "callback_argument_roles": {
            "arg0": "original NameInfo pointer; word(arg0+2) is NamesParsed",
            "arg1": "normalized access mask",
            "arg2": "record+0x20 push-lock address",
            "arg3": "outer sixth native argument; higher-level type not assumed",
        },
        "record_layout": {
            "basis": "outer R14=record; R13=record+0x20; helper RDI=R13",
            "fields": {
                "0x00": "20-byte SHA1(UTF-16LE extension)",
                "0x18": "callback pointer",
                "0x28": "read-side access counter; +1 when its predicate is true",
                "0x2C": "mutation-side access counter; +1 when its predicate is true",
                "0x34": "deny-helper call counter (helper +0x14)",
                "0x38": "retained Name.Length (helper +0x18)",
                "0x3A": "retained name capacity (helper +0x1A)",
                "0x40": "retained name buffer (helper +0x20)",
                "0x48": "64-byte snapshot area based at helper +0x28",
                "0x88": "process-context age field (helper +0x68)",
                "0x8C": "original desired-access field (helper +0x6C)",
            },
        },
        "scope": "current static bytes and exact arithmetic; field roles cross-checked to the older captured-build layout",
        "passed": len(rows) + len(expected) + 1,
        "failed": 0,
        "records": rows,
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"PASS records={len(rows)} classes={len(classes)} counter_increment={counter_increment}")
    print(f"[+] {report['passed']}/{report['passed']} checks; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
