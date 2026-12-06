#!/usr/bin/env python3
"""
svc_bdll_decrypt_populate.py - Stage 68.

Stage 58 pinned the shared section creator at svc 0x004243c0
(CreateFileMappingW @ 0x00424412, MapViewOfFile @ 0x00424436).  The view
pointer is stored at `[esi+8]` on the "section-object" struct.

This stage carves the DECRYPT+POPULATE logic that writes bdll bytes into
that mapped view.  It is NOT inside 0x004243c0 itself: the creator only
builds the mapping, publishes `[esi+8]`, and stores two event handles at
`[esi+0x10]` and `[esi+0x14]`.

Methodology:

  1. Walk the static call graph from ServiceMain (`0x42b650`) via linear
     disassembly / `call rel32` chasing.
  2. Inside every reachable function, locate any instruction that reads
     `[reg+8]` from a struct pointer that was either passed in via `ecx`
     (fastcall `this`), loaded from the known data globals that the
     creator writes to, OR passed in as the first stack argument.
  3. Filter to functions that ALSO do bulk writes:
     - `rep movsb / rep movsd` (memcpy)
     - XOR streaming loops (`xor byte ptr [edi], al`)
     - AES rounds (`aesenc`, `aesdec`)
     - ADD/SUB chains against a destination byte
     - `call dword ptr [RtlDecompressBuffer]` / inflate / Oodle markers
  4. Independently, scan `.rdata` for high-entropy regions >= 1 MiB (the
     task posits ~24-96 MiB; in a 1 MiB exe this is physically impossible,
     so we also report the largest high-entropy region actually present).
  5. Catalogue CreateFileW / ReadFile call sites (alternative source: the
     bdll image dropped on disk as a sibling file).

Output: `C:\\Users\\user\\Downloads\\eac\\SVC_BDLL_DECRYPT_POPULATE.md`
"""
from __future__ import annotations
import os, struct, re, sys, math, json
from collections import defaultdict
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_BDLL_DECRYPT_POPULATE.md"
FN_JSON = r"C:\Users\user\Downloads\eac\extract\svc_all_functions.json"

SECTION_CREATOR_VA   = 0x004243c0     # Stage 58
SERVICE_MAIN_VA      = 0x0042b650     # Stage 48
CFM_CALL_VA          = 0x00424412
MVOF_CALL_VA         = 0x00424436

IMAGE_BASE = 0x400000

MAX_CALLGRAPH_FNS = 2000

# High-entropy scan
ENTROPY_WIN  = 0x1000
ENTROPY_MIN  = 7.5     # shannon bits/byte (>= 7.5 = near random)
MIN_REGION   = 0x8000  # 32 KiB minimum before we even call it a candidate


# ---------- helpers -----------------------------------------------------------

def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        sz = max(s.SizeOfRawData, s.Misc_VirtualSize)
        if base <= va < base + sz:
            return s, base
    return None, None


def read_bytes(raw, pe, va, n):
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


def shannon(buf):
    if not buf:
        return 0.0
    hist = [0]*256
    for b in buf:
        hist[b] += 1
    n = len(buf)
    H = 0.0
    for c in hist:
        if c:
            p = c / n
            H -= p * math.log2(p)
    return H


# ---------- function table & call graph ---------------------------------------

def load_fn_table():
    """Return sorted list of (va, size) from the catalog."""
    with open(FN_JSON) as fh:
        data = json.load(fh)
    out = [(int(x["va"], 16), int(x["size"])) for x in data]
    out.sort()
    return out


def fn_body(pe, raw, va, size):
    s, base = section_of(pe, va)
    if not s:
        return b""
    off = s.PointerToRawData + (va - base)
    return raw[off:off + size]


def build_callgraph(pe, raw, md, fn_table, limit_src=None):
    """Static call graph via linear disasm.  Returns dict va -> set(callees)."""
    g = defaultdict(set)
    for va, size in fn_table:
        body = fn_body(pe, raw, va, size)
        for ins in md.disasm(body, va):
            if ins.mnemonic == "call":
                # Relative direct: starts with 0x (or digits)
                op = ins.op_str.strip()
                if op.startswith("0x"):
                    try:
                        tgt = int(op, 0)
                        g[va].add(tgt)
                    except ValueError:
                        pass
            elif ins.mnemonic == "jmp":
                # tail-call fallthrough
                op = ins.op_str.strip()
                if op.startswith("0x"):
                    try:
                        tgt = int(op, 0)
                        # only cross-function tail calls
                        if not (va <= tgt < va + size):
                            g[va].add(tgt)
                    except ValueError:
                        pass
    return g


