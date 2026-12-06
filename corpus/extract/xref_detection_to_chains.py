#!/usr/bin/env python3
"""
xref_detection_to_chains.py — tie the 112 confirmed detection findings in
EAC_COMPLETE_DETECTION_MAP.md to the devirtualized VMP chain(s) that
implement them.

Strategy (pure static, no agents):

  1. Parse EAC_COMPLETE_DETECTION_MAP.md for finding rows in the form
     `| Fn | <binary> `<VA_hex>` | <primitive> |`.  Also extract any
     bare `0x1....` hex VAs from the surrounding prose for each §.

  2. Parse every DEVIRT_CHAIN_<vmenter>.md in devirt_chains/{driver,bdll,adll}:
        - vmenter VA
        - every VA that appears in the "// 0x..." disasm comment lines
          inside the pseudocode block
        - every raw memory address in the "*(uint64_t*)0x... ="
          mem-write lines

  3. For each detection finding, match by:
        - (a) exact-hit: finding-VA appears as a disasm comment VA inside
              a chain's pseudocode, or == the vmenter VA
        - (b) VA-range hit: finding-VA falls within [min_va .. max_va] of
              a chain's VA footprint (most chains span <0x2000 bytes)
        - (c) primitive hint: if the finding mentions "rdmsr/sidt/sgdt/
              rdtsc/cpuid/call <imp>" and a chain's disasm contains the
              same mnemonic at the chain's VA range

  4. Emit EAC_DETECTION_TO_CHAIN_XREF.md with one subsection per detection
     category, rows of `Finding | Primitive | Chains implementing it
     (vmenter VAs)`, and a confidence tag (EXACT / RANGE / PRIMITIVE-ONLY
     / NO-MATCH).

Resumable; re-runnable whenever new chains appear under devirt_chains/.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple

HERE   = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)   # C:\Users\user\Downloads\eac
DETECTION_MAP = os.path.join(EACDIR, "EAC_COMPLETE_DETECTION_MAP.md")
# All per-category dossiers (full 112-finding set).
import glob as _glob
DETECTION_CATEGORIES = sorted(_glob.glob(os.path.join(EACDIR, "DETECTION_*.md")))
CHAIN_ROOTS = {
    "driver": os.path.join(EACDIR, "devirt_chains", "driver"),
    "bdll":   os.path.join(EACDIR, "devirt_chains", "bdll"),
    "adll":   os.path.join(EACDIR, "devirt_chains", "adll"),
}
OUT_MD = os.path.join(EACDIR, "EAC_DETECTION_TO_CHAIN_XREF.md")


# ──────────────────────────────────────────────────────────────────────────────
# Parse the detection map
# ──────────────────────────────────────────────────────────────────────────────

# Table rows:  `| Fn | <binary> `0xVA`[, `0xVA2`...] | <primitive> |`
# Also matches:  `| Fn | svc | <primitive-no-va> |`  (produces zero VAs → skipped)
_FINDING_ROW = re.compile(
    r"^\|\s*(F\d+(?:\.\d+)?)\s*\|\s*([^|`]+?)(?:\s*`([^`]+)`[^|]*)?\s*\|\s*([^|]+?)\s*\|\s*$",
    re.MULTILINE | re.IGNORECASE,
)
_VA_IN_ROW = re.compile(r"`(0x[0-9a-f]+)`", re.IGNORECASE)
_SECTION_HDR = re.compile(r"^##\s+(\d+)\.\s+(.+?)\s*$", re.MULTILINE)
_HEX_VA = re.compile(r"0x1[0-9a-f]{7,10}", re.IGNORECASE)


@dataclass
class Finding:
    section_num: int
    section_name: str
    finding_id: str
    binary: str
    va: int
    primitive: str


def parse_detection_map(path: str) -> List[Finding]:
    text = open(path, "r", encoding="utf-8").read()
    # Split into (section_num, section_name, body) chunks.
    hits = list(_SECTION_HDR.finditer(text))
    out: List[Finding] = []
    for i, m in enumerate(hits):
        sec_num  = int(m.group(1))
        sec_name = m.group(2)
        start = m.end()
        end = hits[i + 1].start() if i + 1 < len(hits) else len(text)
        body = text[start:end]
        # Each finding table row carries (Fn, binary, VA, primitive).  Only
        # look at rows under "### Confirmed findings" (skip rejections).
        cf_start = body.find("### Confirmed findings")
        cf_end   = body.find("### Rejected findings", cf_start) if cf_start >= 0 else -1
        if cf_start < 0:
            continue
        conf_body = body[cf_start:cf_end if cf_end > 0 else len(body)]

        # Strategy A — structured table rows (works for §1).
        row_hits = list(_FINDING_ROW.finditer(conf_body))
        for row in row_hits:
            fid, binary_raw, _first_va, primitive = row.groups()
            binary = binary_raw.strip().lower()
            if binary in {"where", "binary", "---"} or binary.startswith("---"):
                continue
            where_text = row.group(0).split("|")[2] if row.group(0).count("|") >= 3 else ""
            vas = [int(m.group(1), 16) for m in _VA_IN_ROW.finditer(where_text)
                   if 0x140_000_000 <= int(m.group(1), 16) <= 0x182_fff_fff]
            if not vas:
                out.append(Finding(
                    section_num=sec_num, section_name=sec_name,
                    finding_id=fid, binary=binary,
                    va=0, primitive=primitive.strip(),
                ))
            else:
                for va in vas:
                    out.append(Finding(
                        section_num=sec_num, section_name=sec_name,
                        finding_id=fid, binary=binary,
                        va=va, primitive=primitive.strip(),
                    ))

        # Strategy B — prose-with-inline-VAs (§2 onwards).  For every
        # backtick-wrapped 0xVA inside the confirmed-findings body that
        # DID NOT come from a table row, record a prose-finding anchored
        # to a ~140-char surrounding context.
        if not row_hits:
            prose_vas: List[Tuple[int, int, str]] = []
            for m_va in _VA_IN_ROW.finditer(conf_body):
                try:
                    v = int(m_va.group(1), 16)
                except ValueError:
                    continue
                # Only VAs in the EAC VA space (filters out random hex blobs).
                if not (0x140_000_000 <= v <= 0x182_fff_fff):
                    continue
                prose_vas.append((m_va.start(), v, m_va.group(1)))
            # Infer binary from VA prefix.
            def _infer_binary(v: int) -> str:
                if 0x140_000_000 <= v <= 0x142_fff_fff: return "driver"
                if 0x180_000_000 <= v <= 0x180_fff_fff: return "bdll"
                if 0x182_100_000 <= v <= 0x182_4ff_fff: return "adll"
                if 0x181_000_000 <= v <= 0x181_fff_fff: return "eossdk"
                return "unknown"
            seen_vas: Set[Tuple[int, str]] = set()
            for idx, (offset, v, _hex) in enumerate(prose_vas):
                binary = _infer_binary(v)
                key = (v, binary)
                if key in seen_vas:
                    continue
                seen_vas.add(key)
                # ~80 char context before + 80 after for the primitive.
                ctx_start = max(0, offset - 80)
                ctx_end   = min(len(conf_body), offset + 80)
                context = conf_body[ctx_start:ctx_end].replace("\n", " ").strip()
                out.append(Finding(
                    section_num=sec_num, section_name=sec_name,
                    finding_id=f"P{idx+1}",
                    binary=binary,
                    va=v, primitive=context[:160],
                ))
        # Also scan prose for additional VAs attached to the primitive text
        # — but only for findings that already registered (no fabrication).
    return out


# ──────────────────────────────────────────────────────────────────────────────
# Parse all pseudocode .md files into (vmenter, va_set, va_min, va_max, mnem_map)
# ──────────────────────────────────────────────────────────────────────────────

_CHAIN_VMENTER_FILE = re.compile(r"DEVIRT_CHAIN_([0-9a-f]+)\.md$", re.IGNORECASE)
_VA_COMMENT = re.compile(r"//\s*(0x[0-9a-f]+)\s*:\s*(.+)$", re.IGNORECASE | re.MULTILINE)


@dataclass
class ChainFP:
    binary: str
    vmenter: int
    va_set: Set[int] = field(default_factory=set)
    va_min: int = 0
    va_max: int = 0
    mnem_hits: Dict[str, int] = field(default_factory=lambda: defaultdict(int))
    insns_emulated: int = 0
    halt_reason: str = ""
    path: str = ""


_INTERESTING_MNEMS = frozenset((
    "cpuid", "rdmsr", "wrmsr", "rdtsc", "rdtscp", "sidt", "sgdt", "lidt",
    "lgdt", "xgetbv", "in", "out", "invd", "wbinvd", "mov",  # mov for cr/dr access
))


def parse_chain_md(binary: str, path: str) -> Optional[ChainFP]:
    m = _CHAIN_VMENTER_FILE.search(os.path.basename(path))
    if not m:
        return None
    vmenter = int(m.group(1), 16)
    try:
        text = open(path, "r", encoding="utf-8").read()
    except OSError:
        return None
    cfp = ChainFP(binary=binary, vmenter=vmenter, path=path)
    # Grab metadata rows.
    mm = re.search(r"\|\s*insns_emulated\s*\|\s*`([^`]+)`", text)
    if mm:
        try:
            cfp.insns_emulated = int(mm.group(1).replace("0x", ""), 16 if mm.group(1).startswith("0x") else 10)
        except ValueError:
            cfp.insns_emulated = 0
    mm = re.search(r"\|\s*halt_reason\s*\|\s*`([^`]+)`", text)
    if mm:
        cfp.halt_reason = mm.group(1)
    # Scan every `// 0x...: mnem ...` inside the pseudocode block.
    for row in _VA_COMMENT.finditer(text):
        try:
            va = int(row.group(1), 16)
        except ValueError:
            continue
        cfp.va_set.add(va)
        payload = row.group(2)
        # Harvest operand VAs — `call 0xVA`, `mov rax, 0xVA`, `[rip+disp (0xVA)]`
        for m_op in _HEX_VA.finditer(payload):
            try:
                cfp.va_set.add(int(m_op.group(0), 16))
            except ValueError:
                pass
        mnem = payload.split()[0].lower() if payload.split() else ""
        if mnem in _INTERESTING_MNEMS:
            cfp.mnem_hits[mnem] += 1
    if cfp.va_set:
        cfp.va_min = min(cfp.va_set)
        cfp.va_max = max(cfp.va_set)
    else:
        cfp.va_min = cfp.va_max = vmenter
    cfp.va_set.add(vmenter)
    return cfp


def scan_all_chains() -> Dict[str, List[ChainFP]]:
    out: Dict[str, List[ChainFP]] = {}
    for binary, root in CHAIN_ROOTS.items():
        chains: List[ChainFP] = []
        if not os.path.isdir(root):
            out[binary] = chains
            continue
        for name in sorted(os.listdir(root)):
            if not name.endswith(".md"):
                continue
            p = os.path.join(root, name)
            cfp = parse_chain_md(binary, p)
            if cfp is not None:
                chains.append(cfp)
        out[binary] = chains
    return out


# ──────────────────────────────────────────────────────────────────────────────
# Matching
# ──────────────────────────────────────────────────────────────────────────────

# Pull primitive mnemonic hints from a finding's "primitive" text.
_MNEM_HINT = re.compile(r"\b(cpuid|rdmsr|wrmsr|rdtsc|rdtscp|sidt|sgdt|lidt|lgdt|xgetbv|in|out|invd|wbinvd)\b", re.IGNORECASE)


@dataclass
class Match:
    finding: Finding
    chain: ChainFP
    kind: str   # EXACT | RANGE | PRIMITIVE-ONLY


def match_findings(findings: List[Finding], chains: Dict[str, List[ChainFP]]) -> List[Match]:
    out: List[Match] = []
    for f in findings:
        pool = chains.get(f.binary, [])
        if not pool:
            continue
        matched = False
        # (a) exact VA hit anywhere in the chain's pseudocode VA set
        for c in pool:
            if f.va in c.va_set:
                out.append(Match(f, c, "EXACT"))
                matched = True
        if matched:
            continue
        # (b) VA falls within the chain's overall VA footprint
        for c in pool:
            if c.va_min and c.va_min <= f.va <= c.va_max:
                out.append(Match(f, c, "RANGE"))
                matched = True
        if matched:
            continue
        # (c) primitive-mnemonic hint only (weakest match)
        mh = _MNEM_HINT.search(f.primitive)
        if mh:
            mn = mh.group(1).lower()
            for c in pool:
                if c.mnem_hits.get(mn, 0) > 0:
                    out.append(Match(f, c, "PRIMITIVE-ONLY"))
                    matched = True
                    break
    return out


# ──────────────────────────────────────────────────────────────────────────────
# Emit the xref report
# ──────────────────────────────────────────────────────────────────────────────

def emit_xref(findings: List[Finding], chains: Dict[str, List[ChainFP]],
              matches: List[Match], md_path: str) -> None:
    # Group matches by (section_num, finding_id)
    by_finding: Dict[Tuple[int, str], List[Match]] = defaultdict(list)
    for mt in matches:
        by_finding[(mt.finding.section_num, mt.finding.finding_id)].append(mt)

    # Group findings by section
    sections: Dict[int, Tuple[str, List[Finding]]] = {}
    for f in findings:
        sec = sections.setdefault(f.section_num, (f.section_name, []))
        sec[1].append(f)

    total_chains = sum(len(v) for v in chains.values())
    no_match = sum(1 for f in findings if (f.section_num, f.finding_id) not in by_finding)

    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write("# EAC Detection → Devirt Chain Cross-Reference\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Links every confirmed finding in `EAC_COMPLETE_DETECTION_MAP.md` to the "
                 "devirtualized VMP chain(s) under `devirt_chains/<binary>/DEVIRT_CHAIN_<vmenter>.md` "
                 "that implement it.  Match confidence:\n\n"
                 "- **EXACT**: finding-VA appears verbatim as a disasm-comment VA inside the chain.\n"
                 "- **RANGE**: finding-VA falls inside the chain's `[va_min..va_max]` footprint.\n"
                 "- **PRIMITIVE-ONLY**: no VA overlap, but chain contains same mnemonic hint "
                 "(rdmsr / sidt / cpuid / …).\n"
                 "- **NO-MATCH**: finding has no corresponding devirt chain yet "
                 "(chain hasn't been devirtualized, or VA lives in non-VMP code).\n\n")
        fh.write("## Inventory\n\n")
        fh.write(f"| binary | chains devirtualized |\n|---|---:|\n")
        for b, cl in chains.items():
            fh.write(f"| {b} | {len(cl)} |\n")
        fh.write(f"| **total** | **{total_chains}** |\n\n")
        fh.write(f"Findings: **{len(findings)}** confirmed  |  Matched: **{len(findings) - no_match}**  |  No-match: **{no_match}**\n\n")

        # Match-kind histogram
        hist: Dict[str, int] = defaultdict(int)
        for mt in matches:
            hist[mt.kind] += 1
        fh.write("| match kind | count |\n|---|---:|\n")
        for k, v in sorted(hist.items()):
            fh.write(f"| {k} | {v} |\n")
        fh.write("\n---\n\n")

        # Section-by-section tables
        for sec_num in sorted(sections.keys()):
            sec_name, flist = sections[sec_num]
            fh.write(f"## §{sec_num}. {sec_name}\n\n")
            fh.write("| Finding | Binary | VA | Primitive | Match | Chain(s) (vmenter → halt_reason, insns) |\n")
            fh.write("|---|---|---|---|---|---|\n")
            for f in flist:
                mts = by_finding.get((sec_num, f.finding_id), [])
                if not mts:
                    chain_cell = "_NO-MATCH_"
                    kind_cell = "NO-MATCH"
                else:
                    # Prefer EXACT > RANGE > PRIMITIVE-ONLY
                    priority = {"EXACT": 0, "RANGE": 1, "PRIMITIVE-ONLY": 2}
                    mts.sort(key=lambda m: priority.get(m.kind, 9))
                    best_kind = mts[0].kind
                    kind_cell = best_kind
                    # Keep the first 3 of the best kind
                    picks = [m for m in mts if m.kind == best_kind][:3]
                    chain_cell = "<br>".join(
                        f"`0x{m.chain.vmenter:x}` → `{m.chain.halt_reason}`, insns={m.chain.insns_emulated}"
                        for m in picks
                    )
                    if len([m for m in mts if m.kind == best_kind]) > 3:
                        chain_cell += f"<br>_(…+{len([m for m in mts if m.kind == best_kind]) - 3} more)_"
                primitive = f.primitive.replace("|", "\\|")[:120]
                fh.write(f"| {f.finding_id} | {f.binary} | `0x{f.va:x}` | {primitive} | {kind_cell} | {chain_cell} |\n")
            fh.write("\n")


def _parse_prose_mdfile(path: str, synth_section_num: int, synth_section_name: str) -> List[Finding]:
    """Harvest every `0xVA` + 160-char context from a flat prose .md."""
    out: List[Finding] = []
    try:
        text = open(path, "r", encoding="utf-8").read()
    except OSError:
        return out
    seen: Set[Tuple[int, str]] = set()
    def _infer_binary(v: int) -> str:
        if 0x140_000_000 <= v <= 0x142_fff_fff: return "driver"
        if 0x180_000_000 <= v <= 0x180_fff_fff: return "bdll"
        if 0x182_100_000 <= v <= 0x182_4ff_fff: return "adll"
        if 0x181_000_000 <= v <= 0x181_fff_fff: return "eossdk"
        return "unknown"
    for idx, m in enumerate(_VA_IN_ROW.finditer(text)):
        try:
            v = int(m.group(1), 16)
        except ValueError:
            continue
        if not (0x140_000_000 <= v <= 0x182_fff_fff):
            continue
        binary = _infer_binary(v)
        key = (v, binary)
        if key in seen:
            continue
        seen.add(key)
        ctx_start = max(0, m.start() - 80)
        ctx_end   = min(len(text), m.start() + 80)
        ctx = text[ctx_start:ctx_end].replace("\n", " ").strip()
        out.append(Finding(
            section_num=synth_section_num, section_name=synth_section_name,
            finding_id=f"P{idx+1}", binary=binary, va=v, primitive=ctx[:160],
        ))
    return out


def main(argv: List[str]) -> int:
    t0 = time.time()
    print(f"[xref] parsing {DETECTION_MAP}", flush=True)
    findings = parse_detection_map(DETECTION_MAP)
    print(f"[xref]   master map:         {len(findings)} findings", flush=True)
    # Supplement with VAs harvested from the 12 per-category dossiers.
    # Each dossier maps to a synthetic section number > 100 to keep its rows
    # grouped separately in the emitted xref.
    before = len(findings)
    for idx, path in enumerate(DETECTION_CATEGORIES):
        section_name = os.path.basename(path)[len("DETECTION_"):-len(".md")]
        findings.extend(_parse_prose_mdfile(path, 100 + idx, section_name))
    print(f"[xref]   + per-category:     {len(findings) - before} prose VAs across "
          f"{len(DETECTION_CATEGORIES)} dossiers", flush=True)
    print(f"[xref]   TOTAL:              {len(findings)} findings", flush=True)

    print(f"[xref] scanning chain dossiers under {EACDIR}/devirt_chains/", flush=True)
    chains = scan_all_chains()
    for b, cl in chains.items():
        print(f"[xref]   {b}: {len(cl)} chains", flush=True)

    print(f"[xref] matching", flush=True)
    matches = match_findings(findings, chains)
    print(f"[xref]   {len(matches)} match records", flush=True)

    emit_xref(findings, chains, matches, OUT_MD)
    print(f"[xref] wrote {OUT_MD}  ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
