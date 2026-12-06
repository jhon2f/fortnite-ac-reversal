#!/usr/bin/env python3
"""
eos_anticheat_exports_full.py — Stage 13.

Enumerate every EOS_AntiCheat{Client,Server,Common}_* export in
EOSSDK-Win64-Shipping.dll, classify its thunk pattern, extract the
vtable SLOT offset, group by interface, and scan the whole binary
for 64-bit pointer-value references (IAT-like indirect dispatch) and
E8 rel32 intra-module callers.
"""

from __future__ import annotations

import os
import struct
import sys
import time
from collections import Counter, defaultdict
from typing import Any, Dict, List, Optional, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

EACDIR = r"C:\Users\user\Downloads\eac"
OUT_MD = os.path.join(EACDIR, "EOS_ANTICHEAT_EXPORTS_FULL.md")

CANDIDATES = [
    os.path.join(EACDIR, "EOSSDK-Win64-Shipping.dll"),
    r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    r"C:\Program Files (x86)\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
]


def find_dll() -> Optional[str]:
    for p in CANDIDATES:
        if os.path.isfile(p):
            return p
    # last-ditch: walk Epic Games dir
    roots = [r"C:\Program Files\Epic Games", r"C:\Program Files (x86)\Epic Games"]
    for r in roots:
        if not os.path.isdir(r):
            continue
        for dp, _dn, fns in os.walk(r):
            for f in fns:
                if f.lower() == "eossdk-win64-shipping.dll":
                    return os.path.join(dp, f)
    return None


def rva_to_offset(pe: pefile.PE, rva: int) -> Optional[int]:
    for s in pe.sections:
        start = s.VirtualAddress
        end = start + max(s.Misc_VirtualSize, s.SizeOfRawData)
        if start <= rva < end:
            return s.PointerToRawData + (rva - start)
    return None


def classify_thunk(md: Cs, code: bytes, start_va: int) -> Tuple[str, Optional[int], List[str]]:
    """
    Return (pattern_name, slot_offset_or_None, first_insns_list).
    Patterns:
      - tail-jump thunk: test rcx,rcx; jz .ret_null; mov rax,[rcx]; jmp qword ptr [rax+SLOT]
      - call-return thunk: ...; call qword ptr [rax+SLOT]; <epilogue>
      - other
    """
    insns: List[Any] = list(md.disasm(code, start_va))
    textual: List[str] = [f"{i.mnemonic} {i.op_str}".strip() for i in insns[:10]]
    if not insns:
        return "empty", None, textual

    has_test_rcx = False
    has_jz = False
    has_mov_rax_rcx = False
    slot: Optional[int] = None
    kind: Optional[str] = None

    for i in insns:
        m, o = i.mnemonic, i.op_str
        if m == "test" and "rcx, rcx" in o:
            has_test_rcx = True
        elif m in ("jz", "je") and has_test_rcx:
            has_jz = True
        elif m == "mov" and o.startswith("rax, qword ptr [rcx"):
            has_mov_rax_rcx = True
        elif m == "jmp" and "qword ptr [rax" in o:
            # extract displacement
            try:
                disp = i.op_str.split("[rax")[1].split("]")[0].strip()
                if disp.startswith("+"):
                    slot = int(disp[1:], 16) if "x" in disp else int(disp[1:])
                elif disp == "":
                    slot = 0
                else:
                    slot = int(disp, 16)
            except Exception:
                slot = None
            kind = "tail-jump"
            break
        elif m == "call" and "qword ptr [rax" in o:
            try:
                disp = i.op_str.split("[rax")[1].split("]")[0].strip()
                if disp.startswith("+"):
                    slot = int(disp[1:], 16) if "x" in disp else int(disp[1:])
                elif disp == "":
                    slot = 0
                else:
                    slot = int(disp, 16)
            except Exception:
                slot = None
            kind = "call-return"
            break

    if kind and has_test_rcx and has_jz and has_mov_rax_rcx:
        return kind, slot, textual
    if kind:
        return kind + "-nostd", slot, textual
    return "other", None, textual


def thunk_end_rva(md: Cs, data: bytes, pe: pefile.PE, start_rva: int) -> Optional[int]:
    """Disasm a thunk until first terminating instruction (jmp/ret). Return end RVA."""
    off = rva_to_offset(pe, start_rva)
    if off is None:
        return None
    blob = data[off:off + 0x80]
    va = pe.OPTIONAL_HEADER.ImageBase + start_rva
    for i in md.disasm(blob, va):
        if i.mnemonic in ("jmp", "ret") or i.mnemonic.startswith("ret"):
            return start_rva + (i.address - va) + i.size
    return None


