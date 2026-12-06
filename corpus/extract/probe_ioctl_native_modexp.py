#!/usr/bin/env python3
"""Characterize the first resolved IOCTL native arithmetic callee."""
from __future__ import annotations

import hashlib
import json
import random
import struct
from pathlib import Path

import pefile
from unicorn import UC_ARCH_X86, UC_MODE_64, Uc
from unicorn.x86_const import (
    UC_X86_REG_EAX,
    UC_X86_REG_RAX,
    UC_X86_REG_RCX,
    UC_X86_REG_RDX,
    UC_X86_REG_RIP,
    UC_X86_REG_R8,
    UC_X86_REG_R9,
    UC_X86_REG_R10,
    UC_X86_REG_R11,
    UC_X86_REG_RSP,
)

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
OUT = ROOT / "extract" / "ioctl_native_modexp_probe.json"
EXPECTED_SHA256 = "3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B"
BASE = 0x140000000
FUNCTION = BASE + 0x97D8E
RETURN = BASE + 0x97E58
STACK = 0x20000000
SELECTOR = 0xAE8DDEA9D0C44927
MASK64 = (1 << 64) - 1


def eac_hash(value: int) -> int:
    product = value * 0xFF51AFD7ED558CCD & MASK64
    return (((((product >> 32) >> (product >> 60)) ^ product)
             * 0xFF51AFD7ED558CCD & MASK64) ^ value)


def mapped_driver(pe: pefile.PE) -> bytes:
    mapped = bytearray(pe.OPTIONAL_HEADER.SizeOfImage)
    mapped[:len(pe.header)] = pe.header
    for section in pe.sections:
        data = section.get_data()
        mapped[section.VirtualAddress:section.VirtualAddress + len(data)] = data
    return bytes(mapped)


def invoke(image: bytes, base: int, modulus: int) -> int:
    uc = Uc(UC_ARCH_X86, UC_MODE_64)
    uc.mem_map(BASE, (len(image) + 0xFFF) & ~0xFFF)
    uc.mem_write(BASE, image)
    uc.mem_map(STACK, 0x10000)
    uc.reg_write(UC_X86_REG_RSP, STACK + 0x8000)
    uc.mem_write(STACK + 0x8000, struct.pack("<Q", RETURN))
    uc.reg_write(UC_X86_REG_RCX, SELECTOR)
    uc.reg_write(UC_X86_REG_RDX, base)
    uc.reg_write(UC_X86_REG_R8, modulus)
    uc.emu_start(FUNCTION, RETURN, count=1000)
    assert uc.reg_read(UC_X86_REG_RIP) == RETURN
    return uc.reg_read(UC_X86_REG_EAX)


def invoke_wrapper(image: bytes, modulus: int) -> dict[str, int]:
    """Execute the captured zero-input wrapper with a valid synthetic modulus."""
    assert modulus != 0
    uc = Uc(UC_ARCH_X86, UC_MODE_64)
    uc.mem_map(BASE, (len(image) + 0xFFF) & ~0xFFF)
    uc.mem_write(BASE, image)
    uc.mem_write(BASE + 0x32E020, struct.pack("<Q", modulus))
    uc.mem_map(STACK, 0x10000)
    stack = STACK + 0x8000
    uc.reg_write(UC_X86_REG_RSP, stack)
    uc.mem_write(stack, struct.pack("<Q", BASE + 0x150060))
    uc.reg_write(UC_X86_REG_RCX, 0)
    uc.reg_write(UC_X86_REG_RDX, 0)
    uc.reg_write(UC_X86_REG_R8, 0x6E0EF6515C7010D0)
    uc.reg_write(UC_X86_REG_R9, 0)
    uc.emu_start(BASE + 0x14FF6F, BASE + 0x150060, count=100000)
    assert uc.reg_read(UC_X86_REG_RIP) == BASE + 0x150060
    return {
        "rax": uc.reg_read(UC_X86_REG_RAX),
        "rcx": uc.reg_read(UC_X86_REG_RCX),
        "rdx": uc.reg_read(UC_X86_REG_RDX),
        "r8": uc.reg_read(UC_X86_REG_R8),
        "r9": uc.reg_read(UC_X86_REG_R9),
        "r10": uc.reg_read(UC_X86_REG_R10),
        "r11": uc.reg_read(UC_X86_REG_R11),
        "rsp": uc.reg_read(UC_X86_REG_RSP),
    }


