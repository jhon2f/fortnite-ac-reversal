#!/usr/bin/env python3
"""Trace handler 230's read of the stack-resident DOS-device string selector."""

from __future__ import annotations

import json
import struct
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from unicorn import UC_HOOK_MEM_READ
from unicorn.x86_const import UC_X86_REG_RIP

from replay_driverentry_states import HandlerReplayer, STACK_BASE

ROOT = Path(__file__).resolve().parent.parent
STATE_PATH = ROOT / "extract" / "driverentry_stack229_state.bin"
STACK_PATH = Path(str(STATE_PATH) + ".stack.bin")
OUTPUT_PATH = ROOT / "extract" / "driverentry_handler230_selector_read.json"
ENTRY = 0x141B3533F
FINAL_JMP = 0x141B36D6F
SELECTOR = 0x7FFFFA32
EXPECTED_READ = 0x141B354A8
EXPECTED_NEXT = 0x14043164D


def main() -> int:
    state = STATE_PATH.read_bytes()
    stack = STACK_PATH.read_bytes()
    string_address = struct.unpack_from("<Q", state, 0x88)[0]
    string_offset = string_address - STACK_BASE
    end = string_offset
    while end + 1 < len(stack) and stack[end : end + 2] != b"\x00\x00":
        end += 2
    text = stack[string_offset:end].decode("utf-16le")
    if text != r"\DosDevices\EasyAntiCheat_EOS":
        raise ValueError(f"unexpected DOS-device buffer {text!r}")
    selector_index = (SELECTOR - string_address) // 2
    if selector_index != 9 or text[selector_index] != "e":
        raise ValueError("selector does not identify the expected UTF-16 code unit")

    replayer = HandlerReplayer(ENTRY, FINAL_JMP)
    reads: list[dict[str, object]] = []

    def on_read(uc, _access, address, size, _value, _user_data) -> None:
        if address <= SELECTOR < address + size:
            reads.append(
                {
                    "rip": uc.reg_read(UC_X86_REG_RIP),
                    "address": address,
                    "size": size,
                }
            )

    replayer.uc.hook_add(UC_HOOK_MEM_READ, on_read)
    result = replayer.run(state, stack=stack)
    if result["error"] is not None or result["next"] != EXPECTED_NEXT:
        raise ValueError(f"unexpected replay result {result}")
    if len(reads) != 1 or reads[0]["rip"] != EXPECTED_READ:
        raise ValueError(f"unexpected selector reads {reads}")
    if reads[0]["address"] != SELECTOR or reads[0]["size"] != 2:
        raise ValueError(f"selector was not read as one UTF-16 code unit: {reads}")

    raw = (ROOT / "EasyAntiCheat_EOS.sys").read_bytes()
    pe = pefile.PE(data=raw, fast_load=True)
    try:
        offset = pe.get_offset_from_rva(EXPECTED_READ - pe.OPTIONAL_HEADER.ImageBase)
        md = Cs(CS_ARCH_X86, CS_MODE_64)
        instruction = next(md.disasm(raw[offset : offset + 16], EXPECTED_READ))
        disassembly = f"{instruction.mnemonic} {instruction.op_str}"
    finally:
        pe.close()
    if disassembly != "movzx ebx, word ptr [rax + rcx]":
        raise ValueError(f"unexpected selector instruction {disassembly}")

    report = {
        "entry": f"0x{ENTRY:X}",
        "next": f"0x{result['next']:X}",
        "context_pointer_offset": "0x88",
        "string_address": f"0x{string_address:X}",
        "string_utf16": text,
        "selector_address": f"0x{SELECTOR:X}",
        "selector_character_index": selector_index,
        "selector_character": text[selector_index],
        "read": {
            "rip": f"0x{EXPECTED_READ:X}",
            "address": f"0x{reads[0]['address']:X}",
            "size": reads[0]["size"],
            "disassembly": disassembly,
        },
        "scope": "Synthetic VMPLift capture; this is not a live driver-memory claim.",
    }
    OUTPUT_PATH.write_text(json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    print(
        f"PASS read=0x{EXPECTED_READ:X} selector=0x{SELECTOR:X} "
        f"utf16_index={selector_index} next=0x{result['next']:X}"
    )
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