def scan_pointer_hits(data: bytes, va: int) -> List[int]:
    """Scan full binary for aligned 8-byte LE values matching va. Return file offsets."""
    needle = struct.pack("<Q", va)
    hits: List[int] = []
    pos = 0
    while True:
        j = data.find(needle, pos)
        if j < 0:
            break
        hits.append(j)
        pos = j + 1
    return hits


def scan_e8_callers(data: bytes, pe: pefile.PE, thunk_rva: int, thunk_end: int) -> List[int]:
    """Scan .text for E8 rel32 whose target falls inside [thunk_rva, thunk_end)."""
    callers: List[int] = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode("latin-1", "ignore")
        if name not in (".text", "text"):
            continue
        start = s.PointerToRawData
        end = start + s.SizeOfRawData
        vbase = s.VirtualAddress
        # Scan for E8 opcodes
        i = start
        while i < end - 5:
            if data[i] == 0xE8:
                rel = struct.unpack("<i", data[i + 1:i + 5])[0]
                src_rva = vbase + (i - start)
                tgt_rva = src_rva + 5 + rel
                if thunk_rva <= tgt_rva < thunk_end:
                    callers.append(src_rva)
            i += 1
    return callers


def main() -> int:
    t0 = time.time()
    dll = find_dll()
    if not dll:
        print("[eos-ac] EOSSDK-Win64-Shipping.dll not found; blocked", flush=True)
        with open(OUT_MD, "w", encoding="utf-8") as fh:
            fh.write("# EOS_AntiCheat Exports — BLOCKED\n\nEOSSDK-Win64-Shipping.dll not found on disk.\n")
        print("STATUS:blocked")
        return 0

    print(f"[eos-ac] using {dll}", flush=True)
    data = open(dll, "rb").read()
    pe = pefile.PE(data=data, fast_load=True)
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_EXPORT'],
    ])
    base = pe.OPTIONAL_HEADER.ImageBase

    # 1. Parse exports → filter EOS_AntiCheat
    matches: List[Dict[str, Any]] = []
    if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
        for exp in pe.DIRECTORY_ENTRY_EXPORT.symbols:
            if exp.name is None:
                continue
            name = exp.name.decode("latin-1", "ignore")
            if not name.startswith("EOS_AntiCheat"):
                continue
            matches.append({
                "name": name,
                "rva": exp.address,
                "va": base + exp.address,
                "ordinal": exp.ordinal,
            })
    print(f"[eos-ac] matched {len(matches)} EOS_AntiCheat* exports", flush=True)

    # 2. Classify each thunk
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    for m in matches:
        off = rva_to_offset(pe, m["rva"])
        if off is None:
            m["pattern"] = "no-mapping"
            m["slot"] = None
            m["raw_insns"] = []
            continue
        code = data[off:off + 0x40]
        pat, slot, insns = classify_thunk(md, code, m["va"])
        m["pattern"] = pat
        m["slot"] = slot
        m["raw_insns"] = insns

    # 3. Group by slot offset
    slot_map: Dict[Optional[int], List[str]] = defaultdict(list)
    for m in matches:
        slot_map[m["slot"]].append(m["name"])

    # 4. Group by interface prefix
    iface_prefixes = {
        "EOS_AntiCheatClient_": [],
        "EOS_AntiCheatServer_": [],
        "EOS_AntiCheatCommon_": [],
    }
    for m in matches:
        for pfx in iface_prefixes:
            if m["name"].startswith(pfx):
                iface_prefixes[pfx].append(m)
                break

    # 5/6. Scan for pointer-value hits + E8 rel32 callers per export
    total_hits = 0
    for m in matches:
        hits = scan_pointer_hits(data, m["va"])
        m["ptr_hits"] = hits
        total_hits += len(hits)

        tend = thunk_end_rva(md, data, pe, m["rva"])
        if tend is None:
            m["e8_callers"] = []
        else:
            m["e8_callers"] = scan_e8_callers(data, pe, m["rva"], tend)

    # most-hit export
    most_hit = max(matches, key=lambda x: len(x["ptr_hits"])) if matches else None

    # Emit markdown
    client_exports = [m for m in matches if m["name"].startswith("EOS_AntiCheatClient_")]
    server_exports = [m for m in matches if m["name"].startswith("EOS_AntiCheatServer_")]
    common_exports = [m for m in matches if m["name"].startswith("EOS_AntiCheatCommon_")]
    interfaces_identified = sum(1 for v in iface_prefixes.values() if v)
    unique_slots = sorted({m["slot"] for m in matches if m["slot"] is not None})

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EOS_AntiCheat Exports — Full Catalog + Caller Fanout\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write(f"Binary: `{dll}`\n")
        fh.write(f"Image base: `0x{base:016x}`\n\n")
        fh.write(f"- Total EOS_AntiCheat* exports: **{len(matches)}**\n")
        fh.write(f"- Unique vtable slot offsets: **{len(unique_slots)}**\n")
        fh.write(f"- Interfaces identified (non-empty prefix groups): **{interfaces_identified}** / 3\n")
        fh.write(f"- `EOS_AntiCheatClient_*`: **{len(client_exports)}**\n")
        fh.write(f"- `EOS_AntiCheatServer_*`: **{len(server_exports)}**\n")
        fh.write(f"- `EOS_AntiCheatCommon_*`: **{len(common_exports)}**\n")
        fh.write(f"- Total pointer-value hits across all exports: **{total_hits}**\n\n")

        fh.write("## Full export table\n\n")
        fh.write("| export | rva | va | pattern | slot | prefix | ptr_hits | e8_callers |\n")
        fh.write("|---|---|---|---|---|---|---:|---:|\n")
        for m in sorted(matches, key=lambda x: x["rva"]):
            pfx = next((p for p in iface_prefixes if m["name"].startswith(p)), "?")
            slot_s = f"0x{m['slot']:x}" if m["slot"] is not None else "-"
            fh.write(f"| `{m['name']}` | 0x{m['rva']:x} | 0x{m['va']:x} | "
                     f"{m['pattern']} | {slot_s} | {pfx} | "
                     f"{len(m['ptr_hits'])} | {len(m['e8_callers'])} |\n")
        fh.write("\n")

        fh.write("## Interface groupings\n\n")
        for pfx, lst in iface_prefixes.items():
            if not lst:
                fh.write(f"### `{pfx}*` — (none)\n\n")
                continue
            slots = sorted({m["slot"] for m in lst if m["slot"] is not None})
            fh.write(f"### `{pfx}*` ({len(lst)} exports, {len(slots)} unique slots)\n\n")
            fh.write("Slots: " + ", ".join(f"0x{s:x}" for s in slots) + "\n\n")
            fh.write("| export | slot | pattern |\n|---|---|---|\n")
            for m in sorted(lst, key=lambda x: (x["slot"] if x["slot"] is not None else -1)):
                ss = f"0x{m['slot']:x}" if m["slot"] is not None else "-"
                fh.write(f"| `{m['name']}` | {ss} | {m['pattern']} |\n")
            fh.write("\n")

        fh.write("## Slot collisions (multiple exports sharing a slot)\n\n")
        coll = {k: v for k, v in slot_map.items() if k is not None and len(v) > 1}
        if not coll:
            fh.write("_None — each slot used by at most one export (expected for well-formed interfaces)._\n\n")
        else:
            for slot, names in sorted(coll.items()):
                fh.write(f"- `0x{slot:x}`: {', '.join(names)}\n")
            fh.write("\n")

        fh.write("## Pointer-value hits per export\n\n")
        fh.write("Counts of 64-bit occurrences of each export's VA anywhere in the DLL (indirect-dispatch tables, .rdata refs).\n\n")
        fh.write("| export | hit_count | first_offsets |\n|---|---:|---|\n")
        for m in sorted(matches, key=lambda x: -len(x["ptr_hits"])):
            offs = ", ".join(f"0x{o:x}" for o in m["ptr_hits"][:4])
            fh.write(f"| `{m['name']}` | {len(m['ptr_hits'])} | {offs} |\n")
        fh.write("\n")

        fh.write("## E8 rel32 intra-module callers (per thunk)\n\n")
        any_e8 = False
        fh.write("| export | caller_count | caller_rvas (first 5) |\n|---|---:|---|\n")
        for m in sorted(matches, key=lambda x: -len(x["e8_callers"])):
            if m["e8_callers"]:
                any_e8 = True
            rvas = ", ".join(f"0x{r:x}" for r in m["e8_callers"][:5])
            fh.write(f"| `{m['name']}` | {len(m['e8_callers'])} | {rvas} |\n")
        if not any_e8:
            fh.write("\n_No intra-EOSSDK E8 calls to any AntiCheat thunk — thunks are externally dispatched only._\n")
        fh.write("\n")

        if most_hit is not None:
            fh.write("## Most-referenced export\n\n")
            fh.write(f"- **{most_hit['name']}** — {len(most_hit['ptr_hits'])} pointer-value hits, "
                     f"slot={('0x%x' % most_hit['slot']) if most_hit['slot'] is not None else '-'}\n\n")

    print(f"[eos-ac] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    print(f"COUNTS exports={len(matches)} slots={len(unique_slots)} "
          f"ifaces={interfaces_identified} ptr_hits={total_hits} "
          f"client={len(client_exports)} server={len(server_exports)} common={len(common_exports)}")
    if most_hit is not None:
        print(f"MOST_HIT {most_hit['name']} {len(most_hit['ptr_hits'])}")
    print("STATUS:shipped")
    return 0


if __name__ == "__main__":
    sys.exit(main())
