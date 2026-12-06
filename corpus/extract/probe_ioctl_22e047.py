#!/usr/bin/env python3
"""Execute the native 0x22E047 parser body on controlled synthetic PE images."""
from __future__ import annotations

import hashlib
import json
import struct
from pathlib import Path

import pefile
from unicorn import UC_ARCH_X86, UC_MODE_64, Uc
from unicorn.x86_const import (
    UC_X86_REG_EAX,
    UC_X86_REG_R14,
    UC_X86_REG_RAX,
    UC_X86_REG_RDI,
    UC_X86_REG_RIP,
    UC_X86_REG_RSI,
    UC_X86_REG_R15,
    UC_X86_REG_RSP,
)

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
OUT = ROOT / "extract" / "ioctl_22e047_probe.json"
EXPECTED_SHA256 = "3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B"
DRIVER_BASE = 0x140000000
PARSER = DRIVER_BASE + 0xCC729
RETURN = DRIVER_BASE + 0xCC7DC
IMAGE = 0x10000000
IMAGE_SIZE = 0x2000
STACK = 0x20000000
STACK_SIZE = 0x10000
OUT_ADDR = 0x30000000
SENTINEL = 0x1122334455667788
NORMAL_KEY = 0x0C47394295C18059
MASK64 = (1 << 64) - 1


def p64(value: int) -> bytes:
    return struct.pack("<Q", value & MASK64)


def section_name(name: bytes) -> int:
    assert len(name) <= 8
    return int.from_bytes(name.ljust(8, b"\0"), "little")


def make_image(sections: list[tuple[bytes, int, int]], *, mz: bool = True,
               pe_magic: bool = True) -> bytes:
    image = bytearray(IMAGE_SIZE)
    image[0:2] = b"MZ" if mz else b"NZ"
    struct.pack_into("<i", image, 0x3C, 0x80)
    nt = 0x80
    image[nt:nt + 4] = b"PE\0\0" if pe_magic else b"PX\0\0"
    struct.pack_into("<H", image, nt + 6, len(sections))
    struct.pack_into("<H", image, nt + 0x14, 0xF0)
    table = nt + 0x18 + 0xF0
    for index, (name, virtual_address, virtual_size) in enumerate(sections):
        offset = table + index * 0x28
        image[offset:offset + 8] = name[:8].ljust(8, b"\0")
        struct.pack_into("<I", image, offset + 8, virtual_size)
        struct.pack_into("<I", image, offset + 0xC, virtual_address)
    return bytes(image)


def run_parser(driver: bytes, pe: pefile.PE, image: bytes, target_name: int,
               fifth_argument: int = 0, key: int = NORMAL_KEY) -> dict[str, object]:
    uc = Uc(UC_ARCH_X86, UC_MODE_64)
    mapped = bytearray(pe.OPTIONAL_HEADER.SizeOfImage)
    mapped[:len(pe.header)] = pe.header
    for section in pe.sections:
        start = section.VirtualAddress
        data = section.get_data()
        mapped[start:start + len(data)] = data
    uc.mem_map(DRIVER_BASE, (len(mapped) + 0xFFF) & ~0xFFF)
    uc.mem_write(DRIVER_BASE, bytes(mapped))
    uc.mem_map(IMAGE, IMAGE_SIZE)
    uc.mem_write(IMAGE, image)
    uc.mem_map(STACK, STACK_SIZE)
    uc.mem_map(OUT_ADDR, 0x1000)
    uc.mem_write(OUT_ADDR, p64(SENTINEL) + p64(SENTINEL))

    rsp = STACK + 0x8000
    uc.reg_write(UC_X86_REG_RSP, rsp)
    uc.reg_write(UC_X86_REG_RAX, IMAGE)
    uc.reg_write(UC_X86_REG_R14, key)
    uc.reg_write(UC_X86_REG_RDI, target_name)
    uc.reg_write(UC_X86_REG_R15, OUT_ADDR)
    uc.reg_write(UC_X86_REG_RSI, OUT_ADDR + 8)
    uc.mem_write(rsp + 0x70, p64(fifth_argument))
    uc.mem_write(rsp + 0x48, p64(RETURN))
    uc.emu_start(PARSER, RETURN, count=10000)
    assert uc.reg_read(UC_X86_REG_RIP) == RETURN
    section_address, section_size = struct.unpack(
        "<QQ", bytes(uc.mem_read(OUT_ADDR, 16)))
    return {
        "return": uc.reg_read(UC_X86_REG_EAX),
        "section_address": section_address,
        "section_size": section_size,
    }


