#!/usr/bin/env python3
"""Decode and verify the current name-policy Startup parent-path fallback."""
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
OUT = ROOT / "extract" / "startup_fallback_current.json"
EXPECTED_SHA256 = "3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B"
BASE = 0x140000000
MASK64 = (1 << 64) - 1
EXPECTED = "\\Microsoft\\Windows\\Start Menu\\Programs\\Startup".encode("utf-16le") + b"\0\0"


def rol32(value: int, count: int) -> int:
    return ((value << count) | (value >> (32 - count))) & 0xFFFFFFFF


def main() -> None:
    raw = DRIVER.read_bytes()
    digest = hashlib.sha256(raw).hexdigest().upper()
    assert digest == EXPECTED_SHA256
    pe = pefile.PE(data=raw)
    text = {}
    for begin, end in ((0xAC77B, 0xAD108), (0xAB945, 0xABA85)):
        for insn in Cs(CS_ARCH_X86, CS_MODE_64).disasm(
                pe.get_data(begin, end - begin), BASE + begin):
            text[insn.address] = f"{insn.mnemonic} {insn.op_str}".strip()
    expected_instructions = {
        0x1400ACECC: "mov eax, dword ptr [rsp + 0x34]",
        0x1400ACED0: "test dword ptr [rsp + 0x30], eax",
        0x1400ACEDB: "xor ecx, r14d",
        0x1400ACEDE: "cmp ecx, 0x82d5c407",
        0x1400ACEFD: "test word ptr [rsi + 2], ax",
        0x1400ACF07: "cmp qword ptr [rsi + 0x70], 0",
        0x1400ACF12: "add rsi, 0x68",
        0x1400ACF16: "cmp word ptr [rsi], 0",
        0x1400ACFCD: "mov r11, qword ptr [rsp + 0x90]",
        0x1400ACFD5: "mov r11d, dword ptr [r11 + rbp*4]",
        0x1400ACFD9: "xor r11d, eax",
        0x1400ACFE4: "mov dword ptr [rbx + rbp*4], r11d",
        0x1400ACFE8: "imul eax, edx",
        0x1400ACFEB: "add eax, r8d",
        0x1400ACFEE: "rol eax, cl",
        0x1400AD050: "mov r8, qword ptr [rsp + 0x80]",
        0x1400AD058: "mov r8b, byte ptr [r8 + rax]",
        0x1400AD05C: "xor r8b, dl",
        0x1400AD064: "mov byte ptr [r9 + rax], r8b",
        0x1400AD068: "shr edx, cl",
        0x1400AD0C3: "call r9",
        0x1400AD0E8: "cmovne r14d, eax",
        0x1400ABA5B: "movzx eax, word ptr [rcx]",
        0x1400ABA5E: "test ax, ax",
        0x1400ABA61: "sete cl",
    }
    for address, expected_text in expected_instructions.items():
        assert text.get(address) == expected_text, (hex(address), text.get(address))

    key = eac_hash(OUTER_SECOND)
    key32 = key & 0xFFFFFFFF
    global_source = struct.unpack_from("<Q", raw, pe.get_offset_from_rva(0x319BB8))[0]
    source = (global_source - 0xB895E34819A87F9B * key) & MASK64
    length = ((0x46EB87A276EA1BF8 * key) & MASK64) ^ 0x92B7CAFF2D9B6596
    seed = ((key32 * 0xBB5E9011) & 0xFFFFFFFF) ^ 0xE1B797DD
    multiplier = ((key32 * 0x97805156) & 0xFFFFFFFF) ^ 0xD3C9A827
    increment = ((key32 * 0x9EFF4750) & 0xFFFFFFFF) ^ 0xBD0B41F3
    rotation = (21 * key32 & 0xFFFFFFFF) ^ 0x10
    steps = ((0xD1A4A69F5C0EED6D * key) & MASK64) ^ 0x436577B16D8EBEAC
    assert (source, length, steps) == (BASE + 0x2E1BB0, 94, 23)
    assert (seed, multiplier, increment) == (0xC97AAFEA, 0x43FD43FD, 0xC39EC3)
    assert rotation & 63 == 3

    encoded = pe.get_data(source - BASE, length)
    decoded = bytearray()
    state = seed
    for index in range(steps):
        value = struct.unpack_from("<I", encoded, index * 4)[0] ^ state
        decoded += struct.pack("<I", value)
        state = rol32((state * multiplier + increment) & 0xFFFFFFFF, rotation & 63)
    assert decoded == EXPECTED[:-2]

    term_start = 0x84A5BD68940B3A34 ^ ((0xCA258CB2858F6258 * key) & MASK64)
    term_end = length
    term_state = ((key32 * 0xB5846370) & 0xFFFFFFFF) ^ 0xCDD8424F
    term_shift = ((key32 * 0x16FDF154) & 0xFFFFFFFF) ^ 0x6AD73444
    assert (term_start, term_end, term_state, term_shift) == (92, 94, 0x961F5E5F, 8)
    for byte in encoded[92:94]:
        decoded.append(byte ^ (term_state & 0xFF))
        term_state >>= term_shift
    assert decoded == EXPECTED

    read_mask = ((key32 * 0x85855936) & 0xFFFFFFFF) ^ 0x8324AA73
    mutation_mask = ((key32 * 0xD7818333) & 0xFFFFFFFF) ^ 0xCC1EACB3
    names_mask = ((key32 * 0x19DB) & 0xFFFFFFFF) ^ 0x235
    no_record_result = (((key32 * 0x1548F9D3) & 0xFFFFFFFF) ^ 0x82D5C407)
    assert (read_mask, mutation_mask) == (0x89, 0x10116)
    assert names_mask & 0xFFFF == 8
    assert no_record_result == 2

    matcher_global = struct.unpack_from("<Q", raw, pe.get_offset_from_rva(0x314EF0))[0]
    matcher = (matcher_global - 0x3098654B96FB4E62 * key) & MASK64
    assert matcher == BASE + 0xAB945

    report = {
        "driver_sha256": digest,
        "decoded_utf16le": EXPECTED.decode("utf-16le").rstrip("\0"),
        "encoded_source": f"0x{source:X}",
        "encoded_bytes": length,
        "dword_schedule": {
            "steps": steps, "seed": f"0x{seed:08X}", "multiplier": f"0x{multiplier:08X}",
            "increment": f"0x{increment:08X}", "rol": rotation & 63,
        },
        "terminator": {"start": term_start, "end": term_end,
                       "xor_state": f"0x{term_state:08X}", "shift": term_shift},
        "fallback_gates": {
            "callback_result": no_record_result,
            "mapped_access_mask": f"0x{mutation_mask:X}",
            "names_parsed_mask": names_mask & 0xFFFF,
            "parent_dir_buffer": "NameInfo+0x70 non-null",
            "parent_dir_length": "NameInfo+0x68 nonzero",
        },
        "read_counter_mask": f"0x{read_mask:X}",
        "parent_component_matcher": f"0x{matcher:X}",
        "matcher_boundary": "following UTF-16 code unit NUL test directly verified; backslash arithmetic documented separately",
        "scope": "current static bytes and deterministic decode; no live path event claimed",
        "passed": len(expected_instructions) + 11,
        "failed": 0,
        "decoded_sha256": hashlib.sha256(decoded).hexdigest(),
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"PASS decoded {EXPECTED.decode('utf-16le').rstrip(chr(0))!r}")
    print(f"PASS source={source:#x} matcher={matcher:#x}")
    print(f"[+] {report['passed']}/{report['passed']} checks; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
