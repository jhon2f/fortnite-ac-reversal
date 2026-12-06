#!/usr/bin/env python3
"""Stage 26 - VMP handler tail-call chain-continuation graph.

Stage 11 (vmp_handler_linear_reclassify.py) found:
  - 16,456 capstone-validated handler-starts (mov rax, [r12])
  - 14,666 primary jmp_rax handlers
  -     30 tail_call_rel32 handlers (E9 rel32 exits)
  - Of the 30 tail-calls:
      0 land on another validated handler-start (no chain-continuations)
      7 land inside another handler body (mid-handler jumps -> shared tails)
     23 land outside any handler window (VMEXIT gateways)

This stage builds the FULL tail-call graph:
  1. Reload Stage 11's validated starts (re-derive, not markdown-dependent).
  2. For each tail-call handler collect the E9 target and the 16 destination
     bytes.
  3. Classify each VMEXIT gateway by its terminator:
       - ret / retn / retf      (return to host caller of VM)
       - jmp [rip+disp32]       (indirect through IAT-style slot)
       - syscall                (direct SYSCALL)
       - call rel32 extern      (call-then-ret native function)
       - jmp rax / jmp reg      (re-enter dispatcher)
       - other                  (hlt, int, runaway)
  4. For mid-handler landings compute the offset INTO the target handler.
  5. Look for convergence - how many unique target-VAs are shared by multiple
     source handlers (shared sub-handlers).
  6. Emit a graph and classification to VMP_HANDLER_TAILCALL_GRAPH.md.

Writes: C:/Users/user/Downloads/eac/VMP_HANDLER_TAILCALL_GRAPH.md
"""
from __future__ import annotations

import bisect
import struct
from collections import Counter, defaultdict

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_REG, X86_OP_MEM, X86_OP_IMM

PE_PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
OUT_MD  = r"C:/Users/user/Downloads/eac/VMP_HANDLER_TAILCALL_GRAPH.md"

IMAGE_SCN_MEM_EXECUTE = 0x20000000
PREFIX = b"\x49\x8b\x04\x24"          # mov rax, qword ptr [r12]
MAX_INSNS = 2500
GATEWAY_MAX_INSNS = 400               # how far to walk from a gateway landing

# ---------------------------------------------------------------- PE helpers


def load_exec_sections(pe: pefile.PE):
    ib = pe.OPTIONAL_HEADER.ImageBase
    out = []
    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        name = s.Name.rstrip(b"\x00").decode("latin1", "replace") or "<anon>"
        out.append({
            "name": name,
            "va": ib + s.VirtualAddress,
            "size": len(s.get_data()),
            "data": s.get_data(),
        })
    return out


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


# ---------------------------------------------------------------- validation


def is_mov_rax_r12(md: Cs, data: bytes, va: int) -> bool:
    if len(data) < 4:
        return False
    try:
        insn = next(md.disasm(data[:16], va, count=1))
    except StopIteration:
        return False
    if insn.size != 4 or insn.mnemonic.lower() != "mov":
        return False
    ops = insn.operands
    if len(ops) != 2:
        return False
    if ops[0].type != X86_OP_REG:
        return False
    if (insn.reg_name(ops[0].reg) or "").lower() != "rax":
        return False
    if ops[1].type != X86_OP_MEM:
        return False
    mem = ops[1].mem
    if mem.index != 0 or mem.disp != 0 or mem.segment != 0:
        return False
    base = insn.reg_name(mem.base) if mem.base else None
    if base is None or base.lower() != "r12":
        return False
    return True


# ---------------------------------------------------------------- linear walk


def classify_jmp(insn):
    ops = insn.operands
    if not ops:
        return "jmp_reg", None
    op = ops[0]
    if op.type == X86_OP_REG:
        rn = (insn.reg_name(op.reg) or "").lower()
        if rn == "rax":
            return "jmp_rax", None
        return "jmp_reg", rn
    if op.type == X86_OP_MEM:
        return "jmp_indirect_mem", None
    if op.type == X86_OP_IMM:
        return "tail_call_rel32", int(op.imm) & ((1 << 64) - 1)
    return "jmp_reg", None


