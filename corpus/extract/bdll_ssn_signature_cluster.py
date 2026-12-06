"""
Stage 35 - bdll SSN XOR-signature cluster + Nt* candidate labeling.

For each of the 94 XOR-constant signature groups produced in Stage 21,
pick a representative syscall site, Capstone-disassemble 0x40 bytes
backward from the `syscall` instruction, extract the syscall calling-
convention fingerprint (which of r10/rdx/r8/r9 are loaded, how many
stack args, memcpy presence, zeroing patterns), and rank the top-3
likely Nt* APIs.

Emits BDLL_SSN_SIGNATURE_CLUSTERS.md.
"""

from __future__ import annotations

import json
import os
from collections import Counter, OrderedDict
from typing import Dict, List, Tuple

import capstone
import pefile


EAC_DIR = r"C:/Users/user/Downloads/eac"
DLL_PATH = os.path.join(EAC_DIR, "EasyAntiCheat_EOS.dll")
CONSTFOLD_JSON = os.path.join(EAC_DIR, "extract", "bdll_ssn_constfold.json")
RESOLVED_JSON = os.path.join(EAC_DIR, "extract", "bdll_syscalls_resolved.json")
OUT_MD = os.path.join(EAC_DIR, "BDLL_SSN_SIGNATURE_CLUSTERS.md")

BACK_BYTES = 0x40
IB_DEFAULT = 0x180000000

# -- registers that matter for the kernel syscall calling convention -------
# NB: on the user side it's the normal MS x64 ABI (rcx, rdx, r8, r9) and
# the kernel entry sequence is `mov r10, rcx` immediately before `mov eax,
# <ssn>; syscall`. So the "user-side" marker we look for is `mov r10, rcx`
# (or equivalent) which flags that rcx was prepared as the 1st arg.
R10_KIN = {"r10", "r10d", "r10w", "r10b"}
RCX_KIN = {"rcx", "ecx", "cx", "cl"}
RDX_KIN = {"rdx", "edx", "dx", "dl"}
R8_KIN = {"r8", "r8d", "r8w", "r8b"}
R9_KIN = {"r9", "r9d", "r9w", "r9b"}


def load_text_section(pe: pefile.PE) -> Tuple[bytes, int]:
    ib = pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if s.Name.rstrip(b"\x00") == b".text":
            return s.get_data(), ib + s.VirtualAddress
    raise RuntimeError(".text not found")


def disasm_backward(md: capstone.Cs, text_bytes: bytes, text_va: int,
                    syscall_va: int, back: int = BACK_BYTES) -> List:
    """Walk forward from (syscall_va - back) and linearly disassemble.
    Return only the insns preceding (and including) the syscall.
    """
    start_va = syscall_va - back
    off = start_va - text_va
    if off < 0 or off + back + 16 > len(text_bytes):
        return []
    chunk = bytes(text_bytes[off:off + back + 16])
    insns = []
    for insn in md.disasm(chunk, start_va):
        insns.append(insn)
        if insn.address == syscall_va or insn.mnemonic == "syscall":
            break
    # Realign: the backward chunk may start mid-instruction; try a few
    # offsets and keep the alignment that reaches the syscall VA.
    best = None
    for shift in range(8):
        chunk2 = bytes(text_bytes[off + shift:off + back + 16])
        trial = list(md.disasm(chunk2, start_va + shift))
        if any(i.address == syscall_va for i in trial):
            # score: more insns reaching the syscall is better
            score = sum(1 for i in trial if i.address <= syscall_va)
            if best is None or score > best[0]:
                best = (score, trial)
    if best is not None:
        insns = [i for i in best[1] if i.address <= syscall_va]
    return insns


def classify_write(reg: str) -> str | None:
    """Collapse sub-reg writes onto their 64-bit parent."""
    if reg in R10_KIN:
        return "r10"
    if reg in RCX_KIN:
        return "rcx"
    if reg in RDX_KIN:
        return "rdx"
    if reg in R8_KIN:
        return "r8"
    if reg in R9_KIN:
        return "r9"
    return None


