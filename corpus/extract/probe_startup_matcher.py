#!/usr/bin/env python3
"""Execute the current native Startup parent-component matcher on controlled paths."""
from __future__ import annotations

import hashlib
import json
import struct
from pathlib import Path

import pefile
from unicorn import UC_ARCH_X86, UC_HOOK_CODE, UC_MODE_64, Uc, UcError
from unicorn.x86_const import (
    UC_X86_REG_EAX,
    UC_X86_REG_RAX,
    UC_X86_REG_R10,
    UC_X86_REG_RCX,
    UC_X86_REG_RDX,
    UC_X86_REG_RIP,
    UC_X86_REG_R8,
    UC_X86_REG_RSP,
)

from probe_flt_name_policy_chain import OUTER_SECOND
from probe_flt_native_deny import eac_hash
from probe_name_policy_sha1 import mapped_image

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
OUT = ROOT / "extract" / "startup_matcher_current.json"
EXPECTED_SHA256 = "3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B"
BASE = 0x140000000
START = BASE + 0xAB945
END = BASE + 0xABA85
MEMORY = 0x600000000000
STACK = 0x20000000
MASK64 = (1 << 64) - 1
NEEDLE = "\\Microsoft\\Windows\\Start Menu\\Programs\\Startup"


def selector_and_target(raw: bytes, pe: pefile.PE) -> tuple[int, int, int]:
    outer_key = 0xD30CB2405AF28BC7
    selector = (OUTER_SECOND ^ 0x81954B23D051C88E ^
                (outer_key * 0x3455BFCF3EE90825 & MASK64))
    key = eac_hash(selector)
    global_value = struct.unpack_from("<Q", raw, pe.get_offset_from_rva(0x314EA0))[0]
    target = (global_value - key * 0xBB42316400EAABEA) & MASK64
    return selector, key, target


def run_matcher(image: bytes, selector: int, parent: str | None, *,
                empty_length: bool = False, null_buffer: bool = False) -> int:
    parent_info = MEMORY + 0x1000
    parent_buffer = 0x5000
    needle_buffer = MEMORY + 0x6000
    encoded = (parent or "").encode("utf-16le")
    uc = Uc(UC_ARCH_X86, UC_MODE_64)
    uc.mem_map(BASE, (len(image) + 0xFFF) & ~0xFFF)
    uc.mem_write(BASE, image)
    uc.mem_map(MEMORY, 0x20000)
    uc.mem_map(STACK, 0x10000)
    uc.mem_map(parent_buffer, 0x1000)
    if parent is not None and not null_buffer:
        uc.mem_write(parent_buffer, encoded + b"\0\0")
    buffer = 0 if null_buffer or parent is None else parent_buffer
    length = 0 if empty_length or parent is None else len(encoded)
    maximum = 0 if null_buffer or parent is None else length + 2
    bytes_view = bytearray(16)
    struct.pack_into("<HHQ", bytes_view, 0, length, maximum, buffer)
    uc.mem_write(parent_info, bytes(bytes_view))
    uc.mem_write(needle_buffer, NEEDLE.encode("utf-16le") + b"\0\0")
    rsp = STACK + 0x8000
    uc.reg_write(UC_X86_REG_RSP, rsp)
    uc.mem_write(rsp, struct.pack("<Q", END - 1))
    uc.reg_write(UC_X86_REG_RCX, selector)
    uc.reg_write(UC_X86_REG_RDX, parent_info)
    uc.reg_write(UC_X86_REG_R8, needle_buffer)
    trace = {"count": 0}

    def trace_search(engine, address, _size, _user):
        if (BASE + 0xAB945 <= address <= BASE + 0xABA85 or
                address in (BASE + 0x672D0, BASE + 0x672E7, BASE + 0x672F2)):
            if trace["count"] < 60:
                print(f"TRACE {address:#x} rax={engine.reg_read(UC_X86_REG_RAX):#x} "
                      f"rdx={engine.reg_read(UC_X86_REG_RDX):#x} r10={engine.reg_read(UC_X86_REG_R10):#x} "
                      f"rcx={engine.reg_read(UC_X86_REG_RCX):#x} "
                      f"parent_bytes={bytes(engine.mem_read(parent_info, 16)).hex()}")
                trace["count"] += 1

    uc.hook_add(UC_HOOK_CODE, trace_search)
    try:
        uc.emu_start(START, END - 1, count=1000000)
    except UcError as exc:
        raise RuntimeError(
            f"matcher {exc}; rip={uc.reg_read(UC_X86_REG_RIP):#x} "
            f"rax={uc.reg_read(UC_X86_REG_RAX):#x} r10={uc.reg_read(UC_X86_REG_R10):#x}"
        ) from exc
    assert uc.reg_read(UC_X86_REG_RIP) == END - 1
    return uc.reg_read(UC_X86_REG_EAX)


def main() -> None:
    raw = DRIVER.read_bytes()
    digest = hashlib.sha256(raw).hexdigest().upper()
    assert digest == EXPECTED_SHA256
    pe = pefile.PE(data=raw)
    image = mapped_image(pe)
    selector, key, target = selector_and_target(raw, pe)
    assert selector == 0x5ECEA728115D551B
    assert key == 0x5359E5F195E1B44F
    assert target == BASE + 0x6725D
    assert ((key & 0xFFFFFFFF) * -0x44 & 0xFF) ^ 5 == 1
    assert ((key & 0xFFFFFFFF) * -0x7B & 0xFF) ^ 0xA == 1
    assert (((key & 0xFFFFFFFF) * 0x594E & 0xFFFF) ^ 0x674E) == 0x5C

    cases = [
        ("exact_nul_terminated", NEEDLE, {}, 1),
        ("ascii_mixed_case", "\\mIcRoSoFt\\WiNdOwS\\sTaRt MeNu\\PrOgRaMs\\StArTuP", {}, 1),
        ("followed_by_backslash_and_file", NEEDLE + "\\payload.exe", {}, 1),
        ("followed_by_backslash_only", NEEDLE + "\\", {}, 1),
        ("followed_by_letter", NEEDLE + "X", {}, 0),
        ("followed_by_forward_slash", NEEDLE + "/payload.exe", {}, 0),
        ("prefix_only", NEEDLE[:-1], {}, 0),
        ("unrelated_path", "\\Windows\\System32", {}, 0),
        ("zero_length", NEEDLE, {"empty_length": True}, 0),
        ("null_buffer", NEEDLE, {"null_buffer": True}, 0),
        ("null_parent", None, {}, 0),
    ]
    rows = []
    for name, parent, kwargs, expected in cases:
        actual = run_matcher(image, selector, parent, **kwargs)
        assert actual == expected, (name, actual, expected)
        rows.append({"name": name, "parent": parent, "options": kwargs,
                     "return": actual, "expected": expected})
        print(f"PASS {name}: {actual}")

    report = {
        "driver_sha256": digest,
        "matcher": f"0x{START:X}",
        "selector": f"0x{selector:X}",
        "selector_key": f"0x{key:X}",
        "substring_helper": f"0x{target:X}",
        "needle": NEEDLE,
        "verified_semantics": "ASCII case-insensitive component match; following code unit must be NUL or backslash",
        "passed": len(rows),
        "failed": 0,
        "results": rows,
    }
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"[+] {len(rows)}/{len(rows)} PASS; wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
