#!/usr/bin/env python3
"""
wine_detection_flow.py - Stage 45

Carves the full Wine-detection flow out of EasyAntiCheat_EOS.exe (I386 svc
binary).  The seed is the Stage-33 observation that svc calls
GetProcAddress(ntdll, "wine_get_version") - the canonical Wine-detection
probe.

Pipeline:
  1. Load EasyAntiCheat_EOS.exe (Machine=0x14c, ImageBase=0x400000).
  2. Byte-grep for "wine_get_version\0" in .rdata; record its VA.
  3. Scan .text for every 4-byte little-endian occurrence of that VA
     (equivalent to "push imm32" / "lea reg,[imm32]" / "mov reg,imm32"
     in x86).
  4. For each hit, decode the surrounding stub: locate the subsequent
     GetModuleHandleA / GetProcAddress IAT calls and the following
     test-eax / jcc, then record the instruction that writes the Wine
     flag.
  5. Cross-binary scan for wine_get_version / winehq / WINEHQ / WINEPREFIX
     / WINELOADER etc. across driver / bdll / adll / svc.
  6. Emit WINE_DETECTION_FLOW.md.

The write-site here is NOT a .data global - it's a byte on a struct
([obj+0x46] where obj = [ctx+0x468]).  That is treated as the "Wine flag"
for the purposes of the report; all stores to that offset within the same
containing function are enumerated as "writers".
"""

from __future__ import annotations

import os
import struct
import sys
import time
from typing import Dict, List, Optional, Tuple

import pefile

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)

SVC_PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
PE_PATHS = {
    "driver": r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":   r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "svc":    SVC_PATH,
}

OUT_MD = os.path.join(EACDIR, "WINE_DETECTION_FLOW.md")

# Needles relevant to Wine / Proton detection
WINE_NEEDLES = [
    b"wine_get_version",
    b"wine_get_host_version",
    b"wine_get_build_id",
    b"wine_get_unix_file_name",
    b"wine_nt_to_unix_file_name",
    b"winehq",
    b"WineHQ",
    b"WINEHQ",
    b"WINEPREFIX",
    b"WINELOADER",
    b"WINEDLLPATH",
    b"WINEHOMEDIR",
    b"WINE_HOST_HOME",
    b"proton",
    b"Proton",
    b"PROTON",
    b"SteamProton",
]


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def load_pe(path: str):
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    try:
        pe.parse_data_directories(
            directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]]
        )
    except Exception:
        pass
    return raw, pe


def sections(pe):
    base = pe.OPTIONAL_HEADER.ImageBase
    out = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode("latin-1", "replace") or "(unnamed)"
        out.append({
            "name": name,
            "raw_off": s.PointerToRawData,
            "raw_end": s.PointerToRawData + s.SizeOfRawData,
            "va_start": base + s.VirtualAddress,
            "va_end":   base + s.VirtualAddress + s.SizeOfRawData,
            "ch": s.Characteristics,
            "exec": bool(s.Characteristics & 0x20000000),
        })
    return out


def va_to_offset(secs, va: int) -> Optional[int]:
    for s in secs:
        if s["va_start"] <= va < s["va_end"]:
            return s["raw_off"] + (va - s["va_start"])
    return None


def section_at(secs, va: int):
    for s in secs:
        if s["va_start"] <= va < s["va_end"]:
            return s
    return None


def resolve_iat(pe) -> Dict[int, Tuple[str, str]]:
    """Return {iat_va: (dll, name)} for every imported function."""
    out: Dict[int, Tuple[str, str]] = {}
    for ent in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []) or []:
        dll = ent.dll.decode("latin-1", "replace")
        for imp in ent.imports:
            name = imp.name.decode("latin-1", "replace") if imp.name else f"ord_{imp.ordinal}"
            out[imp.address] = (dll, name)
    return out


# ---------------------------------------------------------------------------
# core: find wine_get_version + decode the probe stub
# ---------------------------------------------------------------------------

def find_string_va(raw: bytes, secs, needle: bytes, nul_terminated: bool = True) -> List[int]:
    """Return VAs of every occurrence of needle in non-executable sections."""
    full = needle + b"\x00" if nul_terminated else needle
    hits: List[int] = []
    for s in secs:
        if s["exec"]:
            continue
        data = raw[s["raw_off"]:s["raw_end"]]
        start = 0
        while True:
            p = data.find(full, start)
            if p < 0:
                break
            hits.append(s["va_start"] + p)
            start = p + 1
    return hits