def fingerprint(insns: List) -> Dict:
    """Walk the preceding insns and record which kernel-ABI arg registers
    were written, how many stack slots filled, and misc markers.
    """
    regs_written = []  # ordered uniques
    seen = set()
    stack_slots = set()  # e.g. "[rsp+0x20]"
    memcpy = False
    xor_r10 = False
    rip_rel_loads = 0
    zeroing = Counter()

    for insn in insns:
        if insn.mnemonic == "syscall":
            continue
        ops = insn.op_str
        mnem = insn.mnemonic

        # Call to something that looks like memcpy / rep movs
        if mnem in ("rep", "repne", "repe") or " movs" in f" {mnem}":
            memcpy = True
        if mnem == "call":
            # Most VMP syscall gadgets won't contain a call, but sometimes
            # a struct is prepared via a helper
            memcpy = memcpy or ("memcpy" in ops.lower())

        # xor reg, reg -> zeroing idiom
        if mnem == "xor":
            parts = [p.strip() for p in ops.split(",")]
            if len(parts) == 2 and parts[0] == parts[1]:
                parent = classify_write(parts[0])
                if parent:
                    zeroing[parent] += 1
                    if parent == "r10":
                        xor_r10 = True
                    if parent not in seen:
                        seen.add(parent)
                        regs_written.append(parent)

        # mov / lea / xor-with-value target
        if mnem in ("mov", "lea", "movabs", "movzx", "movsx", "movsxd"):
            parts = [p.strip() for p in ops.split(",", 1)]
            if len(parts) == 2:
                dst, src = parts
                # stack slot writes
                if dst.startswith("qword ptr [rsp") or dst.startswith("dword ptr [rsp"):
                    stack_slots.add(dst)
                parent = classify_write(dst)
                if parent and parent not in seen:
                    seen.add(parent)
                    regs_written.append(parent)
                if "rip" in src:
                    rip_rel_loads += 1

        # add/sub/or targeting one of the arg regs count as a write too
        if mnem in ("add", "sub", "or", "and"):
            parts = [p.strip() for p in ops.split(",", 1)]
            if len(parts) == 2:
                parent = classify_write(parts[0])
                if parent and parent not in seen:
                    seen.add(parent)
                    regs_written.append(parent)

    # Normalise: treat rcx as r10 (kernel entry does mov r10, rcx)
    normalized = []
    rcx_seen = False
    r10_seen = False
    for r in regs_written:
        if r == "rcx":
            rcx_seen = True
            if "r10" not in normalized:
                normalized.append("r10")
        elif r == "r10":
            r10_seen = True
            if "r10" not in normalized:
                normalized.append("r10")
        else:
            normalized.append(r)

    arg_order = [r for r in ("r10", "rdx", "r8", "r9") if r in normalized]
    n_reg_args = len(arg_order)
    n_stack = len(stack_slots)

    return {
        "regs_written_order": regs_written,
        "arg_regs_used": arg_order,
        "n_reg_args": n_reg_args,
        "n_stack_args": n_stack,
        "memcpy_like": memcpy,
        "xor_r10_zero": xor_r10,
        "rip_rel_loads": rip_rel_loads,
        "zeroing": dict(zeroing),
        "mov_r10_rcx": rcx_seen and r10_seen,
    }


# --------------------------------------------------------------------------
# Candidate ranking
# --------------------------------------------------------------------------
# Each candidate has: minimum register args, canonical fingerprint hints.
#
# The patterns are intentionally broad -- we rank by a simple heuristic
# "fit" score so every group gets a top-3 even when the fingerprint is
# nearly empty (VMP often strips or reorders the arg prep).

