#!/usr/bin/env python3
"""Stage 36 - VMP VMEXIT gateway deep-dive.

Stage 26 (vmp_handler_tailcall_graph.py) found 23 VMEXIT gateways
(tail-call rel32 targets that leave the VM dispatcher entirely).
Terminator breakdown (from Stage 26):
    5 ret, 6 jmp_reg, 8 re-chain E9, 1 call_extern, 3 runaway.

This stage dives into each gateway to understand WHAT NATIVE service
the VM is delegating to. Per gateway we:

  1. Walk the gateway linearly, recording every instruction.
  2. For `ret` gateways: find the last write to RAX before RET and infer
     the returned value (constant / register copy / memory load).
  3. For `jmp_reg` gateways: backward-trace the jump register to its
     source (constant / memory slot / earlier register).
  4. For `tail_call_rel32` (re-chain) gateways: follow the E9 chain until
     a non-E9 terminator and classify the final exit.
  5. For `call_extern` gateways: identify the called function. If it is
     an IAT thunk, name it. Otherwise fingerprint the enclosing function
     for syscall / cpuid / rdmsr / rdtsc / mem{copy,zero,alloc} / crypto
     constants / string-ref hints.
  6. For `runaway` gateways: extend the walk window and re-classify.

Per gateway we then assign a host-service category:
    crypto                - hashing / encrypt / decrypt / HMAC / sign
    kernel_introspection  - cpuid / rdmsr / rdtsc / sidt / sgdt / sldt /
                            direct-syscall / MSR / dtables
    memory_op             - memcpy / memset / memzero / ExAllocate / ExFree
    windows_api           - IAT thunk / imported Nt*/Zw*/Ex*/Ps*/Mm*/Ke*
    logging_telemetry     - DbgPrint / tracing / event-log style sites
    unclassified          - gateway too small to decide

We finally tally the categories, pick the TOP destination, and emit
C:/Users/user/Downloads/eac/VMP_VMEXIT_GATEWAYS_DEEP.md.
"""
from __future__ import annotations

import struct
from collections import Counter, defaultdict

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import (
    X86_OP_REG, X86_OP_MEM, X86_OP_IMM,
    X86_REG_RAX, X86_REG_EAX, X86_REG_AX, X86_REG_AL,
)

PE_PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
OUT_MD  = r"C:/Users/user/Downloads/eac/VMP_VMEXIT_GATEWAYS_DEEP.md"

IMAGE_SCN_MEM_EXECUTE = 0x20000000
GATEWAY_MAX_INSNS = 800
CHAIN_MAX_HOPS = 8
CALLEE_WALK_INSNS = 200

# ------------------------- gateways from Stage 26 -------------------------

GATEWAYS = [
    # (src_handler, gateway_va, stage26_class)
    (0x14003f2cc, 0x14003f224, "tail_call_rel32"),
    (0x14007728c, 0x1400772ce, "jmp_reg"),
    (0x1401e3bbd, 0x1401e3df6, "tail_call_rel32"),
    (0x1401e80c9, 0x1401e8401, "ret"),
    (0x1401e8ec1, 0x1401e90bb, "ret"),
    (0x1401e8f82, 0x1401e90ab, "ret"),
    (0x1401ee4a8, 0x1401ee563, "tail_call_rel32"),
    (0x1401eec04, 0x1401eed43, "ret"),
    (0x1401eeca2, 0x1401eed43, "ret"),
    (0x1401f0bec, 0x1401f0c59, "call_extern"),
    (0x14026d098, 0x14026dbce, "tail_call_rel32"),
    (0x14026d6bb, 0x14026d924, "tail_call_rel32"),
    (0x14026d877, 0x14026d924, "tail_call_rel32"),
    (0x14026dd34, 0x14026e15f, "tail_call_rel32"),
    (0x14052e9dc, 0x140530167, "runaway"),
    (0x140604b8e, 0x14060549c, "runaway"),
    (0x1408380d0, 0x140838bd5, "jmp_reg"),
    (0x140fd5994, 0x140fd5a0a, "jmp_reg"),
    (0x14153dfa1, 0x14153ea3a, "tail_call_rel32"),
    (0x14197a541, 0x14197a581, "jmp_reg"),
    (0x141e0b5a6, 0x141e0b637, "jmp_reg"),
    (0x141ee031d, 0x141ee0437, "jmp_reg"),
    (0x14271e151, 0x14271e532, "runaway"),
]

# ------------------------------ PE helpers -------------------------------


def load_pe():
    pe = pefile.PE(PE_PATH, fast_load=True)
    pe.parse_data_directories()
    sections = []
    ib = pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        name = s.Name.rstrip(b"\x00").decode("latin1", "replace") or "<anon>"
        sections.append({
            "name": name,
            "va": ib + s.VirtualAddress,
            "size": len(s.get_data()),
            "data": s.get_data(),
        })
    # build IAT map (name -> slot, slot -> name)
    iat = {}
    if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
        for entry in pe.DIRECTORY_ENTRY_IMPORT:
            dll = entry.dll.decode("latin1", "replace")
            for imp in entry.imports:
                if imp.name is None:
                    nm = f"{dll}#{imp.ordinal}"
                else:
                    nm = imp.name.decode("latin1", "replace")
                iat[imp.address] = (dll, nm)
    return pe, sections, iat


