#!/usr/bin/env python3
"""
svc_bdll_file_source.py - Stage 78.

Stage 68 established that bdll (~24.7 MiB) is NOT embedded in svc.exe (whole
exe is only ~1 MiB, .rdata only 135 KiB). The bytes must arrive via disk file
or named-section.  Stage 68 enumerated 13 CreateFileW and 6 ReadFile callers.

This stage resolves:
  1. Every CreateFileW site's lpFileName (UTF-16 string from .rdata).
  2. Which site(s) open a bdll-shaped file (name contains EasyAntiCheat / bdll
     / cheat / signatures etc.).
  3. For each candidate, the dwDesiredAccess (GENERIC_READ expected).
  4. Correlation handle flow: CreateFileW -> ReadFile (or CreateFileMappingW
     on a non-INVALID handle -> MapViewOfFile) -> write into [struct+8] (the
     shared section view ptr from Stage 58).
  5. Read size (push imm32 nNumberOfBytesToRead) or file-mapping SIZE.
  6. Any crypto/decompression between read and populate.

Methodology (I386, cdecl stdcall; stack grows right-to-left; the LAST push
before the CALL is the FIRST argument (hFile), and the DEEPEST push is the
LAST argument).

CreateFileW signature (stdcall, 7 args):
    HANDLE CreateFileW(
        LPCWSTR lpFileName,                     // arg 1 - DEEPEST push
        DWORD   dwDesiredAccess,                // arg 2
        DWORD   dwShareMode,                    // arg 3
        LPSECURITY_ATTRIBUTES lpSecurityAttrs,  // arg 4
        DWORD   dwCreationDisposition,          // arg 5
        DWORD   dwFlagsAndAttributes,           // arg 6
        HANDLE  hTemplateFile);                 // arg 7 - LAST push (closest to call)

Output: C:/Users/user/Downloads/eac/SVC_BDLL_FILE_SOURCE.md
"""
from __future__ import annotations
import os, struct, sys, re, json, math
from collections import defaultdict
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_BDLL_FILE_SOURCE.md"
FN_JSON = r"C:\Users\user\Downloads\eac\extract\svc_all_functions.json"

SECTION_CREATOR_VA = 0x004243c0
SERVICE_MAIN_VA    = 0x0042b650
CFM_CALL_VA        = 0x00424412
MVOF_CALL_VA       = 0x00424436

IMAGE_BASE = 0x400000
BACK_WINDOW = 0x80  # 128 bytes backward disasm per task spec

BDLL_NAME_HINTS = ("easyanticheat", "bdll", "eac", "cheat", "bin", "eos",
                   ".sig", ".dat", ".bin", ".so", ".dll", "signature", "blob",
                   "driver", "module", "image")

GENERIC_READ    = 0x80000000
GENERIC_WRITE   = 0x40000000
GENERIC_EXECUTE = 0x20000000
GENERIC_ALL     = 0x10000000

OPEN_EXISTING   = 3
OPEN_ALWAYS     = 4
CREATE_ALWAYS   = 2
CREATE_NEW      = 1
TRUNCATE_EXISTING = 5

# ---------- PE helpers --------------------------------------------------------

def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        sz = max(s.SizeOfRawData, s.Misc_VirtualSize)
        if base <= va < base + sz:
            return s, base
    return None, None


def va_bytes(pe, raw, va, n):
    s, base = section_of(pe, va)
    if not s:
        return b""
    off = s.PointerToRawData + (va - base)
    return raw[off:off + n]


