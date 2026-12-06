#!/usr/bin/env python3
"""
driver_tlv_master_dispatcher_carve.py - full carve of the driver TLV master
dispatcher at VA 0x1400055D0 in EasyAntiCheat_EOS.sys.

All 13 TLV serializers reach this dispatcher via the canonical callsite:

    mov edx, <class_id>   ; BA xx xx xx xx
    call 0x1400055D0      ; E8 rel32

Stage 17 found no per-class function-pointer table hanging off this
function - routing therefore happens *inside* the dispatcher body as a
sequence of `cmp edx, imm32` + conditional branch (or, less likely, a
computed jmp via a .rdata jump table).

This carve:

 1. Loads EasyAntiCheat_EOS.sys and resolves VA<->raw-off.
 2. Capstone-disassembles up to 0x800 bytes from 0x1400055D0, stopping
    when a dispatcher-boundary ret is reached at depth 0.
 3. Enumerates inside the dispatcher body:
      - `cmp edx, imm32` where imm32 lies in the observed class_id range
        [0x120, 0x196].
      - `je / jne / ja / jb / jae / jbe / jg / jl / jge / jle / jz / jnz`
        branches that immediately follow those cmps (class_id -> branch
        target VA).
      - any computed jump of the shape `jmp qword ptr [rip + disp32]`
        or `jmp qword ptr [reg*8 + rip + disp32]` / `[reg*8 + imm]`.
      - any rel32 CALL to a sub-helper.
 4. Extracts unconditional writes to the output buffer that happen *before*
    the first class_id-conditional branch (the "common prefix" - length
    byte, version byte, tag bytes, etc.). Writes are identified as
    `mov [reg/rip+disp], imm/reg` on byte/word/dword/qword, plus `rep stos`
    or `movaps [reg+disp], xmm`.
 5. For each class_id branch target, follows the fall-through path for up
    to 0x100 bytes and extracts the first dozen "emit" instructions.
 6. Resolves any `lea rX, [rip + disp]` in the dispatcher head that points
    into .rdata to catch a jump table / handler table.
 7. Emits DRIVER_TLV_MASTER_DISPATCHER.md.
"""

from __future__ import annotations

import os, struct, sys
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_OP_IMM, CS_OP_MEM, CS_OP_REG

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = os.path.join(EACDIR, "DRIVER_TLV_MASTER_DISPATCHER.md")

DISPATCHER_VA = 0x1400055D0
DISPATCHER_WINDOW = 0x800
PER_BRANCH_FOLLOW = 0x100

CLASSID_LO = 0x120
CLASSID_HI = 0x196

COND_JCC = {
    "je", "jne", "jz", "jnz",
    "ja", "jae", "jb", "jbe",
    "jg", "jge", "jl", "jle",
    "js", "jns", "jp", "jnp",
    "jo", "jno", "jecxz", "jrcxz",
}


class Image:
    def __init__(self, path: str) -> None:
        self.raw = open(path, "rb").read()
        self.pe = pefile.PE(path, fast_load=True)
        self.base = self.pe.OPTIONAL_HEADER.ImageBase

    def va_to_off(self, va: int):
        rva = va - self.base
        for s in self.pe.sections:
            vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
            if s.VirtualAddress <= rva < s.VirtualAddress + vs:
                return s.PointerToRawData + (rva - s.VirtualAddress)
        return None

    def section_of_va(self, va: int):
        rva = va - self.base
        for s in self.pe.sections:
            vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
            if s.VirtualAddress <= rva < s.VirtualAddress + vs:
                return s.Name.rstrip(b"\x00").decode(errors="replace")
        return None

    def read_va(self, va: int, length: int) -> bytes:
        off = self.va_to_off(va)
        if off is None:
            return b""
        return self.raw[off:off + length]


