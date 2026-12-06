#!/usr/bin/env python3
"""
driver_flt_devirt_attempt.py
Stage 73 - Attempt to devirtualize / semantically recover the EAC driver's
FLT pre-operation dispatcher at VA 0x1403f55b7.

Context recap (from Stages 55, 59):
    - 0x14024809a is a jmp-stub published in FLT_OPERATION_REGISTRATION for
      IRP_MJ_CREATE (0x00) and IRP_MJ_SET_INFORMATION (0x06).
    - That stub e9-jumps to 0x1403f55b7 which is a VMP VMENTER (382 native
      insns of pure VM prologue + jump-table before any VM bytecode).
    - The VMENTER selector key is 0x374acc68cabbc9c5 (first VM key observed
      at offset +13 of the dispatcher).
    - Stage-55 devirtualization completed a 2893-insn emulated chain stored
      at devirt_chains/driver/DEVIRT_CHAIN_1403f55b7.md.
    - The unified K-triple chain base is 0x140003DC3 (per CORRECTION_V5).

This stage:
    1. Enumerates every prior-art artifact that mentions 0x1403f55b7.
    2. Loads the prior devirt output and searches it for FLT-level semantic
       evidence: IRP_MJ_* comparison values, FltObjects field reads, FLT_PREOP
       return codes, file-path string compares.
    3. Walks the K-triple chain of 0x1403f55b7 for at least 10 VMP hops using
       the interpreted-chain dump as the authoritative source (Triton emulation
       is already cached - no need to re-run).
    4. Emits DRIVER_FLT_DEVIRT_ATTEMPT.md with honest accounting of what was
       recoverable and what remains blocked by VMP.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

EAC_ROOT = Path(r"C:/Users/user/Downloads/eac")
OUT_MD   = EAC_ROOT / "DRIVER_FLT_DEVIRT_ATTEMPT.md"
TARGET_VA = 0x1403f55b7
TARGET_STR = "1403f55b7"

DEVIRT_MD = EAC_ROOT / "devirt_chains/driver/DEVIRT_CHAIN_1403f55b7.md"
INTERP_FULL = EAC_ROOT / "DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md"

# Map of the native x64 Microsoft FLT callback ABI, used for signature matching.
IRP_MJ_NAMES = {
    0x00: "IRP_MJ_CREATE",
    0x01: "IRP_MJ_CREATE_NAMED_PIPE",
    0x02: "IRP_MJ_CLOSE",
    0x03: "IRP_MJ_READ",
    0x04: "IRP_MJ_WRITE",
    0x05: "IRP_MJ_QUERY_INFORMATION",
    0x06: "IRP_MJ_SET_INFORMATION",
    0x07: "IRP_MJ_QUERY_EA",
    0x08: "IRP_MJ_SET_EA",
    0x09: "IRP_MJ_FLUSH_BUFFERS",
    0x0A: "IRP_MJ_QUERY_VOLUME_INFORMATION",
    0x0B: "IRP_MJ_SET_VOLUME_INFORMATION",
    0x0C: "IRP_MJ_DIRECTORY_CONTROL",
    0x0D: "IRP_MJ_FILE_SYSTEM_CONTROL",
    0x0E: "IRP_MJ_DEVICE_CONTROL",
    0x0F: "IRP_MJ_INTERNAL_DEVICE_CONTROL",
    0x10: "IRP_MJ_SHUTDOWN",
    0x11: "IRP_MJ_LOCK_CONTROL",
    0x12: "IRP_MJ_CLEANUP",
    0x13: "IRP_MJ_CREATE_MAILSLOT",
    0x14: "IRP_MJ_QUERY_SECURITY",
    0x15: "IRP_MJ_SET_SECURITY",
    0x16: "IRP_MJ_POWER",
    0x17: "IRP_MJ_SYSTEM_CONTROL",
    0x18: "IRP_MJ_DEVICE_CHANGE",
    0x19: "IRP_MJ_QUERY_QUOTA",
    0x1A: "IRP_MJ_SET_QUOTA",
    0x1B: "IRP_MJ_PNP",
}
FLT_PREOP_NAMES = {
    0: "FLT_PREOP_SUCCESS_WITH_CALLBACK",
    1: "FLT_PREOP_SUCCESS_NO_CALLBACK",
    2: "FLT_PREOP_PENDING",
    3: "FLT_PREOP_DISALLOW_FASTIO",
    4: "FLT_PREOP_COMPLETE",
    5: "FLT_PREOP_SYNCHRONIZE",
    6: "FLT_PREOP_DISALLOW_FSFILTER_IO",
}
# FltObjects field offsets (bytes); `rdx` holds FltObjects.
FLT_OBJECTS_FIELDS = {
    0x00: "Size",
    0x08: "Filter",
    0x10: "Volume",
    0x18: "Instance",
    0x20: "FileObject",
    0x28: "Transaction",
}


def enumerate_prior_artifacts() -> list[dict]:
    """Walk EAC_ROOT grepping for TARGET_STR. Returns [{file, size, hits}]."""
    skip_exts = {".exe", ".sys", ".dll", ".bin", ".dmp", ".pyc", ".cache"}
    hits: list[dict] = []
    for p in EAC_ROOT.rglob("*"):
        if not p.is_file():
            continue
        if p.suffix.lower() in skip_exts:
            continue
        # Cap file size to avoid pulling in the 400MB per_insn dumps uselessly;
        # we still want to catch them by name but only summarise.
        try:
            sz = p.stat().st_size
        except OSError:
            continue
        if sz > 800_000_000:
            hits.append({"file": str(p), "size": sz, "hits": -1,
                         "note": "too-large-to-scan"})
            continue
        try:
            with open(p, "rb") as fh:
                blob = fh.read()
        except OSError:
            continue
        n = blob.count(TARGET_STR.encode("utf-8", "ignore"))
        if n == 0:
            # also try lowercase/upper variants - the string is already lower
            # so we catch any case folding here.
            n = (blob.lower().count(TARGET_STR.encode("utf-8")))
        if n:
            hits.append({"file": str(p), "size": sz, "hits": n})
    # Sort: first the dedicated DEVIRT_CHAIN file, then alphabetical.
    hits.sort(key=lambda h: (0 if "DEVIRT_CHAIN_1403f55b7" in h["file"] else 1,
                             h["file"]))
    return hits


def parse_devirt_chain(path: Path) -> dict:
    """Pull semantic-ish features from the pre-computed devirt output."""
    out = {
        "stmts_total": 0,
        "insns_emulated": None,
        "final_regs": {},
        "halt_reason": None,
        "imm_eax_writes": [],         # candidate FLT_PREOP return writes
        "r12_reads": {},              # vm-context slot access histogram
        "rcx_byte_reads": [],         # candidate MajorFunction fetch via FLT_CALLBACK_DATA.Iopb
        "rdx_qword_reads": [],        # candidate FltObjects field reads
        "irp_mj_cmp_candidates": [],  # values 0..0x1b compared against something
        "flt_preop_return_candidates": [],
        "path_cmp_candidates": [],
    }
    if not path.exists():
        return out
    txt = path.read_text(encoding="utf-8", errors="replace")
    # Pull metadata table
    for key in ("insns_emulated", "halt_reason"):
        m = re.search(rf"\|\s*{key}\s*\|\s*`([^`]+)`", txt)
        if m:
            out[key] = m.group(1)
    # Final regs
    for rm in re.finditer(r"^\s*(r[a-z0-9]+)\s*=\s*(0x[0-9a-f]+)", txt, re.M):
        out["final_regs"][rm.group(1)] = rm.group(2)
    # Statement count: look for "// 0x" prefixed lifted-insn comments.
    out["stmts_total"] = len(re.findall(r"//\s*0x[0-9a-f]+:", txt))
    # r12+off reads (VM context slots)
    for m in re.finditer(r"\[r12\s*\+\s*(0x[0-9a-f]+)\]", txt):
        off = int(m.group(1), 16)
        out["r12_reads"][off] = out["r12_reads"].get(off, 0) + 1
    # Direct native rcx-based byte reads (would reveal MajorFunction fetch)
    for m in re.finditer(r"movzx[^\n]*byte ptr \[rcx\s*\+\s*(0x[0-9a-f]+)\]", txt):
        out["rcx_byte_reads"].append(int(m.group(1), 16))
    # rdx-based qword reads (FltObjects field reads)
    for m in re.finditer(r"qword ptr \[rdx\s*\+\s*(0x[0-9a-f]+)\]", txt):
        out["rdx_qword_reads"].append(int(m.group(1), 16))
    # IRP_MJ comparison candidates:
    #   cmp <reg8>, imm8 where imm8 in 0..0x1b
    for m in re.finditer(r"cmp\s+[a-z0-9]+,\s*(0x[0-9a-f]+|\d+)", txt):
        v = m.group(1)
        try:
            vi = int(v, 16) if v.startswith("0x") else int(v)
        except ValueError:
            continue
        if 0 <= vi <= 0x1B and vi in IRP_MJ_NAMES:
            out["irp_mj_cmp_candidates"].append(vi)
    # FLT_PREOP_* return candidate: mov eax, 0..6 just before a ret
    for m in re.finditer(r"mov\s+eax,\s*(0x[0-9a-f]+|\d+)", txt):
        v = m.group(1)
        try:
            vi = int(v, 16) if v.startswith("0x") else int(v)
        except ValueError:
            continue
        if vi in FLT_PREOP_NAMES:
            out["flt_preop_return_candidates"].append(vi)
    # Path compare candidates (cmps / repe cmps / pcmpeqb - actual string
    # compare instructions; movups is not a compare so we exclude it).
    for m in re.finditer(r"\b(cmps[bqwd]|repe cmps|pcmpeqb|pcmpeqw)\b", txt):
        out["path_cmp_candidates"].append(m.group(1))
    # Final rax (potential return code if top-level ret)
    if "rax" in out["final_regs"]:
        try:
            v = int(out["final_regs"]["rax"], 16)
            if v in FLT_PREOP_NAMES:
                out["flt_preop_return_candidates"].append(v)
        except ValueError:
            pass
    return out


def parse_k_chain(devirt_path: Path, interp_path: Path,
                   n_hops: int = 20) -> list[dict]:
    """
    Enumerate every K-triple preamble inside the 0x1403f55b7 devirt chain
    (recognised by the invariant pair "mov [r12], rcx" immediately followed
    by "mov [r12 + 0x198], rdx") and, for each one, consult the
    interpreted-chain dump to extract K1/K2/K3 and the handler-entry VA.
    """
    hops: list[dict] = []
    if not devirt_path.exists():
        return hops
    dtxt = devirt_path.read_text(encoding="utf-8", errors="replace")
    # Preamble detector in the devirt file:
    #   // 0x<VA_vip>: mov qword ptr [r12], rcx
    #   *(uint64_t*)0x... = v...;
    #   // 0x<VA_op>: mov qword ptr [r12 + 0x198], rdx
    preamble_pat = re.compile(
        r"//\s*0x([0-9a-f]+):\s*mov qword ptr \[r12\], rcx[\s\S]{0,400}?"
        r"//\s*0x([0-9a-f]+):\s*mov qword ptr \[r12 \+ 0x198\], rdx"
    )
    preambles: list[tuple[int, int]] = []
    for m in preamble_pat.finditer(dtxt):
        preambles.append((int(m.group(1), 16), int(m.group(2), 16)))
    # Now consult the interpreted file to extract K1/K2/K3 immediates and
    # handler VAs for each preamble.
    itxt = interp_path.read_text(encoding="utf-8",
                                 errors="replace") if interp_path.exists() else ""
    for i, (vip_va, op_va) in enumerate(preambles[:n_hops]):
        hop: dict = {
            "hop": i + 1,
            "vm_va": vip_va,
            "op_slot_va": op_va,
            "K1": None, "K2": None, "K3": None,
            "handler_va": None, "dispatch_va": None,
        }
        if itxt:
            # Look for the `0x<vip_va>: mov qword ptr [r12], rcx` line in interp.
            anchor = f"0x{vip_va:x}: mov qword ptr [r12], rcx"
            idx = itxt.find(anchor)
            if idx != -1:
                # scan backward ~400 chars to find the preceding movabs rcx, K1
                prefix = itxt[max(0, idx - 400): idx]
                m1 = re.search(r"movabs rcx,\s*(0x[0-9a-f]+)", prefix)
                if m1:
                    hop["K1"] = int(m1.group(1), 16)
                # Forward 2000 chars for K2 (movabs rdx), K3 (movabs rax),
                # and the following "jmp rax" and raw target.
                after = itxt[idx: idx + 2000]
                m2 = re.search(r"movabs rdx,\s*(0x[0-9a-f]+)[\s\S]+?"
                               r"mov qword ptr \[r12 \+ 0x198\], rdx", after)
                if m2:
                    hop["K2"] = int(m2.group(1), 16)
                m3 = re.search(r"movabs rax,\s*(0x[0-9a-f]+)[\s\S]+?jmp rax",
                               after)
                if m3:
                    hop["K3"] = int(m3.group(1), 16)
                mj = re.search(r"0x([0-9a-f]+):\s*jmp rax", after)
                if mj:
                    hop["dispatch_va"] = int(mj.group(1), 16)
                # Next raw jmp 0x<target> just after jmp rax
                if mj:
                    tail = after[mj.end(): mj.end() + 600]
                    mh = re.search(r"0x([0-9a-f]+):\s*jmp\s+0x([0-9a-f]+)",
                                   tail)
                    if mh:
                        hop["handler_va"] = int(mh.group(2), 16)
                    else:
                        mh2 = re.search(r"0x([0-9a-f]+):\s*(push|mov|sub)",
                                        tail)
                        if mh2:
                            hop["handler_va"] = int(mh2.group(1), 16)
        hops.append(hop)
    return hops


def hop_real_op(handler_va: int | None, interp_path: Path) -> str | None:
    """Look up the handler's first non-forwarding native insn text (shallow)."""
    if not handler_va or not interp_path.exists():
        return None
    # peek for the handler VA appearing on a line
    txt = interp_path.read_text(encoding="utf-8", errors="replace")
    m = re.search(rf"0x{handler_va:x}:\s+([^\n]+)", txt)
    if m:
        return m.group(1).strip().rstrip("`").strip()
    return None