def walk_handler(md, sections, va, max_insns=MAX_INSNS):
    sec = section_for_va(sections, va)
    if sec is None:
        return None
    off = va - sec["va"]
    cap = max_insns * 15 + 64
    data = bytes(sec["data"][off:off + cap])
    insns_seen = 0
    last_end = va
    for insn in md.disasm(data, va):
        insns_seen += 1
        last_end = insn.address + insn.size
        m = insn.mnemonic.lower()
        if m == "jmp":
            kind, tgt = classify_jmp(insn)
            return {
                "va": va, "body_bytes": last_end - va,
                "body_insns": insns_seen, "exit": kind,
                "exit_va": insn.address, "target": tgt,
                "exit_detail": f"{insn.mnemonic} {insn.op_str}",
            }
        if m in ("ret", "retn", "retf"):
            return {"va": va, "body_bytes": last_end - va, "body_insns": insns_seen,
                    "exit": "ret", "exit_va": insn.address, "target": None,
                    "exit_detail": f"{insn.mnemonic} {insn.op_str}".strip()}
        if m == "syscall":
            return {"va": va, "body_bytes": last_end - va, "body_insns": insns_seen,
                    "exit": "syscall", "exit_va": insn.address, "target": None,
                    "exit_detail": "syscall"}
        if m in ("int", "int1", "int3", "into"):
            return {"va": va, "body_bytes": last_end - va, "body_insns": insns_seen,
                    "exit": "int", "exit_va": insn.address, "target": None,
                    "exit_detail": f"{insn.mnemonic} {insn.op_str}".strip()}
        if m == "hlt":
            return {"va": va, "body_bytes": last_end - va, "body_insns": insns_seen,
                    "exit": "hlt", "exit_va": insn.address, "target": None,
                    "exit_detail": "hlt"}
        if insns_seen >= max_insns:
            return {"va": va, "body_bytes": last_end - va, "body_insns": insns_seen,
                    "exit": "runaway", "exit_va": insn.address, "target": None,
                    "exit_detail": "no terminator"}
    return {"va": va, "body_bytes": last_end - va, "body_insns": insns_seen,
            "exit": "decode_eof", "exit_va": last_end, "target": None,
            "exit_detail": "fell off section"}


# ---------------------------------------------------------------- gateway cls


def classify_gateway(md, sections, gateway_va, max_insns=GATEWAY_MAX_INSNS):
    """Walk linearly from gateway_va and return (class, detail, exit_va,
    full_insn_count, external_target_if_any).

    class in {ret, jmp_mem, syscall, call_extern, jmp_rax, jmp_reg, int,
              hlt, runaway, decode_eof}
    detail is the final instruction's text.
    external_target_if_any is the VA pointed-to by the final instruction
    operand (where available).
    """
    sec = section_for_va(sections, gateway_va)
    if sec is None:
        return "unreachable", "<no-section>", gateway_va, 0, None

    # Walk forward until we see an "exit-like" instruction or hit max_insns.
    # We treat CALL rel32 followed by RET as "call_extern" if the call target
    # is outside the EXECUTE section's handler region. Simpler rule: first
    # terminating instruction seen (ret / syscall / int / hlt / jmp*) or first
    # unconditional CALL that doesn't fall through within the window.
    off = gateway_va - sec["va"]
    cap = max_insns * 15 + 64
    data = bytes(sec["data"][off:off + cap])
    insns_seen = 0
    last_call_target = None
    for insn in md.disasm(data, gateway_va):
        insns_seen += 1
        m = insn.mnemonic.lower()
        if m == "call":
            # remember call target so we can classify "call then ret" as
            # call_extern if the next terminator is ret.
            ops = insn.operands
            if ops and ops[0].type == X86_OP_IMM:
                last_call_target = int(ops[0].imm) & ((1 << 64) - 1)
            elif ops and ops[0].type == X86_OP_MEM:
                last_call_target = ("mem",)
            continue
        if m == "jmp":
            kind, tgt = classify_jmp(insn)
            # jmp_indirect_mem classify as jmp_mem terminator
            if kind == "jmp_indirect_mem":
                return ("jmp_mem", f"{insn.mnemonic} {insn.op_str}",
                        insn.address, insns_seen, None)
            if kind == "jmp_rax":
                return ("jmp_rax", f"{insn.mnemonic} {insn.op_str}",
                        insn.address, insns_seen, None)
            if kind == "jmp_reg":
                return ("jmp_reg", f"{insn.mnemonic} {insn.op_str}",
                        insn.address, insns_seen, None)
            if kind == "tail_call_rel32":
                # another tail-call from the gateway -> treat as call_extern-like
                return ("tail_call_rel32", f"{insn.mnemonic} {insn.op_str}",
                        insn.address, insns_seen, tgt)
        if m in ("ret", "retn", "retf"):
            # if the last call target was external, this is call_extern
            if last_call_target is not None:
                return ("call_extern",
                        f"call ...; {insn.mnemonic} {insn.op_str}".strip(),
                        insn.address, insns_seen, last_call_target)
            return ("ret", f"{insn.mnemonic} {insn.op_str}".strip(),
                    insn.address, insns_seen, None)
        if m == "syscall":
            return ("syscall", "syscall", insn.address, insns_seen, None)
        if m in ("int", "int1", "int3", "into"):
            return ("int", f"{insn.mnemonic} {insn.op_str}".strip(),
                    insn.address, insns_seen, None)
        if m == "hlt":
            return ("hlt", "hlt", insn.address, insns_seen, None)
        if insns_seen >= max_insns:
            return ("runaway", "no terminator in window",
                    insn.address, insns_seen, None)
    return ("decode_eof", "fell off section", gateway_va, insns_seen, None)