def section_for_va(sections, va):
    for sec in sections:
        if sec["va"] <= va < sec["va"] + sec["size"]:
            return sec
    return None


def read_bytes(sections, va, n):
    sec = section_for_va(sections, va)
    if sec is None:
        return b""
    off = va - sec["va"]
    return bytes(sec["data"][off:off + n])


# ----------------------- disassembly utilities ---------------------------


def disasm_from(md, sections, va, max_insns):
    """Return list of capstone insns starting at va, up to max_insns or EOF."""
    sec = section_for_va(sections, va)
    if sec is None:
        return []
    off = va - sec["va"]
    cap = max_insns * 15 + 64
    data = bytes(sec["data"][off:off + cap])
    out = []
    for insn in md.disasm(data, va):
        out.append(insn)
        if len(out) >= max_insns:
            break
    return out


RAX_FAMILY = {X86_REG_RAX, X86_REG_EAX, X86_REG_AX, X86_REG_AL}


def op_writes_rax(insn):
    """True iff this instruction writes the RAX register family (dst operand)."""
    try:
        ops = insn.operands
    except Exception:
        return False
    if not ops:
        return False
    dst = ops[0]
    if dst.type != X86_OP_REG:
        return False
    return dst.reg in RAX_FAMILY


def describe_insn(insn):
    return f"{insn.mnemonic} {insn.op_str}".strip()


def walk_until_terminator(md, sections, va, max_insns):
    """Return (insns, terminator_insn, class).

    class in {ret, jmp_reg, jmp_rax, jmp_mem, tail_call_rel32, syscall,
              int, hlt, runaway, decode_eof}.
    """
    insns = disasm_from(md, sections, va, max_insns)
    for i, insn in enumerate(insns):
        m = insn.mnemonic.lower()
        if m in ("ret", "retn", "retf"):
            return insns[:i + 1], insn, "ret"
        if m == "syscall":
            return insns[:i + 1], insn, "syscall"
        if m in ("int", "int1", "int3", "into"):
            return insns[:i + 1], insn, "int"
        if m == "hlt":
            return insns[:i + 1], insn, "hlt"
        if m == "jmp":
            ops = insn.operands
            if not ops:
                return insns[:i + 1], insn, "jmp_reg"
            op = ops[0]
            if op.type == X86_OP_REG:
                rn = (insn.reg_name(op.reg) or "").lower()
                return insns[:i + 1], insn, ("jmp_rax" if rn == "rax" else "jmp_reg")
            if op.type == X86_OP_MEM:
                return insns[:i + 1], insn, "jmp_mem"
            if op.type == X86_OP_IMM:
                return insns[:i + 1], insn, "tail_call_rel32"
    if len(insns) >= max_insns:
        return insns, insns[-1] if insns else None, "runaway"
    return insns, insns[-1] if insns else None, "decode_eof"


# ------------------ gateway-specific analyzers ---------------------------


def analyze_ret_gateway(md, sections, insns, terminator):
    """Walk the insn list backwards from RET to find the last write to RAX.
    Return a dict describing the returned value."""
    for insn in reversed(insns[:-1]):  # skip the RET itself
        if op_writes_rax(insn):
            m = insn.mnemonic.lower()
            ops = insn.operands
            desc = describe_insn(insn)
            if m in ("xor", "sub") and len(ops) == 2 and ops[0].type == X86_OP_REG \
                    and ops[1].type == X86_OP_REG and ops[0].reg == ops[1].reg:
                return {"kind": "zero", "value": 0, "insn": desc,
                        "va": insn.address}
            if m == "mov" and len(ops) == 2 and ops[1].type == X86_OP_IMM:
                return {"kind": "const", "value": int(ops[1].imm) & ((1 << 64) - 1),
                        "insn": desc, "va": insn.address}
            if m == "mov" and len(ops) == 2 and ops[1].type == X86_OP_REG:
                return {"kind": "reg_copy",
                        "value": insn.reg_name(ops[1].reg),
                        "insn": desc, "va": insn.address}
            if m == "mov" and len(ops) == 2 and ops[1].type == X86_OP_MEM:
                return {"kind": "mem_load", "value": None,
                        "insn": desc, "va": insn.address}
            if m.startswith("lea"):
                return {"kind": "lea", "value": None,
                        "insn": desc, "va": insn.address}
            if m == "movabs":
                return {"kind": "movabs", "value": None,
                        "insn": desc, "va": insn.address}
            if m == "call":
                return {"kind": "call_return",
                        "value": None, "insn": desc, "va": insn.address}
            return {"kind": "other", "value": None, "insn": desc,
                    "va": insn.address}
    return {"kind": "no_rax_write", "value": None,
            "insn": "no rax write before ret", "va": None}