CANDIDATES = [
    # (name, n_reg_args, n_stack_args_hint, notes)
    ("NtClose",                         1, 0, "r10 = handle"),
    ("NtTerminateProcess",              2, 0, "r10 = handle, rdx = exit status"),
    ("NtOpenProcess",                   4, 0, "r10 = &handle, rdx = ACCESS, r8 = &OA, r9 = &CID"),
    ("NtOpenThread",                    4, 0, "r10 = &handle, rdx = ACCESS, r8 = &OA, r9 = &CID"),
    ("NtOpenFile",                      4, 2, "6 args: &handle, access, &OA, &iosb, share, options"),
    ("NtReadVirtualMemory",             4, 1, "r10 = handle, rdx = addr, r8 = buf, r9 = size, [rsp+28h] = bytes_read"),
    ("NtWriteVirtualMemory",            4, 1, "r10 = handle, rdx = addr, r8 = buf, r9 = size, [rsp+28h] = bytes_written"),
    ("NtProtectVirtualMemory",          4, 1, "r10 = handle, rdx = &base, r8 = &size, r9 = new_prot, [rsp+28h] = &old_prot"),
    ("NtAllocateVirtualMemory",         4, 2, "r10 = handle, rdx = &base, r8 = zbits, r9 = &size, +type +prot"),
    ("NtFreeVirtualMemory",             4, 0, "r10 = handle, rdx = &base, r8 = &size, r9 = type"),
    ("NtQueryVirtualMemory",            4, 2, "r10 = handle, rdx = base, r8 = class, r9 = buf, +len +retlen"),
    ("NtMapViewOfSection",              4, 6, "many args; r10 = section_handle, rdx = proc, r8 = &base, r9 = zbits"),
    ("NtUnmapViewOfSection",            2, 0, "r10 = handle, rdx = base"),
    ("NtCreateFile",                    4, 7, "11-arg monster"),
    ("NtQuerySystemInformation",        4, 0, "r10 = class, rdx = buf, r8 = len, r9 = &retlen"),
    ("NtQueryInformationProcess",       4, 1, "r10 = handle, rdx = class, r8 = buf, r9 = len, +retlen"),
    ("NtQueryInformationThread",        4, 1, "r10 = handle, rdx = class, r8 = buf, r9 = len, +retlen"),
    ("NtSetInformationProcess",         4, 0, "r10 = handle, rdx = class, r8 = buf, r9 = len"),
    ("NtSetInformationThread",          4, 0, "r10 = handle, rdx = class, r8 = buf, r9 = len"),
    ("NtQueryObject",                   4, 1, "r10 = handle, rdx = class, r8 = buf, r9 = len, +retlen"),
    ("NtDeviceIoControlFile",           4, 6, "10-arg; handle, event, apc, ctx, iosb, code, inbuf, inlen, outbuf, outlen"),
    ("NtWaitForSingleObject",           3, 0, "r10 = handle, rdx = alert, r8 = &timeout"),
    ("NtDelayExecution",                2, 0, "r10 = alert, rdx = &interval"),
    ("NtContinue",                      2, 0, "r10 = &context, rdx = alert"),
    ("NtGetContextThread",              2, 0, "r10 = thread, rdx = &context"),
    ("NtSetContextThread",              2, 0, "r10 = thread, rdx = &context"),
    ("NtRaiseException",                3, 0, "r10 = &exc, rdx = &context, r8 = firstchance"),
    ("NtResumeThread",                  2, 0, "r10 = handle, rdx = &prevcount"),
    ("NtSuspendThread",                 2, 0, "r10 = handle, rdx = &prevcount"),
]


def score_candidate(cand: Tuple[str, int, int, str], fp: Dict) -> float:
    name, n_reg, n_stack, _ = cand
    s = 0.0
    # Register-arg count fit
    diff_reg = abs(fp["n_reg_args"] - n_reg)
    s += max(0, 4 - diff_reg) * 2.0
    # Stack-arg count fit (soft)
    diff_stk = abs(fp["n_stack_args"] - n_stack)
    s += max(0, 3 - diff_stk) * 0.6
    # Reward if the exact ordered arg-reg prefix matches (r10, rdx, r8, r9)
    expected = ["r10", "rdx", "r8", "r9"][:n_reg]
    if fp["arg_regs_used"][:n_reg] == expected:
        s += 2.0
    # If memcpy-like pattern seen and candidate is a "big struct" one
    if fp["memcpy_like"] and n_stack >= 3:
        s += 1.0
    # mov r10, rcx canonical prep is a strong signal that *any* syscall
    # with >=1 arg is happening - weakly reinforces 1+ arg candidates.
    if fp["mov_r10_rcx"] and n_reg >= 1:
        s += 0.3
    # xor r10,r10 (zero handle) biases toward NtClose-of-NULL (rare) /
    # NtQuerySystemInformation which takes class in rcx (not handle).
    # Treat as light penalty for handle-bearing candidates.
    if fp["xor_r10_zero"] and "handle" in cand[3].lower() and "class" not in cand[3].lower():
        s -= 0.5
    return s


def rank_top3(fp: Dict) -> List[Tuple[str, float]]:
    scored = [(c[0], score_candidate(c, fp)) for c in CANDIDATES]
    scored.sort(key=lambda t: (-t[1], t[0]))
    return scored[:3]


# --------------------------------------------------------------------------

def pick_representative(sites: List[str], text_va: int, text_len: int) -> str | None:
    for s in sites:
        va = int(s, 16)
        off = va - text_va
        if 0 <= off < text_len - BACK_BYTES - 16:
            return s
    return None


