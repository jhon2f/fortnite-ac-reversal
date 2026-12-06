#!/usr/bin/env python3
"""
svc_stager_callee_read.py - Stage 88.

Stage 78 pinned the shared-section STAGER function `0x004246f0` (ServiceMain
reach, opens `EasyAntiCheat_EOSSys` with CreateFileW, SetEvents the
[section+0x10] ready-event at `0x00424eff`) but found ZERO ReadFile sites
inside the stager itself.  The read of the on-disk `EasyAntiCheat_EOSSys`
image into the mapped section view (`[esi+8]`, from Stage 58) must happen
in a CALLEE of the stager.

This stage:
  1. Enumerates every E8 (near call rel32) callee of fn `0x004246f0`
     (body size 0xcc4, from Stage 78).
  2. For each callee:
     - disassembles the body (LLD prolog to size)
     - locates every IAT call (FF 15) and resolves the api name
     - flags ReadFile sites
     - inspects argument pushes for hFile taken from arg/ecx/eax, and
       lpBuffer that could trace back to [esi+8] (the shared view ptr)
  3. Picks the "populate" fn: a callee whose body contains a ReadFile call.
  4. For that fn, extracts the derivation of nNumberOfBytesToRead
     (GetFileSizeEx / SetFilePointer / header-prefixed chunk etc.) and
     looks for adjacent HASH / SIGNATURE / DECRYPT APIs (BCryptHashData,
     BCryptFinishHash, CryptVerifySignature*, BCryptVerifySignature,
     WinVerifyTrust, RtlDecompressBuffer, ...).

Methodology (I386, cdecl/stdcall; stack grows right-to-left; the LAST push
before the CALL is the FIRST argument - but inside a fastcall/thiscall
callee `this` may arrive in ecx and the file handle may arrive in eax).

Output: C:/Users/user/Downloads/eac/SVC_STAGER_CALLEE_READ.md
"""
from __future__ import annotations
import os, struct, sys, re, json
from collections import defaultdict
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_STAGER_CALLEE_READ.md"
FN_JSON = r"C:\Users\user\Downloads\eac\extract\svc_all_functions.json"

IMAGE_BASE  = 0x400000
STAGER_VA   = 0x004246f0
STAGER_SIZE = 0xcc4

# Interesting IAT APIs (hash/sign/decrypt/file)
FILE_APIS = (
    "ReadFile", "GetFileSizeEx", "GetFileSize", "SetFilePointer",
    "SetFilePointerEx", "CloseHandle", "GetFileType", "GetFileAttributesW",
    "GetFileInformationByHandle", "ReadFileEx", "LockFile", "UnlockFile",
)

CRYPTO_APIS_SUB = ("Hash", "Verify", "Decompress", "Decrypt",
                   "Crypt", "Sign", "RtlDecompressBuffer")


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


def load_fn_table():
    with open(FN_JSON) as fh:
        data = json.load(fh)
    out = [(int(x["va"], 16), int(x["size"])) for x in data]
    out.sort()
    return out


def fn_size_lookup(fn_table, va):
    for v, s in fn_table:
        if v == va:
            return s
    # Binary search for nearest-containing
    lo, hi = 0, len(fn_table) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        f_va, f_sz = fn_table[mid]
        if f_va <= va < f_va + f_sz:
            return f_sz
        if va < f_va:
            hi = mid - 1
        else:
            lo = mid + 1
    return None


# ---------- disasm -----------------------------------------------------------

def disasm_forward(md, pe, raw, start_va, n_bytes):
    body = va_bytes(pe, raw, start_va, n_bytes)
    return list(md.disasm(body, start_va))


def preceding_pushes(insns, call_idx, max_back=40):
    """Return pushes immediately preceding call_idx, newest-first."""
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
    if s == "-1":
        return 0xFFFFFFFF
    try:
        v = int(s, 0)
        if v < 0:
            v = v & 0xFFFFFFFF
        return v
    except ValueError:
        return None


def push_op(ins):
    return ins.op_str.strip() if ins is not None else None


# ---------- E8 callee enumerator --------------------------------------------