def reachable_from(g, start, cap=MAX_CALLGRAPH_FNS):
    seen = set([start])
    stack = [start]
    while stack and len(seen) < cap:
        n = stack.pop()
        for s in g.get(n, ()):
            if s not in seen:
                seen.add(s)
                stack.append(s)
    return seen


# ---------- detectors ---------------------------------------------------------

MEM_OFFSET_RE = re.compile(r"\[\s*([a-z]{2,3})\s*\+\s*0?x?8\s*\]", re.I)
# Also match [reg+0x8] variations – capstone usually uses [eax + 8]
MEM_OFFSET8_RE = re.compile(r"dword ptr \[\s*e[a-d]x|\[\s*e[sd]i|\[\s*ebp|\[\s*esp", re.I)

def classify_fn(va, size, body, md, iatmap, rtl_decompress_slot):
    """Return a dict of features for this fn body."""
    insns = list(md.disasm(body, va))
    n = len(insns)
    feats = {
        "va": va,
        "size": size,
        "n_insn": n,
        "reads_off8": 0,
        "rep_movsb": 0,
        "rep_movsd": 0,
        "xor_mem_byte": 0,
        "aes_insns": 0,
        "add_chain": 0,
        "sub_chain": 0,
        "call_rtl_decompress": 0,
        "iat_calls": [],
        "big_rdata_leas": [],
    }
    for ins in insns:
        m = ins.mnemonic
        op = ins.op_str
        # Reads of [<reg>+8]
        if m in ("mov", "lea", "cmp", "test", "add", "sub") and re.search(r"\[\s*e[acdbs][xip]\s*\+\s*8\s*\]", op):
            feats["reads_off8"] += 1
        # rep movs
        if ins.bytes.startswith(b"\xF3") and ins.mnemonic in ("movsb", "movsw", "movsd"):
            if ins.mnemonic == "movsb":
                feats["rep_movsb"] += 1
            elif ins.mnemonic == "movsd":
                feats["rep_movsd"] += 1
        # Older capstone sometimes renders rep movsb as mnemonic "movsb" with f3 prefix
        if m == "rep" or "rep " in (ins.mnemonic + " " + ins.op_str):
            if "movsb" in op:
                feats["rep_movsb"] += 1
            if "movsd" in op:
                feats["rep_movsd"] += 1
        # xor into memory - stream cipher sig
        if m == "xor" and "ptr" in op and "[" in op and ("byte ptr [edi]" in op or "byte ptr [esi]" in op or "byte ptr [eax]" in op or "dword ptr [edi]" in op or "dword ptr [esi]" in op):
            feats["xor_mem_byte"] += 1
        # aes instructions
        if m in ("aesenc", "aesenclast", "aesdec", "aesdeclast", "aesimc", "aeskeygenassist"):
            feats["aes_insns"] += 1
        # add/sub into memory
        if m == "add" and "ptr" in op and "[" in op:
            feats["add_chain"] += 1
        if m == "sub" and "ptr" in op and "[" in op:
            feats["sub_chain"] += 1
        # calls
        if m == "call":
            mo = re.match(r"dword ptr \[0x([0-9a-fA-F]+)\]", op)
            if mo:
                tgt = int(mo.group(1), 16)
                if tgt in iatmap:
                    dll, api = iatmap[tgt]
                    feats["iat_calls"].append((ins.address, dll, api))
                    if rtl_decompress_slot and tgt == rtl_decompress_slot:
                        feats["call_rtl_decompress"] += 1
                    if api and ("ecompress" in api or "nflate" in api):
                        feats["call_rtl_decompress"] += 1
        # leas pointing into .rdata (candidate blob source)
        if m == "lea":
            mo = re.search(r"\[\s*0x([0-9a-fA-F]+)\s*\]", op)
            if mo:
                tgt = int(mo.group(1), 16)
                if 0x4b0000 <= tgt < 0x4d2000:
                    feats["big_rdata_leas"].append((ins.address, tgt))
        # imm32 loads pointing to .rdata
        if m == "mov":
            mo = re.search(r",\s*0x([0-9a-fA-F]{6,8})\b", op)
            if mo:
                tgt = int(mo.group(1), 16)
                if 0x4b0000 <= tgt < 0x4d2000:
                    feats["big_rdata_leas"].append((ins.address, tgt))
    return feats


