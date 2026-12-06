#!/usr/bin/env python3
"""Execute current name-policy SHA-1 update/final helpers for all extensions."""
from __future__ import annotations

import hashlib
import json
import struct
from pathlib import Path

import pefile
from unicorn import UC_ARCH_X86, UC_MODE_64, Uc, UcError
from unicorn.x86_const import (
    UC_X86_REG_RAX,
    UC_X86_REG_R12,
    UC_X86_REG_RCX,
    UC_X86_REG_RDX,
    UC_X86_REG_RIP,
    UC_X86_REG_R8,
    UC_X86_REG_R9,
    UC_X86_REG_RSP,
)

from probe_flt_name_policy_chain import OUTER_SECOND
from verify_name_policy_records import EXTENSIONS

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
OUT = ROOT / "extract" / "name_policy_sha1_current.json"
EXPECTED_SHA256 = "3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B"
BASE = 0x140000000
MEMORY = 0x600000000000
STACK = 0x20000000
UPDATE = BASE + 0x1A9D4
UPDATE_END = BASE + 0x1ABE8
FINAL = BASE + 0x1ABE8
FINAL_END = BASE + 0x1AF96
MASK64 = (1 << 64) - 1
UPDATE_SELECTOR = 0xB7AB34034609E73A
FINAL_SELECTOR = 0x24E997CC9DC3D06E


def resolve(raw: bytes, pe: pefile.PE, global_rva: int, multiplier: int) -> int:
    key = 0xD30CB2405AF28BC7
    value = struct.unpack_from("<Q", raw, pe.get_offset_from_rva(global_rva))[0]
    return (value - key * multiplier) & MASK64


def mapped_image(pe: pefile.PE) -> bytes:
    image = bytearray(pe.OPTIONAL_HEADER.SizeOfImage)
    image[:len(pe.header)] = pe.header
    for section in pe.sections:
        data = section.get_data()
        image[section.VirtualAddress:section.VirtualAddress + len(data)] = data
    return bytes(image)


def sha1_native(image: bytes, initial_state: bytes, extension: str) -> bytes:
    encoded = extension.encode("utf-16le")
    state = MEMORY + 0x1000
    input_buffer = MEMORY + 0x5000
    digest_out = MEMORY + 0x6000
    uc = Uc(UC_ARCH_X86, UC_MODE_64)
    uc.mem_map(BASE, (len(image) + 0xFFF) & ~0xFFF)
    uc.mem_write(BASE, image)
    uc.mem_map(MEMORY, 0x20000)
    uc.mem_map(STACK, 0x10000)
    uc.mem_write(state, initial_state)
    uc.mem_write(input_buffer, encoded)
    rsp = STACK + 0x8000
    uc.reg_write(UC_X86_REG_RSP, rsp)
    uc.mem_write(rsp, struct.pack("<Q", UPDATE_END - 1))
    uc.mem_write(rsp + 0x28, struct.pack("<Q", input_buffer >> 18))
    uc.reg_write(UC_X86_REG_RCX, len(extension))  # Outer shifts byte Length right by 1.
    uc.reg_write(UC_X86_REG_RDX, UPDATE_SELECTOR)
    uc.reg_write(UC_X86_REG_R8, state)
    uc.reg_write(UC_X86_REG_R9, input_buffer & 0x3FFFF)
    try:
        uc.emu_start(UPDATE, UPDATE_END - 1, count=1000000)
    except UcError as exc:
        raise RuntimeError(
            f"update {exc}; rip={uc.reg_read(UC_X86_REG_RIP):#x} "
            f"r8={uc.reg_read(UC_X86_REG_R8):#x} rsp={uc.reg_read(UC_X86_REG_RSP):#x} "
            f"rax={uc.reg_read(UC_X86_REG_RAX):#x} r12={uc.reg_read(UC_X86_REG_R12):#x}"
        ) from exc
    assert uc.reg_read(UC_X86_REG_RIP) == UPDATE_END - 1

    uc.reg_write(UC_X86_REG_RSP, rsp)
    uc.mem_write(rsp, struct.pack("<Q", FINAL_END - 1))
    uc.reg_write(UC_X86_REG_RCX, digest_out)
    uc.reg_write(UC_X86_REG_RDX, FINAL_SELECTOR)
    uc.reg_write(UC_X86_REG_R8, state)
    uc.emu_start(FINAL, FINAL_END - 1, count=1000000)
    assert uc.reg_read(UC_X86_REG_RIP) == FINAL_END - 1
    return bytes(uc.mem_read(digest_out, 20))


def main() -> None:
    raw = DRIVER.read_bytes()
    digest = hashlib.sha256(raw).hexdigest().upper()
    assert digest == EXPECTED_SHA256
    pe = pefile.PE(data=raw)
    image = mapped_image(pe)

    default_address = resolve(raw, pe, 0x319B60, 0xBFAECEA1B60720E1)
    initial_address = resolve(raw, pe, 0x319B68, 0xD9D4A9D6CFCA7608)
    assert default_address == BASE + 0x2E1B9C
    assert initial_address == BASE + 0x313184
    default = pe.get_data(default_address - BASE, 20)
    initial = pe.get_data(initial_address - BASE, 20)
    assert default == hashlib.sha1(b"").digest()
    assert initial.hex() == "0123456789abcdeffedcba9876543210f0e1d2c3"
    assert resolve(raw, pe, 0x314ED8, 0x677F5E3BA1B1374D) == UPDATE
    assert resolve(raw, pe, 0x314EE0, 0x89D4774240ABD9A0) == FINAL

    rows = []
    for extension in EXTENSIONS:
        encoded = extension.encode("utf-16le")
        expected = hashlib.sha1(encoded).digest()
        actual = default if not extension else sha1_native(image, initial, extension)
        assert actual == expected, (extension, actual.hex(), expected.hex())
        rows.append({"extension": extension, "sha1_utf16le": actual.hex(),
                     "method": "default_empty_digest" if not extension else "native_update_final"})
        print(f"PASS {extension or '(empty)'}: {actual.hex()}")

    case_rows = []
    for extension in ("BMP", "Bmp", "ExE", "EXE", "TXT", "é", "€"):
        actual = sha1_native(image, initial, extension)
        comparison = extension.lower() if extension.isascii() else extension
        expected = hashlib.sha1(comparison.encode("utf-16le")).digest()
        assert actual == expected, (extension, actual.hex(), expected.hex())
        case_rows.append({"extension": extension, "hashed_as": comparison,
                          "sha1_utf16le": actual.hex()})
        print(f"PASS case {extension!r} hashed as {comparison!r}")

    report = {
        "driver_sha256": digest,
        "update": f"0x{UPDATE:X}",
        "final": f"0x{FINAL:X}",
        "initial_state_address": f"0x{initial_address:X}",
        "default_empty_digest_address": f"0x{default_address:X}",
        "outer_second_argument": f"0x{OUTER_SECOND:X}",
        "update_selector": f"0x{UPDATE_SELECTOR:X}",
        "final_selector": f"0x{FINAL_SELECTOR:X}",
        "ascii_case_behavior": "ASCII uppercase is folded to lowercase before SHA-1; tested non-ASCII remains exact",
        "passed": len(rows) + len(case_rows),
        "failed": 0,
        "results": rows,
        "case_results": case_rows,
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"[+] {len(rows) + len(case_rows)}/{len(rows) + len(case_rows)} PASS; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