def enumerate_e8_callees(md, pe, raw, fn_va, fn_size):
    """Walk the fn body and return all direct E8 (near call rel32) targets."""
    insns = disasm_forward(md, pe, raw, fn_va, fn_size)
    callees = []
    for ins in insns:
        if ins.mnemonic != "call":
            continue
        # Only direct rel32 call: ins.bytes[0] == 0xE8 and operand is numeric
        if not ins.bytes or ins.bytes[0] != 0xE8:
            continue
        s = ins.op_str.strip()
        if not s.startswith("0x"):
            continue
        try:
            tgt = int(s, 0)
        except ValueError:
            continue
        callees.append((ins.address, tgt))
    return callees


# ---------- callee analysis --------------------------------------------------

def iat_calls_in_fn(md, pe, raw, fn_va, fn_size, iatmap):
    """Return list of (call_va, dll, api, iat_slot) for FF 15 IAT calls in fn."""
    insns = disasm_forward(md, pe, raw, fn_va, fn_size)
    out = []
    for ins in insns:
        if ins.mnemonic != "call":
            continue
        # FF 15 dword ptr [imm32]
        if not ins.bytes or ins.bytes[:2] != b"\xFF\x15":
            continue
        mo = re.match(r"dword ptr \[0x([0-9a-fA-F]+)\]", ins.op_str)
        if not mo:
            continue
        slot = int(mo.group(1), 16)
        if slot in iatmap:
            dll, api = iatmap[slot]
            out.append((ins.address, dll, api, slot))
    return out


def analyze_readfile_site(insns, call_idx):
    """Extract (hFile_op, lpBuffer_op, nBytesToRead_op, nBytesRead_op, overlapped_op).

    ReadFile(hFile, lpBuffer, nNumberOfBytesToRead, lpNumberOfBytesRead, lpOverlapped)
    stdcall; pushes right-to-left: last push is first arg (hFile).
    Newest-first: [lpOverlapped, lpNumberOfBytesRead, nBytesToRead, lpBuffer, hFile]
    """
    pushes = preceding_pushes(insns, call_idx, max_back=20)
    args = {"hFile": None, "lpBuffer": None, "nBytesToRead": None,
            "lpNumberOfBytesRead": None, "lpOverlapped": None,
            "nBytesToRead_imm": None, "n_pushes": len(pushes)}
    if len(pushes) >= 5:
        args["lpOverlapped"]       = push_op(pushes[0])
        args["lpNumberOfBytesRead"]= push_op(pushes[1])
        args["nBytesToRead"]       = push_op(pushes[2])
        args["nBytesToRead_imm"]   = push_imm(pushes[2])
        args["lpBuffer"]           = push_op(pushes[3])
        args["hFile"]              = push_op(pushes[4])
    elif pushes:
        # partial
        for i, p in enumerate(pushes):
            args[f"push{i}"] = push_op(p)
    return args


def detect_integrity_adjacency(iat_calls):
    """Count IAT calls whose api name matches a hash/sign/decrypt substring."""
    rows = []
    for va, dll, api, slot in iat_calls:
        if any(sub in api for sub in CRYPTO_APIS_SUB):
            rows.append((va, dll, api))
    return rows


def esi_offset_usage(md, pe, raw, fn_va, fn_size):
    """Scan the fn body for memory ops touching `[esi+8]` (the shared-view ptr)
    or `[esi+N]` for any N - used to prove the callee works on the stager's
    section-object struct."""
    insns = disasm_forward(md, pe, raw, fn_va, fn_size)
    hits = []
    pat = re.compile(r"\[esi(?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?\]")
    for ins in insns:
        m = pat.search(ins.op_str)
        if m:
            hits.append((ins.address, ins.mnemonic + " " + ins.op_str))
    return hits


# ---------- main --------------------------------------------------------------