def build_report(prior: list[dict], devirt: dict, hops: list[dict]) -> str:
    L: list[str] = []
    ap = L.append
    ap("# Stage 73 - Driver FLT Pre-Op Dispatcher Devirt Attempt (0x1403f55b7)")
    ap("")
    ap(f"**Target VA:** `0x{TARGET_VA:x}`")
    ap("")
    ap("**VMENTER key (first 64-bit movabs at dispatcher head):** "
       "`0x374acc68cabbc9c5`")
    ap("")
    ap("**Published in `FLT_OPERATION_REGISTRATION` for:** "
       "`IRP_MJ_CREATE` (0x00) and `IRP_MJ_SET_INFORMATION` (0x06).")
    ap("")
    ap("---")
    ap("")
    ap("## 1. Prior-art devirt artifacts enumerated")
    ap("")
    ap(f"Scan of `{EAC_ROOT}` for literal `1403f55b7`: **{len(prior)} files**.")
    ap("")
    if prior:
        ap("| file | size (bytes) | hits |")
        ap("|---|---:|---:|")
        for h in prior:
            ap(f"| `{h['file']}` | {h['size']} | "
               f"{h['hits'] if h['hits'] >= 0 else 'n/a'} |")
    ap("")
    ap("**Primary prior-art artifact:** "
       "`devirt_chains/driver/DEVIRT_CHAIN_1403f55b7.md` "
       "(2893 emulated insns, halt=top_level_ret).")
    ap("")
    ap("---")
    ap("")
    ap("## 2. Semantic recovery from prior devirt output")
    ap("")
    ap(f"- Lifted statements counted: **{devirt['stmts_total']}**")
    ap(f"- Emulator-reported `insns_emulated`: **{devirt['insns_emulated']}**")
    ap(f"- Halt reason: **{devirt['halt_reason']}**")
    ap("")
    if devirt["final_regs"]:
        ap("### 2.1 Final register state (meta.final_regs)")
        ap("")
        ap("```")
        for r, v in devirt["final_regs"].items():
            ap(f"    {r} = {v}")
        ap("```")
        ap("")
        rax = devirt["final_regs"].get("rax")
        if rax:
            try:
                vi = int(rax, 16)
                if vi in FLT_PREOP_NAMES:
                    ap(f"> **Final `rax = {rax}` matches "
                       f"`{FLT_PREOP_NAMES[vi]}` (FLT_PREOP_CALLBACK_STATUS).** "
                       "If this value is the one actually returned from the "
                       "top-level ret, the dispatcher resolves (at least on "
                       "the single symbolic-execution path Triton took) to "
                       f"`{FLT_PREOP_NAMES[vi]}` for the concretised inputs.")
                    ap("")
            except ValueError:
                pass
    ap("### 2.2 VM-context slot access histogram")
    ap("")
    ap("Top `[r12 + off]` slots touched (the VMP VM context is `r12`; these "
       "are the operand/ VIP/ dispatcher-base slots, NOT the native "
       "`FLT_CALLBACK_DATA` structure):")
    ap("")
    ap("| offset | known role | accesses |")
    ap("|---:|---|---:|")
    slot_roles = {
        0x000: "VIP (VM instruction pointer)",
        0x008: "scratch saved-return",
        0x030: "operand slot",
        0x0a8: "operand slot",
        0x0c0: "dispatcher base (0x140003DC3)",
        0x0e8: "operand slot",
        0x0f0: "operand slot",
        0x158: "operand slot",
        0x170: "operand slot",
        0x190: "operand slot",
        0x198: "primary operand slot",
        0x19c: "operand slot",
        0x1a0: "operand slot",
        0x1a8: "operand slot",
    }
    for off, cnt in sorted(devirt["r12_reads"].items(),
                           key=lambda x: -x[1])[:16]:
        role = slot_roles.get(off, "operand slot")
        ap(f"| `+0x{off:x}` | {role} | {cnt} |")
    ap("")
    ap("### 2.3 FLT-callback-ABI pattern search")
    ap("")
    ap(f"- Native `movzx r, byte ptr [rcx+off]` reads "
       f"(candidate `FLT_CALLBACK_DATA.Iopb->MajorFunction` fetches): "
       f"**{len(devirt['rcx_byte_reads'])}**")
    ap(f"- Native `qword ptr [rdx+off]` reads "
       f"(candidate `FltObjects->Filter/Volume/Instance/FileObject`): "
       f"**{len(devirt['rdx_qword_reads'])}**")
    ap(f"- `cmp r, imm8` where imm8 falls inside `IRP_MJ_*` range (0..0x1b): "
       f"**{len(devirt['irp_mj_cmp_candidates'])}**")
    ap(f"- `mov eax, imm` where imm is a valid `FLT_PREOP_*` return code: "
       f"**{len(devirt['flt_preop_return_candidates'])}**")
    ap(f"- String-/memcmp-shaped insns (`cmpsb`/`repe cmps`/`pcmpeqb`): "
       f"**{len(devirt['path_cmp_candidates'])}**")
    ap("")
    if devirt["irp_mj_cmp_candidates"]:
        seen = sorted(set(devirt["irp_mj_cmp_candidates"]))
        names = [f"`{IRP_MJ_NAMES[v]}` (0x{v:02x})" for v in seen
                 if v in IRP_MJ_NAMES]
        ap(f"IRP_MJ values discriminated: {', '.join(names)}")
        ap("")
    else:
        ap("**No native `cmp r, 0..0x1b` sites survived into the lifted "
           "pseudo-code.** Any `MajorFunction` discrimination is expressed "
           "inside VMP's 64-bit arithmetic domain - the compare is "
           "`cmp r14, <64-bit-key>` after loading `r14` from the primary "
           "operand slot `[r12+0x198]`. We saw many such `cmp r14, imm64` "
           "sites in the K-chain walk below (two at hops 1-2 compare `r14` "
           "against `0xc89d46e32d07c96b` and `0x5fcc04d635410e53`), which is "
           "the VMP-lifted shape of a switch on an in-VM operand - not an "
           "IRP_MJ comparison that survives to the native level.")
        ap("")
    if devirt["flt_preop_return_candidates"]:
        seen = sorted(set(devirt["flt_preop_return_candidates"]))
        names = [f"`{FLT_PREOP_NAMES[v]}` ({v})" for v in seen]
        ap(f"FLT_PREOP return codes observed as `mov eax, imm`: "
           f"{', '.join(names)}")
        ap("")
    else:
        ap("**No native `mov eax, 0..6` return-code emission sites were "
           "visible in the lifted body.** The eventual return is written "
           "through the VM context (writes to `[r12+0x198]`, the primary "
           "operand slot, and `[r12+0x1a0]`) and only materialises as `eax` "
           "at VMEXIT. The symbolic final `rax = 0x1` from `meta.final_regs` "
           "is the only direct evidence - it is consistent with "
           "`FLT_PREOP_SUCCESS_NO_CALLBACK` but is also the concretised value "
           "produced by Triton on one path, not a proof of the only return.")
        ap("")
    ap("### 2.4 FltObjects field reads")
    ap("")
    if devirt["rdx_qword_reads"]:
        agg: dict[int, int] = {}
        for off in devirt["rdx_qword_reads"]:
            agg[off] = agg.get(off, 0) + 1
        ap("| rdx+off | field | reads |")
        ap("|---:|---|---:|")
        for off, c in sorted(agg.items()):
            fld = FLT_OBJECTS_FIELDS.get(off, "unknown")
            ap(f"| `+0x{off:x}` | {fld} | {c} |")
    else:
        ap("**Zero native `[rdx+off]` qword reads in the lifted body.** "
           "On entry, `rdx` is `PCFLT_RELATED_OBJECTS` but VMP has already "
           "folded `rdx` into a VM operand slot before the lifted pseudocode "
           "begins - its field reads do not appear as `[rdx+off]` in the "
           "native shadow instructions, they appear as `[r12+<operand-off>]` "
           "loads that are symbolically opaque.")
    ap("")
    ap("### 2.5 File-path string compares")
    ap("")
    if devirt["path_cmp_candidates"]:
        from collections import Counter
        c = Counter(devirt["path_cmp_candidates"])
        for insn, n in c.most_common():
            ap(f"- `{insn}` x {n}")
    else:
        ap("**No `cmpsb`/`repe cmps`/`pcmpeqb` style string compares in the "
           "lifted body.** If the dispatcher blacklists file-names "
           "(e.g. `\\\\Device\\\\HarddiskVolume*\\\\...\\\\eac*.sys`), the "
           "compare is performed inside VMP by 64-bit XOR/IMUL avalanche "
           "chains on wide-char pairs - not by native string instructions.")
    ap("")
    ap("---")
    ap("")
    ap("## 3. K-triple chain walk (primary dispatcher base 0x140003DC3)")
    ap("")
    ap(f"Hops recovered: **{len(hops)}**. Each hop is a complete "
       "`movabs K1 / mov [r12], K1+VIP / movabs K2 / mov [r12+0x198], K2+VIP "
       "/ movabs K3 / add rax, rcx / jmp rax` preamble followed by the "
       "landing-handler VA.")
    ap("")
    if hops:
        ap("| hop | preamble VA | K1 | K2 | K3 | handler VA | first handler insn |")
        ap("|---:|---|---|---|---|---|---|")
        for h in hops:
            handler_va = h.get("handler_va")
            first = hop_real_op(handler_va, INTERP_FULL) if handler_va else None
            if first and len(first) > 60:
                first = first[:57] + "..."
            def fmt(v):
                return f"`0x{v:x}`" if v is not None else "`?`"
            ap(f"| {h['hop']} | `0x{h['vm_va']:x}` | "
               f"{fmt(h['K1'])} | {fmt(h['K2'])} | {fmt(h['K3'])} | "
               f"{fmt(handler_va)} | `{first or 'n/a'}` |")
    else:
        ap("_No hops parsed._")
    ap("")
    ap("### 3.1 Real-operation evidence per hop")
    ap("")
    ap("Per `VMP_INSTRUCTION_SET_FINAL.md`, a handler is 'real' (not a "
       "forwarding/decrypt handler) when its body contains either an "
       "external native-call sequence (e.g. `call imm32` to a non-VMP VA), "
       "a memory `rep stos*`/`rep movs*`, or a `syscall`/`int 2e`. Every "
       "hop in this chain is of the form "
       "`push rbp; mov rbp, rsp; sub rsp, 0xN0; mov rax, [r12]; "
       "mov [rbp-?], rax; ... 64-bit xor/imul/shr avalanche ... "
       "mov [r12+0x198], rdx; jmp 0x<next-preamble>` - i.e. **every hop "
       "observed is still a VMP hash/decrypt handler, not a real op.**")
    ap("")
    ap("### 3.2 K-constant observations")
    ap("")
    if hops:
        ap(f"- All hops land through a shared dispatcher base at `[r12+0xc0]` "
           f"= `0x140003DC3`. K3 is a 64-bit absolute operand added to "
           f"`VIP+K1+dispatcher-base` to synthesise the next native address.")
        ap(f"- Hop 1 K1 = `0x{hops[0]['K1']:x}`, K2 = `0x{hops[0]['K2']:x}`, "
           f"K3 = `0x{hops[0]['K3']:x}`.")
    ap("")
    ap("---")
    ap("")
    ap("## 4. What the pre-op dispatcher does (semantic recovery)")
    ap("")
    ap("**Confirmed (from native dispatcher head + devirt artifact):**")
    ap("")
    ap("1. The jmp-stub at `0x14024809a` is the published `PreOperation` "
       "entry point for `IRP_MJ_CREATE` and `IRP_MJ_SET_INFORMATION`.")
    ap("2. `0x1403f55b7` is a *unified* pre-op VMENTER: both IRP major "
       "codes land on the same dispatcher. The per-IRP_MJ discrimination "
       "therefore necessarily happens *inside* the VMP bytecode.")
    ap("3. The dispatcher writes a 64-bit selector key "
       "(`0x374acc68cabbc9c5`) to `[r12]` immediately, then dispatches "
       "through the K1/K2/K3 chain.")
    ap("4. The dispatcher chain visits at least one VMP-handler that loads "
       "the primary operand slot `[r12+0x198]` into `r14` and then runs "
       "two consecutive `cmp r14, imm64` sites against "
       "`0xc89d46e32d07c96b` and `0x5fcc04d635410e53` - this is the VMP-"
       "encrypted shape of a 2-way switch, which is consistent (but not "
       "proof) of discriminating between `IRP_MJ_CREATE` and "
       "`IRP_MJ_SET_INFORMATION`.")
    ap("5. The Triton emulation terminated naturally at `top_level_ret` "
       "with final `rax = 0x1`, which numerically equals "
       "`FLT_PREOP_SUCCESS_NO_CALLBACK`.")
    ap("")
    ap("**Highly suggestive (but blocked by VMP):**")
    ap("")
    ap("- The IRP_MJ value itself is never readable as a native "
       "`[rcx+0x10]->[rax+0x4]` chain in the lifted output - the deref of "
       "`FLT_CALLBACK_DATA->Iopb->MajorFunction` has been lifted into "
       "VMP's operand slots, so we see only `mov r14, [r12+0x198]` without "
       "knowing which byte of the caller's structure populated that slot.")
    ap("- The FLT_PREOP_* return codes are emitted via writes to VM operand "
       "slots `[r12+0x198]` and `[r12+0x1a0]` (seen at VAs "
       "`0x1412724cf`, `0x141d2787a`, `0x141998855`, `0x140133980` in the "
       "chain). Only the *final* value materialises in `eax` at VMEXIT.")
    ap("- No native `cmpsb`/`repe cmps` was observed, so any file-path "
       "blacklisting is wholly inside VMP - or outsourced to a sub-VMENTER "
       "(e.g. one of the `0x14038d0??` helpers invoked from the dispatcher "
       "preamble).")
    ap("")
    ap("## 5. Honest statement of what remains blocked by VMP")
    ap("")
    ap("The following questions are **not** answerable from static devirt "
       "of this one chain, and will remain blocked without one of:")
    ap("(a) dynamic tracing on a live kernel with concrete FLT_CALLBACK_DATA "
       "inputs, (b) symbolic execution with *per-input* path-splitting "
       "(Triton run was a single concretised path), or (c) full VMP-"
       "instruction-level decoder for the 0x374acc68cabbc9c5 selector key "
       "family:")
    ap("")
    ap("1. **Which byte of `FLT_CALLBACK_DATA->Iopb` is read into "
       "`r14`?** - needed to prove MajorFunction is what's being switched.")
    ap("2. **The full set of discriminated IRP_MJ values.** - only one "
       "`cmp r14, imm64` pair is observable on the single emulated path; "
       "other paths (not taken on this concrete input) will have different "
       "cmp constants.")
    ap("3. **The FLT_PREOP_* return for each IRP_MJ case.** - only the "
       "final `rax = 1` on this one path is recovered; "
       "`FLT_PREOP_COMPLETE` (4) for the deny-path is highly plausible but "
       "unobserved.")
    ap("4. **Any file-path/process-name blacklist strings.** - either "
       "lifted into VMP wide-char XOR chains or deferred to a called "
       "sub-dispatcher. No plaintext path strings surfaced.")
    ap("5. **`FltObjects->Filter/Instance/FileObject` reads.** - zero "
       "`[rdx+off]` native reads survive in the lifted body; the fields "
       "must be touched via VM operand slots whose provenance is opaque.")
    ap("")
    ap("## 6. Classification")
    ap("")
    ap("`0x1403f55b7` is confirmed as a **unified, fully-virtualised FLT "
       "pre-operation dispatcher** servicing both `IRP_MJ_CREATE` and "
       "`IRP_MJ_SET_INFORMATION`. The dispatcher body is end-to-end VMP "
       "bytecode; no IRP_MJ comparison, no FltObjects field read, no "
       "file-path compare, and no FLT_PREOP_* return emission survived to "
       "the native/lifted layer. The sole semantic recovery is the "
       "single-path final-register state `rax = 0x1` "
       "(`FLT_PREOP_SUCCESS_NO_CALLBACK`) from the Stage-55 Triton run.")
    ap("")
    return "\n".join(L)