def main() -> dict:
    with open(CONSTFOLD_JSON, "r") as f:
        cf = json.load(f)
    with open(RESOLVED_JSON, "r") as f:
        _ = json.load(f)  # loaded for completeness / Stage-21 lineage

    sig_groups: Dict[str, List[str]] = cf["signature_groups"]
    print(f"[+] Loaded {len(sig_groups)} signature groups from constfold")

    pe = pefile.PE(DLL_PATH, fast_load=True)
    text_bytes, text_va = load_text_section(pe)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = False

    results = []
    for sig, sites in sig_groups.items():
        rep = pick_representative(sites, text_va, len(text_bytes))
        if rep is None:
            results.append({
                "signature": sig,
                "site_count": len(sites),
                "representative": None,
                "fingerprint": None,
                "top3": [],
            })
            continue

        rep_va = int(rep, 16)
        insns = disasm_backward(md, text_bytes, text_va, rep_va)
        fp = fingerprint(insns)
        top3 = rank_top3(fp)
        preceding_asm = [f"{i.mnemonic} {i.op_str}".strip() for i in insns
                        if i.mnemonic != "syscall"][-12:]
        results.append({
            "signature": sig,
            "site_count": len(sites),
            "representative": rep,
            "fingerprint": fp,
            "preceding_asm": preceding_asm,
            "top3": top3,
        })

    # -- aggregate stats ---------------------------------------------------
    groups_with_candidates = sum(1 for r in results if r["top3"] and r["top3"][0][1] > 0)
    unique_top = Counter(r["top3"][0][0] for r in results if r["top3"])
    largest_group_sites = max((r["site_count"] for r in results), default=0)
    most_common_top = unique_top.most_common(1)[0][0] if unique_top else "<none>"

    counts = {
        "signature_groups": len(results),
        "groups_with_candidates": groups_with_candidates,
        "unique_top_candidates": len(unique_top),
        "largest_group_sites": largest_group_sites,
    }
    notes = {"most_common_top_candidate": most_common_top}

    # -- emit markdown -----------------------------------------------------
    lines = []
    lines.append("# BDLL SSN XOR-Signature Clusters -> Nt* API Candidates")
    lines.append("")
    lines.append("Stage 35 - For each of the 94 XOR-constant signature groups "
                 "(from Stage 21 constant-folding over the 237 BDLL syscall sites), "
                 "we pick a representative site, Capstone-disassemble "
                 f"`0x{BACK_BYTES:x}` bytes backward from the `syscall` instruction, "
                 "extract the Windows-kernel-ABI calling-convention fingerprint "
                 "(which of r10/rdx/r8/r9 are loaded, stack-arg slot count, "
                 "memcpy/zeroing/RIP-relative-load markers), and rank the top-3 "
                 "most-likely Nt* APIs by a fit score.")
    lines.append("")
    lines.append(f"- Image: `EasyAntiCheat_EOS.dll` (AMD64, VMP, ImageBase `0x{pe.OPTIONAL_HEADER.ImageBase:x}`)")
    lines.append(f"- Signature groups: **{counts['signature_groups']}**")
    lines.append(f"- Groups with a non-zero candidate match: **{counts['groups_with_candidates']}**")
    lines.append(f"- Unique top-candidate APIs: **{counts['unique_top_candidates']}**")
    lines.append(f"- Largest group: **{counts['largest_group_sites']} sites**")
    lines.append(f"- Most common top candidate: **`{most_common_top}`**")
    lines.append("")

    # -- table -------------------------------------------------------------
    lines.append("## Per-Group Table")
    lines.append("")
    lines.append("| # | sites | xor_signature | repr_site | arg_regs | #reg | #stk | memcpy | xor_r10 | top-3 candidates (score) |")
    lines.append("|---:|---:|---|---|---|---:|---:|:---:|:---:|---|")
    for i, r in enumerate(results):
        sig = r["signature"]
        if sig != "<none>" and len(sig) > 40:
            sig_s = sig[:37] + "..."
        else:
            sig_s = sig
        rep = r["representative"] or "-"
        fp = r["fingerprint"]
        if fp is None:
            lines.append(f"| {i} | {r['site_count']} | `{sig_s}` | - | - | - | - | - | - | - |")
            continue
        arg_regs = ",".join(fp["arg_regs_used"]) or "-"
        mem = "Y" if fp["memcpy_like"] else " "
        xr = "Y" if fp["xor_r10_zero"] else " "
        top3_s = " / ".join(f"{n}({s:.1f})" for n, s in r["top3"])
        lines.append(f"| {i} | {r['site_count']} | `{sig_s}` | `{rep}` | `{arg_regs}` | {fp['n_reg_args']} | {fp['n_stack_args']} | {mem} | {xr} | {top3_s} |")

    lines.append("")

    # -- capability summary ------------------------------------------------
    cap = Counter()
    for r in results:
        if r["top3"]:
            cap[r["top3"][0][0]] += 1

    CAPABILITY_MAP = {
        "NtOpenProcess": "process handle acquisition",
        "NtOpenThread": "thread handle acquisition",
        "NtOpenFile": "file open",
        "NtCreateFile": "file create/open",
        "NtReadVirtualMemory": "cross-process memory read",
        "NtWriteVirtualMemory": "cross-process memory write",
        "NtProtectVirtualMemory": "memory permission change (shellcode staging)",
        "NtAllocateVirtualMemory": "memory allocation",
        "NtFreeVirtualMemory": "memory free",
        "NtQueryVirtualMemory": "VAD/region introspection",
        "NtMapViewOfSection": "section mapping (image injection / shared mem)",
        "NtUnmapViewOfSection": "section unmapping",
        "NtClose": "handle close",
        "NtTerminateProcess": "process termination",
        "NtQuerySystemInformation": "system-wide process/module enumeration",
        "NtQueryInformationProcess": "per-process introspection (PEB, debug port, image name)",
        "NtQueryInformationThread": "per-thread introspection",
        "NtSetInformationProcess": "process-token / image-info mutate",
        "NtSetInformationThread": "thread hide-from-debugger / name set",
        "NtQueryObject": "object-name / type introspection",
        "NtDeviceIoControlFile": "driver IOCTL dispatch",
        "NtWaitForSingleObject": "sync wait",
        "NtDelayExecution": "sleep",
        "NtContinue": "context resume",
        "NtGetContextThread": "thread context read (CPU regs, DRs)",
        "NtSetContextThread": "thread context write (CPU regs, DRs)",
        "NtRaiseException": "exception dispatch",
        "NtResumeThread": "thread resume",
        "NtSuspendThread": "thread suspend",
    }

    lines.append("## Capability Summary (by top candidate per group)")
    lines.append("")
    lines.append("| Nt* API | groups | capability |")
    lines.append("|---|---:|---|")
    for api, n in cap.most_common():
        lines.append(f"| `{api}` | {n} | {CAPABILITY_MAP.get(api, '-')} |")
    lines.append("")

    # -- detail blocks for notable groups ---------------------------------
    lines.append("## Representative Disassembly Snippets")
    lines.append("")
    lines.append("Showing the last up-to-12 insns preceding each representative "
                 "`syscall` for the 20 largest groups.")
    lines.append("")
    top_groups = sorted(
        [r for r in results if r["representative"] is not None],
        key=lambda r: -r["site_count"],
    )[:20]
    for r in top_groups:
        lines.append(f"### group `{r['signature']}`  ({r['site_count']} sites)")
        lines.append("")
        lines.append(f"- representative site: `{r['representative']}`")
        fp = r["fingerprint"]
        lines.append(f"- arg regs: `{fp['arg_regs_used']}`  reg#={fp['n_reg_args']}  stk#={fp['n_stack_args']}  mov_r10_rcx={fp['mov_r10_rcx']}  xor_r10={fp['xor_r10_zero']}  rip_loads={fp['rip_rel_loads']}")
        lines.append("- top-3 candidates:")
        for n, s in r["top3"]:
            lines.append(f"  - `{n}`  (score {s:.2f})")
        lines.append("")
        lines.append("```")
        for ln in r["preceding_asm"]:
            lines.append(f"    {ln}")
        lines.append("    syscall")
        lines.append("```")
        lines.append("")

    lines.append("## Caveats")
    lines.append("")
    lines.append("- VMP syscall gadgets routinely interleave junk insns, "
                 "indirect reg->reg movs through scratch regs, and mutate "
                 "the 4-register ABI prep across non-adjacent basic blocks. "
                 "A `0x40`-byte backward window captures the *last* prep "
                 "stanza only; registers set further back than that are "
                 "invisible and inflate the apparent count for "
                 "`NtClose`/`NtTerminateProcess`.")
    lines.append("- The group keyed `<none>` holds 129 sites whose XOR "
                 "constants were either elided by constant folding (pure "
                 "symbolic ops) or hidden behind reg-reg xors. Those sites "
                 "get a representative fingerprint too, but the XOR "
                 "signature itself is not discriminating.")
    lines.append("- Scores are a *fit heuristic*, not a proof. Use the "
                 "top-3 as a shortlist; confirm against the kernel-side "
                 "SSN table once the per-group SSN is recovered (Stage "
                 "36+).")
    lines.append("")

    with open(OUT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"[+] Wrote {OUT_MD}")
    print(f"[+] counts = {counts}")
    print(f"[+] notes  = {notes}")
    return {"counts": counts, "notes": notes, "results": results}


if __name__ == "__main__":
    main()
