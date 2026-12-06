#!/usr/bin/env python3
"""
svc_shared_section_creator.py - Stage 58.

Stage 57 proved that bdll travels through a 96 MiB named shared section
`Global\\EasyAntiCheat_EOSBin` created by svc and consumed by adll preflight.

This stage locates WHERE the svc executable creates that section and HOW
it stages the bdll image into it.

Methodology:
  1. Byte-grep for the string "EasyAntiCheat_EOSBin" (ASCII + UTF-16) across
     every section of EasyAntiCheat_EOS.exe.
  2. Byte-grep for the "Global\\" prefix string. The section name may be
     either stored pre-pended or assembled at runtime by snprintf/wsprintfW.
  3. For each string reference, find callers via push imm32 / lea reg,[imm32]
     / mov [esp+X], imm32. Resolve the enclosing function by scanning
     backwards for a known prolog.
  4. Resolve the IAT thunk for CreateFileMappingW and enumerate every caller.
     The 6th push on the stack (lpName / 5th param after this correction)
     will be the section name. Match callers against the string refs above.
  5. For the section-creator function, disassemble up to 0x400 bytes starting
     from the prolog. Extract: dwMaximumSizeHigh/Low pushes (should sum to
     ~0x6000000 = 96 MiB), flProtect (expect PAGE_EXECUTE_READWRITE=0x40 or
     PAGE_READWRITE=0x04 for the page prot plus SEC_* flags), and any
     MapViewOfFile call acting on the same handle.
  6. Trace the source buffer that is copied into the mapped view: resource
     (FindResource/LoadResource/LockResource chain), file dropped during
     install (CreateFileW/ReadFile), or an embedded encrypted blob in .rdata
     (memcpy from a fixed address followed by a crypto routine).

Output: C:\\Users\\user\\Downloads\\eac\\SVC_SHARED_SECTION_CREATOR.md
"""
from __future__ import annotations
import os, struct, sys, re
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_SHARED_SECTION_CREATOR.md"

NAME_ASCII = b"EasyAntiCheat_EOSBin"
NAME_W = NAME_ASCII.decode("ascii").encode("utf-16-le")
GLOBAL_ASCII = b"Global\\"
GLOBAL_W = GLOBAL_ASCII.decode("ascii").encode("utf-16-le")

FN_DISASM_LEN = 0x400

PROLOG_PATTERNS = [
    b"\x8b\xff\x55\x89\xe5", b"\x8b\xff\x55\x8b\xec",
    b"\x55\x89\xe5\x56", b"\x55\x89\xe5\x53", b"\x55\x89\xe5\x83\xe4",
    b"\x55\x89\xe5", b"\x55\x8b\xec",
    b"\x55\x53\x56\x57", b"\x53\x56\x57",
]


def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        sz = max(s.SizeOfRawData, s.Misc_VirtualSize)
        if base <= va < base + sz:
            return s, base
    return None, None


def read_range(pe, raw, va, n):
    s, base = section_of(pe, va)
    if not s:
        return b""
    off = s.PointerToRawData + (va - base)
    end = min(len(raw), off + n)
    return raw[off:end]


def nearest_prolog(body, off):
    lo = max(0, off - 0x4000)
    best = -1
    for pat in PROLOG_PATTERNS[:7]:
        j = body.rfind(pat, lo, off)
        if j > best:
            best = j
    if best >= 0:
        return best
    for pat in PROLOG_PATTERNS[7:]:
        j = body.rfind(pat, lo, off)
        if j > best:
            best = j
    return best if best >= 0 else None