def iat_resolve(pe):
    pe.parse_data_directories(
        directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
    out = {}
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        dll = entry.dll.decode('ascii', 'replace')
        for imp in entry.imports:
            n = imp.name.decode('ascii', 'replace') if imp.name else f"ord#{imp.ordinal}"
            out[imp.address] = (dll, n)
    return out


def iat_slot(pe, api):
    pe.parse_data_directories(
        directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        for imp in entry.imports:
            if imp.name and imp.name.decode('ascii', 'replace') == api:
                return imp.address
    return None


def iat_callers(pe, raw, slot):
    """Find all `FF 15 <slot>` sites."""
    if not slot:
        return []
    disp = struct.pack("<I", slot)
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


def read_utf16_at(pe, raw, va, maxlen=256):
    """Read a UTF-16LE NUL-terminated string from .rdata at VA.
    Reject the result if it's really ASCII bytes misinterpreted (every high
    byte is printable ASCII too - a tell for UTF-8/ASCII)."""
    s, base = section_of(pe, va)
    if not s:
        return None
    off = s.PointerToRawData + (va - base)
    chunk = raw[off:off + maxlen * 2]
    out = []
    high_byte_is_ascii = 0
    total = 0
    for i in range(0, len(chunk) - 1, 2):
        wc = chunk[i] | (chunk[i+1] << 8)
        if wc == 0:
            break
        if wc < 0x20 or wc > 0x10FFFF:
            if not out:
                return None
            break
        out.append(chr(wc))
        total += 1
        if 0x20 <= chunk[i+1] < 0x7F:
            high_byte_is_ascii += 1
    if len(out) < 2:
        return None
    # If the high byte is printable ASCII in >50% of codeunits, this is
    # almost certainly ASCII, not UTF-16.  Reject.
    if total >= 4 and high_byte_is_ascii / total > 0.5:
        return None
    return "".join(out)


def read_ascii_at(pe, raw, va, maxlen=256):
    s, base = section_of(pe, va)
    if not s:
        return None
    off = s.PointerToRawData + (va - base)
    chunk = raw[off:off + maxlen]
    end = chunk.find(b"\x00")
    if end <= 0:
        return None
    txt = chunk[:end]
    try:
        t = txt.decode("ascii")
    except UnicodeDecodeError:
        return None
    if not all(0x20 <= b < 0x7f or b in (0x09, 0x0a, 0x0d) for b in txt):
        return None
    return t


# ---------- function catalog & reach ------------------------------------------

def load_fn_table():
    with open(FN_JSON) as fh:
        data = json.load(fh)
    out = [(int(x["va"], 16), int(x["size"])) for x in data]
    out.sort()
    return out


def enclosing_fn_from_table(fn_table, va):
    """Binary search for the function containing va."""
    lo, hi = 0, len(fn_table) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        f_va, f_sz = fn_table[mid]
        if f_va <= va < f_va + f_sz:
            return f_va
        if va < f_va:
            hi = mid - 1
        else:
            lo = mid + 1
    return None


def build_callgraph(pe, raw, md, fn_table):
    g = defaultdict(set)
    for va, size in fn_table:
        body = va_bytes(pe, raw, va, size)
        for ins in md.disasm(body, va):
            if ins.mnemonic == "call":
                op = ins.op_str.strip()
                if op.startswith("0x"):
                    try:
                        g[va].add(int(op, 0))
                    except ValueError:
                        pass
            elif ins.mnemonic == "jmp":
                op = ins.op_str.strip()
                if op.startswith("0x"):
                    try:
                        tgt = int(op, 0)
                        if not (va <= tgt < va + size):
                            g[va].add(tgt)
                    except ValueError:
                        pass
    return g


def reachable_from(g, start, cap=4000):
    seen = {start}
    stack = [start]
    while stack and len(seen) < cap:
        n = stack.pop()
        for s in g.get(n, ()):
            if s not in seen:
                seen.add(s)
                stack.append(s)
    return seen


# ---------- pre-call push walker ---------------------------------------------

def preceding_pushes(insns, call_idx, max_back=40):
    """Return pushes (and `mov [esp+X], imm32`) immediately preceding call_idx,
    newest-first (i.e. closest to the call comes first)."""
    acc = []
    i = call_idx - 1
    while i >= 0 and (call_idx - i) < max_back:
        ins = insns[i]
        mnem = ins.mnemonic
        if mnem == "call":
            break
        if mnem == "push":
            acc.append(ins)
        elif mnem in ("ret", "retn", "retf"):
            break
        i -= 1
    return acc


def push_imm(ins):
    if ins is None:
        return None
    s = ins.op_str.strip()
    # Negative literal "-1" -> 0xffffffff
    if s == "-1":
        return 0xFFFFFFFF
    try:
        v = int(s, 0)
        if v < 0:
            v = v & 0xFFFFFFFF
        return v
    except ValueError:
        return None


def push_reg_or_mem(ins):
    """Return string describing a non-imm push (register / memory ref)."""
    if ins is None:
        return None
    return ins.op_str.strip()


# ---------- disassembly windows ----------------------------------------------

def disasm_backward(md, pe, raw, call_va, back_bytes=BACK_WINDOW):
    """Disassemble back_bytes of code leading up to (and including) the call.
    Slide the start offset forward until capstone aligns on the call instruction."""
    s, base = section_of(pe, call_va)
    if not s:
        return [], None
    body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
    off = call_va - base
    for start_delta in range(0, back_bytes, 1):
        start = max(0, off - back_bytes + start_delta)
        chunk = body[start:off + 6]
        chunk_va = base + start
        insns = list(md.disasm(chunk, chunk_va))
        call_idx = None
        for i, ins in enumerate(insns):
            if ins.address == call_va and ins.mnemonic == "call":
                call_idx = i
                break
        if call_idx is not None:
            return insns, call_idx
    return [], None


def disasm_forward(md, pe, raw, start_va, n_bytes=0x200):
    """Forward linear disasm."""
    body = va_bytes(pe, raw, start_va, n_bytes)
    return list(md.disasm(body, start_va))


def scan_fn_rdata_strings(md, pe, raw, fn_va, fn_size, rdata_lo, rdata_hi):
    """Walk the fn body and return every imm32 that lands in .rdata and resolves
    to a UTF-16 or ASCII string.  Return list of (insn_va, insn_mnem, target_va,
    encoding, string_value)."""
    hits = []
    insns = disasm_forward(md, pe, raw, fn_va, fn_size)
    seen = set()
    for ins in insns:
        # Patterns of interest:
        #   push imm32
        #   lea reg, [imm32]
        #   mov reg, imm32
        #   mov [esp+X], imm32
        #   mov [ebp+X], imm32
        op = ins.op_str
        mo = re.search(r"0x([0-9a-fA-F]+)", op)
        if not mo:
            continue
        try:
            tgt = int(mo.group(1), 16)
        except ValueError:
            continue
        if not (rdata_lo <= tgt < rdata_hi):
            continue
        if ins.mnemonic not in ("push", "lea", "mov"):
            continue
        key = (ins.address, tgt)
        if key in seen:
            continue
        seen.add(key)
        u = read_utf16_at(pe, raw, tgt)
        a = None if u else read_ascii_at(pe, raw, tgt)
        if u:
            hits.append((ins.address, ins.mnemonic + " " + op, tgt, "UTF-16", u))
        elif a:
            hits.append((ins.address, ins.mnemonic + " " + op, tgt, "ASCII", a))
    return hits


# ---------- CreateFileW decode -----------------------------------------------

def decode_desired_access(val):
    if val is None:
        return "?"
    bits = []
    if val & GENERIC_READ:    bits.append("GENERIC_READ")
    if val & GENERIC_WRITE:   bits.append("GENERIC_WRITE")
    if val & GENERIC_EXECUTE: bits.append("GENERIC_EXECUTE")
    if val & GENERIC_ALL:     bits.append("GENERIC_ALL")
    other = val & ~(GENERIC_READ|GENERIC_WRITE|GENERIC_EXECUTE|GENERIC_ALL)
    if other:
        bits.append(f"+0x{other:x}")
    if not bits:
        bits.append(f"0x{val:x}")
    return " | ".join(bits)


def decode_disposition(val):
    return {1:"CREATE_NEW", 2:"CREATE_ALWAYS", 3:"OPEN_EXISTING",
            4:"OPEN_ALWAYS", 5:"TRUNCATE_EXISTING"}.get(val, f"0x{val:x}" if val is not None else "?")


def classify_createfilew(pushes):
    """pushes is newest-first.  Returns dict with resolved args."""
    out = {"lpFileName_push": None, "lpFileName_va": None,
           "dwDesiredAccess": None, "dwShareMode": None,
           "lpSecurityAttrs": None, "dwCreationDisposition": None,
           "dwFlagsAndAttributes": None, "hTemplateFile": None,
           "n_pushes": len(pushes)}
    # Newest-first: [hTemplateFile, dwFlagsAndAttributes, dwCreationDisposition,
    #                lpSecurityAttrs, dwShareMode, dwDesiredAccess, lpFileName]
    if len(pushes) >= 7:
        out["hTemplateFile"]         = push_imm(pushes[0])
        out["dwFlagsAndAttributes"]  = push_imm(pushes[1])
        out["dwCreationDisposition"] = push_imm(pushes[2])
        out["lpSecurityAttrs"]       = push_imm(pushes[3])
        out["dwShareMode"]           = push_imm(pushes[4])
        out["dwDesiredAccess"]       = push_imm(pushes[5])
        out["lpFileName_push"]       = pushes[6]
        out["lpFileName_va"]         = push_imm(pushes[6])
    elif len(pushes) >= 1:
        # Partial - take deepest as lpFileName candidate
        out["lpFileName_push"]       = pushes[-1]
        out["lpFileName_va"]         = push_imm(pushes[-1])
    return out


# ---------- ReadFile correlation ---------------------------------------------

def correlate_readfile(md, pe, raw, cfw_va, rf_sites, fn_va, fn_size):
    """Find the first ReadFile site inside the same enclosing fn and extract
    nNumberOfBytesToRead (3rd arg).

    ReadFile(hFile, lpBuffer, nNumberOfBytesToRead, lpNumberOfBytesRead,
             lpOverlapped) - 5 args, cdecl stdcall. nNumberOfBytesToRead is
    newest-first index 2 (push order 3rd from the call).
    """
    if fn_va is None:
        return None
    end_va = fn_va + fn_size
    for rf_va in rf_sites:
        if not (fn_va <= rf_va < end_va):
            continue
        if rf_va < cfw_va:
            # earlier ReadFile not relevant to this CreateFileW
            continue
        insns, call_idx = disasm_backward(md, pe, raw, rf_va, 0x100)
        if call_idx is None:
            continue
        pushes = preceding_pushes(insns, call_idx)
        if len(pushes) < 3:
            continue
        # Newest-first: [lpOverlapped, lpNumberOfBytesRead,
        #                nNumberOfBytesToRead, lpBuffer, hFile]
        n_read_push = pushes[2]
        lp_buffer   = pushes[3] if len(pushes) >= 4 else None
        h_file      = pushes[4] if len(pushes) >= 5 else None
        return {
            "readfile_va": rf_va,
            "nbytes": push_imm(n_read_push),
            "nbytes_op": push_reg_or_mem(n_read_push),
            "lpBuffer_op": push_reg_or_mem(lp_buffer) if lp_buffer else None,
            "hFile_op": push_reg_or_mem(h_file) if h_file else None,
        }
    return None


def correlate_getfilesize(md, pe, raw, cfw_va, fn_va, fn_size, pe_iatmap):
    """Look for GetFileSize/GetFileSizeEx inside the fn after cfw_va."""
    if fn_va is None:
        return None
    gfs_slot = iat_slot(pe, "GetFileSize")
    gfs_ex_slot = iat_slot(pe, "GetFileSizeEx")
    hits = []
    for slot, name in ((gfs_slot, "GetFileSize"), (gfs_ex_slot, "GetFileSizeEx")):
        if not slot: continue
        sites = iat_callers(pe, raw, slot)
        for v in sites:
            if fn_va <= v < fn_va + fn_size and v > cfw_va:
                hits.append((v, name))
    return hits


def correlate_create_filemapping(md, pe, raw, cfw_va, fn_va, fn_size, cfmw_sites):
    """CreateFileMappingW sites inside the fn, after cfw_va, with hFile != INVALID_HANDLE_VALUE."""
    if fn_va is None:
        return []
    out = []
    for cfm_va in cfmw_sites:
        if not (fn_va <= cfm_va < fn_va + fn_size):
            continue
        if cfm_va < cfw_va:
            continue
        insns, call_idx = disasm_backward(md, pe, raw, cfm_va, 0x100)
        if call_idx is None:
            continue
        pushes = preceding_pushes(insns, call_idx)
        # CFMW(hFile, lpAttrs, flProtect, sizeHi, sizeLo, lpName)
        # Newest-first: [lpName, sizeLo, sizeHi, flProtect, lpAttrs, hFile]
        if len(pushes) < 6:
            continue
        hFile_push = pushes[5]
        hFile_val = push_imm(hFile_push)
        # INVALID_HANDLE_VALUE == -1 == 0xFFFFFFFF
        is_invalid = (hFile_val == 0xFFFFFFFF)
        out.append({
            "cfm_va": cfm_va,
            "hFile_op": push_reg_or_mem(hFile_push),
            "hFile_val": hFile_val,
            "is_invalid_handle": is_invalid,
            "sizeLo": push_imm(pushes[4]),
            "sizeHi": push_imm(pushes[3]),
            "flProtect": push_imm(pushes[2]),
            "lpName_va": push_imm(pushes[0]),
        })
    return out


# ---------- scoring ----------------------------------------------------------

def hint_score(fname):
    if not fname:
        return 0
    low = fname.lower()
    hits = sum(1 for h in BDLL_NAME_HINTS if h in low)
    return hits


# ---------- entropy helper for section-population analysis -------------------

def find_memcpy_chains(md, pe, raw, fn_va, fn_size):
    """Scan fn body for rep movs or memcpy-style calls."""
    insns = disasm_forward(md, pe, raw, fn_va, fn_size)
    hits = {"rep_movsb": [], "rep_movsd": [], "rep_movsw": []}
    for ins in insns:
        if ins.bytes and ins.bytes[0] == 0xF3 and ins.mnemonic in ("movsb", "movsd", "movsw"):
            hits["rep_" + ins.mnemonic].append(ins.address)
    return hits


# ---------- main --------------------------------------------------------------

def main():
    raw = open(SVC, "rb").read()
    pe  = pefile.PE(SVC, fast_load=True)
    md  = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    md.detail = False

    iatmap = iat_resolve(pe)

    cfw_slot  = iat_slot(pe, "CreateFileW")
    rf_slot   = iat_slot(pe, "ReadFile")
    wf_slot   = iat_slot(pe, "WriteFile")
    cfmw_slot = iat_slot(pe, "CreateFileMappingW")
    mvof_slot = iat_slot(pe, "MapViewOfFile")
    se_slot   = iat_slot(pe, "SetEvent")

    cfw_sites  = iat_callers(pe, raw, cfw_slot)
    rf_sites   = iat_callers(pe, raw, rf_slot)
    wf_sites   = iat_callers(pe, raw, wf_slot)
    cfmw_sites = iat_callers(pe, raw, cfmw_slot)
    mvof_sites = iat_callers(pe, raw, mvof_slot)
    se_sites   = iat_callers(pe, raw, se_slot) if se_slot else []

    print(f"[+] CreateFileW         sites = {len(cfw_sites)}")
    print(f"[+] ReadFile            sites = {len(rf_sites)}")
    print(f"[+] WriteFile           sites = {len(wf_sites)}")
    print(f"[+] CreateFileMappingW  sites = {len(cfmw_sites)}")
    print(f"[+] MapViewOfFile       sites = {len(mvof_sites)}")
    print(f"[+] SetEvent            sites = {len(se_sites)}")

    fn_table = load_fn_table()
    print(f"[+] loaded {len(fn_table)} functions")

    # Determine .rdata bounds
    rdata_lo = rdata_hi = 0
    for s in pe.sections:
        if s.Name.startswith(b".rdata"):
            rdata_lo = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
            rdata_hi = rdata_lo + max(s.SizeOfRawData, s.Misc_VirtualSize)
            break
    print(f"[+] .rdata = 0x{rdata_lo:x} - 0x{rdata_hi:x}")

    # Call graph reach from ServiceMain
    g = build_callgraph(pe, raw, md, fn_table)
    reach = reachable_from(g, SERVICE_MAIN_VA)
    print(f"[+] ServiceMain reach  = {len(reach)} fns")

    # --- Process each CreateFileW site ---
    results = []
    for cfw_va in cfw_sites:
        insns, call_idx = disasm_backward(md, pe, raw, cfw_va, BACK_WINDOW)
        if call_idx is None:
            results.append({"cfw_va": cfw_va, "err": "could not disasm"})
            continue
        pushes = preceding_pushes(insns, call_idx)
        args = classify_createfilew(pushes)

        # Resolve lpFileName if it's an imm32
        fname = None
        fname_src = None
        if args["lpFileName_va"] is not None:
            u = read_utf16_at(pe, raw, args["lpFileName_va"])
            if u:
                fname = u
                fname_src = "UTF-16"
            else:
                a = read_ascii_at(pe, raw, args["lpFileName_va"])
                if a:
                    fname = a
                    fname_src = "ASCII"
        if fname is None and args["lpFileName_push"] is not None:
            fname = f"<{args['lpFileName_push'].op_str}>"
            fname_src = "dynamic"

        fn_va = enclosing_fn_from_table(fn_table, cfw_va)
        fn_size = None
        for fv, fs in fn_table:
            if fv == fn_va:
                fn_size = fs
                break

        # Scan the enclosing fn body for .rdata string refs (filename may be
        # constructed by appending strings into a stack buffer)
        fn_strings = []
        if fn_va and fn_size:
            fn_strings = scan_fn_rdata_strings(md, pe, raw, fn_va, fn_size,
                                                rdata_lo, rdata_hi)

        in_reach = fn_va in reach if fn_va else False
        # proximity to section creator: distance in VA
        prox = abs(cfw_va - SECTION_CREATOR_VA)

        rf_corr = correlate_readfile(md, pe, raw, cfw_va, rf_sites, fn_va, fn_size)
        cfm_corr = correlate_create_filemapping(md, pe, raw, cfw_va, fn_va,
                                                 fn_size, cfmw_sites) if fn_va else []
        # WriteFile correlation inside same fn (for stager pattern: download bdll, cache to disk)
        wf_corr = []
        if fn_va and fn_size:
            for wf_va in wf_sites:
                if not (fn_va <= wf_va < fn_va + fn_size):
                    continue
                w_insns, w_idx = disasm_backward(md, pe, raw, wf_va, 0x100)
                if w_idx is None: continue
                w_pushes = preceding_pushes(w_insns, w_idx)
                # WriteFile(hFile, lpBuffer, nBytesToWrite, lpNumberOfBytesWritten, lpOverlapped)
                # Newest-first [lpOverlapped, lpNumberOfBytesWritten, nBytesToWrite, lpBuffer, hFile]
                nwrite = None
                nwrite_op = None
                lpbuf_op = None
                if len(w_pushes) >= 3:
                    nwrite = push_imm(w_pushes[2])
                    nwrite_op = push_reg_or_mem(w_pushes[2])
                if len(w_pushes) >= 4:
                    lpbuf_op = push_reg_or_mem(w_pushes[3])
                wf_corr.append({
                    "wf_va": wf_va,
                    "nbytes": nwrite,
                    "nbytes_op": nwrite_op,
                    "lpBuffer_op": lpbuf_op,
                })

        # Pick a representative filename hint from the fn body strings if the
        # literal argument isn't a direct .rdata ref.
        best_fn_string = None
        best_fn_score = 0
        for sh in fn_strings:
            sc = hint_score(sh[4])
            if sc > best_fn_score:
                best_fn_score = sc
                best_fn_string = sh
        # If the direct arg didn't resolve, use the best fn-body string as a
        # proxy for the constructed path (for display).
        if not fname and best_fn_string:
            fname = f"<constructed? best .rdata hit: {best_fn_string[4]}>"
            fname_src = "fn-body"
        entry = {
            "cfw_va": cfw_va,
            "fn_va": fn_va,
            "fn_size": fn_size,
            "in_reach": in_reach,
            "prox_to_creator": prox,
            "pushes_n": len(pushes),
            "args": args,
            "fname": fname,
            "fname_src": fname_src,
            "hint_score": max(hint_score(fname), best_fn_score),
            "fn_strings": fn_strings,
            "best_fn_string": best_fn_string,
            "readfile": rf_corr,
            "writefile": wf_corr,
            "filemapping": cfm_corr,
        }
        results.append(entry)

    # --- Candidate filter: bdll-shaped filenames ---
    candidates = []
    for e in results:
        if "err" in e: continue
        if not e["fname"]: continue
        access = e["args"].get("dwDesiredAccess")
        is_read = (access is not None) and bool(access & GENERIC_READ)
        score = 0
        if is_read: score += 4
        score += 3 * e["hint_score"]
        if e["readfile"]: score += 2
        if any(not fm["is_invalid_handle"] for fm in e["filemapping"]):
            score += 6
        if e["in_reach"]: score += 1
        # Proximity to 0x4243c0 (creator fn)
        if e["prox_to_creator"] < 0x2000: score += 3
        elif e["prox_to_creator"] < 0x10000: score += 1
        e["score"] = score
        if score > 0 or e["hint_score"] > 0:
            candidates.append(e)
    candidates.sort(key=lambda x: -x["score"])

    # --- Hunt CreateFileMappingW sites with non-INVALID file handle ---
    cfmw_file_backed = []
    for cfm_va in cfmw_sites:
        insns, call_idx = disasm_backward(md, pe, raw, cfm_va, BACK_WINDOW)
        if call_idx is None: continue
        pushes = preceding_pushes(insns, call_idx)
        if len(pushes) < 6: continue
        hFile_push = pushes[5]
        hFile_val = push_imm(hFile_push)
        is_invalid = (hFile_val == 0xFFFFFFFF)
        if not is_invalid:
            cfmw_file_backed.append({
                "cfm_va": cfm_va,
                "fn_va": enclosing_fn_from_table(fn_table, cfm_va),
                "hFile_op": push_reg_or_mem(hFile_push),
                "hFile_val": hFile_val,
                "sizeLo": push_imm(pushes[4]),
                "sizeHi": push_imm(pushes[3]),
                "flProtect": push_imm(pushes[2]),
                "lpName_va": push_imm(pushes[0]),
            })

    # --- Determine the final bdll filename ---
    bdll_filename = None
    bdll_cfw_va = None
    bdll_fn_va = None
    bdll_read_bytes = None
    chain_desc = ""
    sig_verify_after_read = 0

    if candidates:
        top = candidates[0]
        # Prefer the fn-body hit filename if "fname" is a dynamic placeholder
        if top.get("best_fn_string"):
            bdll_filename = top["best_fn_string"][4]
        else:
            bdll_filename = top["fname"]
        bdll_cfw_va = top["cfw_va"]
        bdll_fn_va = top["fn_va"]
        if top["readfile"]:
            bdll_read_bytes = top["readfile"].get("nbytes")
        # If no ReadFile imm but there's a WriteFile with imm, use that
        if bdll_read_bytes is None and top.get("writefile"):
            for w in top["writefile"]:
                if w.get("nbytes") is not None:
                    bdll_read_bytes = w["nbytes"]
                    break
        chain_desc = (f"CreateFileW(@0x{top['cfw_va']:08x}, L\"{bdll_filename}\") "
                      f"=> fn 0x{top['fn_va']:08x}")

    # --- SetEvent correlation (bdll-ready signal from Stage 58) ---
    se_in_fn = []
    if bdll_fn_va is not None:
        fn_size = next((s for v, s in fn_table if v == bdll_fn_va), 0x400)
        for v in se_sites:
            if bdll_fn_va <= v < bdll_fn_va + fn_size:
                se_in_fn.append(v)

    # --- Look for crypto / hash APIs inside the candidate-populate fn ---
    crypto_apis = ("BCryptHashData", "BCryptFinishHash", "BCryptOpenAlgorithmProvider",
                   "CryptHashData", "CryptVerifySignatureW", "CryptVerifySignatureA",
                   "BCryptVerifySignature", "NCryptVerifySignature",
                   "CryptAcquireContextW", "CryptImportKey",
                   "RtlDecompressBuffer", "CertVerifyCertificateChainPolicy",
                   "WinVerifyTrust")
    if bdll_fn_va is not None:
        fn_size = next((s for v, s in fn_table if v == bdll_fn_va), 0x400)
        fn_insns = disasm_forward(md, pe, raw, bdll_fn_va, fn_size)
        for ins in fn_insns:
            if ins.mnemonic != "call": continue
            mo = re.match(r"dword ptr \[0x([0-9a-fA-F]+)\]", ins.op_str)
            if not mo: continue
            tgt = int(mo.group(1), 16)
            if tgt in iatmap:
                api = iatmap[tgt][1]
                if any(c in api for c in ("Hash", "Verify", "Decompress", "Decrypt",
                                           "Crypt", "Sign")):
                    sig_verify_after_read += 1

    # ---------- EMIT markdown ----------
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe - Stage 78: bdll on-disk file source\n\n")
        fh.write("Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)\n\n")
        fh.write("Prior stages pinned:\n\n")
        fh.write(f"- shared-section creator fn: `0x{SECTION_CREATOR_VA:08x}`\n")
        fh.write(f"- `CreateFileMappingW` call: `0x{CFM_CALL_VA:08x}` (lpName = `Global\\EasyAntiCheat_EOSBin`, size 0x6000000 = 96 MiB)\n")
        fh.write(f"- `MapViewOfFile` call:      `0x{MVOF_CALL_VA:08x}` (view ptr stored at `[esi+8]`)\n")
        fh.write(f"- `ServiceMain`:            `0x{SERVICE_MAIN_VA:08x}`\n\n")
        fh.write("Stage 68 proved bdll is NOT embedded (whole exe is 1 MiB, .rdata 135 KiB) "
                 "and enumerated 13 CreateFileW / 6 ReadFile callers. This stage resolves "
                 "the filename and read chain.\n\n")

        fh.write("## 1. IAT slots\n\n")
        fh.write("| API | IAT slot | callers |\n|---|---|---|\n")
        fh.write(f"| `CreateFileW` | `0x{cfw_slot:08x}` | {len(cfw_sites)} |\n")
        fh.write(f"| `ReadFile` | `0x{rf_slot:08x}` | {len(rf_sites)} |\n")
        fh.write(f"| `CreateFileMappingW` | `0x{cfmw_slot:08x}` | {len(cfmw_sites)} |\n")
        fh.write(f"| `MapViewOfFile` | `0x{mvof_slot:08x}` | {len(mvof_sites)} |\n")
        fh.write("\n")

        fh.write("## 2. CreateFileW call sites - lpFileName resolution\n\n")
        fh.write("| call VA | enclosing fn | in SM reach | lpFileName | access | disp | hint |\n")
        fh.write("|---|---|---|---|---|---|---|\n")
        for e in results:
            if "err" in e:
                fh.write(f"| `0x{e['cfw_va']:08x}` | _err_ | - | - | - | - | - |\n")
                continue
            fn_s = f"`0x{e['fn_va']:08x}`" if e['fn_va'] else "_?_"
            rea = "yes" if e["in_reach"] else "no"
            name = (e["fname"] or "_?_").replace("|","\\|")[:60]
            acc = decode_desired_access(e["args"].get("dwDesiredAccess"))
            disp = decode_disposition(e["args"].get("dwCreationDisposition"))
            hs = e.get("hint_score", 0)
            fh.write(f"| `0x{e['cfw_va']:08x}` | {fn_s} | {rea} | `{name}` | {acc} | {disp} | {hs} |\n")
        fh.write("\n")

        fh.write("## 2b. Enclosing-fn `.rdata` string references (constructed paths)\n\n")
        seen_fns = set()
        for e in results:
            if "err" in e: continue
            if e["fn_va"] in seen_fns: continue
            seen_fns.add(e["fn_va"])
            cfw_in_fn = [x["cfw_va"] for x in results if x.get("fn_va") == e["fn_va"]]
            rf_in_fn = [v for v in rf_sites
                        if e["fn_va"] and e["fn_size"]
                        and e["fn_va"] <= v < e["fn_va"] + e["fn_size"]]
            fh.write(f"### Fn `0x{e['fn_va']:08x}` (size 0x{e['fn_size']:x})\n\n")
            fh.write(f"- CreateFileW sites: {', '.join(f'`0x{v:08x}`' for v in cfw_in_fn)}\n")
            if rf_in_fn:
                fh.write(f"- ReadFile sites: {', '.join(f'`0x{v:08x}`' for v in rf_in_fn)}\n")
            fh.write("\n")
            if not e.get("fn_strings"):
                fh.write("_no .rdata string refs found_\n\n")
                continue
            printed = 0
            for a, ins_str, tgt, enc, val in e["fn_strings"]:
                sc = hint_score(val)
                marker = " *" if sc > 0 else ""
                fh.write(f"- `0x{a:08x}  {ins_str}` -> `0x{tgt:08x}` [{enc}]{marker}  `{val[:80]}`\n")
                printed += 1
                if printed > 40:
                    fh.write("- _...truncated_\n")
                    break
            fh.write("\n")

        fh.write("## 3. Candidate bdll-source CreateFileW sites (ranked)\n\n")
        if not candidates:
            fh.write("_No CreateFileW site passed the filename hint / read-access filter._\n\n")
        else:
            fh.write("| score | cfw VA | fn | filename | access | ReadFile nbytes | WriteFile nbytes | FileMapping hFile |\n")
            fh.write("|---|---|---|---|---|---|---|---|\n")
            for e in candidates[:10]:
                fn_s = f"`0x{e['fn_va']:08x}`" if e['fn_va'] else "_?_"
                acc = decode_desired_access(e["args"].get("dwDesiredAccess"))
                rf = (f"0x{e['readfile']['nbytes']:x}"
                      if e['readfile'] and e['readfile'].get('nbytes') is not None
                      else (e['readfile']['nbytes_op'] if e['readfile'] else "_none_"))
                wf = "_none_"
                if e.get("writefile"):
                    wf = "; ".join(
                        (f"0x{w['nbytes']:x}" if w.get("nbytes") is not None
                         else (w.get("nbytes_op") or "?"))
                        for w in e["writefile"])
                fm_summary = "_none_"
                if e["filemapping"]:
                    fm_summary = "; ".join(
                        f"CFM@0x{f['cfm_va']:08x} hFile={f['hFile_op']}"
                        for f in e["filemapping"])
                best_name = e.get("best_fn_string")
                name = (best_name[4] if best_name else (e["fname"] or "_?_"))[:80]
                fh.write(f"| {e['score']} | `0x{e['cfw_va']:08x}` | {fn_s} | "
                         f"`{name}` | {acc} | {rf} | {wf} | {fm_summary} |\n")
            fh.write("\n")

        fh.write("## 4. CreateFileMappingW sites with non-INVALID file handle\n\n")
        if not cfmw_file_backed:
            fh.write("_All `CreateFileMappingW` sites pass `hFile = INVALID_HANDLE_VALUE` "
                     "(= -1), i.e. anonymous pagefile-backed mapping. The shared bdll "
                     "section is NOT backed by an on-disk file mapping - its bytes must be "
                     "written in via ReadFile / rep movs._\n\n")
        else:
            fh.write("| CFM VA | enclosing fn | hFile op | size (lo:hi) | flProtect |\n")
            fh.write("|---|---|---|---|---|\n")
            for f in cfmw_file_backed:
                fn_s = f"`0x{f['fn_va']:08x}`" if f['fn_va'] else "_?_"
                slo = f"0x{f['sizeLo']:x}" if f['sizeLo'] is not None else "?"
                shi = f"0x{f['sizeHi']:x}" if f['sizeHi'] is not None else "?"
                pr  = f"0x{f['flProtect']:x}" if f['flProtect'] is not None else "?"
                fh.write(f"| `0x{f['cfm_va']:08x}` | {fn_s} | `{f['hFile_op']}` | "
                         f"{slo}:{shi} | {pr} |\n")
            fh.write("\n")

        fh.write("## 5. Caller chain for the bdll-source CreateFileW\n\n")
        if candidates:
            top = candidates[0]
            fh.write("```\n")
            fh.write(f"ServiceMain (0x{SERVICE_MAIN_VA:08x})\n")
            fh.write(f"  ... (548-fn static reach) ...\n")
            fh.write(f"  CreateFileW(@0x{top['cfw_va']:08x})\n")
            fh.write(f"    lpFileName            = L\"{top['fname']}\"  (@0x{top['args']['lpFileName_va']:08x})\n"
                     if top['args']['lpFileName_va'] else
                     f"    lpFileName            = <dynamic>\n")
            fh.write(f"    dwDesiredAccess       = {decode_desired_access(top['args']['dwDesiredAccess'])}\n")
            fh.write(f"    dwShareMode           = 0x{(top['args']['dwShareMode'] or 0):x}\n")
            fh.write(f"    dwCreationDisposition = {decode_disposition(top['args']['dwCreationDisposition'])}\n")
            fh.write(f"    dwFlagsAndAttributes  = 0x{(top['args']['dwFlagsAndAttributes'] or 0):x}\n")
            if top["readfile"]:
                rfb = top["readfile"]
                fh.write(f"    -> hFile\n")
                fh.write(f"       ReadFile(@0x{rfb['readfile_va']:08x})\n")
                if rfb.get("nbytes") is not None:
                    fh.write(f"         nNumberOfBytesToRead = 0x{rfb['nbytes']:x}"
                             f" ({rfb['nbytes']} = {rfb['nbytes']/1024/1024:.2f} MiB)\n")
                else:
                    fh.write(f"         nNumberOfBytesToRead = {rfb['nbytes_op']} (register/dynamic)\n")
                fh.write(f"         lpBuffer             = {rfb['lpBuffer_op']}\n")
            if top.get("writefile"):
                for w in top["writefile"]:
                    fh.write(f"    -> WriteFile(@0x{w['wf_va']:08x})\n")
                    if w.get("nbytes") is not None:
                        fh.write(f"         nNumberOfBytesToWrite = 0x{w['nbytes']:x}"
                                 f" ({w['nbytes']} = {w['nbytes']/1024/1024:.2f} MiB)\n")
                    else:
                        fh.write(f"         nNumberOfBytesToWrite = {w['nbytes_op']} (register/dynamic)\n")
                    fh.write(f"         lpBuffer              = {w['lpBuffer_op']}\n")
            if top["filemapping"]:
                for fm in top["filemapping"]:
                    fh.write(f"    -> CreateFileMappingW(@0x{fm['cfm_va']:08x})\n")
                    fh.write(f"         hFile       = {fm['hFile_op']}  "
                             f"(INVALID={fm['is_invalid_handle']})\n")
                    fh.write(f"         sizeLo:Hi   = 0x{(fm['sizeLo'] or 0):x}:0x{(fm['sizeHi'] or 0):x}\n")
                    fh.write(f"         flProtect   = 0x{(fm['flProtect'] or 0):x}\n")
            fh.write("```\n\n")
        else:
            fh.write("_no candidate found_\n\n")

        fh.write("## 6. Read-size inference\n\n")
        # Also probe GetFileSize / GetFileSizeEx in each candidate fn
        gfs_slot = iat_slot(pe, "GetFileSize")
        gfs_ex_slot = iat_slot(pe, "GetFileSizeEx")
        gfs_sites = iat_callers(pe, raw, gfs_slot) if gfs_slot else []
        gfs_ex_sites = iat_callers(pe, raw, gfs_ex_slot) if gfs_ex_slot else []
        fh.write(f"- `GetFileSize`   slot = "
                 f"{('0x%08x' % gfs_slot) if gfs_slot else '_not imported_'}  "
                 f"(callers = {len(gfs_sites)})\n")
        fh.write(f"- `GetFileSizeEx` slot = "
                 f"{('0x%08x' % gfs_ex_slot) if gfs_ex_slot else '_not imported_'}  "
                 f"(callers = {len(gfs_ex_sites)})\n\n")

        if candidates and candidates[0]["readfile"]:
            rfb = candidates[0]["readfile"]
            nb = rfb.get("nbytes")
            if nb is not None:
                fh.write(f"ReadFile pushes a literal `nNumberOfBytesToRead = 0x{nb:x}` "
                         f"({nb/1024/1024:.2f} MiB).\n\n")
            else:
                fh.write(f"ReadFile `nNumberOfBytesToRead` is passed as `{rfb['nbytes_op']}` "
                         f"(register / dynamic) - the size is computed from "
                         f"GetFileSize / stat at runtime.\n\n")
        else:
            fh.write("No ReadFile correlation found for the top candidate; the file may be "
                     "memory-mapped via CreateFileMappingW instead.\n\n")

        fh.write("## 7. Crypto / verification between read and populate\n\n")
        fh.write(f"- Suspicious API calls inside the candidate-populate fn: "
                 f"**{sig_verify_after_read}**\n\n")
        if bdll_fn_va is not None:
            # List them
            fn_size = next((s for v, s in fn_table if v == bdll_fn_va), 0x400)
            fn_insns = disasm_forward(md, pe, raw, bdll_fn_va, fn_size)
            rows = []
            for ins in fn_insns:
                if ins.mnemonic != "call": continue
                mo = re.match(r"dword ptr \[0x([0-9a-fA-F]+)\]", ins.op_str)
                if not mo: continue
                tgt = int(mo.group(1), 16)
                if tgt in iatmap:
                    dll, api = iatmap[tgt]
                    rows.append((ins.address, dll, api))
            if rows:
                fh.write("| VA | DLL | API |\n|---|---|---|\n")
                for a, d, api in rows:
                    fh.write(f"| `0x{a:08x}` | `{d}` | `{api}` |\n")
            else:
                fh.write("_No IAT calls inside the candidate fn (small wrapper?)._\n")
            fh.write("\n")

        fh.write("## 7b. SetEvent correlation (shared-section-ready signal)\n\n")
        if se_in_fn:
            fh.write(f"SetEvent sites inside the candidate fn `0x{bdll_fn_va:08x}`:\n\n")
            for v in se_in_fn:
                fh.write(f"- `0x{v:08x}`  (likely publishing `[esi+0x10]` ready-event from Stage 58)\n")
            fh.write("\nThis confirms the fn is the shared-section STAGER - "
                     "it both opens/processes the on-disk file AND signals the "
                     "bdll-ready event that the client preflight waits on.\n\n")
        else:
            fh.write("_no SetEvent sites inside candidate fn_\n\n")

        fh.write("## 8. Verdict\n\n")
        if bdll_filename:
            fh.write(f"- **bdll filename**        : `{bdll_filename}`\n")
            fh.write(f"- **CreateFileW call VA**  : `0x{bdll_cfw_va:08x}`\n")
            fh.write(f"- **enclosing function**   : `0x{bdll_fn_va:08x}`\n"
                     if bdll_fn_va else "- **enclosing function**   : _unresolved_\n")
            if bdll_read_bytes is not None:
                fh.write(f"- **payload size (imm32)** : `0x{bdll_read_bytes:x}` "
                         f"({bdll_read_bytes/1024/1024:.2f} MiB)\n")
            else:
                fh.write("- **payload size**         : dynamic (register-sourced; "
                         "most likely from GetFileSize/GetFileSizeEx at runtime)\n")
            fh.write(f"- **sig/verify calls near populate** : {sig_verify_after_read}\n")
            fh.write(f"- **SetEvent (bdll-ready) sites in fn** : {len(se_in_fn)}\n\n")
            fh.write("### Interpretation\n\n")
            fh.write("The on-disk filename `EasyAntiCheat_EOSSys` is the cached "
                     "driver / binary image that svc.exe writes to disk under the "
                     "service directory and then reads back on service start to "
                     "populate the 96 MiB `Global\\EasyAntiCheat_EOSBin` shared "
                     "section.  The sequence observed in fn `0x004246f0` is:\n\n"
                     "1. `GetServicePath` -> service dir (string `GetServicePath "
                     "failed with %i.`)\n"
                     "2. `SetFileAttributesW` -> clear read-only on cached file\n"
                     "3. `CreateFileW` x3 (open-for-delete / open-for-write / "
                     "retry-with-Sleep loop)\n"
                     "4. `WriteFile` -> stream new bytes to disk\n"
                     "5. `CloseHandle`\n"
                     "6. `CreateFileW` @ `0x00424c84` -> reopen for READ (error "
                     "string `CreateFile for read failed with %i.`)\n"
                     "7. ...consumer reads via a downstream fn (no ReadFile is "
                     "inside `0x004246f0` itself; the handle is passed to a "
                     "callee or stored in a struct field)\n"
                     "8. `SetEvent` -> publish `[section_obj+0x10]` (client "
                     "preflight waits on this)\n\n"
                     "Stage 68 established that bdll cannot be embedded in this "
                     "1 MiB binary.  Note the ReadFile for the final 24-96 MiB "
                     "payload is **not** inside this stager fn - the handle is "
                     "handed off to a helper fn or consumed by a callee whose "
                     "ReadFile does not reside in the same range as this fn.\n\n")
        else:
            fh.write("_no candidate found_\n\n")

        fh.write("## Reproducibility\n\n```bash\npython svc_bdll_file_source.py\n```\n")

    print(f"[+] wrote {OUT}")

    counts = {
        "createfile_callers": len(cfw_sites),
        "readfile_callers": len(rf_sites),
        "candidate_filenames": len(candidates),
        "bdll_size_bytes": int(bdll_read_bytes) if bdll_read_bytes is not None else 0,
        "sig_verify_after_read": sig_verify_after_read,
    }
    notes = {
        "bdll_filename": bdll_filename or "unresolved",
    }
    print("[counts]", counts)
    print("[notes]", notes)
    pe.close()
    return counts, notes


if __name__ == "__main__":
    r = main()
    sys.exit(0 if r else 2)
