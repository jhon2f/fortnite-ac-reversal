#!/usr/bin/env python3
"""Deterministic branch explorer for EAC's VMENTER using Triton.

Replays from VMENTER with a map of forced branch targets. Each run records all
conditional branches; subsequent runs flip selected branches. No random fuzzing.
"""
import json
import sys
import time
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM
from triton import EXCEPTION, Instruction, OPCODE

from devirt_triton import Emulator, PEImage

DRIVER = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"
ENTRY = 0x140433822


class BranchEmulator(Emulator):
    def __init__(self, *args, overrides=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.overrides = overrides or {}
        self.branches = {}
        self.md = Cs(CS_ARCH_X86, CS_MODE_64)
        self.md.detail = True

    def run_explore(self, entry):
        self.set_initial_state(entry)
        steps = 0
        call_depth = 0
        start = time.time()
        halt = "step_limit"
        last = entry
        while steps < self.step_limit:
            rip = int(self.ctx.getConcreteRegisterValue(self._reg("rip")))
            last = rip
            opcode = self._fetch(rip, 16)
            if opcode is None:
                halt = f"unmapped_rip=0x{rip:x}"
                break
            insn = Instruction()
            insn.setOpcode(opcode)
            insn.setAddress(rip)
            try:
                exc = self.ctx.processing(insn)
            except Exception as e:
                halt = f"processing_exception={type(e).__name__}: {e}"
                break
            if exc != EXCEPTION.NO_FAULT:
                halt = f"cpu_fault={exc} ({insn.getDisassembly()} va=0x{rip:x})"
                break

            itype = insn.getType()
            if itype == OPCODE.X86.CALL:
                call_depth += 1
            elif itype in (OPCODE.X86.RET, OPCODE.X86.RETF, OPCODE.X86.RETFQ):
                call_depth -= 1
                if call_depth < 0:
                    halt = "top_level_ret"
                    break
            elif itype == OPCODE.X86.HLT:
                halt = "hlt"
                break

            # Conditional branch? Capstone identifies JCC group.
            cs_insns = list(self.md.disasm(opcode, rip, count=1))
            if cs_insns:
                ci = cs_insns[0]
                if ci.group(2):  # CS_GRP_JUMP
                    mnemonic = ci.mnemonic
                    if mnemonic not in ("jmp", "ljmp") and ci.operands and ci.operands[0].type == X86_OP_IMM:
                        taken = int(self.ctx.getConcreteRegisterValue(self._reg("rip")))
                        fallthrough = rip + ci.size
                        target = ci.operands[0].imm
                        self.branches[rip] = {
                            "mnemonic": mnemonic,
                            "taken": taken,
                            "fallthrough": fallthrough,
                            "target": target,
                        }
                        if rip in self.overrides:
                            forced = self.overrides[rip]
                            self.ctx.setConcreteRegisterValue(self._reg("rip"), forced)

            steps += 1
            if time.time() - start > 60:
                halt = "wall_timeout_60s"
                break
        return {
            "halt_reason": halt,
            "steps": steps,
            "last_va": last,
            "wall_seconds": round(time.time() - start, 3),
            "branches": self.branches,
        }


def main():
    img = PEImage.load(DRIVER)
    emu = BranchEmulator(img, step_limit=10000)
    result = emu.run_explore(ENTRY)
    with open("extract/ioctl_branch_baseline.json", "w") as f:
        json.dump(result, f, indent=2)
    print(f"halt={result['halt_reason']} steps={result['steps']} branches={len(result['branches'])}")
    for addr, b in result["branches"].items():
        print(f"0x{addr:X} {b['mnemonic']} target=0x{b['target']:X} taken=0x{b['taken']:X} fall=0x{b['fallthrough']:X}")


if __name__ == "__main__":
    main()