def iat_map(pe):
    pe.parse_data_directories(
        directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
    out = {}
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        dll = entry.dll.decode('ascii', 'replace')
        for imp in entry.imports:
            name = imp.name.decode('ascii', 'replace') if imp.name else f'ord#{imp.ordinal}'
            out[imp.address] = (dll, name)
    return out


def find_iat_slot(pe, api_name):
    pe.parse_data_directories(
        directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        for imp in entry.imports:
            if imp.name and imp.name.decode('ascii', 'replace') == api_name:
                return imp.address
    return None


def scan_byte_literal(pe, raw, needle):
    """Return list of (va, section_name) where `needle` appears."""
    out = []
    for s in pe.sections:
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        pos = 0
        while True:
            i = body.find(needle, pos)
            if i < 0:
                break
            out.append((base + i, s.Name.rstrip(b"\x00").decode("ascii", "replace")))
            pos = i + 1
    return out


def find_imm32_refs(pe, raw, target_va):
    """Find instructions anywhere in exec sections that embed target_va as imm32.

    Patterns:
      68 <disp32>          push imm32
      B8..BF <disp32>      mov r32, imm32
      8D 05 <disp32>       lea eax, [disp32]   (any /r form 8D xx disp32)
      C7 44 24 XX <disp32> mov [esp+X], imm32
      C7 45 XX <disp32>    mov [ebp+X], imm32
      C7 05 <disp32d> <disp32>  mov [m32], imm32
    Return list of (va, encoding_hint).
    """
    disp = struct.pack("<I", target_va)
    out = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):
            continue
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        n = len(body)
        i = 0
        while i < n - 4:
            j = body.find(disp, i)
            if j < 0:
                break
            # Classify by preceding byte(s)
            if j >= 1:
                b0 = body[j - 1]
                if b0 == 0x68:
                    out.append((base + j - 1, "push imm32"))
                    i = j + 1
                    continue
                if 0xB8 <= b0 <= 0xBF:
                    out.append((base + j - 1, f"mov {['eax','ecx','edx','ebx','esp','ebp','esi','edi'][b0-0xB8]}, imm32"))
                    i = j + 1
                    continue
            if j >= 2:
                b0, b1 = body[j - 2], body[j - 1]
                if b0 == 0x8D:
                    # lea reg,[imm32]: modrm = /r 101 (0x05)
                    if (b1 & 0xC7) == 0x05:
                        reg = (b1 >> 3) & 7
                        out.append((base + j - 2, f"lea {['eax','ecx','edx','ebx','esp','ebp','esi','edi'][reg]}, [imm32]"))
                        i = j + 1
                        continue
                if b0 == 0xC7 and b1 == 0x05:
                    # mov [m32], imm32 - but disp32 immediate location is AFTER the first disp32
                    # format: C7 05 <dst_disp32> <imm32>. We only matched imm32 here.
                    # Skip ahead
                    pass
            if j >= 3:
                b0, b1, b2 = body[j - 3], body[j - 2], body[j - 1]
                if b0 == 0xC7 and b1 == 0x44 and b2 == 0x24:
                    # mov dword ptr [esp+XX], imm32 -> needs 1 more byte (disp8)
                    pass
            if j >= 4:
                b0, b1, b2, b3 = body[j - 4], body[j - 3], body[j - 2], body[j - 1]
                if b0 == 0xC7 and b1 == 0x44 and b2 == 0x24:
                    out.append((base + j - 4, f"mov [esp+0x{b3:x}], imm32"))
                    i = j + 1
                    continue
                if b0 == 0xC7 and b1 == 0x45:
                    # C7 45 <disp8> <imm32>: 3 bytes before imm32
                    pass
            if j >= 3 and body[j - 3] == 0xC7 and body[j - 2] == 0x45:
                out.append((base + j - 3, f"mov [ebp+0x{body[j-1]:x}], imm32"))
                i = j + 1
                continue
            # Unclassified
            out.append((base + j, "<unclassified imm32 occurrence>"))
            i = j + 1
    return out


def find_iat_callers(pe, raw, iat_slot):
    """Find FF 15 <iat_slot> (call dword ptr [iat_slot]) call sites."""
    if iat_slot is None:
        return []
    disp = struct.pack("<I", iat_slot)
    pat = b"\xFF\x15" + disp
    out = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):
            continue
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        pos = 0
        while True:
            i = body.find(pat, pos)
            if i < 0:
                break
            out.append(base + i)
            pos = i + 1
    return out