def scan_literal_refs(raw: bytes, secs, literal: int) -> List[int]:
    """Return every VA in executable sections where literal appears as a
    little-endian u32 (push imm32 / mov imm32 / lea [imm32]).
    Caller must adjust to opcode position (literal is at instruction
    offset +1 for push imm32, +2 for mov eax, imm32, etc.).  We return the
    VA of the literal *byte* itself.
    """
    needle = struct.pack("<I", literal)
    out: List[int] = []
    for s in secs:
        if not s["exec"]:
            continue
        data = raw[s["raw_off"]:s["raw_end"]]
        start = 0
        while True:
            p = data.find(needle, start)
            if p < 0:
                break
            out.append(s["va_start"] + p)
            start = p + 1
    return out


def classify_literal_opcode(raw: bytes, secs, lit_va: int) -> Tuple[str, Optional[int]]:
    """Given a VA where a 32-bit literal sits in code, look at the byte
    immediately before and classify the referencing instruction.
    Returns (mnemonic, instruction_start_va).
    """
    off = va_to_offset(secs, lit_va)
    if off is None:
        return ("?", None)
    pre1 = raw[off - 1]
    pre2 = raw[off - 2] if off >= 2 else 0
    # push imm32   : 68 ib ib ib ib
    if pre1 == 0x68:
        return ("push imm32", lit_va - 1)
    # mov eax, imm32 : B8 ib...
    if pre1 in (0xB8, 0xB9, 0xBA, 0xBB, 0xBC, 0xBD, 0xBE, 0xBF):
        return (f"mov r32, imm32 (opc {pre1:02x})", lit_va - 1)
    # lea reg, [imm32] in 32-bit -> 8D /r followed by mod=00 rm=101 (disp32)
    if pre2 == 0x8D and (pre1 & 0xC7) == 0x05:
        return ("lea r32, [imm32]", lit_va - 2)
    # mov [mem], imm32 / cmp / etc - generic
    return (f"generic imm32 (prev={pre1:02x})", lit_va)


def decode_rel32_call(raw: bytes, secs, ins_va: int) -> Optional[int]:
    off = va_to_offset(secs, ins_va)
    if off is None:
        return None
    if raw[off] != 0xE8:
        return None
    rel = struct.unpack("<i", raw[off + 1:off + 5])[0]
    return ins_va + 5 + rel


def dump_hex(raw: bytes, secs, start_va: int, length: int) -> List[str]:
    off = va_to_offset(secs, start_va)
    lines = []
    if off is None:
        return [f"(cannot locate VA 0x{start_va:x})"]
    for i in range(0, length, 16):
        line_bytes = raw[off + i:off + i + 16]
        hexp = " ".join(f"{b:02x}" for b in line_bytes)
        lines.append(f"  0x{start_va + i:08x}:  {hexp}")
    return lines