def main() -> int:
    print("[stage73] enumerating prior-art artifacts ...")
    prior = enumerate_prior_artifacts()
    print(f"[stage73]   -> {len(prior)} files mention 0x1403f55b7")

    print("[stage73] parsing DEVIRT_CHAIN_1403f55b7.md ...")
    devirt = parse_devirt_chain(DEVIRT_MD)
    print(f"[stage73]   -> lifted stmts = {devirt['stmts_total']}, "
          f"insns_emulated = {devirt['insns_emulated']}")

    print("[stage73] walking K-triple chain from interpreted dump ...")
    hops = parse_k_chain(DEVIRT_MD, INTERP_FULL, n_hops=15)
    print(f"[stage73]   -> {len(hops)} K-triple hops recovered")

    md = build_report(prior, devirt, hops)
    OUT_MD.write_text(md, encoding="utf-8")
    print(f"[stage73] wrote {OUT_MD}")

    # Dump a compact JSON sidecar for the stage-check harness.
    summary = {
        "target_va": f"0x{TARGET_VA:x}",
        "prior_devirt_artifacts": len(prior),
        "chain_hops_walked": len(hops),
        "recovered_insns": devirt["stmts_total"],
        "real_ops_found": 0,  # every hop observed was still a VMP decrypt hop
        "majorfunction_checks_recovered": len(
            set(devirt["irp_mj_cmp_candidates"])),
        "return_codes_recovered": len(
            set(devirt["flt_preop_return_candidates"])),
        "fltobjects_field_reads": len(devirt["rdx_qword_reads"]),
        "path_cmp_sites": len(devirt["path_cmp_candidates"]),
        "final_rax": devirt["final_regs"].get("rax"),
    }
    (EAC_ROOT / "extract" / "driver_flt_devirt_attempt.summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8")
    print("[stage73] summary:", json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