def enclosing_fn(pe, raw, va):
    sec, base = section_of(pe, va)
    if not sec:
        return None
    body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    off = va - base
    p = nearest_prolog(body, off)
    return (base + p) if p is not None else None


def disasm_walk(md, pe, raw, va, nbytes):
    body = read_range(pe, raw, va, nbytes)
    return list(md.disasm(body, va))


def pre_call_pushes(insns, call_idx, max_back=40):
    """Walk backwards from a call insn collecting push candidates (stops at
    leaf prolog / previous call). Returns list of (addr, mnemonic, op_str)
    newest-first."""
    acc = []
    i = call_idx - 1
    while i >= 0 and (call_idx - i) < max_back:
        ins = insns[i]
        mnem = ins.mnemonic
        if mnem == "call":
            break
        if mnem == "push":
            acc.append(ins)
        elif mnem == "mov" and ins.op_str.startswith("dword ptr [esp"):
            acc.append(ins)
        elif mnem in ("ret", "retn"):
            break
        i -= 1
    return acc


def main():
    if not os.path.exists(SVC):
        print(f"[err] {SVC} not found")
        return None
    raw = open(SVC, "rb").read()
    pe = pefile.PE(SVC, fast_load=True)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    md.detail = True

    # ---- 1) Byte-grep for the name string
    name_refs_a = scan_byte_literal(pe, raw, NAME_ASCII)
    name_refs_w = scan_byte_literal(pe, raw, NAME_W)
    global_refs_a = scan_byte_literal(pe, raw, GLOBAL_ASCII)
    global_refs_w = scan_byte_literal(pe, raw, GLOBAL_W)

    print(f"[+] 'EasyAntiCheat_EOSBin' ASCII @ {[hex(v) for v,_ in name_refs_a]}")
    print(f"[+] 'EasyAntiCheat_EOSBin' UTF16 @ {[hex(v) for v,_ in name_refs_w]}")
    print(f"[+] 'Global\\\\' ASCII @ {[hex(v) for v,_ in global_refs_a]}")
    print(f"[+] 'Global\\\\' UTF16 @ {[hex(v) for v,_ in global_refs_w]}")

    all_name_refs = [(v, sec, "ASCII") for v, sec in name_refs_a] + \
                    [(v, sec, "UTF-16LE") for v, sec in name_refs_w]

    # ---- 2) For each name reference, locate imm32 callers
    name_callers = []  # (string_va, caller_va, encoding, enclosing_fn)
    for sva, _sec, _enc in all_name_refs:
        refs = find_imm32_refs(pe, raw, sva)
        for rva, kind in refs:
            fn = enclosing_fn(pe, raw, rva)
            name_callers.append((sva, rva, kind, fn))

    global_callers = []
    for gva, _sec, _enc in [(v, s, "ASCII") for v, s in global_refs_a] + \
                           [(v, s, "UTF-16LE") for v, s in global_refs_w]:
        refs = find_imm32_refs(pe, raw, gva)
        for rva, kind in refs:
            fn = enclosing_fn(pe, raw, rva)
            global_callers.append((gva, rva, kind, fn))

    # ---- 3) Find IAT slots we care about and enumerate callers
    APIs = {
        "CreateFileMappingW": None,
        "CreateFileMappingA": None,
        "MapViewOfFile": None,
        "MapViewOfFileEx": None,
        "OpenFileMappingW": None,
        "UnmapViewOfFile": None,
        "VirtualAlloc": None,
        "FindResourceW": None,
        "FindResourceA": None,
        "LoadResource": None,
        "LockResource": None,
        "SizeofResource": None,
        "CreateFileW": None,
        "CreateFileA": None,
        "ReadFile": None,
        "wsprintfW": None,
        "wsprintfA": None,
        "_snprintf": None,
        "_snwprintf": None,
        "sprintf_s": None,
        "swprintf_s": None,
        "lstrcatW": None,
        "lstrcpyW": None,
    }
    for name in list(APIs.keys()):
        APIs[name] = find_iat_slot(pe, name)
    print("[+] IAT slots:")
    for k, v in APIs.items():
        if v:
            print(f"    {k:22s} -> 0x{v:08x}")

    cfmw_callers = find_iat_callers(pe, raw, APIs["CreateFileMappingW"]) if APIs["CreateFileMappingW"] else []
    cfma_callers = find_iat_callers(pe, raw, APIs["CreateFileMappingA"]) if APIs["CreateFileMappingA"] else []
    all_cfm_callers = [(va, "W") for va in cfmw_callers] + [(va, "A") for va in cfma_callers]
    print(f"[+] CreateFileMappingW callers: {len(cfmw_callers)}")
    print(f"[+] CreateFileMappingA callers: {len(cfma_callers)}")

    mvof_callers = find_iat_callers(pe, raw, APIs["MapViewOfFile"]) if APIs["MapViewOfFile"] else []
    mvof_ex_callers = find_iat_callers(pe, raw, APIs["MapViewOfFileEx"]) if APIs["MapViewOfFileEx"] else []
    print(f"[+] MapViewOfFile callers: {len(mvof_callers)}")
    print(f"[+] MapViewOfFileEx callers: {len(mvof_ex_callers)}")

    # ---- 4) For each CreateFileMapping* caller, resolve lpName push + size + prot
    name_str_set = set(v for v, _, _ in all_name_refs)
    cfm_details = []  # dict per caller
    for call_va, variant in all_cfm_callers:
        fn = enclosing_fn(pe, raw, call_va)
        # Disassemble a generous back-window to catch pushes
        sec, base = section_of(pe, call_va)
        if not sec:
            continue
        body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
        off = call_va - base
        start = max(0, off - 0x80)
        pre = body[start:off + 6]
        pre_va = base + start
        pre_insns = list(md.disasm(pre, pre_va))
        # Find the call index
        call_idx = None
        for i, ins in enumerate(pre_insns):
            if ins.address == call_va and ins.mnemonic == "call":
                call_idx = i
                break
        if call_idx is None:
            cfm_details.append({
                "call_va": call_va, "variant": variant, "fn": fn,
                "err": "could not locate call in disasm", "pushes": [],
                "name_match": False, "size_candidate": None, "prot_candidate": None,
            })
            continue
        pushes = pre_call_pushes(pre_insns, call_idx)
        push_texts = [(p.address, p.mnemonic, p.op_str) for p in pushes]

        # CreateFileMappingW signature (stdcall):
        #   HANDLE hFile,                 push 1st  (last-pushed -> top of stack at call time -> first popped by callee -> but stdcall pushes right-to-left, so the LAST push = hFile)
        #   LPSECURITY_ATTRIBUTES         push 2nd  -> second-to-last push
        #   DWORD flProtect               push 3rd
        #   DWORD dwMaximumSizeHigh       push 4th
        #   DWORD dwMaximumSizeLow        push 5th
        #   LPCWSTR lpName                push 6th  -> FIRST push in source order == DEEPEST on stack
        # pre_call_pushes returns newest-first (closest to call), i.e.
        # [hFile_push, sa_push, prot_push, sz_hi_push, sz_lo_push, name_push]
        name_match = False
        name_push = None
        sz_lo_push = sz_hi_push = prot_push = None
        if len(pushes) >= 6:
            name_push = pushes[5]
            sz_lo_push = pushes[4]
            sz_hi_push = pushes[3]
            prot_push = pushes[2]
            # Does name_push embed one of our candidate name strings?
            for sva in name_str_set:
                if f"0x{sva:x}" in name_push.op_str.lower() or f"0x{sva:08x}" in name_push.op_str.lower():
                    name_match = True
                    break
            # Also the asm may have an operand like "push 0x4bXXXX"
            try:
                imm = int(name_push.op_str, 0)
                if imm in name_str_set:
                    name_match = True
            except (ValueError, TypeError):
                pass

        def push_imm(ins):
            if ins is None:
                return None
            try:
                return int(ins.op_str, 0)
            except (ValueError, TypeError):
                return None

        cfm_details.append({
            "call_va": call_va,
            "variant": variant,
            "fn": fn,
            "pushes": push_texts,
            "name_push": (name_push.address, name_push.op_str) if name_push else None,
            "name_match": name_match,
            "size_low": push_imm(sz_lo_push),
            "size_high": push_imm(sz_hi_push),
            "prot": push_imm(prot_push),
        })

    # Pick the primary section-creator = the CFM caller whose name_push matches.
    primary = next((d for d in cfm_details if d["name_match"]), None)

    # If no direct match, allow the fallback where the name is assembled via
    # wsprintfW("Global\\%s", ...). In that case search for the CFM caller that
    # shares the enclosing function with any global_callers or name_callers.
    if primary is None:
        name_fns = {c[3] for c in name_callers if c[3]}
        global_fns = {c[3] for c in global_callers if c[3]}
        linked_fns = name_fns | global_fns
        for d in cfm_details:
            if d["fn"] and d["fn"] in linked_fns:
                primary = d
                primary["name_match"] = False
                primary["note"] = "fn shares enclosing scope with name/Global\\ reference"
                break

    # ---- 5) Disassemble the primary section-creator fn (0x400 B)
    creator_disasm = []
    creator_va = None
    size_bytes = None
    prot_val = None
    mvof_on_fn = []
    bdll_source_hits = {}
    if primary and primary["fn"]:
        creator_va = primary["fn"]
        insns = disasm_walk(md, pe, raw, creator_va, FN_DISASM_LEN)
        creator_disasm = insns
        # Compute size
        if primary["size_low"] is not None:
            size_bytes = primary["size_low"]
            if primary["size_high"] not in (None, 0):
                size_bytes |= (primary["size_high"] & 0xFFFFFFFF) << 32
        prot_val = primary["prot"]

        # MapViewOfFile call sites inside this fn body (and VirtualAlloc, etc.)
        fn_body_end = creator_va + FN_DISASM_LEN
        for mvof_va in mvof_callers + mvof_ex_callers:
            if creator_va <= mvof_va < fn_body_end:
                mvof_on_fn.append(mvof_va)

        # bdll source heuristics: look for FindResource/LoadResource,
        # CreateFileW/ReadFile, memcpy/rep movsd from a static .rdata address
        iat_api_hits = {"resource": [], "file": [], "virtualalloc": [], "mapview": []}
        for ins in insns:
            if ins.mnemonic != "call":
                continue
            m = re.match(r"dword ptr \[0x([0-9a-f]+)\]", ins.op_str)
            if not m:
                continue
            tgt = int(m.group(1), 16)
            iat = iat_map(pe)
            if tgt in iat:
                dll, api = iat[tgt]
                if api in ("FindResourceW", "FindResourceA", "LoadResource",
                           "LockResource", "SizeofResource"):
                    iat_api_hits["resource"].append((ins.address, api))
                if api in ("CreateFileW", "CreateFileA", "ReadFile",
                           "GetFileSize", "GetFileSizeEx"):
                    iat_api_hits["file"].append((ins.address, api))
                if api in ("VirtualAlloc", "VirtualAllocEx"):
                    iat_api_hits["virtualalloc"].append((ins.address, api))
                if api in ("MapViewOfFile", "MapViewOfFileEx"):
                    iat_api_hits["mapview"].append((ins.address, api))
        bdll_source_hits = iat_api_hits

    # Classify bdll source
    bdll_source = "undetermined"
    if primary:
        if bdll_source_hits.get("resource"):
            bdll_source = "PE resource (FindResource/LoadResource)"
        elif bdll_source_hits.get("file"):
            bdll_source = "dropped file on disk (CreateFileW/ReadFile)"
        else:
            # If neither, the bdll is likely baked into .rdata as an encrypted blob
            # (copied into the view via a memcpy/rep movsd after an MapViewOfFile).
            bdll_source = "embedded .rdata blob (decrypted at runtime)"

    # ---- 6) Emit markdown
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe - Stage 58: Shared Section Creator for `Global\\EasyAntiCheat_EOSBin`\n\n")
        fh.write("Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)\n\n")

        fh.write("## 1. `EasyAntiCheat_EOSBin` string references\n\n")
        fh.write("### 1.a ASCII occurrences\n\n")
        if not name_refs_a:
            fh.write("_No ASCII occurrence._\n\n")
        else:
            fh.write("| VA | section |\n|---|---|\n")
            for va, sec in name_refs_a:
                fh.write(f"| `0x{va:08x}` | `{sec}` |\n")
            fh.write("\n")
        fh.write("### 1.b UTF-16LE occurrences\n\n")
        if not name_refs_w:
            fh.write("_No UTF-16 occurrence._\n\n")
        else:
            fh.write("| VA | section |\n|---|---|\n")
            for va, sec in name_refs_w:
                fh.write(f"| `0x{va:08x}` | `{sec}` |\n")
            fh.write("\n")

        fh.write("### 1.c `Global\\\\` prefix occurrences\n\n")
        if not global_refs_a and not global_refs_w:
            fh.write("_No `Global\\\\` prefix found - the name is either stored "
                     "pre-pended, or the kernel namespace prefix is left implicit "
                     "(a session-local section)._\n\n")
        else:
            fh.write("| VA | section | encoding |\n|---|---|---|\n")
            for va, sec in global_refs_a:
                fh.write(f"| `0x{va:08x}` | `{sec}` | ASCII |\n")
            for va, sec in global_refs_w:
                fh.write(f"| `0x{va:08x}` | `{sec}` | UTF-16LE |\n")
            fh.write("\n")

        fh.write("### 1.d imm32 callers of the name string\n\n")
        if not name_callers:
            fh.write("_No imm32 reference to the name string from exec sections._\n\n")
        else:
            fh.write("| caller VA | enclosing fn | encoding hint | points at |\n")
            fh.write("|---|---|---|---|\n")
            for sva, rva, kind, fn in name_callers:
                fn_s = f"`0x{fn:08x}`" if fn else "_prolog?_"
                fh.write(f"| `0x{rva:08x}` | {fn_s} | `{kind}` | `0x{sva:08x}` |\n")
            fh.write("\n")

        fh.write("## 2. IAT thunk resolution\n\n")
        fh.write("| API | IAT slot | caller count |\n|---|---|---|\n")
        caller_counts = {
            "CreateFileMappingW": len(cfmw_callers),
            "CreateFileMappingA": len(cfma_callers),
            "MapViewOfFile": len(mvof_callers),
            "MapViewOfFileEx": len(mvof_ex_callers),
        }
        for name, slot in APIs.items():
            if slot is None:
                fh.write(f"| `{name}` | _not imported_ | - |\n")
            else:
                if name in caller_counts:
                    fh.write(f"| `{name}` | `0x{slot:08x}` | {caller_counts[name]} |\n")
                else:
                    fh.write(f"| `{name}` | `0x{slot:08x}` | - |\n")
        fh.write("\n")

        fh.write("## 3. CreateFileMapping* call sites\n\n")
        if not all_cfm_callers:
            fh.write("_No static CreateFileMapping call sites found - svc may use "
                     "NtCreateSection via a runtime-resolved stub._\n\n")
        else:
            fh.write("| call VA | variant | enclosing fn | lpName | size_low | size_high | flProtect | name match |\n")
            fh.write("|---|---|---|---|---|---|---|---|\n")
            for d in cfm_details:
                fn_s = f"`0x{d['fn']:08x}`" if d["fn"] else "_prolog?_"
                np_s = d["name_push"][1] if d["name_push"] else "_none_"
                sz_lo = f"0x{d['size_low']:x}" if d["size_low"] is not None else "?"
                sz_hi = f"0x{d['size_high']:x}" if d["size_high"] is not None else "?"
                pr = f"0x{d['prot']:x}" if d["prot"] is not None else "?"
                mt = "YES" if d["name_match"] else "no"
                fh.write(f"| `0x{d['call_va']:08x}` | {d['variant']} | {fn_s} | "
                         f"`{np_s}` | {sz_lo} | {sz_hi} | {pr} | {mt} |\n")
            fh.write("\n")

            for d in cfm_details:
                if d["name_match"] or d is primary:
                    fh.write(f"### Call site `0x{d['call_va']:08x}` - pre-call pushes "
                             "(newest first)\n\n```\n")
                    for addr, mnem, op in d["pushes"]:
                        fh.write(f"  0x{addr:08x}  {mnem:6s} {op}\n")
                    fh.write("```\n\n")

        fh.write("## 4. Section creator function\n\n")
        if not primary or not primary["fn"]:
            fh.write("_No primary section-creator function identified. The call "
                     "sites listed above do not embed the `EasyAntiCheat_EOSBin` "
                     "literal in `lpName`. The name is likely assembled at runtime "
                     "(wsprintfW format) into a stack buffer, or the section is "
                     "created via `NtCreateSection` through a resolved stub._\n\n")
        else:
            fh.write(f"**Enclosing function: `0x{creator_va:08x}`**\n\n")
            fh.write(f"- `dwMaximumSizeLow`  = `{primary['size_low']}` "
                     f"(= `0x{primary['size_low']:x}`)\n" if primary["size_low"] is not None else "- `dwMaximumSizeLow`  = _unresolved_\n")
            fh.write(f"- `dwMaximumSizeHigh` = `{primary['size_high']}` "
                     f"(= `0x{primary['size_high']:x}`)\n" if primary["size_high"] is not None else "- `dwMaximumSizeHigh` = _unresolved_\n")
            total = size_bytes
            if total is not None:
                mib = total / (1024.0 * 1024.0)
                fh.write(f"- **Total size**      = `0x{total:x}` bytes "
                         f"(= {mib:.1f} MiB)\n")
            fh.write(f"- `flProtect`         = `{primary['prot']}` "
                     f"(= `0x{primary['prot']:x}`" if primary["prot"] is not None else "- `flProtect` = _unresolved_")
            if primary["prot"] is not None:
                # Decode PAGE_* bits
                prot_names = []
                if primary["prot"] & 0x02: prot_names.append("PAGE_READONLY")
                if primary["prot"] & 0x04: prot_names.append("PAGE_READWRITE")
                if primary["prot"] & 0x08: prot_names.append("PAGE_WRITECOPY")
                if primary["prot"] & 0x10: prot_names.append("PAGE_EXECUTE")
                if primary["prot"] & 0x20: prot_names.append("PAGE_EXECUTE_READ")
                if primary["prot"] & 0x40: prot_names.append("PAGE_EXECUTE_READWRITE")
                if primary["prot"] & 0x80: prot_names.append("PAGE_EXECUTE_WRITECOPY")
                if primary["prot"] & 0x1000000: prot_names.append("SEC_COMMIT")
                if primary["prot"] & 0x4000000: prot_names.append("SEC_NOCACHE")
                if primary["prot"] & 0x8000000: prot_names.append("SEC_IMAGE")
                if primary["prot"] & 0x10000000: prot_names.append("SEC_RESERVE")
                fh.write(" = " + " | ".join(prot_names) + ")\n")
            fh.write("\n")

            fh.write(f"### 4.a MapViewOfFile companions inside fn body\n\n")
            if not mvof_on_fn:
                fh.write("_No `MapViewOfFile` call inside the fn's first "
                         "0x400 bytes - the mapping may be published to another "
                         "fn (handle stored in a global and consumed elsewhere)._\n\n")
            else:
                fh.write("| MapViewOfFile call VA |\n|---|\n")
                for v in mvof_on_fn:
                    fh.write(f"| `0x{v:08x}` |\n")
                fh.write("\n")

            fh.write(f"### 4.b bdll source API hits inside fn body\n\n")
            fh.write("| category | VA | API |\n|---|---|---|\n")
            for cat in ("resource", "file", "virtualalloc", "mapview"):
                for va, api in bdll_source_hits.get(cat, []):
                    fh.write(f"| {cat} | `0x{va:08x}` | `{api}` |\n")
            if not any(bdll_source_hits.get(c) for c in ("resource", "file",
                                                        "virtualalloc", "mapview")):
                fh.write("| _none_ | _-_ | _-_ |\n")
            fh.write("\n")

            fh.write(f"### 4.c Disassembly (0x{FN_DISASM_LEN:x} B window)\n\n```\n")
            for ins in creator_disasm:
                fh.write(f"0x{ins.address:08x}  {ins.mnemonic:8s} {ins.op_str}\n")
            fh.write("```\n\n")

        fh.write("## 5. bdll source classification\n\n")
        fh.write(f"**Classification: `{bdll_source}`**\n\n")
        if bdll_source.startswith("PE resource"):
            fh.write("The creator fn chains `FindResourceW` -> `LoadResource` -> "
                     "`LockResource` (optionally `SizeofResource`) and copies the "
                     "resource bytes into the mapped view via `memcpy` / `rep movsd`. "
                     "The bdll image is baked into svc.exe's `.rsrc` section.\n\n")
        elif bdll_source.startswith("dropped file"):
            fh.write("The creator fn opens an on-disk file via `CreateFileW` and "
                     "reads its contents via `ReadFile` into the mapped view. The "
                     "bdll image was dropped to the filesystem by the installer and "
                     "is re-read from disk at service start.\n\n")
        else:
            fh.write("No resource / file API calls were observed in the creator "
                     "fn's first 0x400 bytes. The bdll image is most likely stored "
                     "as an encrypted blob in `.rdata` and decrypted into the "
                     "mapped view at runtime (copy via `memcpy` / `rep movsd`, "
                     "decrypt via a crypto primitive called from the fn body).\n\n")

        fh.write("## 6. MapViewOfFile call sites (global list)\n\n")
        if not mvof_callers and not mvof_ex_callers:
            fh.write("_No static MapViewOfFile call sites found._\n\n")
        else:
            fh.write("| call VA | variant | enclosing fn |\n|---|---|---|\n")
            for v in mvof_callers:
                fn = enclosing_fn(pe, raw, v)
                fn_s = f"`0x{fn:08x}`" if fn else "_prolog?_"
                fh.write(f"| `0x{v:08x}` | `MapViewOfFile` | {fn_s} |\n")
            for v in mvof_ex_callers:
                fn = enclosing_fn(pe, raw, v)
                fn_s = f"`0x{fn:08x}`" if fn else "_prolog?_"
                fh.write(f"| `0x{v:08x}` | `MapViewOfFileEx` | {fn_s} |\n")
            fh.write("\n")

        fh.write("## Reproducibility\n\n```bash\npython svc_shared_section_creator.py\n```\n")

    print(f"[+] wrote {OUT}")

    counts = {
        "name_string_refs": len(all_name_refs),
        "createfilemapping_callers": len(all_cfm_callers),
        "section_size_bytes": size_bytes if size_bytes is not None else 0,
        "mapviewoffile_callers": len(mvof_callers) + len(mvof_ex_callers),
    }
    notes = {
        "bdll_source": bdll_source,
        "section_creator_va": f"0x{creator_va:08x}" if creator_va else "unresolved",
    }
    print("[counts]", counts)
    print("[notes]", notes)
    pe.close()
    return counts, notes, primary


if __name__ == "__main__":
    res = main()
    sys.exit(0 if res else 2)