def main() -> None:
    raw = DRIVER.read_bytes()
    digest = hashlib.sha256(raw).hexdigest().upper()
    assert digest == EXPECTED_SHA256
    pe = pefile.PE(data=raw)
    image = mapped_driver(pe)

    key = eac_hash(SELECTOR)
    accumulator = 0xDB7ABDBC84AE8E19 ^ (0x197DE1B2C90CCFD8 * key & MASK64)
    exponent = 0x73C61B8CAC3D3AC9 ^ (0x2C4ED646B8C26ADA * key & MASK64)
    threshold = 0x0FD88EA8A6AD3245 ^ (0x42F63335FF7A1C1F * key & MASK64)
    assert accumulator == 1
    assert exponent == 3
    assert threshold == 2
    assert accumulator & 0xFF == 1  # shift count used by shr rbx, cl

    cases = [(0, 2), (1, 2), (0, 3), (1, 3), (2, 3),
             (2, 5), (3, 5), (4, 5), (42, 0x100000000),
             (0xFFFFFFFE, 0xFFFFFFFF), (0xFFFFFFFFFFFFFFC4, 0xFFFFFFFFFFFFFFC5)]
    rng = random.Random(0x22E047)
    for _ in range(20):
        modulus = rng.getrandbits(64) | (1 << 63) | 1
        base = rng.getrandbits(64) % modulus
        cases.append((base, modulus))

    results = []
    for base, modulus in cases:
        actual = invoke(image, base, modulus)
        expected = pow(base, 3, modulus) & 0xFFFFFFFF
        assert actual == expected, (hex(base), hex(modulus), hex(actual), hex(expected))
        results.append({
            "base": f"0x{base:X}",
            "modulus": f"0x{modulus:X}",
            "actual": f"0x{actual:X}",
            "expected": f"0x{expected:X}",
        })
        print(f"PASS base={base:#x} modulus={modulus:#x} result={actual:#x}")

    expected_wrapper = {
        "rax": 0,
        "rcx": 0x0F43D820,
        "rdx": 0,
        "r8": 0,
        "r9": 0,
        "r10": 0,
        "r11": 0x28ABEC110AC498E5,
        "rsp": STACK + 0x8000,
    }
    wrapper_results = []
    for modulus in (1, 2, 3, 5, 0xFFFFFFFF, 0xFFFFFFFFFFFFFFC5):
        actual = invoke_wrapper(image, modulus)
        assert actual == expected_wrapper, (hex(modulus), actual)
        wrapper_results.append({
            "modulus": f"0x{modulus:X}",
            "terminal": {name: f"0x{value:X}" for name, value in actual.items()},
        })
        print(f"PASS wrapper zero-input terminal state, modulus={modulus:#x}")

    report = {
        "driver_sha256": digest,
        "function": f"0x{FUNCTION:X}",
        "selector": f"0x{SELECTOR:X}",
        "derived": {
            "key": f"0x{key:X}",
            "accumulator": accumulator,
            "exponent": exponent,
            "shift": accumulator & 0xFF,
            "loop_threshold": threshold,
        },
        "formula": "(base^3 mod modulus) & 0xFFFFFFFF",
        "scope": "native helper characterization with synthetic nonzero moduli; not live bridge completion",
        "wrapper": {
            "function": f"0x{BASE + 0x14FF6F:X}",
            "input": "RCX=RDX=R9=0; R8=0x6E0EF6515C7010D0",
            "expected_terminal": {name: f"0x{value:X}" for name, value in expected_wrapper.items()},
            "cases": wrapper_results,
        },
        "passed": len(results) + len(wrapper_results),
        "failed": 0,
        "results": results,
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"[+] {len(results) + len(wrapper_results)}/{len(cases) + len(wrapper_results)} PASS; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
