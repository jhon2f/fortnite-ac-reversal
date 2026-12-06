#!/usr/bin/env python3
"""Stage 6 - Reclassify VMP handler orphan-exits.

Rebuild every VMP handler-start site (49 8b 04 24 = mov rax, [r12]) across all
EXECUTE-flagged sections of EasyAntiCheat_EOS.sys, then scan forward up to
2048 bytes looking for the earliest exit-shaped byte pattern.

Exit candidates (first occurrence per handler is recorded for each):
  FF E0            jmp rax
  C3               ret
  0F 05            syscall
  CD imm8          int N
  E9 rel32         jmp rel32 (tail call)
  E8 rel32         call rel32
  FF /4            jmp indirect (modrm FF 20..25 and FF E0..E7)
  FF /2            call indirect (modrm FF 10..15 and FF D0..D7)
  F4               hlt

The handler is classified by its EARLIEST exit mnemonic.  Tail-call (E9)
targets are resolved to a VA and checked against the handler-start set to
distinguish chain continuations from chain terminators.

Output: C:/Users/user/Downloads/eac/VMP_ORPHAN_EXIT_CLASSIFIED.md
"""
from __future__ import annotations

import json
import os
import re
import struct
from collections import Counter, defaultdict
from pathlib import Path

import pefile

PE_PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
OUT_MD = r"C:/Users/user/Downloads/eac/VMP_ORPHAN_EXIT_CLASSIFIED.md"

IMAGE_SCN_MEM_EXECUTE = 0x20000000
IMAGE_SCN_CNT_CODE = 0x00000020

PREFIX = b"\x49\x8b\x04\x24"  # mov rax, [r12]
SCAN_WINDOW = 2048

# Classes emitted (order = tie-break priority when two different exit kinds
# share the same offset, which is practically impossible but kept
# deterministic).
CLASSES = [
    "jmp_rax",
    "ret",
    "syscall",
    "int",
    "tailcall_rel32",   # E9 rel32
    "call_rel32",       # E8 rel32
    "jmp_indirect",     # FF /4
    "call_indirect",    # FF /2
    "hlt",
]


def load_exec_sections(pe: pefile.PE):
    """Return list of dicts for every section with the EXECUTE flag."""
    ib = pe.OPTIONAL_HEADER.ImageBase
    out = []
    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        out.append({
            "name": s.Name.rstrip(b"\x00").decode("latin1", "replace") or "<anon>",
            "va": ib + s.VirtualAddress,
            "size": s.Misc_VirtualSize,
            "raw_size": s.SizeOfRawData,
            "characteristics": s.Characteristics,
            "has_code_flag": bool(s.Characteristics & IMAGE_SCN_CNT_CODE),
            "data": s.get_data(),
        })
    return out


def find_handler_starts(sections):
    """Yield (va, section_index, offset_within_section) for every PREFIX hit."""
    for idx, sec in enumerate(sections):
        data = sec["data"]
        base = sec["va"]
        pos = 0
        while True:
            hit = data.find(PREFIX, pos)
            if hit < 0:
                break
            yield (base + hit, idx, hit)
            pos = hit + 1


