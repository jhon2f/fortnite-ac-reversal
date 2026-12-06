#!/usr/bin/env python3
"""Disassemble every function-validated EAC signature hit and resolve calls."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import CS_OP_IMM, CS_OP_MEM, X86_REG_RIP

from map_signature_symbols import DRIVER, KERNEL, verify_masked_hit, resolve

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    report = json.loads((ROOT / "extract" / "signature_symbol_map.json").read_text())
    driver = DRIVER.read_bytes()
    pe = pefile.PE(str(KERNEL))
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    call_cache: dict[int, str] = {}
    output_rows = []

    for row in report["rows"]:
        rva = row["rva"]
        size = row["size"]
        verify_masked_hit(driver, pe, row["subpattern"], row["file_offset"], rva,
                          row["section"], size)
        data = pe.get_data(rva, size + 16)
        instructions = []
        covered = 0
        for insn in md.disasm(data, pe.OPTIONAL_HEADER.ImageBase + rva):
            instruction_rva = insn.address - pe.OPTIONAL_HEADER.ImageBase

            def resolve_target(target_rva: int) -> dict[str, object]:
                if target_rva not in call_cache:
                    try:
                        call_cache[target_rva] = resolve(target_rva)[0]
                    except (RuntimeError, subprocess.CalledProcessError):
                        call_cache[target_rva] = ""
                return {"rva": target_rva, "symbol": call_cache[target_rva] or None}

            call_target = None
            if insn.mnemonic == "call" and insn.operands and insn.operands[0].type == CS_OP_IMM:
                call_target = resolve_target(insn.operands[0].imm - pe.OPTIONAL_HEADER.ImageBase)
            memory_targets = []
            for operand in insn.operands:
                if operand.type == CS_OP_MEM and operand.mem.base == X86_REG_RIP:
                    target_rva = instruction_rva + insn.size + operand.mem.disp
                    memory_targets.append(resolve_target(target_rva))
            instructions.append({
                "rva": instruction_rva,
                "bytes": insn.bytes.hex(),
                "text": f"{insn.mnemonic} {insn.op_str}".strip(),
                "call_target": call_target,
                "memory_targets": memory_targets,
            })
            covered += insn.size
            if covered >= size:
                break
        assert covered >= size and instructions
        output_rows.append({**row, "instructions": instructions})

    (ROOT / "extract" / "signature_hit_disassembly.json").write_text(
        json.dumps({"rows": output_rows}, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# EAC Signature DB — Validated Hit Disassembly",
        "",
        "Each listing starts at the PE-converted RVA whose bytes passed the DB",
        "pattern/mask check. Direct call targets use the same matched public PDB.",
        "Wildcard bytes can make call destinations build-specific. These are static",
        "code locations, not proof of execution or a detection trigger.",
        "",
    ]
    for row in output_rows:
        lines += [
            f"## Subpattern {row['subpattern']} — `{row['symbol']}+0x{row['offset_in_symbol']:X}`",
            "",
            f"File offset `0x{row['file_offset']:X}`; RVA `0x{row['rva']:X}`; section `{row['section']}`.",
            "",
            "```asm",
        ]
        for insn in row["instructions"]:
            suffix = ""
            target = insn["call_target"]
            if target and target["symbol"]:
                suffix = f"  ; -> {target['symbol']} (RVA 0x{target['rva']:X})"
            for memory_target in insn["memory_targets"]:
                if memory_target["symbol"]:
                    suffix += f"  ; [RIP] -> {memory_target['symbol']} (RVA 0x{memory_target['rva']:X})"
            lines.append(f"0x{insn['rva']:X}: {insn['text']}{suffix}")
        lines += ["```", ""]
    (ROOT / "DRIVER_SIGNATURE_HIT_DISASM.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] wrote {len(output_rows)} validated listings to DRIVER_SIGNATURE_HIT_DISASM.md")


if __name__ == "__main__":
    main()
