#!/usr/bin/env python3
"""Verify native FLT deny-status arithmetic and control-flow evidence."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pefile
from capstone import CS_ARCH_X86, CS_MODE_64, Cs

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
OUT = ROOT / "extract" / "flt_native_deny_probe.json"
EXPECTED_SHA256 = "3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B"
BASE = 0x140000000
START = BASE + 0x220000
END = BASE + 0x220A91
SALT = 0xF8E94F06A52290BC
MASK64 = (1 << 64) - 1


def eac_hash(value: int) -> int:
    product = value * 0xFF51AFD7ED558CCD & MASK64
    return (((((product >> 32) >> (product >> 60)) ^ product)
             * 0xFF51AFD7ED558CCD & MASK64) ^ value)


def main() -> None:
    raw = DRIVER.read_bytes()
    digest = hashlib.sha256(raw).hexdigest().upper()
    assert digest == EXPECTED_SHA256
    pe = pefile.PE(data=raw)
    instructions = list(Cs(CS_ARCH_X86, CS_MODE_64).disasm(
        pe.get_data(0x220000, END - START), START))
    assert len(instructions) == 542
    by_address = {insn.address: f"{insn.mnemonic} {insn.op_str}".strip() for insn in instructions}
    expected = {
        0x14022007A: "cmp byte ptr [r14 + 0x50], 0",
        0x140220085: "mov r15, qword ptr [r14 + 8]",
        0x14022042F: "imul eax, r13d, 0x4c47fdf8",
        0x140220436: "xor eax, 0x19054ee4",
        0x140220446: "je 0x140220565",
        0x14022044C: "mov dword ptr [rsp + 0x40], eax",
        0x140220565: "mov ebp, eax",
        0x140220799: "xor eax, dword ptr [rsp + 0x3c]",
        0x14022079D: "cmp eax, 0x129d5f25",
        0x1402207A2: "jne 0x140220863",
        0x1402207A8: "imul eax, r13d, 0xe42a71a3",
        0x1402207AF: "xor eax, 0xf51d41ce",
        0x1402207B4: "mov dword ptr [r14 + 0x18], eax",
        0x140220961: "xor edi, eax",
        0x140220963: "cmp edi, 0x129d5f25",
        0x140220969: "jne 0x140220983",
        0x14022096B: "imul eax, r13d, 0xe42a71a3",
        0x140220972: "xor eax, 0xf51d41ce",
        0x140220977: "mov dword ptr [r14 + 0x18], eax",
        0x14022097D: "mov ebp, dword ptr [rsp + 0x40]",
        0x140220983: "mov ebp, dword ptr [rsp + 0x40]",
        0x140220A7B: "mov eax, ebp",
        0x140220A90: "ret",
    }
    for address, text in expected.items():
        assert by_address.get(address) == text, (hex(address), by_address.get(address))

    key = eac_hash(SALT)
    key32 = key & 0xFFFFFFFF
    initial_status = ((key32 * 0x89C03081) & 0xFFFFFFFF) ^ 0x129D5F25
    saved_before_test = (key32 * 0x89C03081) & 0xFFFFFFFF
    complete = ((key32 * 0x4C47FDF8) & 0xFFFFFFFF) ^ 0x19054EE4
    deny = ((key32 * 0xE42A71A3) & 0xFFFFFFFF) ^ 0xF51D41CE
    selector = ((key32 * 0x59E4E061) & 0xFFFFFFFF) ^ 0x10A67BB2
    assert key == 0x73C74E3961200D24
    assert initial_status == 1
    assert saved_before_test ^ 1 == 0x129D5F25
    assert complete == 4
    assert deny == 0xC0000022
    assert selector == 0x120116

    report = {
        "driver_sha256": digest,
        "function": {"begin": f"0x{START:X}", "end": f"0x{END:X}", "instructions": len(instructions)},
        "evidence_type": "static bytes and exact arithmetic; deny path not dynamically reached",
        "captured_native_salt": f"0x{SALT:X}",
        "key": f"0x{key:X}",
        "initial_or_early_return": initial_status,
        "flt_preop_complete": complete,
        "io_status_status_on_helper_return_1": f"0x{deny:08X}",
        "helper_test": "(helper_eax ^ saved_before_test) == 0x129D5F25 <=> helper_eax == 1",
        "deny_write_sites": ["0x1402207B4", "0x140220977"],
        "complete_assignment_sites": ["0x14022044C", "0x140220565"],
        "return_reload_sites": ["0x14022097D", "0x140220983"],
        "selector_value_unnamed": f"0x{selector:X}",
        "wdk_sources": {
            "status": "shared/ntstatus.h:2391 STATUS_ACCESS_DENIED=0xC0000022",
            "preop_enum": "km/fltKernel.h:1812-1820; FLT_PREOP_COMPLETE ordinal 4",
            "io_status_offset": "extract/tools/flt_layout_check.cpp; Data.IoStatus +0x18, Status at +0x18",
        },
        "passed": len(expected) + 7,
        "failed": 0,
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"PASS instructions={len(instructions)} complete={complete} deny={deny:#x}")
    print(f"[+] {report['passed']}/{report['passed']} checks; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