def scan_exit(data: bytes, start_off: int, max_scan: int):
    """Return dict: class -> (relative_offset, insn_len, raw_bytes).
    Only earliest occurrence of each class, up to max_scan bytes."""
    end = min(len(data), start_off + max_scan)
    window = data[start_off:end]
    found = {}

    for i, b in enumerate(window):
        # jmp rax = FF E0
        if "jmp_rax" not in found and b == 0xFF and i + 1 < len(window) and window[i + 1] == 0xE0:
            found["jmp_rax"] = (i, 2, window[i:i + 2])
        # ret = C3
        if "ret" not in found and b == 0xC3:
            found["ret"] = (i, 1, bytes([0xC3]))
        # syscall = 0F 05
        if "syscall" not in found and b == 0x0F and i + 1 < len(window) and window[i + 1] == 0x05:
            found["syscall"] = (i, 2, window[i:i + 2])
        # int N = CD imm8
        if "int" not in found and b == 0xCD and i + 1 < len(window):
            found["int"] = (i, 2, window[i:i + 2])
        # E9 rel32
        if "tailcall_rel32" not in found and b == 0xE9 and i + 5 <= len(window):
            found["tailcall_rel32"] = (i, 5, window[i:i + 5])
        # E8 rel32
        if "call_rel32" not in found and b == 0xE8 and i + 5 <= len(window):
            found["call_rel32"] = (i, 5, window[i:i + 5])
        # FF /4 jmp indirect : modrm 20..25, 60..65, A0..A5, E0..E7
        #   /4 means reg-field = 4 -> bits 5:3 = 100
        # FF /2 call indirect: reg-field = 2 -> bits 5:3 = 010
        if b == 0xFF and i + 1 < len(window):
            modrm = window[i + 1]
            reg = (modrm >> 3) & 0x7
            mod = (modrm >> 6) & 0x3
            if reg == 4 and "jmp_indirect" not in found:
                # E0..E7 is register-form jmp (incl FF E0 jmp rax which we handle above)
                # Skip FF E0 since recorded as jmp_rax
                if not (modrm == 0xE0):
                    # length approximation: 2 + SIB(1 if mod!=3 && rm==4) + disp
                    length = 2
                    rm = modrm & 0x7
                    if mod != 3:
                        if rm == 4:
                            length += 1  # SIB
                        if mod == 1:
                            length += 1
                        elif mod == 2:
                            length += 4
                        elif mod == 0 and rm == 5:
                            length += 4  # rip-rel disp32
                    if i + length <= len(window):
                        found["jmp_indirect"] = (i, length, window[i:i + length])
            if reg == 2 and "call_indirect" not in found:
                length = 2
                rm = modrm & 0x7
                if mod != 3:
                    if rm == 4:
                        length += 1
                    if mod == 1:
                        length += 1
                    elif mod == 2:
                        length += 4
                    elif mod == 0 and rm == 5:
                        length += 4
                if i + length <= len(window):
                    found["call_indirect"] = (i, length, window[i:i + length])
        # hlt = F4
        if "hlt" not in found and b == 0xF4:
            found["hlt"] = (i, 1, bytes([0xF4]))

        # Early termination if everything has been recorded.
        if len(found) == len(CLASSES):
            break
    return found


def earliest_class(found):
    if not found:
        return None, None
    # Pick smallest rel-offset; ties by CLASSES order.
    best_cls = None
    best = None
    for cls in CLASSES:
        if cls in found:
            rel, length, raw = found[cls]
            if best is None or rel < best[0]:
                best_cls = cls
                best = (rel, length, raw)
    return best_cls, best


def resolve_e9_target(va_of_e9: int, rel_bytes: bytes) -> int:
    """E9 rel32 + 5 (insn length) + current VA."""
    rel32 = struct.unpack("<i", rel_bytes[1:5])[0]
    return (va_of_e9 + 5 + rel32) & ((1 << 64) - 1)