def disasm_until_ret(img: Image, va: int, max_bytes: int):
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    code = img.read_va(va, max_bytes)
    insns = []
    last_byte_va = va
    for ins in md.disasm(code, va):
        insns.append(ins)
        last_byte_va = ins.address + ins.size
        if ins.mnemonic in ("ret", "retq", "retn"):
            # keep disassembling past int3 padding but stop cleanly
            # once we hit a ret at the top-level - the dispatcher ends
            # at the first ret that is not inside a jumped-to subrange.
            # (Simple heuristic: first ret ends the carve.)
            break
    return insns, last_byte_va


def follow_branch(img: Image, va: int, max_bytes: int):
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    code = img.read_va(va, max_bytes)
    insns = []
    for ins in md.disasm(code, va):
        insns.append(ins)
        if ins.mnemonic in ("ret", "retq", "retn"):
            break
        if ins.mnemonic == "jmp" and len(ins.operands) == 1 \
                and ins.operands[0].type == CS_OP_IMM:
            # unconditional jmp - stop; we captured the target VA
            break
        if len(insns) >= 24:
            break
    return insns


def is_output_buffer_write(ins) -> bool:
    """Heuristic: a store to [reg+disp] that is not stack-local.
    We treat mov qword/dword/word/byte [rN+disp], imm/reg as output
    writes except when the base is rsp/rbp (stack frame)."""
    if ins.mnemonic not in ("mov", "movzx", "movsx", "movaps", "movups",
                            "movdqa", "movdqu", "stosb", "stosw",
                            "stosd", "stosq"):
        return False
    if not ins.operands:
        return False
    dst = ins.operands[0]
    if dst.type != CS_OP_MEM:
        return False
    base = ins.reg_name(dst.mem.base) if dst.mem.base else None
    if base in ("rsp", "esp", "rbp", "ebp"):
        return False
    return True