def main() -> None:
    driver = DRIVER.read_bytes()
    digest = hashlib.sha256(driver).hexdigest().upper()
    assert digest == EXPECTED_SHA256
    pe = pefile.PE(data=driver)

    low = NORMAL_KEY & 0xFFFFFFFF
    mz_check = (((low * 0xFFFF881E) & 0xFFFF) ^ 0x5A4D) == 0x823
    pe_check = ((((low * 0x6D5B7E48) & 0xFFFFFFFF) ^ 0x4550)
                == 0xE03AA258)
    section_bias = (0xE28247FAEC0E70C5 ^
                    ((0x37AC167273118425 * NORMAL_KEY) & MASK64)) == 0x18
    loop_decrement = (0xBCE4EA7E0CE91F15 ^
                      ((0x3FDC6476BE39D534 * NORMAL_KEY) & MASK64)) == 1
    success = (low * -0x6F) & 0xFFFFFFFF
    success = (success & 0xFFFFFF00) | ((success & 0xFF) ^ 0x68)
    assert all((mz_check, pe_check, section_bias, loop_decrement))
    assert success == 0x11195901

    text = section_name(b".text")
    zero = section_name(b".zero")
    empty = section_name(b".empty")
    ordinary = make_image([
        (b".zero", 0, 0x100),
        (b".empty", 0x2000, 0),
        (b".text", 0x1000, 0x1234),
    ])
    duplicate = make_image([
        (b".text", 0x1000, 0x111),
        (b".text", 0x3000, 0x222),
    ])
    bit = 1 << 25
    split_name = section_name(b".tev")
    split_image = make_image([(b".tev", 0x4000, 0x5678)])
    assert split_name & bit
    cases = [
        ("match_after_zero_field_skips", ordinary, text, 0, NORMAL_KEY,
         True, IMAGE + 0x1000, 0x1234),
        ("first_duplicate_wins", duplicate, text, 0, NORMAL_KEY,
         True, IMAGE + 0x1000, 0x111),
        ("fifth_argument_supplies_name_bit25", split_image, split_name & ~bit, 1,
         NORMAL_KEY, True, IMAGE + 0x4000, 0x5678),
        ("wrong_name", ordinary, section_name(b".data"), 0, NORMAL_KEY,
         False, SENTINEL, SENTINEL),
        ("prefix_does_not_match", ordinary, section_name(b".tex"), 0,
         NORMAL_KEY, False, SENTINEL, SENTINEL),
        ("zero_virtual_address_is_not_a_match", ordinary, zero, 0, NORMAL_KEY,
         False, SENTINEL, SENTINEL),
        ("zero_virtual_size_is_not_a_match", ordinary, empty, 0, NORMAL_KEY,
         False, SENTINEL, SENTINEL),
        ("bad_dos_magic", make_image([(b".text", 0x1000, 0x1234)], mz=False),
         text, 0, NORMAL_KEY, False, SENTINEL, SENTINEL),
        ("bad_nt_signature", make_image([(b".text", 0x1000, 0x1234)], pe_magic=False),
         text, 0, NORMAL_KEY, False, SENTINEL, SENTINEL),
        ("zero_sections", make_image([]), text, 0, NORMAL_KEY,
         False, SENTINEL, SENTINEL),
        ("wrong_key_rejects_genuine_headers", ordinary, text, 0, 0,
         False, SENTINEL, SENTINEL),
    ]
    results = []
    for name, image, target, fifth, key, matched, address, size in cases:
        actual = run_parser(driver, pe, image, target, fifth, key)
        expected_return = success if matched else 0
        assert actual["return"] == expected_return, (name, actual)
        assert actual["section_address"] == address, (name, actual)
        assert actual["section_size"] == size, (name, actual)
        results.append({"name": name, "match": matched, **actual})
        print(f"PASS {name}: return={actual['return']:#x}")

    resolver_global = struct.unpack_from(
        "<Q", driver, pe.get_offset_from_rva(0x315038))[0]
    resolver_target = (resolver_global -
                       NORMAL_KEY * 0xAADCD184541EF810) & MASK64
    image_end = DRIVER_BASE + pe.OPTIONAL_HEADER.SizeOfImage
    resolver_in_image = DRIVER_BASE <= resolver_target < image_end
    assert not resolver_in_image

    report = {
        "driver_sha256": digest,
        "scope": "native parser body 0x1400CC729..0x1400CC7DC; indirect resolver excluded",
        "normal_key": f"0x{NORMAL_KEY:016X}",
        "success_return": f"0x{success:08X}",
        "algebra": {
            "mz_check": mz_check,
            "pe_check": pe_check,
            "section_bias_is_0x18": section_bias,
            "loop_decrement_is_1": loop_decrement,
        },
        "offline_resolver_probe": {
            "global_rva": "0x315038",
            "global_value": f"0x{resolver_global:016X}",
            "target_with_normal_key": f"0x{resolver_target:016X}",
            "target_in_driver_image": resolver_in_image,
            "conclusion": "offline global plus normal-layout key does not resolve the call",
        },
        "passed": len(results),
        "failed": 0,
        "results": results,
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"[+] {len(results)}/{len(cases)} PASS; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