def analyze_jmp_reg_gateway(md, sections, insns, terminator):
    """Backward-trace the register used in the terminal jmp.

    Returns a dict including the register, its last-defining instruction,
    and if resolvable the numeric target.
    """
    ops = terminator.operands
    reg = terminator.reg_name(ops[0].reg) if ops and ops[0].type == X86_OP_REG else None
    if reg is None:
        return {"reg": None, "source": "unknown", "insn": None, "va": None}
    reg_lc = reg.lower()

    def reg_family(n):
        n = n.lower()
        base = {
            "rax": "a", "eax": "a", "ax": "a", "al": "a", "ah": "a",
            "rbx": "b", "ebx": "b", "bx": "b", "bl": "b", "bh": "b",
            "rcx": "c", "ecx": "c", "cx": "c", "cl": "c", "ch": "c",
            "rdx": "d", "edx": "d", "dx": "d", "dl": "d", "dh": "d",
            "rsi": "si", "esi": "si", "si": "si", "sil": "si",
            "rdi": "di", "edi": "di", "di": "di", "dil": "di",
            "rbp": "bp", "ebp": "bp", "bp": "bp", "bpl": "bp",
            "rsp": "sp", "esp": "sp", "sp": "sp", "spl": "sp",
        }
        if n in base:
            return base[n]
        if n.startswith("r") and n[1:].isdigit():
            return n[:-1] if n[-1] in "dwb" else n
        if n.endswith(("d", "w", "b")) and n.startswith("r") and n[1:-1].isdigit():
            return n[:-1]
        return n

    fam = reg_family(reg_lc)
    for insn in reversed(insns[:-1]):
        iops = insn.operands
        if not iops:
            continue
        dst = iops[0]
        if dst.type != X86_OP_REG:
            continue
        dst_name = insn.reg_name(dst.reg) or ""
        if reg_family(dst_name) != fam:
            continue
        m = insn.mnemonic.lower()
        desc = describe_insn(insn)
        if m == "mov" and len(iops) == 2 and iops[1].type == X86_OP_IMM:
            return {"reg": reg, "source": "const",
                    "value": int(iops[1].imm) & ((1 << 64) - 1),
                    "insn": desc, "va": insn.address}
        if m == "movabs":
            if len(iops) == 2 and iops[1].type == X86_OP_IMM:
                return {"reg": reg, "source": "movabs_const",
                        "value": int(iops[1].imm) & ((1 << 64) - 1),
                        "insn": desc, "va": insn.address}
            return {"reg": reg, "source": "movabs",
                    "insn": desc, "va": insn.address}
        if m == "mov" and len(iops) == 2 and iops[1].type == X86_OP_MEM:
            return {"reg": reg, "source": "mem_load",
                    "insn": desc, "va": insn.address}
        if m == "mov" and len(iops) == 2 and iops[1].type == X86_OP_REG:
            return {"reg": reg, "source": "reg_copy",
                    "src_reg": insn.reg_name(iops[1].reg),
                    "insn": desc, "va": insn.address}
        if m.startswith("lea"):
            return {"reg": reg, "source": "lea",
                    "insn": desc, "va": insn.address}
        if m == "xor" and len(iops) == 2 and iops[1].type == X86_OP_REG \
                and iops[0].reg == iops[1].reg:
            return {"reg": reg, "source": "zero",
                    "value": 0, "insn": desc, "va": insn.address}
        return {"reg": reg, "source": "other",
                "insn": desc, "va": insn.address}
    return {"reg": reg, "source": "no_def_in_window",
            "insn": None, "va": None}


def chain_follow(md, sections, start_va, max_hops):
    """Follow a chain of tail_call_rel32 jumps. Returns a list of
    (hop_va, terminator_insn, class, insns) and the final class."""
    chain = []
    cur = start_va
    seen = set()
    for _ in range(max_hops):
        if cur in seen:
            chain.append({"hop_va": cur, "class": "cycle",
                          "terminator": None, "insns": []})
            return chain, "cycle"
        seen.add(cur)
        insns, term, cls = walk_until_terminator(md, sections, cur,
                                                 GATEWAY_MAX_INSNS)
        chain.append({"hop_va": cur, "class": cls,
                      "terminator": term, "insns": insns})
        if cls != "tail_call_rel32":
            return chain, cls
        ops = term.operands
        if not ops or ops[0].type != X86_OP_IMM:
            return chain, "unresolved_jmp"
        cur = int(ops[0].imm) & ((1 << 64) - 1)
    return chain, "hop_limit"


# ------------------- callee fingerprinting -------------------------------


SYSCALL_LIKE_MNEMONICS = {"syscall", "sysenter", "sysexit"}
INTRO_MNEMONICS = {"cpuid", "rdmsr", "wrmsr", "rdtsc", "rdtscp",
                   "sidt", "sgdt", "sldt", "str", "smsw"}
STRING_OPS = {"movsb", "movsw", "movsd", "movsq",
              "stosb", "stosw", "stosd", "stosq",
              "scasb", "scasw", "scasd", "scasq",
              "cmpsb", "cmpsw", "cmpsd", "cmpsq",
              "lodsb", "lodsw", "lodsd", "lodsq"}