def main():
    raw = open(SVC, "rb").read()
    pe  = pefile.PE(SVC, fast_load=True)
    md  = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    md.detail = False

    iatmap = iat_resolve(pe)
    fn_table = load_fn_table()

    rf_slot = iat_slot(pe, "ReadFile")
    print(f"[+] ReadFile IAT slot = 0x{rf_slot:08x}")
    print(f"[+] stager fn         = 0x{STAGER_VA:08x} (size 0x{STAGER_SIZE:x})")

    # Step 1: enumerate all E8 callees of stager fn
    callees_raw = enumerate_e8_callees(md, pe, raw, STAGER_VA, STAGER_SIZE)
    print(f"[+] E8 call sites in stager = {len(callees_raw)}")

    # Dedup by target
    target_sites = defaultdict(list)
    for call_va, tgt in callees_raw:
        target_sites[tgt].append(call_va)
    unique_callees = sorted(target_sites.keys())
    print(f"[+] unique callee targets   = {len(unique_callees)}")

    # Step 2+3: For each callee, analyze body
    callee_info = []
    for tgt in unique_callees:
        size = fn_size_lookup(fn_table, tgt)
        if size is None or size == 0:
            # Not in fn table; try a reasonable default to still probe
            size = 0x400
            size_src = "fallback"
        else:
            size_src = "fn-table"
        # IAT calls
        ias = iat_calls_in_fn(md, pe, raw, tgt, size, iatmap)
        rf_sites = [row for row in ias if row[2] == "ReadFile"]
        file_api_rows = [row for row in ias if row[2] in FILE_APIS]
        crypto_rows = detect_integrity_adjacency(ias)
        esi_refs = esi_offset_usage(md, pe, raw, tgt, size)
        # ReadFile details
        rf_details = []
        if rf_sites:
            insns = disasm_forward(md, pe, raw, tgt, size)
            for rf_va, dll, api, slot in rf_sites:
                # find index of rf_va in insns
                call_idx = None
                for i, ins in enumerate(insns):
                    if ins.address == rf_va:
                        call_idx = i
                        break
                if call_idx is None:
                    continue
                args = analyze_readfile_site(insns, call_idx)
                rf_details.append({"va": rf_va, "args": args})

        callee_info.append({
            "target": tgt,
            "size": size,
            "size_src": size_src,
            "call_sites": target_sites[tgt],
            "iat_calls": ias,
            "readfile_sites": rf_sites,
            "readfile_details": rf_details,
            "file_api_sites": file_api_rows,
            "crypto_sites": crypto_rows,
            "esi_refs": esi_refs,
        })

    # Step 4: pick populate candidates
    candidates = [c for c in callee_info if c["readfile_sites"]]
    print(f"[+] callees with ReadFile = {len(candidates)}")

    # Rank: more ReadFile + more file-API diversity + esi-ref presence
    def score(c):
        return (len(c["readfile_sites"]) * 10
                + len(set(a for _, _, a, _ in c["file_api_sites"])) * 3
                + len(c["esi_refs"]) * 1
                + len(c["crypto_sites"]) * 2)
    candidates.sort(key=lambda c: -score(c))

    populate_fn = candidates[0] if candidates else None
    populate_va = populate_fn["target"] if populate_fn else None

    # Step 5+6: Dump full disasm of populate fn + integrity check listing
    populate_disasm = []
    integrity_rows = []
    size_derivation_notes = []
    if populate_fn:
        pva, psize = populate_fn["target"], populate_fn["size"]
        insns = disasm_forward(md, pe, raw, pva, psize)
        for ins in insns:
            populate_disasm.append((ins.address, ins.mnemonic, ins.op_str,
                                    ins.bytes.hex()))
        integrity_rows = populate_fn["crypto_sites"]
        # Try to find GetFileSizeEx / SetFilePointer context for size derivation
        for va, dll, api, slot in populate_fn["iat_calls"]:
            if api in ("GetFileSizeEx", "GetFileSize", "SetFilePointer",
                       "SetFilePointerEx"):
                size_derivation_notes.append((va, api))

    # ---------- EMIT markdown ----------
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe - Stage 88: stager-callee bdll ReadFile into shared view\n\n")
        fh.write("Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)\n\n")
        fh.write("Prior stages pinned:\n\n")
        fh.write(f"- stager fn:   `0x{STAGER_VA:08x}` (size 0x{STAGER_SIZE:x})\n")
        fh.write("- stager opens `EasyAntiCheat_EOSSys` (CreateFileW x4 inside stager)\n")
        fh.write("- stager signals SetEvent@`0x00424eff` ([section+0x10] ready-event)\n")
        fh.write("- shared-view ptr stored at `[esi+8]` by Stage 58's MapViewOfFile\n")
        fh.write("- Stage 78: 0 ReadFile sites inside stager body (handle handed off to callee)\n\n")

        fh.write("## 1. E8 callees of stager fn\n\n")
        fh.write(f"Total E8 call sites in stager: **{len(callees_raw)}**  "
                 f"(unique targets: **{len(unique_callees)}**)\n\n")
        fh.write("| target | size | src | call sites | IAT calls | ReadFile | GetFileSize* | SetFilePtr* | CloseHandle | crypto | [esi+N] refs |\n")
        fh.write("|---|---|---|---|---|---|---|---|---|---|---|\n")
        for c in callee_info:
            apis = set(a for _, _, a, _ in c["iat_calls"])
            has_rf = "**yes**" if any(a == "ReadFile" for a in apis) else "no"
            has_gfs = "yes" if any(a.startswith("GetFileSize") for a in apis) else "no"
            has_sfp = "yes" if any(a.startswith("SetFilePointer") for a in apis) else "no"
            has_ch = "yes" if "CloseHandle" in apis else "no"
            csites = " ".join(f"0x{v:x}" for v in c["call_sites"][:3])
            if len(c["call_sites"]) > 3:
                csites += " ..."
            fh.write(f"| `0x{c['target']:08x}` | 0x{c['size']:x} | {c['size_src']} | "
                     f"{csites} | {len(c['iat_calls'])} | {has_rf} | {has_gfs} | "
                     f"{has_sfp} | {has_ch} | {len(c['crypto_sites'])} | "
                     f"{len(c['esi_refs'])} |\n")
        fh.write("\n")

        fh.write("## 2. Callees containing a ReadFile IAT call\n\n")
        if not candidates:
            fh.write("_No stager callee contains a direct FF15 ReadFile call._\n\n")
            fh.write("Follow-ups: (a) the ReadFile may be reached via a second-level "
                     "callee (grandchild of stager), (b) the handle may be stored into "
                     "a struct field and read by an unrelated worker thread, or (c) the "
                     "section may be filled by a non-ReadFile mechanism (e.g. ReadFile "
                     "indirect via a dispatcher thunk, or a manual NtReadFile syscall).\n\n")
        else:
            fh.write("| candidate | ReadFile sites | GetFileSizeEx | SetFilePointer | CloseHandle | crypto adj |\n")
            fh.write("|---|---|---|---|---|---|\n")
            for c in candidates:
                apis = [a for _, _, a, _ in c["iat_calls"]]
                fh.write(f"| `0x{c['target']:08x}` | {len(c['readfile_sites'])} | "
                         f"{apis.count('GetFileSizeEx')} | "
                         f"{apis.count('SetFilePointer') + apis.count('SetFilePointerEx')} | "
                         f"{apis.count('CloseHandle')} | "
                         f"{len(c['crypto_sites'])} |\n")
            fh.write("\n")

        fh.write("## 3. Populate fn\n\n")
        if not populate_fn:
            fh.write("_No populate fn candidate._\n\n")
        else:
            fh.write(f"- **populate fn VA**     : `0x{populate_fn['target']:08x}`\n")
            fh.write(f"- **body size**          : 0x{populate_fn['size']:x} bytes\n")
            fh.write(f"- **size source**        : {populate_fn['size_src']}\n")
            fh.write(f"- **stager call sites**  : {', '.join(f'`0x{v:08x}`' for v in populate_fn['call_sites'])}\n\n")

            fh.write("### 3a. IAT calls in populate fn\n\n")
            if populate_fn["iat_calls"]:
                fh.write("| VA | DLL | API |\n|---|---|---|\n")
                for v, d, api, slot in populate_fn["iat_calls"]:
                    fh.write(f"| `0x{v:08x}` | `{d}` | `{api}` |\n")
            else:
                fh.write("_no IAT calls_\n")
            fh.write("\n")

            fh.write("### 3b. ReadFile site arg resolution\n\n")
            for rfd in populate_fn["readfile_details"]:
                a = rfd["args"]
                fh.write(f"ReadFile @ `0x{rfd['va']:08x}` (n_pushes = {a.get('n_pushes', 0)}):\n\n")
                fh.write(f"- hFile                = `{a.get('hFile')}`\n")
                fh.write(f"- lpBuffer             = `{a.get('lpBuffer')}`\n")
                nread_imm = a.get("nBytesToRead_imm")
                if nread_imm is not None:
                    fh.write(f"- nNumberOfBytesToRead = `{a.get('nBytesToRead')}`  "
                             f"(= 0x{nread_imm:x} = {nread_imm/1024/1024:.2f} MiB)\n")
                else:
                    fh.write(f"- nNumberOfBytesToRead = `{a.get('nBytesToRead')}` "
                             f"(register/dynamic - size derived at runtime)\n")
                fh.write(f"- lpNumberOfBytesRead  = `{a.get('lpNumberOfBytesRead')}`\n")
                fh.write(f"- lpOverlapped         = `{a.get('lpOverlapped')}`\n\n")

            fh.write("### 3c. `[esi+N]` field refs (shared-section struct access)\n\n")
            if populate_fn["esi_refs"]:
                for v, s in populate_fn["esi_refs"][:40]:
                    fh.write(f"- `0x{v:08x}  {s}`\n")
                if len(populate_fn["esi_refs"]) > 40:
                    fh.write(f"- _... {len(populate_fn['esi_refs']) - 40} more_\n")
            else:
                fh.write("_no [esi+N] refs found - callee may receive the view ptr "
                         "as an explicit arg rather than inheriting `esi` from the stager_\n")
            fh.write("\n")

            fh.write("### 3d. File-size derivation adjacency\n\n")
            if size_derivation_notes:
                fh.write("| VA | API |\n|---|---|\n")
                for v, api in size_derivation_notes:
                    fh.write(f"| `0x{v:08x}` | `{api}` |\n")
                fh.write("\n")
            else:
                fh.write("_no GetFileSize/SetFilePointer calls - size may come from "
                         "a header prefix read at a prior ReadFile, or from the "
                         "section size constant (0x6000000)_\n\n")

            fh.write("### 3e. Integrity / crypto-check adjacency\n\n")
            if integrity_rows:
                fh.write("| VA | DLL | API |\n|---|---|---|\n")
                for v, d, api in integrity_rows:
                    fh.write(f"| `0x{v:08x}` | `{d}` | `{api}` |\n")
                fh.write("\nAt least one hash/verify/decrypt call is adjacent to the "
                         "ReadFile - the callee performs integrity verification before "
                         "or after writing the bytes into the shared view.\n\n")
            else:
                fh.write("_no Hash/Verify/Decrypt/Crypt/Sign IAT calls inside the "
                         "populate fn - integrity verification is not present at this "
                         "level; it may occur higher in the stager, lower in a "
                         "grandchild callee, or inline (SHA256 implemented in-situ)._\n\n")

            fh.write("### 3f. Full populate-fn disasm\n\n")
            fh.write("```\n")
            for a, mnem, ops, bhex in populate_disasm:
                fh.write(f"0x{a:08x}  {bhex:<16}  {mnem:<8} {ops}\n")
            fh.write("```\n\n")

        fh.write("## 4. Verdict\n\n")
        if populate_fn:
            fh.write(f"- **populate fn VA**   : `0x{populate_fn['target']:08x}`\n")
            fh.write(f"- **ReadFile sites**   : {len(populate_fn['readfile_sites'])}\n")
            fh.write(f"- **integrity calls**  : {len(integrity_rows)}\n")
            fh.write(f"- **size derivation**  : "
                     f"{'direct (GetFileSizeEx/SetFilePointer)' if size_derivation_notes else 'register/dynamic (likely GetFileSizeEx result stashed in a register or struct field)'}\n\n")
        else:
            fh.write("- No ReadFile-bearing callee was found among the stager's direct "
                     "E8 callees. The bytes must flow via a deeper callee or via an "
                     "indirect / non-IAT read path (e.g. memory-mapped view fault).\n\n")

        fh.write("## Reproducibility\n\n```bash\npython svc_stager_callee_read.py\n```\n")

    print(f"[+] wrote {OUT}")

    counts = {
        "stager_callees": len(unique_callees),
        "readfile_sites_in_callees": sum(len(c["readfile_sites"]) for c in callee_info),
        "populate_fn_candidates": len(candidates),
        "integrity_check_calls": len(integrity_rows),
    }
    notes = {
        "populate_fn_va": f"0x{populate_va:08x}" if populate_va is not None else "unresolved",
    }
    print("[counts]", counts)
    print("[notes]", notes)
    pe.close()
    return counts, notes


if __name__ == "__main__":
    r = main()
    sys.exit(0 if r else 2)