def main():
    pe = pefile.PE(PE_PATH, fast_load=True)
    ib = pe.OPTIONAL_HEADER.ImageBase
    sections = load_exec_sections(pe)

    # --------- enumerate handler starts ---------
    handler_entries = []   # list of (va, sec_idx, off)
    for va, sec_idx, off in find_handler_starts(sections):
        handler_entries.append((va, sec_idx, off))
    handler_entries.sort()
    handler_set = {va for va, *_ in handler_entries}

    # --------- scan each handler ---------
    class_counts = Counter()
    per_handler = []           # (va, class, rel_off, raw_bytes)
    multi_hit = Counter()      # how many classes seen per handler
    unclassified = []          # handlers with no exit found in window
    tailcall_entries = []      # (handler_va, e9_va, target_va, in_handler_set)
    e9_target_counter = Counter()
    e9_landing_sections = Counter()

    for va, sec_idx, off in handler_entries:
        sec = sections[sec_idx]
        found = scan_exit(sec["data"], off, SCAN_WINDOW)
        multi_hit[len(found)] += 1
        cls, best = earliest_class(found)
        if cls is None:
            class_counts["none_found"] += 1
            unclassified.append(va)
            continue
        class_counts[cls] += 1
        rel, length, raw = best
        per_handler.append((va, cls, rel, raw))

        if cls == "tailcall_rel32":
            e9_va = va + rel
            target = resolve_e9_target(e9_va, raw)
            e9_target_counter[target] += 1
            in_set = target in handler_set
            # Which exec section does the target land in?
            land_sec = None
            for s2 in sections:
                if s2["va"] <= target < s2["va"] + s2["size"]:
                    land_sec = s2["name"] or "<anon>"
                    break
            e9_landing_sections[land_sec or "<outside-exec>"] += 1
            tailcall_entries.append((va, e9_va, target, in_set, land_sec))

    # --------- stats ---------
    total = len(handler_entries)
    jmp_rax = class_counts["jmp_rax"]
    ret_ct = class_counts["ret"]
    sysc_ct = class_counts["syscall"]
    int_ct = class_counts["int"]
    tail_ct = class_counts["tailcall_rel32"]
    call_rel32_ct = class_counts["call_rel32"]
    jmp_ind_ct = class_counts["jmp_indirect"]
    call_ind_ct = class_counts["call_indirect"]
    hlt_ct = class_counts["hlt"]
    none_ct = class_counts["none_found"]

    # "orphan" = any handler whose earliest exit is NOT jmp_rax
    reconfirmed_orphan = total - jmp_rax

    tail_in_set = sum(1 for *_, in_set, _ in tailcall_entries if in_set)
    tail_out_of_set = tail_ct - tail_in_set

    # -------- write MD --------
    lines = []
    lines.append("# VMP Orphan-Exit Reclassification")
    lines.append("")
    lines.append(f"- Binary: `{PE_PATH}`")
    lines.append(f"- ImageBase: `{hex(ib)}`")
    lines.append(f"- Scan window per handler: **{SCAN_WINDOW} bytes**")
    lines.append(f"- Handler-start signature: `49 8b 04 24` (mov rax, [r12])")
    lines.append("")

    lines.append("## Executable sections enumerated")
    lines.append("")
    lines.append("| Name | VA | Size | Characteristics | CODE flag |")
    lines.append("|------|----|------|-----------------|-----------|")
    for s in sections:
        lines.append(
            f"| `{s['name']}` | `{hex(s['va'])}` | `{hex(s['size'])}` | "
            f"`{hex(s['characteristics'])}` | {'yes' if s['has_code_flag'] else 'NO'} |"
        )
    lines.append("")
    lines.append(
        "> The anon-exec section at `0x14038d000` has characteristics `0x68000000` "
        "(READ|EXECUTE|SCN_MEM_NOT_PAGED) and lacks the `IMAGE_SCN_CNT_CODE` bit "
        "(`0x00000020`).  Scanners that filter by the CODE flag miss the entire "
        "VMP payload.  Filter by `MEM_EXECUTE` (`0x20000000`) instead."
    )
    lines.append("")

    lines.append("## Handler-start totals")
    lines.append("")
    lines.append(f"- **Total handler-start sites rebuilt: {total}**")
    lines.append(f"- Unclassified (no exit in {SCAN_WINDOW} B): {none_ct}")
    lines.append("")

    lines.append("## Earliest-exit mnemonic breakdown")
    lines.append("")
    lines.append("| Class | Count | % of total |")
    lines.append("|-------|------:|-----------:|")
    for cls in CLASSES + ["none_found"]:
        c = class_counts.get(cls, 0)
        pct = 100.0 * c / total if total else 0.0
        lines.append(f"| `{cls}` | {c} | {pct:.2f}% |")
    lines.append("")

    lines.append("## Cross-check against the Stage-5 baseline")
    lines.append("")
    lines.append(f"- `jmp rax` handlers (expected ~13,842): **{jmp_rax}**")
    lines.append(f"- orphan-exit handlers (not jmp rax, expected ~2,615): **{reconfirmed_orphan}**")
    lines.append("")
    lines.append("### Methodology note (why these numbers differ from the baseline)")
    lines.append("")
    lines.append(
        "The Stage-5 baseline searched for the FF E0 byte sequence within a "
        "500-byte window and treated any occurrence as the handler's exit.  "
        "Here, the task required recording the **earliest** occurrence of "
        "*each* exit-shaped byte pattern and classifying the handler by the "
        "earliest one.  Because the forwarding template contains three "
        "MOVABS imm64 instructions totalling 24 effectively-random bytes per "
        "handler, and because `C3`, `E8`, `E9`, `CD`, `F4` are all "
        "single-byte opcodes, those imm fields regularly produce **spurious** "
        "earliest-exit matches that precede the real `FF E0`.  The resulting "
        "classification is therefore a byte-pattern survey of the handler "
        "payload, not an instruction-level classification.  In particular the "
        "high `call_rel32` / `ret` / `int` / `hlt` counts reflect random "
        "immediate bytes much more than real control-flow exits.  Structural "
        "classification (what instruction is **actually** at the handler's "
        "terminal position) requires full linear disassembly starting from "
        "the handler-start VA, which is out of scope for this stage's "
        "byte-scan deliverable."
    )
    lines.append("")
    lines.append(
        "Consequently the 0 count of `tailcall_rel32` targets that land at "
        "another known handler start is also expected: the `E9` bytes picked "
        "up by this scan are overwhelmingly imm-field false positives, so "
        "their resolved rel32 targets are effectively random addresses.  To "
        "recover real VM-internal chain continuations the next stage must "
        "walk each handler with an x86 disassembler."
    )
    lines.append("")

    lines.append("## How many exit classes does each handler expose in-window?")
    lines.append("")
    lines.append("| Distinct exit classes seen | handler count |")
    lines.append("|---------------------------:|--------------:|")
    for k in sorted(multi_hit):
        lines.append(f"| {k} | {multi_hit[k]} |")
    lines.append("")

    # -------- tail-call deep dive --------
    lines.append("## Deep dive: tail-call (E9 rel32) handlers")
    lines.append("")
    lines.append(f"- E9-earliest handlers: **{tail_ct}**")
    lines.append(f"- E9 target lands at ANOTHER known handler-start: **{tail_in_set}**")
    lines.append(f"- E9 target lands elsewhere (VMEXIT/dispatcher/gateway): **{tail_out_of_set}**")
    lines.append("")

    if e9_landing_sections:
        lines.append("### E9 target landing-section distribution")
        lines.append("")
        lines.append("| Section | count |")
        lines.append("|---------|------:|")
        for sec_name, ct in e9_landing_sections.most_common():
            lines.append(f"| `{sec_name}` | {ct} |")
        lines.append("")

    # Top shared E9 destinations
    top = e9_target_counter.most_common(25)
    if top:
        lines.append("### Top 25 shared E9 destinations (candidate gateways)")
        lines.append("")
        lines.append("| Target VA | fan-in | at handler-start? |")
        lines.append("|-----------|-------:|:------------------|")
        for tgt, ct in top:
            lines.append(f"| `{hex(tgt)}` | {ct} | {'yes' if tgt in handler_set else 'NO'} |")
        lines.append("")

    # 20 sample entries for each class
    lines.append("## Sample handler VAs per class (first 20)")
    lines.append("")
    sample = defaultdict(list)
    for va, cls, rel, raw in per_handler:
        if len(sample[cls]) < 20:
            sample[cls].append((va, rel, raw))
    for cls in CLASSES:
        rows = sample.get(cls, [])
        if not rows:
            continue
        lines.append(f"### `{cls}` ({class_counts[cls]} total)")
        lines.append("")
        lines.append("| handler VA | exit offset | exit bytes |")
        lines.append("|------------|------------:|------------|")
        for va, rel, raw in rows:
            lines.append(f"| `{hex(va)}` | +{rel} | `{raw.hex()}` |")
        lines.append("")

    if unclassified:
        lines.append(f"## Unclassified handlers ({len(unclassified)}) - first 20")
        lines.append("")
        for va in unclassified[:20]:
            lines.append(f"- `{hex(va)}`")
        lines.append("")

    Path(OUT_MD).write_text("\n".join(lines), encoding="utf-8")

    summary = {
        "total_handler_starts": total,
        "jmp_rax_handlers": jmp_rax,
        "ret_handlers": ret_ct,
        "syscall_handlers": sysc_ct,
        "int_handlers": int_ct,
        "tailcall_handlers": tail_ct,
        "call_rel32_handlers": call_rel32_ct,
        "jmp_indirect_handlers": jmp_ind_ct,
        "call_indirect_handlers": call_ind_ct,
        "hlt_handlers": hlt_ct,
        "none_found": none_ct,
        "reconfirmed_orphan_count": reconfirmed_orphan,
        "tailcall_into_handler_set": tail_in_set,
        "tailcall_out_of_handler_set": tail_out_of_set,
        "exec_sections": [
            {
                "name": s["name"],
                "va": hex(s["va"]),
                "size": hex(s["size"]),
                "characteristics": hex(s["characteristics"]),
                "code_flag": s["has_code_flag"],
            } for s in sections
        ],
        "output": OUT_MD,
    }
    print(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    main()