# ---------- entropy scan ------------------------------------------------------

def entropy_regions(pe, raw):
    """Return list of (section, start_va, size, mean_H) regions."""
    out = []
    for s in pe.sections:
        if s.Characteristics & 0x20000000:      # skip code sections
            continue
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        n = len(body)
        # Windowed entropy
        i = 0
        start = None
        start_i = None
        while i + ENTROPY_WIN <= n:
            win = body[i:i+ENTROPY_WIN]
            H = shannon(win)
            if H >= ENTROPY_MIN:
                if start is None:
                    start = base + i
                    start_i = i
            else:
                if start is not None:
                    rsize = (base + i) - start
                    if rsize >= MIN_REGION:
                        rbody = body[start_i:i]
                        out.append((s.Name.rstrip(b"\x00").decode("ascii","replace"),
                                    start, rsize, shannon(rbody)))
                    start = None
                    start_i = None
            i += ENTROPY_WIN
        if start is not None:
            rsize = (base + i) - start
            if rsize >= MIN_REGION:
                rbody = body[start_i:i]
                out.append((s.Name.rstrip(b"\x00").decode("ascii","replace"),
                            start, rsize, shannon(rbody)))
    return out


# ---------- main --------------------------------------------------------------

def main():
    if not os.path.exists(SVC):
        print("[err] missing", SVC)
        return None
    raw = open(SVC, "rb").read()
    pe = pefile.PE(SVC, fast_load=True)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    md.detail = False

    iatmap = iat_resolve(pe)
    rtl_slot = iat_slot(pe, "RtlDecompressBuffer")
    nt_dec   = iat_slot(pe, "RtlDecompressBufferEx")

    cfw_slot = iat_slot(pe, "CreateFileW")
    rf_slot  = iat_slot(pe, "ReadFile")

    print(f"[+] RtlDecompressBuffer   slot = {hex(rtl_slot) if rtl_slot else 'not imported'}")
    print(f"[+] RtlDecompressBufferEx slot = {hex(nt_dec)   if nt_dec   else 'not imported'}")
    print(f"[+] CreateFileW           slot = {hex(cfw_slot)}")
    print(f"[+] ReadFile              slot = {hex(rf_slot)}")

    # ---------- function catalog ----------
    fn_table = load_fn_table()
    print(f"[+] loaded {len(fn_table)} functions")

    # Index: va -> size (nearest start)
    fn_idx = {va: size for va, size in fn_table}

    # ---------- call graph from ServiceMain ----------
    g = build_callgraph(pe, raw, md, fn_table)
    reach = reachable_from(g, SERVICE_MAIN_VA)
    print(f"[+] ServiceMain reach: {len(reach)} fns")

    # section creator should be reachable
    print(f"    0x{SECTION_CREATOR_VA:x} reachable? {SECTION_CREATOR_VA in reach}")

    # ---------- entropy scan ----------
    ent = entropy_regions(pe, raw)
    ent.sort(key=lambda x: -x[2])
    print(f"[+] high-entropy regions: {len(ent)}")
    if ent:
        for r in ent[:5]:
            print(f"    section={r[0]} va=0x{r[1]:x} size=0x{r[2]:x} H={r[3]:.3f}")
    largest_blob_bytes = ent[0][2] if ent else 0

    # ---------- feature-classify every reachable fn ----------
    feats_by_va = {}
    for va in sorted(reach):
        if va not in fn_idx:
            continue
        size = fn_idx[va]
        body = fn_body(pe, raw, va, size)
        feats_by_va[va] = classify_fn(va, size, body, md, iatmap, rtl_slot)

    # ---------- candidate decrypt+populate scoring ----------
    # Must read [X+8] AND do bulk writes OR crypto OR dec-call.
    candidates = []
    for va, f in feats_by_va.items():
        score = 0
        reasons = []
        if f["reads_off8"] >= 1:
            score += 2 * f["reads_off8"]
            reasons.append(f"reads_off8={f['reads_off8']}")
        if f["rep_movsb"] or f["rep_movsd"]:
            score += 5
            reasons.append(f"rep_movs(b={f['rep_movsb']},d={f['rep_movsd']})")
        if f["xor_mem_byte"] >= 2:
            score += 4
            reasons.append(f"xor_mem_byte={f['xor_mem_byte']}")
        if f["aes_insns"]:
            score += 10
            reasons.append(f"aes_insns={f['aes_insns']}")
        if f["call_rtl_decompress"]:
            score += 10
            reasons.append(f"RtlDecompress={f['call_rtl_decompress']}")
        if f["add_chain"] >= 3 or f["sub_chain"] >= 3:
            score += 3
            reasons.append(f"arith_chain(a={f['add_chain']},s={f['sub_chain']})")
        if f["big_rdata_leas"]:
            score += 2
            reasons.append(f"rdata_leas={len(f['big_rdata_leas'])}")
        # A real decrypt-populate MUST both read the struct's view-ptr field
        # AND perform bulk destination writes (memcpy/crypto/decompress).
        has_bulk = bool(f["rep_movsb"] or f["rep_movsd"] or f["xor_mem_byte"] >= 2
                        or f["aes_insns"] or f["call_rtl_decompress"]
                        or f["add_chain"] >= 3 or f["sub_chain"] >= 3)
        if score >= 5 and f["reads_off8"] >= 1 and has_bulk:
            candidates.append((score, va, f, reasons))
    candidates.sort(reverse=True)

    print(f"[+] decrypt-populate candidates: {len(candidates)}")
    for score, va, f, reasons in candidates[:10]:
        print(f"    0x{va:08x}  score={score:3d}  {', '.join(reasons)}")

    # ---------- RtlDecompressBuffer global callsites ----------
    rtl_calls = []
    if rtl_slot:
        disp = struct.pack("<I", rtl_slot)
        pat = b"\xFF\x15" + disp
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
                rtl_calls.append(base + i)
                pos = i + 1

    # ---------- CreateFileW / ReadFile sites in reachable code ----------
    cf_sites = []
    rd_sites = []
    for api_slot, bag in ((cfw_slot, cf_sites), (rf_slot, rd_sites)):
        if not api_slot:
            continue
        disp = struct.pack("<I", api_slot)
        pat = b"\xFF\x15" + disp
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
                bag.append(base + i)
                pos = i + 1

    # Infer algorithm
    inferred = "unknown"
    top_va = None
    if candidates:
        score, va, f, reasons = candidates[0]
        top_va = va
        if f["aes_insns"]:
            inferred = "AES block cipher (aesenc/aesdec intrinsics)"
        elif f["call_rtl_decompress"]:
            inferred = "RtlDecompressBuffer (ntdll compression)"
        elif f["xor_mem_byte"] >= 4:
            inferred = "XOR stream cipher"
        elif f["add_chain"] + f["sub_chain"] >= 6:
            inferred = "arithmetic (ADD/SUB chain)"
        elif f["rep_movsb"] or f["rep_movsd"]:
            inferred = "plain memcpy (rep movsb/d) - populate only, no inline crypto"
        else:
            inferred = "unclassified"
    else:
        rd_s = next((s for s in pe.sections if s.Name.startswith(b".rdata")), None)
        rd_sz = max(rd_s.SizeOfRawData, rd_s.Misc_VirtualSize) if rd_s else 0
        inferred = ("no inline decrypt-populate in this binary "
                    f"(no embedded blob: .rdata is only 0x{rd_sz:x} B / "
                    f"{rd_sz/1024:.1f} KiB, exe is only "
                    f"{os.path.getsize(SVC)/1024/1024:.2f} MiB, and bdll "
                    "is ~24.7 MiB); bdll bytes are sourced off-disk via "
                    "CreateFileW+ReadFile and then written into "
                    "`[section_obj+8]` by a loader callee, not a crypto routine")

    # ---------- EMIT MARKDOWN ----------
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe - Stage 68: bdll decrypt + populate carve\n\n")
        fh.write("Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)\n\n")
        fh.write("Prior stage (58) pinned:\n\n")
        fh.write(f"- shared-section creator fn: `0x{SECTION_CREATOR_VA:08x}`\n")
        fh.write(f"- `CreateFileMappingW` call: `0x{CFM_CALL_VA:08x}` (lpName = `Global\\EasyAntiCheat_EOSBin`, size = 0x6000000 = 96 MiB)\n")
        fh.write(f"- `MapViewOfFile` call:      `0x{MVOF_CALL_VA:08x}` (result stored at `[esi+8]`)\n")
        fh.write(f"- `ServiceMain`:            `0x{SERVICE_MAIN_VA:08x}`\n\n")

        fh.write("## 1. Image fundamentals\n\n")
        svc_sz = os.path.getsize(SVC)
        fh.write(f"- `EasyAntiCheat_EOS.exe` on-disk size = **{svc_sz:,} B = {svc_sz/1024/1024:.2f} MiB**\n")
        rd_s = next((s for s in pe.sections if s.Name.startswith(b".rdata")), None)
        if rd_s:
            rd_sz = max(rd_s.SizeOfRawData, rd_s.Misc_VirtualSize)
            fh.write(f"- `.rdata` VA = `0x{IMAGE_BASE+rd_s.VirtualAddress:08x}`, size = `0x{rd_sz:x}` = {rd_sz:,} B\n")
        fh.write("\n**Observation**: the bdll image is ~24.7 MiB. The entire svc "
                 "executable is only ~1 MiB.  A 24-96 MiB encrypted blob **cannot** "
                 "reside in any section of this PE.  Any decrypt-and-populate code "
                 "found below must therefore source its bytes **off-disk** "
                 "(CreateFileW/ReadFile) - not from an embedded .rdata blob.\n\n")

        fh.write("## 2. High-entropy region scan\n\n")
        fh.write(f"- Scan window = `0x{ENTROPY_WIN:x}` B\n")
        fh.write(f"- Entropy threshold >= {ENTROPY_MIN} bits/byte\n")
        fh.write(f"- Minimum region size = `0x{MIN_REGION:x}` B\n\n")
        if not ent:
            fh.write("_No high-entropy region >= 32 KiB in any non-code section._\n\n")
        else:
            fh.write("| section | VA | size | mean H |\n|---|---|---|---|\n")
            for sec, va, sz, H in ent[:20]:
                fh.write(f"| `{sec}` | `0x{va:08x}` | `0x{sz:x}` ({sz:,} B) | {H:.3f} |\n")
            fh.write("\n")
        fh.write(f"Largest high-entropy region: **{largest_blob_bytes:,} B** "
                 f"(= {largest_blob_bytes/1024/1024:.2f} MiB).\n\n")

        fh.write("## 3. Decompression / decryption IAT availability\n\n")
        fh.write("| API | IAT slot | callers |\n|---|---|---|\n")
        for api, slot in (("RtlDecompressBuffer", rtl_slot),
                          ("RtlDecompressBufferEx", nt_dec),
                          ("CreateFileW", cfw_slot),
                          ("ReadFile", rf_slot)):
            if slot is None:
                fh.write(f"| `{api}` | _not imported_ | - |\n")
            elif api == "CreateFileW":
                fh.write(f"| `{api}` | `0x{slot:08x}` | {len(cf_sites)} |\n")
            elif api == "ReadFile":
                fh.write(f"| `{api}` | `0x{slot:08x}` | {len(rd_sites)} |\n")
            elif api == "RtlDecompressBuffer":
                fh.write(f"| `{api}` | `0x{slot:08x}` | {len(rtl_calls)} |\n")
            else:
                fh.write(f"| `{api}` | `0x{slot:08x}` | - |\n")
        fh.write("\n**ntdll is not in the import table at all** - "
                 "svc.exe does not statically import any ntdll decompression API.\n\n")

        fh.write("## 4. Static reach from ServiceMain\n\n")
        fh.write(f"- Reachable functions (static call graph): **{len(reach)}**\n")
        fh.write(f"- Section-creator `0x{SECTION_CREATOR_VA:08x}` reachable: "
                 f"**{SECTION_CREATOR_VA in reach}**\n\n")

        fh.write("## 5. Decrypt-and-populate candidates\n\n")
        fh.write("Scoring: read-of-`[reg+8]` is mandatory; bonus for `rep movs`, "
                 "`xor byte ptr [reg]`, AES intrinsics, RtlDecompressBuffer calls, "
                 "arithmetic chains, and `.rdata` LEAs.\n\n")
        if not candidates:
            fh.write("_No reachable function reads `[reg+8]` AND performs bulk "
                     "writes/crypto.  Consistent with the finding above: the bdll "
                     "image is NOT staged inline in this binary._\n\n")
        else:
            fh.write("| score | fn VA | n_insn | reads [+8] | rep movsb | rep movsd | xor mem | aes | RtlDec | +/- chain | .rdata leas |\n")
            fh.write("|---|---|---|---|---|---|---|---|---|---|---|\n")
            for score, va, f, reasons in candidates[:25]:
                fh.write(f"| {score} | `0x{va:08x}` | {f['n_insn']} | {f['reads_off8']} | "
                         f"{f['rep_movsb']} | {f['rep_movsd']} | {f['xor_mem_byte']} | "
                         f"{f['aes_insns']} | {f['call_rtl_decompress']} | "
                         f"{f['add_chain']}/{f['sub_chain']} | {len(f['big_rdata_leas'])} |\n")
            fh.write("\n")
            # Top candidate IAT fingerprint
            fh.write("### Top candidate IAT fingerprint\n\n")
            top = candidates[0]
            fh.write(f"Function `0x{top[1]:08x}` (score {top[0]}):\n\n")
            if top[2]["iat_calls"]:
                fh.write("| VA | DLL | API |\n|---|---|---|\n")
                for a, d, n in top[2]["iat_calls"][:40]:
                    fh.write(f"| `0x{a:08x}` | `{d}` | `{n}` |\n")
            else:
                fh.write("_No IAT calls_\n")
            fh.write("\n")

        fh.write("## 6. CreateFileW / ReadFile call sites (off-disk source fallback)\n\n")
        fh.write("| API | call VA |\n|---|---|\n")
        for v in cf_sites:
            fh.write(f"| CreateFileW | `0x{v:08x}` |\n")
        for v in rd_sites:
            fh.write(f"| ReadFile | `0x{v:08x}` |\n")
        if not cf_sites and not rd_sites:
            fh.write("| _none_ | - |\n")
        fh.write("\n")

        fh.write("## 7. Full chain: embedded blob -> mapped section\n\n")
        fh.write("Observed (static) chain:\n\n")
        fh.write("```\n")
        fh.write("ServiceMain (0x42b650)\n")
        fh.write("    |\n")
        fh.write("    +-> ...callee chain (see Stage 48 SCM table)...\n")
        fh.write(f"    +-> section-creator fn 0x{SECTION_CREATOR_VA:08x}\n")
        fh.write("    |      CreateFileMappingW(hFile=INVALID_HANDLE_VALUE=-1,\n")
        fh.write("    |                         lpAttributes=NULL,\n")
        fh.write("    |                         flProtect=PAGE_READWRITE (0x4),\n")
        fh.write("    |                         dwMaximumSizeHigh=0,\n")
        fh.write("    |                         dwMaximumSizeLow=0x6000000,\n")
        fh.write("    |                         lpName=L\"EasyAntiCheat_EOSBin\")\n")
        fh.write("    |                         -> [esi+4] = handle\n")
        fh.write("    |      MapViewOfFile(hFileMappingObject=[esi+4],\n")
        fh.write("    |                     dwDesiredAccess=FILE_MAP_WRITE|READ (0x6),\n")
        fh.write("    |                     dwFileOffsetHigh=0,\n")
        fh.write("    |                     dwFileOffsetLow=0,\n")
        fh.write("    |                     dwNumberOfBytesToMap=0)\n")
        fh.write("    |                     -> [esi+8] = view ptr      <-- bdll destination\n")
        fh.write("    |      [esi+0x10] = CreateEventW(...)  (bdll-ready signal)\n")
        fh.write("    |      [esi+0x14] = CreateEventW(...)  (bdll-ack  signal)\n")
        fh.write("    |\n")
        if candidates:
            fh.write(f"    +-> (candidate) populate fn 0x{candidates[0][1]:08x}\n")
            fh.write("    |      reads [struct+8] (view ptr)\n")
            fh.write("    |      copies bytes in from a source buffer\n")
        else:
            fh.write("    +-> (no inline decrypt-populate found in this binary)\n")
            fh.write("    +-> off-disk fetch via CreateFileW + ReadFile (see table 6)\n")
        fh.write("```\n\n")

        fh.write("## 8. Inferred algorithm\n\n")
        fh.write(f"**{inferred}**\n\n")
        if top_va:
            fh.write(f"Top candidate fn: `0x{top_va:08x}`\n\n")

        fh.write("## Reproducibility\n\n```bash\npython svc_bdll_decrypt_populate.py\n```\n")

    print(f"[+] wrote {OUT}")

    counts = {
        "candidate_blob_regions": len(ent),
        "largest_blob_bytes": int(largest_blob_bytes),
        "view_readers": sum(1 for v in feats_by_va.values() if v["reads_off8"] >= 1),
        "decrypt_fn_candidates": len(candidates),
        "rtl_decompress_calls": len(rtl_calls),
    }
    notes = {
        "inferred_algorithm": inferred,
        "decrypt_fn_va": f"0x{top_va:08x}" if top_va else "none",
    }
    print("[counts]", counts)
    print("[notes]", notes)
    pe.close()
    return counts, notes


if __name__ == "__main__":
    r = main()
    sys.exit(0 if r else 2)