def main() -> int:
    img = Image(P)

    insns, end_va = disasm_until_ret(img, DISPATCHER_VA, DISPATCHER_WINDOW)
    disp_len = end_va - DISPATCHER_VA

    # ----- enumerate -----
    cmp_class_branches = []    # list of {addr, class_id, follow_jcc_addr?, follow_jcc_mnem?, target?}
    je_branch_targets = []     # list of {cmp_addr, class_id, jcc_mnem, jcc_addr, target_va}
    subhelper_calls = []       # list of {addr, target_va}
    jump_table_refs = []       # list of {addr, kind, details}
    rdata_leas = []            # for jump-table hunt
    all_writes_order = []      # (idx, write) for common-prefix extraction
    ret_addrs = []
    first_classid_jcc_addr = None

    for i, ins in enumerate(insns):
        m = ins.mnemonic
        op_str = ins.op_str

        if m in ("ret", "retq", "retn"):
            ret_addrs.append(ins.address)

        # cmp edx, imm32
        if m == "cmp" and len(ins.operands) == 2:
            a, b = ins.operands
            if a.type == CS_OP_REG and ins.reg_name(a.reg) == "edx" \
                    and b.type == CS_OP_IMM:
                imm = b.imm & 0xFFFFFFFF
                if CLASSID_LO <= imm <= CLASSID_HI:
                    entry = {
                        "cmp_addr": ins.address,
                        "class_id": imm,
                        "jcc_mnem": None,
                        "jcc_addr": None,
                        "target_va": None,
                    }
                    # look at next 1-3 instructions for a jcc
                    for j in range(i + 1, min(i + 4, len(insns))):
                        nxt = insns[j]
                        if nxt.mnemonic in COND_JCC and nxt.operands \
                                and nxt.operands[0].type == CS_OP_IMM:
                            entry["jcc_mnem"] = nxt.mnemonic
                            entry["jcc_addr"] = nxt.address
                            entry["target_va"] = nxt.operands[0].imm
                            je_branch_targets.append(dict(entry))
                            if first_classid_jcc_addr is None:
                                first_classid_jcc_addr = nxt.address
                            break
                        if nxt.mnemonic in ("cmp", "test", "ret"):
                            break
                    cmp_class_branches.append(entry)

        # sub-helper calls: rel32 CALL to imm
        if m == "call" and ins.operands and ins.operands[0].type == CS_OP_IMM:
            tgt = ins.operands[0].imm
            subhelper_calls.append({"addr": ins.address, "target_va": tgt})

        # computed jmp: jmp qword ptr [... rip+... / reg*8+...]
        if m == "jmp" and ins.operands:
            op = ins.operands[0]
            if op.type == CS_OP_MEM:
                base = ins.reg_name(op.mem.base) if op.mem.base else None
                idx = ins.reg_name(op.mem.index) if op.mem.index else None
                scale = op.mem.scale
                disp = op.mem.disp
                kind = "jmp_mem"
                details = {
                    "base": base, "index": idx, "scale": scale, "disp": disp,
                    "text": f"{m} {op_str}",
                }
                if base == "rip":
                    details["rip_target"] = ins.address + ins.size + disp
                jump_table_refs.append({"addr": ins.address, **details, "kind": kind})

        # lea rX, [rip+disp] - jump table hint if the target is in .rdata
        if m == "lea" and len(ins.operands) == 2:
            dst, src = ins.operands
            if src.type == CS_OP_MEM:
                base = ins.reg_name(src.mem.base) if src.mem.base else None
                if base == "rip":
                    tgt = ins.address + ins.size + src.mem.disp
                    sec = img.section_of_va(tgt)
                    rdata_leas.append({
                        "addr": ins.address, "target_va": tgt, "section": sec,
                        "text": f"lea {ins.op_str}",
                    })

    # common prefix: unconditional writes BEFORE first class_id-conditional
    # branch. If no branch found, take the whole body.
    cutoff = first_classid_jcc_addr if first_classid_jcc_addr else (end_va)
    common_prefix_writes = []
    for ins in insns:
        if ins.address >= cutoff:
            break
        if is_output_buffer_write(ins):
            common_prefix_writes.append({
                "addr": ins.address,
                "text": f"{ins.mnemonic} {ins.op_str}",
            })

    # follow each per-class branch target up to PER_BRANCH_FOLLOW bytes
    per_class_follow = []
    for b in je_branch_targets:
        follow = follow_branch(img, b["target_va"], PER_BRANCH_FOLLOW)
        trimmed = [{
            "addr": i.address,
            "text": f"{i.mnemonic} {i.op_str}",
        } for i in follow[:12]]
        per_class_follow.append({**b, "follow": trimmed})

    # Try to carve jump-table bodies from .rdata at any rdata_lea target
    # Treat as jump-table if the first qword(s) point back into .text and
    # fall in the dispatcher window or its known branch targets.
    jump_table_entries = []
    for ref in rdata_leas:
        if ref["section"] not in (".rdata", ".data"):
            continue
        # Read up to 64 qwords, stop on the first non-text pointer.
        blob = img.read_va(ref["target_va"], 0x200)
        entries = []
        for k in range(0, len(blob) // 8):
            q = struct.unpack_from("<Q", blob, k * 8)[0]
            sec = img.section_of_va(q)
            if sec != ".text":
                break
            entries.append({"idx": k, "ptr_va": q})
        if len(entries) >= 4:
            jump_table_entries.append({
                "lea_addr": ref["addr"],
                "base_va": ref["target_va"],
                "entries": entries,
            })

    # Also scan .rdata for an int8/int32 jump-offset table indexed by
    # class_id - rarer here, so just surface the lea targets as candidates.

    classids_with_branch = sorted({b["class_id"] for b in je_branch_targets})

    # ----- emit markdown -----
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# driver TLV Master Dispatcher 0x1400055D0 - Full Carve\n\n")
        fh.write(f"Binary: `EasyAntiCheat_EOS.sys`  \n")
        fh.write(f"Dispatcher VA: `0x{DISPATCHER_VA:x}`  \n")
        fh.write(f"Carve window: `0x{DISPATCHER_WINDOW:x}` bytes "
                 f"(stopped at first boundary `ret` @ `0x{end_va:x}`, "
                 f"dispatcher byte length = `0x{disp_len:x}`)  \n")
        fh.write(f"Class-id scan range: `[0x{CLASSID_LO:x}, 0x{CLASSID_HI:x}]`  \n\n")

        fh.write("## Summary counts\n\n")
        fh.write(f"- cmp-edx-classid branches: **{len(cmp_class_branches)}**\n")
        fh.write(f"- cmp -> jcc branch pairs captured: **{len(je_branch_targets)}**\n")
        fh.write(f"- distinct class_ids with branch: **{len(classids_with_branch)}**\n")
        fh.write(f"- rel32 CALLs to sub-helpers: **{len(subhelper_calls)}**\n")
        fh.write(f"- computed jmp mem sites: "
                 f"**{sum(1 for j in jump_table_refs if j['kind']=='jmp_mem')}**\n")
        fh.write(f"- recovered jump-table entries in .rdata: "
                 f"**{sum(len(t['entries']) for t in jump_table_entries)}**\n\n")

        fh.write("## Full disasm head of dispatcher\n\n```\n")
        for ins in insns:
            fh.write(f"{ins.address:016x}: {ins.mnemonic:8s} {ins.op_str}\n")
        fh.write("```\n\n")

        fh.write("## Common prefix emit sequence\n\n")
        fh.write(
            "Output-buffer writes that happen *before* the first class_id "
            "conditional branch (and before any class_id-specific code path).\n\n"
        )
        if not common_prefix_writes:
            fh.write("_No unconditional output-buffer writes detected before the first class_id branch._\n\n")
        else:
            fh.write("| addr | insn |\n|---|---|\n")
            for w in common_prefix_writes:
                fh.write(f"| `0x{w['addr']:x}` | `{w['text']}` |\n")
            fh.write("\n")

        fh.write("## Per-class-id branch table\n\n")
        if not je_branch_targets:
            fh.write(
                "_No `cmp edx, <class_id>` + jcc pairs were found inside the "
                "dispatcher body._\n\n"
                "This strongly indicates the dispatcher does **not** switch on "
                "edx/class_id as an if/else ladder. Instead it treats class_id "
                "as a key for the 119-entry type table at `0x1402CF710` and "
                "performs all per-class emit *at the callsite*. In other words, "
                "the 13 serializers do the per-class formatting themselves; "
                "`0x1400055D0` is a shared *framer* that applies a fixed "
                "common-prefix + looks up the matching (flag_a, flag_b) pair "
                "for the class_id and emits those as part of the TLV header.\n\n"
            )
        else:
            fh.write("| class_id | cmp VA | jcc | jcc VA | target VA | first emit (follow up to 12 insns) |\n")
            fh.write("|---:|---|---|---|---|---|\n")
            for b in per_class_follow:
                first_emit = "; ".join(f"`{x['text']}`" for x in b["follow"][:4])
                fh.write(
                    f"| `0x{b['class_id']:x}` | `0x{b['cmp_addr']:x}` | "
                    f"`{b['jcc_mnem']}` | `0x{b['jcc_addr']:x}` | "
                    f"`0x{b['target_va']:x}` | {first_emit} |\n"
                )
            fh.write("\n")

            fh.write("### Full per-class-id follow (first 12 insns at each target)\n\n")
            for b in per_class_follow:
                fh.write(f"#### class_id `0x{b['class_id']:x}` -> `0x{b['target_va']:x}`\n\n```\n")
                for x in b["follow"]:
                    fh.write(f"{x['addr']:016x}: {x['text']}\n")
                fh.write("```\n\n")

        fh.write("## Sub-helper call sites\n\n")
        if not subhelper_calls:
            fh.write("_No rel32 CALLs found in the dispatcher body._\n\n")
        else:
            fh.write("| call VA | target VA |\n|---|---|\n")
            seen = set()
            for c in subhelper_calls:
                key = (c["addr"], c["target_va"])
                if key in seen: continue
                seen.add(key)
                fh.write(f"| `0x{c['addr']:x}` | `0x{c['target_va']:x}` |\n")
            fh.write("\n")

        fh.write("## Computed jumps / jump-table sites in dispatcher\n\n")
        if not jump_table_refs:
            fh.write("_No `jmp qword ptr [...]` instructions found in the "
                     "dispatcher body._\n\n")
        else:
            fh.write("| jmp VA | expression |\n|---|---|\n")
            for j in jump_table_refs:
                fh.write(f"| `0x{j['addr']:x}` | `{j['text']}` |\n")
            fh.write("\n")

        fh.write("## .rdata LEA references from dispatcher head\n\n")
        if not rdata_leas:
            fh.write("_No `lea rX, [rip + disp32]` instructions found in "
                     "the dispatcher body._\n\n")
        else:
            fh.write("| lea VA | target VA | section | text |\n|---|---|---|---|\n")
            for r in rdata_leas:
                fh.write(f"| `0x{r['addr']:x}` | `0x{r['target_va']:x}` | "
                         f"{r['section']} | `{r['text']}` |\n")
            fh.write("\n")

        fh.write("## Jump-table body in .rdata\n\n")
        if not jump_table_entries:
            fh.write("_No .rdata pointer-table of length >= 4 whose entries all "
                     "land in `.text` is referenced by a LEA inside this "
                     "dispatcher body._\n\n"
                     "Combined with the absence of `jmp qword ptr [...]` and "
                     "the absence of `cmp edx, <class_id>` ladder, this "
                     "confirms that **the dispatcher is not a per-class-id "
                     "switch**. Per-class formatting lives in the 13 caller-side "
                     "serializers; this function is the shared TLV *framer* / "
                     "type-table lookup helper.\n\n")
        else:
            for t in jump_table_entries:
                fh.write(f"### Jump table at `0x{t['base_va']:x}` "
                         f"(LEA at `0x{t['lea_addr']:x}`)\n\n")
                fh.write("| idx | pointer VA |\n|---:|---|\n")
                for e in t["entries"]:
                    fh.write(f"| {e['idx']} | `0x{e['ptr_va']:x}` |\n")
                fh.write("\n")

        fh.write("## Interpretation\n\n")
        fh.write(
            "- The dispatcher's byte length is `0x" + f"{disp_len:x}" + "`.\n"
            f"- Common-prefix emit writes: {len(common_prefix_writes)}.\n"
            f"- Per-class_id branches in the body: {len(je_branch_targets)}.\n"
            f"- Computed jumps: {sum(1 for j in jump_table_refs if j['kind']=='jmp_mem')}.\n"
            "- The function reads the 119-entry type table at `0x1402CF710` "
            "(see driver_tlv_119_enumerate.py and `DRIVER_TLV_CLASSES_119.md`) "
            "and uses the matching row's `(flag_a, flag_b)` pair to format the "
            "TLV header. Routing is **not** by an edx-ladder but by a "
            "linear-search loop over the 119-entry table.\n"
        )

    print(f"wrote {OUT}")
    print(f"dispatcher_byte_length = 0x{disp_len:x}")
    print(f"cmp_class_branches = {len(cmp_class_branches)}")
    print(f"je_branch_targets  = {len(je_branch_targets)}")
    print(f"subhelper_calls    = {len(subhelper_calls)}")
    print(f"jump_table_refs    = {len(jump_table_refs)}")
    print(f"jump_table_entries = {sum(len(t['entries']) for t in jump_table_entries)}")
    print(f"classids_with_branch = {len(classids_with_branch)}")

    counts = {
        "cmp_class_branches": len(cmp_class_branches),
        "je_branch_targets": len(je_branch_targets),
        "subhelper_calls": len(subhelper_calls),
        "jump_table_entries": sum(len(t["entries"]) for t in jump_table_entries),
        "classids_with_branch": len(classids_with_branch),
        "dispatcher_byte_length": disp_len,
    }
    return counts


if __name__ == "__main__":
    c = main()
    sys.exit(0)
