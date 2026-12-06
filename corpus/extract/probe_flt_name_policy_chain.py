#!/usr/bin/env python3
"""Prove the native FLT-to-name-policy deny linkage and current gate values."""
from __future__ import annotations

import hashlib
import json
import struct
from pathlib import Path

import pefile
from capstone import CS_ARCH_X86, CS_MODE_64, Cs

from probe_flt_native_deny import eac_hash

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
OUT = ROOT / "extract" / "flt_name_policy_chain.json"
EXPECTED_SHA256 = "3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B"
BASE = 0x140000000
MASK64 = (1 << 64) - 1
FLT_SALT = 0xF8E94F06A52290BC
OUTER_SECOND = 0xD12725A2E287F656


def main() -> None:
    raw = DRIVER.read_bytes()
    digest = hashlib.sha256(raw).hexdigest().upper()
    assert digest == EXPECTED_SHA256
    pe = pefile.PE(data=raw)
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    instructions = list(md.disasm(pe.get_data(0xAC77B, 0xAD875 - 0xAC77B),
                                  BASE + 0xAC77B))
    instructions += list(md.disasm(pe.get_data(0x220700, 0x220990 - 0x220700),
                                   BASE + 0x220700))
    text = {insn.address: f"{insn.mnemonic} {insn.op_str}".strip()
            for insn in instructions}
    expected = {
        0x1400ACD04: "imul ebp, edi, 0xa531e5ba",
        0x1400ACE5C: "mov eax, r14d",
        0x1400ACE5F: "xor eax, ebp",
        0x1400ACE61: "cmp eax, 0xf599197",
        0x1400ACE6A: "jne 0x1400acecc",
        0x1400ACE9D: "mov r10, qword ptr [rip + 0x268044]",
        0x1400ACEA4: "sub r10, rax",
        0x1400ACEBB: "call r10",
        0x1400ACEBE: "xor ebp, 0xf599197",
        0x1400ACEC4: "mov r14d, ebp",
        0x1400AD0F1: "mov eax, r14d",
        0x1400AD2BE: "add dword ptr [rdi + 0x14], r15d",
        0x1400AD5B0: "mov dword ptr [rdi + 0x68], eax",
        0x1400AD6D7: "mov dword ptr [rdi + 0x6c], eax",
        0x1400AD874: "ret",
        0x140220787: "mov r10, qword ptr [rip + 0xf79d2]",
        0x14022078E: "sub r10, rax",
        0x140220796: "call r10",
        0x140220950: "mov rax, qword ptr [rip + 0xf7809]",
        0x140220957: "sub rax, r10",
        0x14022095F: "call rax",
    }
    for address, expected_text in expected.items():
        assert text.get(address) == expected_text, (hex(address), text.get(address))

    flt_key = eac_hash(FLT_SALT)
    flt_global = struct.unpack_from("<Q", raw, pe.get_offset_from_rva(0x318160))[0]
    outer = (flt_global - flt_key * 0xFFAD1ADA17E5B55C) & MASK64
    assert outer == BASE + 0xAC77B

    computed_second = (FLT_SALT ^ 0xDFAE355A34168A42 ^
                       (flt_key * 0x7756BC086A39B7DA & MASK64))
    assert computed_second == OUTER_SECOND
    outer_key = eac_hash(OUTER_SECOND)
    scaled = (outer_key & 0xFFFFFFFF) * 0xA531E5BA & 0xFFFFFFFF
    gates = {result: ((result ^ scaled) == 0x0F599197) for result in (0, 1, 2)}
    assert outer_key == 0xD30CB2405AF28BC7
    assert scaled == 0x0F599196
    assert gates == {0: False, 1: True, 2: False}
    gated_result = scaled ^ 0x0F599197
    assert gated_result == 1

    helper_global = struct.unpack_from("<Q", raw, pe.get_offset_from_rva(0x314EE8))[0]
    helper = (helper_global - outer_key * 0x895A3F24AFF9F4D) & MASK64
    assert helper_global == 0x810720F8010874E3
    assert helper == BASE + 0xAD108

    report = {
        "driver_sha256": digest,
        "flt_native_body": f"0x{BASE + 0x220000:X}",
        "flt_deny_helper_call_sites": ["0x140220796", "0x14022095F"],
        "flt_helper_target": f"0x{outer:X}",
        "outer_second_argument": f"0x{OUTER_SECOND:X}",
        "outer_key": f"0x{outer_key:X}",
        "scaled": f"0x{scaled:08X}",
        "callback_gate": {str(key): value for key, value in gates.items()},
        "outer_result_when_callback_1": gated_result,
        "resolved_runtime_helper": f"0x{helper:X}",
        "helper_observed_record_writes": ["+0x14", "+0x68", "+0x6C"],
        "downstream_effect": "outer return 1 satisfies both FLT ACCESS_DENIED predicates",
        "scope": "static bytes and exact captured-key arithmetic; no live invocation claimed",
        "passed": len(expected) + 8,
        "failed": 0,
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"PASS FLT helper={outer:#x}; callback1_gate={gates[1]}; outer_result={gated_result}")
    print(f"PASS runtime helper={helper:#x}")
    print(f"[+] {report['passed']}/{report['passed']} checks; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