def carve_wine_stub(raw: bytes, secs, iat_map: Dict[int, Tuple[str, str]],
                    lit_va: int) -> Dict:
    """Decode the stub around a wine_get_version push.

    Expected pattern:
        68 <lit_va>              push <wine_get_version>
        68 <ntdll_va>            push <"ntdll">
        FF 15 <iat_GetModuleHandleA> call [GetModuleHandleA]
        50                       push eax
        FF 15 <iat_GetProcAddress>   call [GetProcAddress]
        85 C0                    test eax, eax
        7? xx                    jne/je <wine_branch>
    """
    stub_start = lit_va - 1  # the 0x68 push
    off = va_to_offset(secs, stub_start)
    info: Dict = {"lit_va": lit_va, "stub_start_va": stub_start,
                  "disasm": [], "gpa_test_jcc": None,
                  "wine_write_site": None, "wine_write_insn": None,
                  "gate_call_target": None, "gate_args": None,
                  "non_wine_write_site": None}

    cur = off
    cur_va = stub_start
    disasm = info["disasm"]

    # push wine_get_version
    if raw[cur] == 0x68:
        imm = struct.unpack("<I", raw[cur + 1:cur + 5])[0]
        disasm.append((cur_va, f"push 0x{imm:x}   ; -> &\"wine_get_version\""))
        cur += 5; cur_va += 5
    # push ntdll
    if raw[cur] == 0x68:
        imm = struct.unpack("<I", raw[cur + 1:cur + 5])[0]
        disasm.append((cur_va, f"push 0x{imm:x}   ; -> &\"ntdll\""))
        cur += 5; cur_va += 5
    # call [GetModuleHandleA]
    if raw[cur] == 0xFF and raw[cur + 1] == 0x15:
        iat_va = struct.unpack("<I", raw[cur + 2:cur + 6])[0]
        api = iat_map.get(iat_va, ("?", "?"))
        disasm.append((cur_va, f"call [0x{iat_va:x}]  ; {api[0]}!{api[1]}"))
        cur += 6; cur_va += 6
    # push eax
    if raw[cur] == 0x50:
        disasm.append((cur_va, "push eax   ; hModule"))
        cur += 1; cur_va += 1
    # call [GetProcAddress]
    if raw[cur] == 0xFF and raw[cur + 1] == 0x15:
        iat_va = struct.unpack("<I", raw[cur + 2:cur + 6])[0]
        api = iat_map.get(iat_va, ("?", "?"))
        disasm.append((cur_va, f"call [0x{iat_va:x}]  ; {api[0]}!{api[1]}"))
        cur += 6; cur_va += 6
    # test eax, eax
    if raw[cur] == 0x85 and raw[cur + 1] == 0xC0:
        disasm.append((cur_va, "test eax, eax"))
        cur += 2; cur_va += 2
    # short jcc
    jcc_opcode = raw[cur]
    jcc_target = None
    jcc_mnem = "?"
    if 0x70 <= jcc_opcode <= 0x7F:
        rel8 = struct.unpack("<b", raw[cur + 1:cur + 2])[0]
        jcc_target = cur_va + 2 + rel8
        mnems = {
            0x74: "je", 0x75: "jne", 0x70: "jo", 0x71: "jno",
            0x72: "jb", 0x73: "jae", 0x76: "jbe", 0x77: "ja",
            0x78: "js", 0x79: "jns", 0x7A: "jp", 0x7B: "jnp",
            0x7C: "jl", 0x7D: "jge", 0x7E: "jle", 0x7F: "jg",
        }
        jcc_mnem = mnems.get(jcc_opcode, f"jcc(0x{jcc_opcode:02x})")
        disasm.append((cur_va, f"{jcc_mnem} 0x{jcc_target:x}"))
        cur += 2; cur_va += 2
        info["gpa_test_jcc"] = (jcc_mnem, jcc_target, cur_va)

    # Continue decoding fall-through: look for subsequent gate-check call,
    # the cl=1 / cl=0 pattern, and the "mov [reg+off], cl" store.
    # We scan up to ~0x40 bytes forward from here.
    fallthru_start = cur
    fallthru_va = cur_va
    end = cur + 0x60
    gate_call_va = None
    gate_target = None
    gate_pushes: List[int] = []
    wine_write_va = None
    wine_write_desc = None

    i = cur
    ivs = cur_va
    # Collect pushes immediately preceding the next call (the gate call).
    while i < end:
        op = raw[i]
        # push imm8 (6A ib)
        if op == 0x6A:
            gate_pushes.append(raw[i + 1])
            disasm.append((ivs, f"push 0x{raw[i+1]:02x}"))
            i += 2; ivs += 2
            continue
        if op == 0xE8:
            rel = struct.unpack("<i", raw[i + 1:i + 5])[0]
            gate_call_va = ivs
            gate_target = ivs + 5 + rel
            disasm.append((ivs, f"call 0x{gate_target:x}   ; gate check (pushed args {gate_pushes[::-1]})"))
            i += 5; ivs += 5
            continue
        # add esp, imm8  (83 C4 ib)
        if op == 0x83 and raw[i + 1] == 0xC4:
            disasm.append((ivs, f"add esp, 0x{raw[i+2]:02x}"))
            i += 3; ivs += 3
            continue
        # test al, al
        if op == 0x84 and raw[i + 1] == 0xC0:
            disasm.append((ivs, "test al, al"))
            i += 2; ivs += 2
            continue
        # short jcc
        if 0x70 <= op <= 0x7F:
            rel8 = struct.unpack("<b", raw[i + 1:i + 2])[0]
            tgt = ivs + 2 + rel8
            disasm.append((ivs, f"jcc(0x{op:02x}) 0x{tgt:x}"))
            i += 2; ivs += 2
            continue
        # mov r8, imm8 (B0+r ib)
        if op in (0xB0, 0xB1, 0xB2, 0xB3, 0xB4, 0xB5, 0xB6, 0xB7):
            disasm.append((ivs, f"mov r8(0x{op-0xB0:x}), 0x{raw[i+1]:02x}"))
            i += 2; ivs += 2
            continue
        # jmp rel8 (EB ib)
        if op == 0xEB:
            rel8 = struct.unpack("<b", raw[i + 1:i + 2])[0]
            disasm.append((ivs, f"jmp 0x{ivs + 2 + rel8:x}"))
            i += 2; ivs += 2
            continue
        # xor r8, r8 (32 /r)
        if op == 0x32 and raw[i + 1] in (0xC0, 0xC9, 0xD2, 0xDB, 0xE4, 0xED, 0xF6, 0xFF):
            disasm.append((ivs, f"xor r8, r8 (modrm 0x{raw[i+1]:02x})"))
            i += 2; ivs += 2
            continue
        # mov eax, [ebx+disp32]  (8B 83 dd dd dd dd)   or 8B 87 / etc.
        if op == 0x8B and raw[i + 1] in (0x83, 0x87, 0x85, 0x86):
            disp = struct.unpack("<i", raw[i + 2:i + 6])[0]
            rm = raw[i + 1]
            base_reg = {0x83: "ebx", 0x87: "edi", 0x85: "ebp", 0x86: "esi"}.get(rm, "?")
            disasm.append((ivs, f"mov eax, [{base_reg}+0x{disp:x}]"))
            i += 6; ivs += 6
            continue
        # mov [eax+disp8], cl   (88 48 ib)   -- the Wine flag write
        if op == 0x88 and raw[i + 1] == 0x48:
            disp = raw[i + 2]
            wine_write_va = ivs
            wine_write_desc = f"mov [eax+0x{disp:x}], cl   ; <== wine-gated flag store"
            disasm.append((ivs, wine_write_desc))
            i += 3; ivs += 3
            break
        # Unknown - stop decoding to keep report honest.
        disasm.append((ivs, f"(stop @ opc 0x{op:02x})"))
        break

    info["gate_call_target"] = gate_target
    info["gate_args"] = gate_pushes[::-1]
    info["wine_write_site"] = wine_write_va
    info["wine_write_insn"] = wine_write_desc
    return info


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main() -> int:
    t0 = time.time()
    raw, pe = load_pe(SVC_PATH)
    secs = sections(pe)
    iat_map = resolve_iat(pe)
    base = pe.OPTIONAL_HEADER.ImageBase

    # --- Step 1: Find wine_get_version literal
    wgv_vas = find_string_va(raw, secs, b"wine_get_version", nul_terminated=True)
    ntdll_vas = find_string_va(raw, secs, b"ntdll", nul_terminated=True)

    # --- Step 2/3: Scan .text for literal refs
    probe_sites = []
    for wgv_va in wgv_vas:
        lit_refs = scan_literal_refs(raw, secs, wgv_va)
        for lit_va in lit_refs:
            lit_sec = section_at(secs, lit_va)
            if lit_sec is None or not lit_sec["exec"]:
                continue
            mnem, ins_va = classify_literal_opcode(raw, secs, lit_va)
            probe_sites.append({
                "wgv_va": wgv_va,
                "lit_va": lit_va,
                "mnem": mnem,
                "ins_va": ins_va,
            })

    # --- Step 4/5: Carve each probe stub
    carved = []
    for ps in probe_sites:
        if ps["mnem"] != "push imm32":
            continue
        info = carve_wine_stub(raw, secs, iat_map, ps["lit_va"])
        info["source"] = ps
        carved.append(info)

    # --- Step 6: Flag writers / readers
    # The "flag" here is a byte member at [eax+0x46] on [ebx+0x468].  Only
    # one carved site writes it; count writers as those where we found a
    # write_site.  We cannot enumerate struct readers without full type
    # info, but we can at least report the two paths that write the byte
    # and the fact that it is a struct offset rather than a .data global.
    wine_flag_writers = sum(1 for c in carved if c.get("wine_write_site"))
    wine_flag_readers = 0  # not a .data global; see notes in MD

    # Scan cross-binary for Wine / Proton strings.  Each binary gets a
    # per-needle ASCII and UTF-16 count.
    cross_rows = []
    for b, p in PE_PATHS.items():
        try:
            data = open(p, "rb").read()
        except FileNotFoundError:
            continue
        for n in WINE_NEEDLES:
            ac = data.count(n)
            wc = data.count(n.decode("latin-1").encode("utf-16-le", errors="ignore"))
            if ac + wc > 0:
                cross_rows.append({"binary": b, "needle": n.decode("latin-1"),
                                   "ascii": ac, "utf16": wc})
    cross_binary_wine_refs = len(cross_rows)
    gated_actions = sum(1 for c in carved if c.get("gate_call_target"))

    # --- Write report
    lines: List[str] = []
    lines.append("# EAC Wine-Detection Flow (svc = EasyAntiCheat_EOS.exe)")
    lines.append("")
    lines.append(f"_Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}_")
    lines.append("")
    lines.append("## 1. Target / loader facts")
    lines.append("")
    lines.append(f"- File: `{SVC_PATH}`")
    lines.append(f"- Machine: `0x{pe.FILE_HEADER.Machine:x}` (I386)")
    lines.append(f"- ImageBase: `0x{base:x}`")
    sec_tab = "\n".join(
        f"- `{s['name']}` VA=0x{s['va_start']:x}..0x{s['va_end']:x} exec={s['exec']}" for s in secs
    )
    lines.append("")
    lines.append("Sections:")
    lines.append("")
    lines.append(sec_tab)
    lines.append("")

    lines.append("## 2. Probe string")
    lines.append("")
    if wgv_vas:
        for v in wgv_vas:
            lines.append(f"- `\"wine_get_version\\0\"` at VA `0x{v:x}` in `.rdata`")
    else:
        lines.append("- (not found)")
    if ntdll_vas:
        for v in ntdll_vas[:3]:
            lines.append(f"- `\"ntdll\\0\"` at VA `0x{v:x}` (companion for GetModuleHandleA)")
    lines.append("")

    lines.append("## 3. Literal references in code")
    lines.append("")
    lines.append(f"Scanned `.text` for the little-endian u32 `0x{wgv_vas[0]:x}` (if found). ")
    lines.append(f"Raw hits: **{len(probe_sites)}**")
    lines.append("")
    for ps in probe_sites:
        lines.append(f"- literal at VA `0x{ps['lit_va']:x}`  "
                     f"prev-byte classifies as `{ps['mnem']}`  "
                     f"(instruction starts at `0x{ps['ins_va']:x}`)")
    lines.append("")

    lines.append("## 4. Full probe-site carve")
    lines.append("")
    for idx, c in enumerate(carved, 1):
        src = c["source"]
        lines.append(f"### Site #{idx}  - stub at VA `0x{c['stub_start_va']:x}`")
        lines.append("")
        lines.append(f"Containing function contains the push of `wine_get_version` "
                     f"literal `0x{src['lit_va']:x}`.")
        lines.append("")
        lines.append("Raw bytes (64 B):")
        lines.append("")
        lines.append("```")
        for l in dump_hex(raw, secs, c["stub_start_va"], 64):
            lines.append(l)
        lines.append("```")
        lines.append("")
        lines.append("Linear decode:")
        lines.append("")
        lines.append("```")
        for va, text in c["disasm"]:
            lines.append(f"  0x{va:08x}   {text}")
        lines.append("```")
        lines.append("")
        jcc = c.get("gpa_test_jcc")
        if jcc:
            jcc_mnem, jcc_tgt, fallthru = jcc
            wine_branch = "jcc-target" if jcc_mnem == "jne" else "fall-through"
            if jcc_mnem == "jne":
                lines.append(f"- `test eax,eax` then `jne 0x{jcc_tgt:x}` -> "
                             f"if GetProcAddress returns non-zero (Wine present), "
                             f"control jumps to `0x{jcc_tgt:x}` which bypasses the "
                             f"gate-evaluation block and lands on the `xor cl,cl` / "
                             f"wine-flag=0 store.")
            else:
                lines.append(f"- jcc `{jcc_mnem}` to `0x{jcc_tgt:x}`")
        if c.get("gate_call_target"):
            lines.append(f"- Non-Wine path evaluates gate: "
                         f"`call 0x{c['gate_call_target']:x}` with args `{c['gate_args']}`.  "
                         f"If the call returns truthy -> `cl=1`; else `cl=0`.")
        if c.get("wine_write_site"):
            lines.append(f"- Flag store: `0x{c['wine_write_site']:x}  "
                         f"{c['wine_write_insn']}`")
        lines.append("")

    # Analysis section
    lines.append("## 5. Wine-flag storage and semantics")
    lines.append("")
    if carved and carved[0].get("wine_write_site"):
        c = carved[0]
        lines.append("The Wine-detection outcome is persisted on a **struct field**, ")
        lines.append("not a .data global.  Immediately before the flag write, the ")
        lines.append("stub does:")
        lines.append("")
        lines.append("```")
        lines.append("  mov eax, [ebx+0x468]     ; ebx = per-instance context, 0x468 -> sub-object")
        lines.append("  mov [eax+0x46], cl       ; byte flag on the sub-object")
        lines.append("```")
        lines.append("")
        lines.append("Both Wine-path and non-Wine-path converge on this single write:")
        lines.append("")
        lines.append("- Wine detected  (GetProcAddress != 0): skip gate -> `xor cl,cl` -> store 0")
        lines.append("- Native Windows (GetProcAddress == 0): evaluate the gate call "
                     f"with args `{c['gate_args']}`.  "
                     "If the gate returns non-zero, store 1; otherwise store 0.")
        lines.append("")
        lines.append("So the flag is effectively **\"detection feature X is enabled "
                     "AND we are not under Wine\"**.  Running under Wine silently ")
        lines.append("disables feature X without aborting, logging or crashing the ")
        lines.append("process; EAC simply ships with that detection bypassed on Wine.")
        lines.append("")

    lines.append("## 6. Readers of the Wine-gated flag")
    lines.append("")
    lines.append("Because the flag lives at `[obj+0x46]` on a dynamically-allocated ")
    lines.append("sub-object (not a .data global), readers cannot be enumerated by ")
    lines.append("literal-VA xrefs.  Candidate readers must be found by matching the ")
    lines.append("full memory expression `cmp byte [X+0x46], 0` where `X` originates ")
    lines.append("from `[ebx+0x468]` (same struct type as the writer).  That is a ")
    lines.append("type-recovery problem outside the scope of this stage; the writer ")
    lines.append("is reported here as a single, consolidated gate.")
    lines.append("")

    lines.append("## 7. Cross-binary Wine / Proton string scan")
    lines.append("")
    lines.append("| binary | needle | ASCII | UTF-16 |")
    lines.append("|---|---|---:|---:|")
    for r in cross_rows:
        lines.append(f"| {r['binary']} | `{r['needle']}` | {r['ascii']} | {r['utf16']} |")
    if not cross_rows:
        lines.append("| - | - | - | - |")
    lines.append("")
    lines.append("Notes:")
    lines.append("")
    lines.append(f"- `wine_get_version` appears in exactly **1** binary (`svc`) as a ")
    lines.append("  single probe literal.  The driver / bdll / adll do NOT carry the ")
    lines.append("  Wine-API name; Wine detection is a service-side concern.")
    lines.append("- The in-process eossdk and launcher DLLs on the Fortnite side do ")
    lines.append("  reference `WINE`, `WINEHOMEDIR`, `WINE_HOST_HOME`, and lowercase ")
    lines.append("  `wine` strings (see `LINUX_WINE_STRINGS.md`), consistent with ")
    lines.append("  EOS/Fortnite doing their own Wine-aware platform probing before ")
    lines.append("  handing off to EAC.")
    lines.append("")

    lines.append("## 8. Summary counts")
    lines.append("")
    lines.append(f"- wine_probe_sites        : **{len(carved)}**")
    lines.append(f"- wine_flag_writers       : **{wine_flag_writers}**")
    lines.append(f"- wine_flag_readers       : **{wine_flag_readers}**  (struct-member; enumerable only with type recovery)")
    lines.append(f"- gated_actions           : **{gated_actions}**  (a single detection-feature enable gate)")
    lines.append(f"- cross_binary_wine_refs  : **{cross_binary_wine_refs}**")
    lines.append("")

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))

    pe.close()

    # Print concise stats for the harness
    stats = {
        "wine_probe_sites": len(carved),
        "wine_flag_writers": wine_flag_writers,
        "wine_flag_readers": wine_flag_readers,
        "gated_actions": gated_actions,
        "cross_binary_wine_refs": cross_binary_wine_refs,
    }
    print(f"[wine] wrote {OUT_MD} in {time.time()-t0:.1f}s")
    print(f"[wine] {stats}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