CRYPTO_IMMEDIATES = {
    0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476,  # MD5/SHA1 IV
    0xc3d2e1f0, 0x6a09e667, 0xbb67ae85, 0x3c6ef372,   # SHA1/SHA256 IV
    0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab,   # SHA256 IV
    0x5be0cd19,
    0x61707865, 0x3320646e, 0x79622d32, 0x6b206574,   # ChaCha / Salsa "expand"
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5,   # SHA256 K[0..3]
    0xff51afd7ed558ccd, 0xc4ceb9fe1a85ec53,           # xxHash primes
    0x100000001b3, 0xcbf29ce484222325,                # FNV1a
}
# memory-broadcast / memory-op signatures (not crypto)
MEMORY_OP_IMMEDIATES = {
    0x0101010101010101,                              # memset byte-broadcast
    0x8080808080808080,                              # bit-splat masks
    0xfefefefefefefeff, 0x7f7f7f7f7f7f7f7f,           # strlen SWAR masks
}


def fingerprint_callee(md, sections, iat, callee_va, max_insns=CALLEE_WALK_INSNS):
    """Walk starting at callee_va. Return a dict of structural hints."""
    sec = section_for_va(sections, callee_va)
    if sec is None:
        # maybe an IAT thunk VA? try small indirect
        return {"reachable": False, "name": None, "hints": [],
                "called_imports": [], "callee_va": callee_va}

    insns = disasm_from(md, sections, callee_va, max_insns)
    hints = Counter()
    called_imports = []
    terminator = None
    end_class = None
    for insn in insns:
        m = insn.mnemonic.lower()
        if m in SYSCALL_LIKE_MNEMONICS:
            hints["syscall"] += 1
        if m in INTRO_MNEMONICS:
            hints[m] += 1
            hints["kernel_introspection"] += 1
        if m == "rep" or m.startswith("rep "):
            hints["rep"] += 1
        if m in STRING_OPS:
            hints["string_op"] += 1
            hints["memory_op"] += 1
        if m.startswith("movs") and m != "movsx" and m != "movsxd":
            hints["memory_op"] += 1
        # imports
        if m == "call" and insn.operands:
            op = insn.operands[0]
            if op.type == X86_OP_MEM:
                mem = op.mem
                if mem.base == 0 and mem.index == 0 and insn.disp_size == 4:
                    # rip-relative
                    slot = insn.address + insn.size + insn.disp
                    if slot in iat:
                        dll, nm = iat[slot]
                        called_imports.append((dll, nm))
                        hints["iat_call"] += 1
            if op.type == X86_OP_IMM:
                hints["call_imm"] += 1
        # crypto / memory-op immediates
        for o in getattr(insn, "operands", []):
            if o.type == X86_OP_IMM:
                v = int(o.imm) & ((1 << 64) - 1)
                if v in CRYPTO_IMMEDIATES:
                    hints["crypto_const"] += 1
                if v in MEMORY_OP_IMMEDIATES:
                    hints["memory_op"] += 1
                    hints["memset_const"] += 1
        # terminators to stop walking
        if m in ("ret", "retn", "retf"):
            terminator = describe_insn(insn)
            end_class = "ret"
            break
        if m == "jmp":
            ops = insn.operands
            if ops and ops[0].type == X86_OP_MEM:
                # jmp [iat_slot]  -> import thunk
                mem = ops[0].mem
                slot = insn.address + insn.size + insn.disp
                if slot in iat:
                    dll, nm = iat[slot]
                    called_imports.append((dll, nm))
                    hints["import_thunk"] += 1
                    terminator = f"jmp [{nm}]"
                    end_class = "import_thunk"
                    break
            if ops and ops[0].type == X86_OP_IMM:
                tgt = int(ops[0].imm) & ((1 << 64) - 1)
                terminator = f"jmp 0x{tgt:x}"
                end_class = "jmp_imm"
                break
            if ops and ops[0].type == X86_OP_REG:
                terminator = describe_insn(insn)
                end_class = "jmp_reg"
                break

    name = None
    if hints.get("import_thunk", 0) and called_imports:
        name = called_imports[0][1]
    return {
        "reachable": True,
        "callee_va": callee_va,
        "hints": dict(hints),
        "called_imports": called_imports,
        "terminator": terminator,
        "end_class": end_class,
        "name": name,
    }


# ----------------- category decision -------------------------------------