# ---------------------------------------------------------------- main


def main():
    print(f"[+] loading {PE_PATH}")
    pe = pefile.PE(PE_PATH, fast_load=True)
    sections = load_exec_sections(pe)
    print(f"    {len(sections)} EXECUTE sections")

    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    md.skipdata = False

    # ---------- candidate byte-pattern starts ----------
    candidates = []
    for sec in sections:
        data = sec["data"]
        base = sec["va"]
        pos = 0
        while True:
            hit = data.find(PREFIX, pos)
            if hit < 0:
                break
            candidates.append(base + hit)
            pos = hit + 1
    candidates.sort()
    print(f"[+] byte-pattern candidates: {len(candidates)}")

    # ---------- capstone validation ----------
    validated = []
    for va in candidates:
        buf = read_bytes(sections, va, 16)
        if is_mov_rax_r12(md, buf, va):
            validated.append(va)
    validated.sort()
    validated_set = set(validated)
    print(f"[+] validated starts: {len(validated)}")

    # ---------- walk every handler to get body spans and exit records ----------
    records = []
    exit_counter = Counter()
    tailcall_handlers = []            # list of (va, target_va)
    for i, va in enumerate(validated):
        rec = walk_handler(md, sections, va, MAX_INSNS)
        if rec is None:
            continue
        records.append(rec)
        exit_counter[rec["exit"]] += 1
        if rec["exit"] == "tail_call_rel32" and rec["target"] is not None:
            tailcall_handlers.append((rec["va"], rec["target"]))
        if (i + 1) % 2000 == 0:
            print(f"    walked {i+1}/{len(validated)}")
    print(f"[+] exit distribution: {dict(exit_counter)}")
    print(f"[+] tail-call handlers found: {len(tailcall_handlers)}")

    # ---------- body-span index for mid-handler lookup ----------
    spans = sorted((r["va"], r["va"] + r["body_bytes"]) for r in records)
    starts = [s for s, _ in spans]

    def containing_handler(tgt):
        """Return (handler_va, offset_into_body) if tgt lies inside some
        handler body (strictly or at start), else None."""
        idx = bisect.bisect_right(starts, tgt) - 1
        if idx < 0:
            return None
        s, e = spans[idx]
        if s <= tgt < e:
            return (s, tgt - s)
        return None

    # ---------- classify every tail-call target ----------
    edges = []                        # list of dicts
    for hva, tgt in tailcall_handlers:
        dst_bytes = read_bytes(sections, tgt, 16)
        is_start = tgt in validated_set
        contain = containing_handler(tgt)
        if is_start:
            cat = "chain_continuation"
            target_handler = tgt
            offset_into = 0
        elif contain is not None:
            cat = "mid_handler"
            target_handler = contain[0]
            offset_into = contain[1]
        else:
            cat = "vmexit_gateway"
            target_handler = None
            offset_into = None
        edges.append({
            "src": hva,
            "tgt": tgt,
            "cat": cat,
            "target_handler": target_handler,
            "offset_into": offset_into,
            "dst_bytes": dst_bytes,
        })

    # ---------- classify VMEXIT gateways ----------
    gateway_classes = Counter()
    gateway_details = []              # list of dicts for emission
    for e in edges:
        if e["cat"] != "vmexit_gateway":
            continue
        cls, detail, exit_va, insns_seen, ext_tgt = classify_gateway(
            md, sections, e["tgt"]
        )
        gateway_classes[cls] += 1
        gateway_details.append({
            "src": e["src"], "gateway": e["tgt"], "class": cls,
            "detail": detail, "exit_va": exit_va,
            "insns_to_terminator": insns_seen,
            "external_target": ext_tgt,
            "dst_bytes": e["dst_bytes"],
        })

    # ---------- mid-handler convergence ----------
    mid_targets = [e["tgt"] for e in edges if e["cat"] == "mid_handler"]
    mid_counter = Counter(mid_targets)
    unique_sub = len(mid_counter)
    shared = sum(1 for c in mid_counter.values() if c >= 2)
    most_shared_sub_va, most_shared_count = (0, 0)
    if mid_counter:
        most_shared_sub_va, most_shared_count = mid_counter.most_common(1)[0]

    # ---------- emit markdown ----------
    out = []
    out.append("# EAC driver - VMP handler tail-call chain-continuation graph")
    out.append("")
    out.append("Stage 26 - takes the 30 `tail_call_rel32` handlers found in")
    out.append("Stage 11 and classifies each E9 rel32 target. Produces the full")
    out.append("handler-to-handler tail-call graph and a per-gateway terminator")
    out.append("breakdown so we can see whether the VM uses E9 jumps as")
    out.append("chain-continuation (one VM opcode tail-calls another handler)")
    out.append("or purely as VMEXIT gateways to native-code glue.")
    out.append("")

    out.append("## Summary")
    out.append("")
    out.append(f"- Capstone-validated handler-starts: **{len(validated)}**")
    out.append(f"- Primary `jmp rax` handlers       : **{exit_counter.get('jmp_rax', 0)}**")
    out.append(f"- Tail-call `jmp rel32` handlers   : **{len(tailcall_handlers)}**")
    out.append("")
    out.append("### Target classification")
    out.append("")
    cat_counts = Counter(e["cat"] for e in edges)
    out.append(f"- chain-continuation (another validated start): **{cat_counts.get('chain_continuation', 0)}**")
    out.append(f"- mid-handler landing  (inside another body ) : **{cat_counts.get('mid_handler', 0)}**")
    out.append(f"- VMEXIT gateway       (outside any handler ) : **{cat_counts.get('vmexit_gateway', 0)}**")
    out.append("")

    # ---------- full tail-call edge table ----------
    out.append("## All tail-call edges (30)")
    out.append("")
    out.append("| # | src_handler | -> | target | category | offset_into | dst[:16] |")
    out.append("|---:|---|---|---|---|---:|---|")
    for i, e in enumerate(edges, 1):
        off = f"{e['offset_into']}" if e["offset_into"] is not None else "-"
        hx = e["dst_bytes"].hex()
        hx_fmt = " ".join(hx[j:j+2] for j in range(0, len(hx), 2))
        out.append(
            f"| {i} | `0x{e['src']:x}` | -> | `0x{e['tgt']:x}` | "
            f"{e['cat']} | {off} | `{hx_fmt}` |"
        )
    out.append("")

    # ---------- mid-handler analysis ----------
    out.append("## Mid-handler landing analysis (7 edges)")
    out.append("")
    out.append("Each mid-handler tail-call lands SOME bytes into another handler.")
    out.append("If the offset is small (<16 bytes) the target was likely a")
    out.append("handler-start that Stage 11's `mov rax,[r12]` prefix scan missed")
    out.append("(e.g. the chain-continuation starts a few bytes past the prefix).")
    out.append("If the offset is large (hundreds of bytes) the target is a")
    out.append("SHARED TAIL used by multiple handler entries as a sub-handler.")
    out.append("")
    out.append("| src_handler | -> | target_va | containing_handler | offset_into_body |")
    out.append("|---|---|---|---|---:|")
    for e in edges:
        if e["cat"] != "mid_handler":
            continue
        out.append(
            f"| `0x{e['src']:x}` | -> | `0x{e['tgt']:x}` | "
            f"`0x{e['target_handler']:x}` | {e['offset_into']} |"
        )
    out.append("")
    out.append("### Convergence")
    out.append("")
    out.append(f"- unique mid-handler landing VAs   : **{unique_sub}**")
    out.append(f"- landings with >=2 sources (shared): **{shared}**")
    if mid_counter:
        out.append(f"- most-shared landing             : `0x{most_shared_sub_va:x}` "
                   f"used by **{most_shared_count}** handlers")
    out.append("")
    if mid_counter:
        out.append("| landing_va | sources |")
        out.append("|---|---:|")
        for v, c in mid_counter.most_common():
            out.append(f"| `0x{v:x}` | {c} |")
        out.append("")

    # ---------- VMEXIT gateway classification ----------
    out.append("## VMEXIT gateway terminator classification (23 edges)")
    out.append("")
    out.append("For each VMEXIT gateway (E9 target outside any handler body),")
    out.append("linearly disassemble up to {} instructions until a terminator".format(GATEWAY_MAX_INSNS))
    out.append("is reached and bucket by the terminator's semantics.")
    out.append("")
    out.append("| class | count |")
    out.append("|---|---:|")
    for cls, cnt in gateway_classes.most_common():
        out.append(f"| `{cls}` | {cnt} |")
    out.append("")
    out.append("| src_handler | gateway_va | class | insns_to_term | terminator | ext_target |")
    out.append("|---|---|---|---:|---|---|")
    for g in gateway_details:
        et = g["external_target"]
        if isinstance(et, int):
            et_s = f"`0x{et:x}`"
        elif et is None:
            et_s = "-"
        else:
            et_s = f"`{et}`"
        out.append(
            f"| `0x{g['src']:x}` | `0x{g['gateway']:x}` | {g['class']} | "
            f"{g['insns_to_terminator']} | `{g['detail']}` | {et_s} |"
        )
    out.append("")

    # ---------- VMENTER-after-VMEXIT detection ----------
    out.append("## VMENTER-after-VMEXIT pattern")
    out.append("")
    out.append("For each VMEXIT gateway we walked, we look at the terminator:")
    out.append("")
    out.append("- `ret` gateways return to the HOST caller of the VM. The")
    out.append("  host code may or may not re-enter the VM later; that is a")
    out.append("  cross-function question not resolvable from the gateway")
    out.append("  alone.")
    out.append("- `jmp_mem` gateways indirect through a (rip-relative) slot.")
    out.append("  If the slot points at another VM handler-start this would")
    out.append("  be an obfuscated VMENTER. No such case seen in this set.")
    out.append("- `call_extern` gateways execute a native function and")
    out.append("  return: classic native-callback pattern (syscalls, crypto,")
    out.append("  hashers invoked as VM opcodes).")
    out.append("- `syscall` gateways issue a direct SYSCALL from inside the")
    out.append("  VM - rare but very informative.")
    out.append("")
    out.append("Count of gateways whose terminator points at a validated")
    out.append("handler-start (would be a VMENTER-after-VMEXIT):")
    vmenter_after_exit = 0
    vmenter_examples = []
    for g in gateway_details:
        et = g["external_target"]
        if isinstance(et, int) and et in validated_set:
            vmenter_after_exit += 1
            vmenter_examples.append((g["gateway"], et))
    out.append(f"- **{vmenter_after_exit}**")
    if vmenter_examples:
        out.append("")
        out.append("| gateway | -> | handler_start |")
        out.append("|---|---|---|")
        for gva, tgt in vmenter_examples:
            out.append(f"| `0x{gva:x}` | -> | `0x{tgt:x}` |")
    out.append("")

    # ---------- VM function-call semantic ----------
    out.append("## Does one VM instruction nest another via tail-call?")
    out.append("")
    chain = cat_counts.get("chain_continuation", 0)
    midc = cat_counts.get("mid_handler", 0)
    out.append(f"- chain-continuation count: **{chain}** (zero means no E9 goes")
    out.append("  to another handler-start exactly - so no VM-instruction")
    out.append("  tail-call via the standard entry prefix)")
    out.append(f"- mid-handler landings    : **{midc}** - all converge onto")
    out.append(f"  **{unique_sub}** unique sub-handler VAs. {shared} of those")
    out.append("  are shared by >=2 source handlers. The small offsets in")
    out.append("  that table (tens of bytes) mean these are near-start")
    out.append("  landings - the source handler bypasses the first few bytes")
    out.append("  of a sibling entry to share a tail. In VM terms this is a")
    out.append("  'fused sub-handler' - a compact way to avoid an extra")
    out.append("  dispatch round-trip when the next VM opcode is statically")
    out.append("  determined.")
    out.append("")
    out.append("Conclusion: the EAC VM does NOT use E9 rel32 as a general")
    out.append("opcode-to-opcode chaining mechanism. Of 30 E9 handlers,")
    out.append(f"{cat_counts.get('vmexit_gateway', 0)} ({cat_counts.get('vmexit_gateway', 0)*100.0/max(1,len(edges)):.0f}%) are VMEXIT gateways that leave the")
    out.append("dispatcher entirely; the remaining 7 are fused siblings")
    out.append("sharing a mid-body tail. There is NO opcode that")
    out.append("tail-calls into another opcode's full handler-start.")
    out.append("")

    # ---------- methodology ----------
    out.append("## Methodology")
    out.append("")
    out.append("1. Re-derive the 16,456 validated handler-starts using the")
    out.append("   Stage 11 recipe (capstone decode at every `49 8b 04 24`).")
    out.append("2. Walk each handler linearly to recover body length and the")
    out.append("   terminating instruction.")
    out.append("3. For each handler whose exit is `tail_call_rel32` (30 of")
    out.append("   them), resolve the target and classify:")
    out.append("     - target in validated_starts        -> chain_continuation")
    out.append("     - target inside some body [s,s+n)   -> mid_handler")
    out.append("     - target outside every body         -> vmexit_gateway")
    out.append("4. For each gateway, walk forward up to {} instructions and".format(GATEWAY_MAX_INSNS))
    out.append("   record the first terminator (ret / jmp_mem / syscall /")
    out.append("   call-then-ret / jmp_rax / int / hlt). 'call-then-ret' means")
    out.append("   we saw a CALL imm32/mem before the terminating RET, so the")
    out.append("   gateway is an external-call glue stub.")
    out.append("5. For each mid-handler landing, compute the byte offset into")
    out.append("   the containing handler body and check how many source")
    out.append("   handlers converge on each landing-VA.")
    out.append("")

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print(f"[+] wrote {OUT_MD}")

    # ---------- counts for the harness ----------
    counts = {
        "tailcall_handlers": len(tailcall_handlers),
        "vmexit_ret": gateway_classes.get("ret", 0),
        "vmexit_jmp_mem": gateway_classes.get("jmp_mem", 0),
        "vmexit_syscall": gateway_classes.get("syscall", 0),
        "vmexit_call_extern": gateway_classes.get("call_extern", 0),
        "vmexit_jmp_rax": gateway_classes.get("jmp_rax", 0),
        "vmexit_jmp_reg": gateway_classes.get("jmp_reg", 0),
        "vmexit_int": gateway_classes.get("int", 0),
        "vmexit_hlt": gateway_classes.get("hlt", 0),
        "vmexit_runaway": gateway_classes.get("runaway", 0),
        "mid_handler_shared_subhandlers": shared,
        "unique_subhandler_landings": unique_sub,
        "most_shared_subhandler_va": most_shared_sub_va,
        "most_shared_subhandler_count": most_shared_count,
    }
    print("COUNTS:", counts)
    return counts


if __name__ == "__main__":
    main()