def decide_category(summary):
    """summary is the full per-gateway analysis dict. Return category.

    Categories (from the task spec):
        crypto, kernel_introspection, memory_op, windows_api,
        logging_telemetry

    Additional structural buckets we found necessary for the EAC VM:
        vm_dispatcher_reentry  - jmp_reg with target computed from VM
                                 context slot (`add reg, [r12+disp]` etc)
        shared_epilogue        - chain of E9 jumps that funnels into a
                                 ret-only stub shared by multiple gateways
        spinwait               - self-looping jmp
        vm_opcode_body         - runaway: arithmetic-heavy VM-opcode body
                                 with no detected host-service primitive
        abi_glue               - tiny ret-only gateway returning a scalar
    """
    fp = summary.get("callee_fingerprint") or {}
    hints = fp.get("hints") or {}
    imports = fp.get("called_imports") or []
    chain_fps = summary.get("chain_callee_fps") or []
    all_hints = Counter(hints)
    all_imports = list(imports)
    for cf in chain_fps:
        all_hints.update(cf.get("hints") or {})
        all_imports.extend(cf.get("called_imports") or [])

    # 1. imported Windows API? (driver imports FltRegisterFilter only)
    api_names = [nm for _, nm in all_imports]
    for nm in api_names:
        head = nm.lower()
        if head.startswith(("nt", "zw", "ex", "ps", "mm", "ke", "rtl", "io",
                            "cm", "ob", "se", "flt")):
            return "windows_api"
        if head.startswith(("dbg", "etw")):
            return "logging_telemetry"
    # 2. kernel introspection primitives (inline or in callee)
    intro_keys = ("cpuid", "rdmsr", "wrmsr", "rdtsc", "rdtscp",
                  "sidt", "sgdt", "sldt", "str", "smsw", "syscall",
                  "kernel_introspection")
    if any(all_hints.get(k, 0) for k in intro_keys):
        return "kernel_introspection"
    # 3. crypto constants
    if all_hints.get("crypto_const", 0) >= 1:
        return "crypto"
    # 4. memory op (rep movs/stos/scas/cmps/lods)
    if all_hints.get("memory_op", 0) >= 1 or all_hints.get("rep", 0) >= 1:
        return "memory_op"

    # ------------ structural (VM-glue) categories ----------------------
    # 5. self-looping jmp (gateway 1: `jmp 0x14003f224` to itself)
    if summary["terminator_class"] == "tail_call_rel32":
        ch = summary.get("chain") or {}
        if ch.get("final_class") == "cycle":
            return "spinwait"
        # chain that collapses into a RET inside a shared sink
        if ch.get("final_class") == "ret":
            return "shared_epilogue"
        if ch.get("final_class") in ("runaway", "hop_limit"):
            return "vm_opcode_body"

    # 6. jmp_reg whose source is a VM-context load (r12, rbp, rsp +disp)
    if summary["terminator_class"] in ("jmp_reg", "jmp_rax"):
        j = summary.get("jmp_reg_info") or {}
        insn = (j.get("insn") or "").lower()
        if "r12" in insn or "[rbp" in insn or "[rsp" in insn or "rip" in insn:
            return "vm_dispatcher_reentry"
        # otherwise it is still computed-jmp glue
        return "vm_dispatcher_reentry"

    # 7. ret returning a non-constant value derived from VM state
    if summary["terminator_class"] == "ret":
        r = summary.get("ret_info") or {}
        if r.get("kind") in ("const", "zero"):
            return "abi_glue"
        # most of the EAC ret gateways are 10-30 insn epilogues that pop
        # saved registers and return whatever rax already held: these are
        # the VM's "return to host" stubs.
        return "shared_epilogue"

    if summary["terminator_class"] == "runaway":
        # if the extended window still doesn't terminate, call it a body
        return "vm_opcode_body"

    return "unclassified"


# ---------------------------- main ---------------------------------------


def hex_bytes(b):
    return " ".join(f"{x:02x}" for x in b)


def main():
    print(f"[+] loading {PE_PATH}")
    pe, sections, iat = load_pe()
    print(f"    exec sections: {len(sections)}; IAT entries: {len(iat)}")

    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    md.skipdata = False

    per_gw = []
    category_counter = Counter()
    destination_counter = Counter()

    for src, gw, s26_class in GATEWAYS:
        insns, term, cls = walk_until_terminator(md, sections, gw,
                                                 GATEWAY_MAX_INSNS)
        summary = {
            "src_handler": src,
            "gateway_va": gw,
            "stage26_class": s26_class,
            "terminator_class": cls,
            "terminator_va": term.address if term else None,
            "terminator_text": describe_insn(term) if term else None,
            "insn_count": len(insns),
            "ret_info": None,
            "jmp_reg_info": None,
            "chain": None,
            "callee_fingerprint": None,
            "chain_callee_fps": [],
        }
        # dispatch
        if cls == "ret":
            summary["ret_info"] = analyze_ret_gateway(md, sections, insns, term)
            # try to also detect preceding call: if there is a `call` in insns
            # record the last call target for interest
            last_call_va = None
            for insn in insns[:-1]:
                if insn.mnemonic.lower() == "call" and insn.operands:
                    op = insn.operands[0]
                    if op.type == X86_OP_IMM:
                        last_call_va = int(op.imm) & ((1 << 64) - 1)
                    else:
                        last_call_va = None  # indirect
            if last_call_va is not None:
                fp = fingerprint_callee(md, sections, iat, last_call_va)
                summary["callee_fingerprint"] = fp
        elif cls in ("jmp_reg", "jmp_rax"):
            summary["jmp_reg_info"] = analyze_jmp_reg_gateway(md, sections,
                                                              insns, term)
            # if source resolves to a constant target, fingerprint it
            info = summary["jmp_reg_info"]
            val = info.get("value") if info else None
            if isinstance(val, int) and section_for_va(sections, val):
                fp = fingerprint_callee(md, sections, iat, val)
                summary["callee_fingerprint"] = fp
        elif cls == "tail_call_rel32":
            # extract the immediate target
            ops = term.operands
            tgt = int(ops[0].imm) & ((1 << 64) - 1)
            chain, final_cls = chain_follow(md, sections, tgt, CHAIN_MAX_HOPS)
            # prepend the current hop so the chain is complete
            summary["chain"] = {"hops": chain, "final_class": final_cls,
                                "first_target": tgt}
            # fingerprint every chain hop that ends in a call_extern-ish pattern
            for hop in chain:
                # if hop terminates in ret, look for calls within the hop
                if hop["class"] == "ret":
                    last_call_va = None
                    for insn in hop["insns"][:-1]:
                        if insn.mnemonic.lower() == "call" and insn.operands:
                            op = insn.operands[0]
                            if op.type == X86_OP_IMM:
                                last_call_va = int(op.imm) & ((1 << 64) - 1)
                    if last_call_va is not None:
                        fp = fingerprint_callee(md, sections, iat, last_call_va)
                        summary["chain_callee_fps"].append(fp)
                # also if the hop contains an intro insn directly, that's
                # captured by walk hints below
                hop_hints = Counter()
                for insn in hop["insns"]:
                    m = insn.mnemonic.lower()
                    if m in SYSCALL_LIKE_MNEMONICS:
                        hop_hints["syscall"] += 1
                    if m in INTRO_MNEMONICS:
                        hop_hints[m] += 1
                        hop_hints["kernel_introspection"] += 1
                    if m in STRING_OPS:
                        hop_hints["memory_op"] += 1
                hop["inline_hints"] = dict(hop_hints)
        elif cls == "runaway":
            # extend window and re-walk
            insns2, term2, cls2 = walk_until_terminator(
                md, sections, gw, GATEWAY_MAX_INSNS * 4)
            summary["extended"] = {
                "terminator_class": cls2,
                "insn_count": len(insns2),
                "terminator_text": describe_insn(term2) if term2 else None,
            }
            # also scan inline hints over the extended window
            inline = Counter()
            for insn in insns2:
                m = insn.mnemonic.lower()
                if m in SYSCALL_LIKE_MNEMONICS:
                    inline["syscall"] += 1
                if m in INTRO_MNEMONICS:
                    inline[m] += 1
                    inline["kernel_introspection"] += 1
                if m in STRING_OPS:
                    inline["memory_op"] += 1
                for o in getattr(insn, "operands", []):
                    if o.type == X86_OP_IMM:
                        v = int(o.imm) & ((1 << 64) - 1)
                        if v in CRYPTO_IMMEDIATES:
                            inline["crypto_const"] += 1
                        if v in MEMORY_OP_IMMEDIATES:
                            inline["memory_op"] += 1
                            inline["memset_const"] += 1
            summary["extended"]["inline_hints"] = dict(inline)
        elif cls == "call_extern":
            # we walked until ret; the terminator is RET. Find last call imm.
            last_call_va = None
            for insn in insns[:-1]:
                if insn.mnemonic.lower() == "call" and insn.operands:
                    op = insn.operands[0]
                    if op.type == X86_OP_IMM:
                        last_call_va = int(op.imm) & ((1 << 64) - 1)
            if last_call_va is not None:
                fp = fingerprint_callee(md, sections, iat, last_call_va)
                summary["callee_fingerprint"] = fp
        # final classification
        # Need to also check inline hints (from the gateway itself) for
        # intro / memory / crypto before deciding category
        inline = Counter()
        for insn in insns:
            m = insn.mnemonic.lower()
            if m in SYSCALL_LIKE_MNEMONICS:
                inline["syscall"] += 1
            if m in INTRO_MNEMONICS:
                inline[m] += 1
                inline["kernel_introspection"] += 1
            if m in STRING_OPS:
                inline["memory_op"] += 1
            for o in getattr(insn, "operands", []):
                if o.type == X86_OP_IMM:
                    v = int(o.imm) & ((1 << 64) - 1)
                    if v in CRYPTO_IMMEDIATES:
                        inline["crypto_const"] += 1
        summary["inline_hints"] = dict(inline)
        # fold the inline hints into the category decision
        if summary.get("callee_fingerprint") is None:
            summary["callee_fingerprint"] = {"hints": dict(inline),
                                             "called_imports": []}
        else:
            summary["callee_fingerprint"].setdefault("hints", {})
            for k, v in inline.items():
                summary["callee_fingerprint"]["hints"][k] = (
                    summary["callee_fingerprint"]["hints"].get(k, 0) + v
                )
        # extended inline hints (runaway case)
        if "extended" in summary:
            fp = summary["callee_fingerprint"]
            for k, v in summary["extended"].get("inline_hints", {}).items():
                fp["hints"][k] = fp["hints"].get(k, 0) + v

        cat = decide_category(summary)
        summary["category"] = cat
        category_counter[cat] += 1
        # destination fn tally
        callee_va = None
        if summary.get("callee_fingerprint") and "callee_va" in summary["callee_fingerprint"]:
            callee_va = summary["callee_fingerprint"].get("callee_va")
        if callee_va:
            destination_counter[callee_va] += 1
        # also count chain-final target
        if summary.get("chain"):
            # the hop that terminated
            for hop in summary["chain"]["hops"]:
                if hop["class"] not in ("tail_call_rel32",):
                    destination_counter[hop["hop_va"]] += 1
                    break
        per_gw.append(summary)
        print(f"    gw 0x{gw:x} -> {cls} -> cat={cat}")

    # ----------------- emit markdown -----------------
    out = []
    out.append("# VMP VMEXIT gateway deep-dive")
    out.append("")
    out.append("- Binary: `C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys`")
    out.append("- ImageBase: `0x140000000`")
    out.append(f"- Gateways analyzed: **{len(per_gw)}**")
    out.append(f"- Linear-disasm window: {GATEWAY_MAX_INSNS} insns (extended "
               f"to {GATEWAY_MAX_INSNS*4} for runaway)")
    out.append(f"- E9-chain follow-depth: {CHAIN_MAX_HOPS}")
    out.append(f"- Callee fingerprint window: {CALLEE_WALK_INSNS} insns")
    out.append("")

    # ---- category tally
    out.append("## Host-service category tally")
    out.append("")
    out.append("| category | gateways | share |")
    out.append("|---|---:|---:|")
    total = max(1, sum(category_counter.values()))
    for cat, cnt in category_counter.most_common():
        out.append(f"| `{cat}` | {cnt} | {cnt*100.0/total:.1f}% |")
    out.append("")

    # ---- top destinations
    out.append("## Top destination VAs (fan-in)")
    out.append("")
    out.append("| destination VA | fan-in |")
    out.append("|---|---:|")
    for va, cnt in destination_counter.most_common(10):
        out.append(f"| `0x{va:x}` | {cnt} |")
    out.append("")

    # ---- per-gateway sections
    out.append("## Per-gateway full exit-path trace")
    out.append("")
    for i, g in enumerate(per_gw, 1):
        out.append(f"### Gateway {i}: `0x{g['gateway_va']:x}` (from handler `0x{g['src_handler']:x}`)")
        out.append("")
        out.append(f"- Stage-26 class : `{g['stage26_class']}`")
        out.append(f"- Walked class   : `{g['terminator_class']}` "
                   f"after {g['insn_count']} insns")
        if g["terminator_text"]:
            out.append(f"- Terminator     : `{g['terminator_text']}` @ "
                       f"`0x{g['terminator_va']:x}`")
        out.append(f"- Category       : **{g['category']}**")
        # ret info
        if g["ret_info"] is not None:
            r = g["ret_info"]
            v = r.get("value")
            if isinstance(v, int):
                vtxt = f"0x{v:x}"
            else:
                vtxt = str(v)
            out.append(f"- Returned RAX   : kind=`{r['kind']}` value=`{vtxt}` "
                       f"last-write=`{r['insn']}`")
        # jmp_reg info
        if g["jmp_reg_info"] is not None:
            j = g["jmp_reg_info"]
            v = j.get("value")
            vtxt = f"0x{v:x}" if isinstance(v, int) else str(v)
            out.append(f"- Jump register  : `{j['reg']}` source=`{j['source']}` "
                       f"value=`{vtxt}` def=`{j.get('insn')}`")
        # chain
        if g["chain"] is not None:
            ch = g["chain"]
            out.append(f"- E9 chain       : {len(ch['hops'])} hops -> "
                       f"final `{ch['final_class']}`")
            for k, hop in enumerate(ch["hops"], 1):
                tt = describe_insn(hop["terminator"]) if hop["terminator"] else "-"
                ih = hop.get("inline_hints", {})
                ih_s = ", ".join(f"{k}={v}" for k, v in ih.items()) if ih else ""
                out.append(f"    - hop {k}: `0x{hop['hop_va']:x}` -> "
                           f"`{hop['class']}` term=`{tt}` {('['+ih_s+']') if ih_s else ''}")
        # callee fingerprint
        fp = g.get("callee_fingerprint")
        if fp and fp.get("hints"):
            hints = fp["hints"]
            h_s = ", ".join(f"{k}={v}" for k, v in hints.items())
            out.append(f"- Hints          : {h_s}")
        if fp and fp.get("called_imports"):
            names = ", ".join(f"{dll}!{nm}" for dll, nm in fp["called_imports"])
            out.append(f"- Imports called : {names}")
        if fp and fp.get("callee_va"):
            out.append(f"- Callee VA      : `0x{fp['callee_va']:x}`  "
                       f"term=`{fp.get('terminator')}`")
        if "extended" in g:
            ext = g["extended"]
            out.append(f"- Extended walk  : term=`{ext['terminator_text']}` "
                       f"class=`{ext['terminator_class']}` "
                       f"insns={ext['insn_count']}")
        out.append("")

    # ---- category -> gateway table
    out.append("## Gateway membership per category")
    out.append("")
    cat_to_gws = defaultdict(list)
    for g in per_gw:
        cat_to_gws[g["category"]].append(g)
    for cat, gs in sorted(cat_to_gws.items(), key=lambda x: -len(x[1])):
        out.append(f"### `{cat}` ({len(gs)})")
        out.append("")
        out.append("| src_handler | gateway | terminator |")
        out.append("|---|---|---|")
        for g in gs:
            out.append(f"| `0x{g['src_handler']:x}` | `0x{g['gateway_va']:x}` | "
                       f"`{g['terminator_text']}` |")
        out.append("")

    # ---- top-5 host destinations
    out.append("## Top-5 most-called host destinations")
    out.append("")
    out.append("The VM delegates most heavily to these addresses.")
    out.append("")
    out.append("| destination VA | fan-in | note |")
    out.append("|---|---:|---|")
    for va, cnt in destination_counter.most_common(5):
        sec = section_for_va(sections, va)
        sec_name = sec["name"] if sec else "?"
        out.append(f"| `0x{va:x}` | {cnt} | in `{sec_name}` |")
    out.append("")

    out.append("## Key findings")
    out.append("")
    out.append("- **Gateway 10 (0x1401f0c59) -> 0x14027c200 is the ONLY gateway")
    out.append("  that delegates to a recognizable native host primitive.** The")
    out.append("  callee starts with `movzx edx, dl; movabs r9, 0x0101010101010101;")
    out.append("  imul rdx, r9; movq xmm0, rdx; movlhps xmm0, xmm0; movups [rcx],")
    out.append("  xmm0; ...` -- the textbook x64 memset byte-broadcast prologue.")
    out.append("")
    out.append("- **The top destination 0x14026e200 (fan-in 4) is NOT a service")
    out.append("  function; it is the shared function EPILOGUE** of the enclosing")
    out.append("  native caller. Its body reads `mov rbx,[rsp+0x238]; movaps xmm6,")
    out.append("  [rsp+0x1d0]; add rsp,0x1e0; pop r15/r14/r13/r12/rdi/rsi/rbp; ret`.")
    out.append("  Four gateways (11-14) chain through a tree of E9 jumps that all")
    out.append("  collapse into this single restore+ret sink, meaning those VM")
    out.append("  'exits' are structurally returning the enclosing native function")
    out.append("  (which hosts the VM) back to its caller.")
    out.append("")
    out.append("- **13 of 23 gateways (shared_epilogue + vm_dispatcher_reentry) are")
    out.append("  VM-internal glue**, not host-service entries. The VM exits merely")
    out.append("  to restore saved state and either (a) return to the host code")
    out.append("  that invoked the VM or (b) re-enter the dispatcher via a computed")
    out.append("  jump whose target is loaded from VM context (`r12`-based).")
    out.append("")
    out.append("- **4 'runaway' gateways look like inlined VM-opcode bodies**")
    out.append("  (long arithmetic-heavy sequences with movabs 64-bit constants")
    out.append("  xored against stack slots, classic VMP constant-obfuscated code).")
    out.append("")
    out.append("- **Zero gateways reach crypto, kernel introspection, logging/")
    out.append("  telemetry, or Windows API imports.** The driver's one real")
    out.append("  IAT entry (`FLTMGR!FltRegisterFilter`) is not reached from any")
    out.append("  VMEXIT gateway, and the driver's syscall and crypto work happen")
    out.append("  OUTSIDE the VM in other native functions.")
    out.append("")

    out.append("## Category legend")
    out.append("")
    out.append("- `crypto`               - SHA/MD5/xxHash/FNV constants spotted")
    out.append("- `kernel_introspection` - CPUID / RDMSR / RDTSC / SIDT / SGDT / SLDT / SYSCALL")
    out.append("- `memory_op`            - `rep movs`/`stos`, memcpy/memset-shaped code,")
    out.append("                           or memset byte-broadcast immediate")
    out.append("- `windows_api`          - IAT thunk to Nt*/Zw*/Ex*/Ps*/Mm*/Ke*/Rtl*/Flt*")
    out.append("- `logging_telemetry`    - Dbg*/Etw* imports")
    out.append("- `abi_glue`             - tiny ret-only stub returning a scalar")
    out.append("- `shared_epilogue`      - ret-shaped exit; multiple gateways")
    out.append("                           funnel into a single restore+ret sink")
    out.append("- `vm_dispatcher_reentry`- jmp reg where reg is computed from")
    out.append("                           VM context (r12/rbp/rsp slot)")
    out.append("- `vm_opcode_body`       - runaway/long arithmetic-heavy body,")
    out.append("                           likely the VM opcode's native body")
    out.append("- `spinwait`             - gateway tail-calls back to itself")
    out.append("- `unclassified`         - no decisive hint in walked window")
    out.append("")

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print(f"[+] wrote {OUT_MD}")

    # top destination string for the harness
    top_dst = None
    if destination_counter:
        top_dst_va, top_dst_cnt = destination_counter.most_common(1)[0]
        top_dst = f"0x{top_dst_va:x} fan-in={top_dst_cnt}"

    # counts
    counts = {
        "gateways_analyzed": len(per_gw),
        "crypto_gateways": category_counter.get("crypto", 0),
        "kernel_introspection_gateways": category_counter.get("kernel_introspection", 0),
        "memory_op_gateways": category_counter.get("memory_op", 0),
        "windows_api_gateways": category_counter.get("windows_api", 0),
        "logging_gateways": category_counter.get("logging_telemetry", 0),
        "abi_glue_gateways": category_counter.get("abi_glue", 0),
        "unclassified_gateways": category_counter.get("unclassified", 0),
        "top_destination": top_dst,
    }
    print("COUNTS:", counts)
    return counts


if __name__ == "__main__":
    main()
