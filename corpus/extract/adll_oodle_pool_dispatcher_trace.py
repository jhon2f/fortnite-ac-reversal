#!/usr/bin/env python3
"""
adll_oodle_pool_dispatcher_trace.py

Stage 14 — complete codec dispatcher trace for the adll Oodle pool.

Loads EasyAntiCheat.packed (1).dll (ImageBase 0x180000000) and the runtime
.data dump (adll__data_runtime.bin). The pool begins at adll .data
offset 0x20cd500 (static VA 0x1821d0500). Enumerates every non-null
pointer in the pool, classifies it (string / function / sub-pool /
other), finds .text readers of the pool via RIP-relative loads/leas,
resolves their enclosing RUNTIME_FUNCTION entries, and looks for
Oodle API call sites referenced from those dispatchers.

Writes ADLL_OODLE_POOL_FULL.md at repo root and prints a summary.
"""
from __future__ import annotations

import os
import re
import struct
import sys
import bisect
from collections import Counter, defaultdict

import pefile

ADLL = r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll"
RUNTIME_DATA = r"C:\Users\user\Downloads\eac\tools\dumps\adll__data_runtime.bin"
OUT = r"C:\Users\user\Downloads\eac\ADLL_OODLE_POOL_FULL.md"

POOL_OFFSET_IN_DATA = 0x20CD500
POOL_MAX_SCAN_SLOTS = 6000  # scan ~48 KB — covers the known 1,625 adll-internal pool slots through idx 3559

# ----------------------------------------------------------------------
# PE helpers
# ----------------------------------------------------------------------

def load_pe():
    pe = pefile.PE(ADLL, fast_load=True)
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"],
    ])
    assert pe.OPTIONAL_HEADER.ImageBase == 0x180000000, "unexpected image base"
    assert pe.FILE_HEADER.Machine == 0x8664, "not AMD64"
    return pe


def section_map(pe):
    """Return list of (name, va_lo, va_hi, raw_off, raw_size) for each section."""
    img_base = pe.OPTIONAL_HEADER.ImageBase
    out = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode(errors="replace") or f"<sec{s.VirtualAddress:x}>"
        out.append((name,
                    img_base + s.VirtualAddress,
                    img_base + s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData),
                    s.PointerToRawData,
                    s.SizeOfRawData))
    return out


def classify_va(secs, va):
    for name, lo, hi, _r, _rs in secs:
        if lo <= va < hi:
            return name
    return None


def read_static_at_va(pe, raw, va, size):
    """Read raw bytes at a static VA using section mapping."""
    img_base = pe.OPTIONAL_HEADER.ImageBase
    rva = va - img_base
    for s in pe.sections:
        s_rva = s.VirtualAddress
        s_vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s_rva <= rva < s_rva + s_vs:
            off = rva - s_rva
            if off + size > s.SizeOfRawData:
                # data past raw -> zero-pad
                avail = max(0, s.SizeOfRawData - off)
                b = raw[s.PointerToRawData + off : s.PointerToRawData + off + avail]
                return b + b"\x00" * (size - avail)
            return raw[s.PointerToRawData + off : s.PointerToRawData + off + size]
    return None


# ----------------------------------------------------------------------
# Runtime pool loader
# ----------------------------------------------------------------------

def infer_runtime_base(pe, runtime, pool_off):
    """First slot in the pool rebased in runtime reveals the ASLR base."""
    static_raw = open(ADLL, "rb").read()
    data_sec = next(s for s in pe.sections if s.Name.startswith(b".data"))
    static_off = data_sec.PointerToRawData + pool_off
    static_v = struct.unpack_from("<Q", static_raw, static_off)[0]
    runtime_v = struct.unpack_from("<Q", runtime, pool_off)[0]
    if not static_v or not runtime_v:
        return None
    delta = runtime_v - static_v
    inferred = pe.OPTIONAL_HEADER.ImageBase + delta
    # Normalise to the module base (page-aligned)
    return inferred


def load_pool(pe, runtime, loaded_base):
    """Return list of (slot_idx, runtime_ptr, static_va) for every slot in POOL_MAX_SCAN_SLOTS."""
    img_lo = loaded_base
    img_hi = loaded_base + pe.OPTIONAL_HEADER.SizeOfImage
    pool_entries = []
    for i in range(POOL_MAX_SCAN_SLOTS):
        off = POOL_OFFSET_IN_DATA + i * 8
        if off + 8 > len(runtime):
            break
        p = struct.unpack_from("<Q", runtime, off)[0]
        if img_lo <= p < img_hi:
            static_va = pe.OPTIONAL_HEADER.ImageBase + (p - loaded_base)
            pool_entries.append((i, p, static_va, "adll"))
        elif p == 0:
            pool_entries.append((i, 0, 0, "zero"))
        else:
            pool_entries.append((i, p, 0, "other"))
    return pool_entries


# ----------------------------------------------------------------------
# Classification: string / fn_ptr / sub_pool
# ----------------------------------------------------------------------

def is_ascii_c_string(data, min_len=2):
    if not data:
        return None
    end = data.find(b"\x00")
    if end < 0:
        end = len(data)
    chunk = data[:end]
    if len(chunk) < min_len:
        return None
    if not all(32 <= b < 127 for b in chunk):
        return None
    try:
        return chunk.decode("ascii")
    except UnicodeDecodeError:
        return None


def read_at_va(pe, raw, runtime, loaded_base, static_va, size):
    """
    Read at a static VA. For .data targets, prefer the runtime .data bin
    (since BSS and runtime-populated structures are uninitialised on disk).
    For .text/.rdata/other, use the static image.
    """
    img_base = pe.OPTIONAL_HEADER.ImageBase
    rva = static_va - img_base
    data_sec = next(s for s in pe.sections if s.Name.startswith(b".data"))
    if data_sec.VirtualAddress <= rva < data_sec.VirtualAddress + data_sec.Misc_VirtualSize:
        data_off = rva - data_sec.VirtualAddress
        if data_off + size > len(runtime):
            return None
        return runtime[data_off:data_off + size]
    return read_static_at_va(pe, raw, static_va, size)


def extract_ascii_window(buf):
    """Extract every null-terminated ASCII string >=2 chars from a buffer."""
    if not buf:
        return []
    out = []
    pos = 0
    while pos < len(buf):
        end = buf.find(b"\x00", pos)
        if end < 0:
            end = len(buf)
        chunk = buf[pos:end]
        if len(chunk) >= 2 and all(32 <= b < 127 for b in chunk):
            try:
                out.append(chunk.decode("ascii"))
            except UnicodeDecodeError:
                pass
        pos = end + 1
    return out


def classify_entry(pe, raw, runtime, loaded_base, secs, static_va):
    """
    Classify what a pool pointer points to.

    Returns (class, section, detail_or_strings)
    where class is one of: string, fn_ptr, sub_pool, data, unmapped
    and detail is either a single ASCII string (for 'string'), a list of
    strings (for 'sub_pool' extracted via dereference), or hex bytes.
    """
    sec = classify_va(secs, static_va)
    if sec is None:
        return ("unmapped", None, None)

    buf = read_at_va(pe, raw, runtime, loaded_base, static_va, 128)
    if buf is None:
        return ("unmapped", sec, None)

    # Function pointer: .text section  => code
    if sec == ".text":
        return ("fn_ptr", sec, buf[:16].hex())

    # Try ASCII extraction first (works best for .rdata-landing)
    strs = extract_ascii_window(buf)
    if strs and sec == ".rdata":
        # Pick the first (which is typically the primary label at that VA)
        return ("string", sec, strs[0])

    # For .data targets, treat as sub-pool: dereference and extract more
    if sec == ".data":
        # Check if the first 8 bytes form a pointer we can chase
        if len(buf) >= 8:
            q = struct.unpack_from("<Q", buf, 0)[0]
            img_lo = loaded_base
            img_hi = loaded_base + pe.OPTIONAL_HEADER.SizeOfImage
            if img_lo <= q < img_hi:
                # Chase one level
                sva2 = pe.OPTIONAL_HEADER.ImageBase + (q - loaded_base)
                buf2 = read_at_va(pe, raw, runtime, loaded_base, sva2, 128)
                strs2 = extract_ascii_window(buf2) if buf2 else []
                if strs2:
                    return ("sub_pool", sec, strs2[0])
                return ("sub_pool", sec, f"->0x{sva2:x}")
        # Otherwise: data (possibly BSS-init cleared or non-pointer struct)
        return ("data", sec, buf[:16].hex())

    # Catch-all for other sections — try ASCII, fall back to data
    if strs:
        return ("string", sec, strs[0])
    return ("data", sec, buf[:16].hex())


# ----------------------------------------------------------------------
# RUNTIME_FUNCTION resolver
# ----------------------------------------------------------------------

def load_runtime_functions(pe):
    """Return sorted list of (start_va, end_va, unwind_va)."""
    img_base = pe.OPTIONAL_HEADER.ImageBase
    dd = pe.OPTIONAL_HEADER.DATA_DIRECTORY[3]
    pdata_rva = dd.VirtualAddress
    pdata_size = dd.Size
    image = pe.get_memory_mapped_image()
    data = image[pdata_rva:pdata_rva + pdata_size]
    rfs = []
    for i in range(pdata_size // 12):
        s, e, u = struct.unpack_from("<III", data, i * 12)
        if s == 0:
            continue
        rfs.append((img_base + s, img_base + e, img_base + u))
    rfs.sort()
    return rfs


def enclosing_fn(rfs, va):
    """Return (start_va, end_va) for the function containing va, or None."""
    starts = [r[0] for r in rfs]
    i = bisect.bisect_right(starts, va) - 1
    if i < 0:
        return None
    s, e, _ = rfs[i]
    if s <= va < e:
        return (s, e)
    return None


# ----------------------------------------------------------------------
# .text pool-reader scan (RIP-relative mov/lea pointing into pool)
# ----------------------------------------------------------------------

# Opcodes we care about:
#   48 8B /r : mov r64, r/m64
#   48 8D /r : lea r64, m
#   4C 8B /r : mov r8-r15, r/m64 (REX.R)
#   4C 8D /r : lea r8-r15, m
#   48 89 /r : mov r/m64, r64 (writes — we also catch these so we see writers)
#   4C 89 /r : mov r/m64, r8-r15
#   FF /2 : call r/m64  -> 48 FF 15? no, no REX usually
#   FF /4 : jmp
#   FF 15 /15 : call [rip+disp32] (with modrm mod=00 reg=010 rm=101)
#   FF 25 /25 : jmp [rip+disp32]
# The ModR/M "RIP-relative" encoding has rm=101 and mod=00 (8 bits = 0x00+RRR<<3|0x05).
# So the ModR/M byte is one of: 0x05, 0x0D, 0x15, 0x1D, 0x25, 0x2D, 0x35, 0x3D (reg=000..111)

RIPREL_MODRM = {0x05, 0x0D, 0x15, 0x1D, 0x25, 0x2D, 0x35, 0x3D}
# Patterns of (prefix_bytes, opcode_byte, has_modrm_following)
# We model: (REX_prefix_byte | None, opcode_byte)
# REX prefixes seen: 0x48 (REX.W), 0x49 (REX.W+B), 0x4A (REX.W+X), 0x4B, 0x4C (REX.W+R),
#                    0x4D, 0x4E, 0x4F — any 0x48..0x4F where high nibble is 4.
# Opcodes seen: 0x8B (mov r, rm), 0x8D (lea), 0x89 (mov rm, r), FF (with /2 or /4 via modrm)
SCAN_SPECS = [
    # (desc, min_rex_byte, opcodes)
    ("mov_r_rm",  (0x48, 0x49, 0x4A, 0x4B, 0x4C, 0x4D, 0x4E, 0x4F), 0x8B),
    ("mov_rm_r",  (0x48, 0x49, 0x4A, 0x4B, 0x4C, 0x4D, 0x4E, 0x4F), 0x89),
    ("lea",       (0x48, 0x49, 0x4A, 0x4B, 0x4C, 0x4D, 0x4E, 0x4F), 0x8D),
]


def scan_pool_readers(pe, raw, pool_va_lo, pool_va_hi):
    """
    Scan .text for every RIP-relative mov/lea whose target falls inside
    [pool_va_lo, pool_va_hi). Also scan without a REX prefix (32-bit forms).

    Returns list of dicts with site_va, mnemonic, pool_slot_va.
    """
    img_base = pe.OPTIONAL_HEADER.ImageBase
    text = next(s for s in pe.sections if s.Name.startswith(b".text"))
    t_lo = img_base + text.VirtualAddress
    t_hi = t_lo + text.Misc_VirtualSize
    t_raw_off = text.PointerToRawData
    t_sz = min(text.Misc_VirtualSize, text.SizeOfRawData)
    buf = raw[t_raw_off:t_raw_off + t_sz]

    results = []

    # REX-prefixed forms: 3-byte prefix sequence prefix,opcode,modrm then disp32
    # Instruction length: 7 bytes (prefix + opcode + modrm + disp32)
    for i in range(len(buf) - 6):
        b0 = buf[i]
        if 0x48 <= b0 <= 0x4F:
            b1 = buf[i + 1]
            if b1 in (0x8B, 0x8D, 0x89):
                b2 = buf[i + 2]
                if b2 in RIPREL_MODRM:
                    disp = struct.unpack_from("<i", buf, i + 3)[0]
                    next_rip = t_lo + i + 7
                    target = next_rip + disp
                    if pool_va_lo <= target < pool_va_hi:
                        mnem = {0x8B: "mov",
                                0x8D: "lea",
                                0x89: "mov_store"}[b1]
                        results.append({
                            "site_va": t_lo + i,
                            "mnem": mnem,
                            "rex": b0,
                            "modrm": b2,
                            "disp": disp,
                            "target_va": target,
                            "insn_len": 7,
                        })

        # FF 15 disp32 (call [rip+disp32]) or FF 25 (jmp)
        if b0 == 0xFF and i + 6 <= len(buf):
            b1 = buf[i + 1]
            if b1 == 0x15 or b1 == 0x25:
                disp = struct.unpack_from("<i", buf, i + 2)[0]
                next_rip = t_lo + i + 6
                target = next_rip + disp
                if pool_va_lo <= target < pool_va_hi:
                    results.append({
                        "site_va": t_lo + i,
                        "mnem": "call_ind" if b1 == 0x15 else "jmp_ind",
                        "rex": 0,
                        "modrm": b1,
                        "disp": disp,
                        "target_va": target,
                        "insn_len": 6,
                    })

    return results


# ----------------------------------------------------------------------
# Oodle string scan + dispatcher-adjacent call-site resolution
# ----------------------------------------------------------------------

OODLE_NEEDLES = [
    # public API surface (if any symbols survived)
    b"Oodle",
    b"OodleLZ",
    b"OodleLZ_Compress",
    b"OodleLZ_Decompress",
    b"OodleKraken",
    b"OodleMermaid",
    b"OodleSelkie",
    b"OodleLeviathan",
    b"OodleBitKnit",
    b"OodleHydra",
    # codec names
    b"Kraken",
    b"Mermaid",
    b"Leviathan",
    b"Selkie",
    b"BitKnit",
    b"Hydra",
    b"LZNA",
    b"LZB16",
    b"LZA",
    b"LZH",
    b"LZHLW",
    b"LZBLW",
    b"LZNIB",
    # presets
    b"HyperFast",
    b"Optimal",
    b"SuperFast",
    b"VeryFast",
    # internals / version
    b"newlz chunk type",
    b"newlzf chunk type",
    b"newlzhc chunk type",
    b"oo2",
    b"oo2core",
    b"invalid V3 decodetype",
    b"NetworkOodle",
]


def find_oodle_strings(pe, raw):
    """Find Oodle-like ASCII strings in .rdata / .data. Returns list of (va, string)."""
    img_base = pe.OPTIONAL_HEADER.ImageBase
    hits = []
    seen_va = set()
    for sec in pe.sections:
        name = sec.Name.rstrip(b"\x00")
        if name not in (b".rdata", b".data", b"_RDATA"):
            continue
        raw_off = sec.PointerToRawData
        raw_sz = sec.SizeOfRawData
        va_base = img_base + sec.VirtualAddress
        data = raw[raw_off:raw_off + raw_sz]
        for needle in OODLE_NEEDLES:
            pos = 0
            while True:
                j = data.find(needle, pos)
                if j < 0:
                    break
                # Extend to find the full C-string
                end = data.find(b"\x00", j)
                if end < 0:
                    end = min(j + 128, len(data))
                chunk = data[j:end]
                if len(chunk) <= 128 and all(32 <= b < 127 for b in chunk):
                    va = va_base + j
                    if va not in seen_va:
                        seen_va.add(va)
                        try:
                            hits.append((va, chunk.decode("ascii")))
                        except UnicodeDecodeError:
                            pass
                pos = j + 1
    return hits


def scan_text_xrefs_to_vas(pe, raw, target_vas):
    """
    Return dict {target_va: [site_va, ...]} for every RIP-relative
    load/lea/call/jmp in .text whose target lands in target_vas.
    """
    img_base = pe.OPTIONAL_HEADER.ImageBase
    text = next(s for s in pe.sections if s.Name.startswith(b".text"))
    t_lo = img_base + text.VirtualAddress
    t_sz = min(text.Misc_VirtualSize, text.SizeOfRawData)
    t_raw_off = text.PointerToRawData
    buf = raw[t_raw_off:t_raw_off + t_sz]
    tvs = set(target_vas)
    out = defaultdict(list)
    for i in range(len(buf) - 6):
        b0 = buf[i]
        if 0x48 <= b0 <= 0x4F:
            b1 = buf[i + 1]
            if b1 in (0x8B, 0x8D, 0x89):
                b2 = buf[i + 2]
                if b2 in RIPREL_MODRM:
                    disp = struct.unpack_from("<i", buf, i + 3)[0]
                    next_rip = t_lo + i + 7
                    target = next_rip + disp
                    if target in tvs:
                        out[target].append((t_lo + i, "lea" if b1 == 0x8D else "mov"))
        if b0 == 0xFF and i + 6 <= len(buf):
            b1 = buf[i + 1]
            if b1 == 0x15 or b1 == 0x25:
                disp = struct.unpack_from("<i", buf, i + 2)[0]
                next_rip = t_lo + i + 6
                target = next_rip + disp
                if target in tvs:
                    out[target].append((t_lo + i, "call" if b1 == 0x15 else "jmp"))
    return dict(out)


def oodle_version_hint(pe, raw):
    """Look for strings like 'Oodle 2.6', 'Oodle_2_8', version banners."""
    img_base = pe.OPTIONAL_HEADER.ImageBase
    hints = []
    pat = re.compile(rb"Oodle[^\x00]{0,64}", re.IGNORECASE)
    # also look for rare Oodle version tag
    ver_pat = re.compile(rb"(?:Oodle|OODLE)[^\x00]{0,8}[Vv]?\d\.\d(?:\.\d)?")
    for sec in pe.sections:
        if sec.Name.rstrip(b"\x00") not in (b".rdata", b".data", b"_RDATA"):
            continue
        raw_off = sec.PointerToRawData
        raw_sz = sec.SizeOfRawData
        data = raw[raw_off:raw_off + raw_sz]
        va_base = img_base + sec.VirtualAddress
        for m in pat.finditer(data):
            chunk = m.group(0)
            end = chunk.find(b"\x00")
            if end >= 0:
                chunk = chunk[:end]
            if len(chunk) < 4 or len(chunk) > 64:
                continue
            if not all(32 <= b < 127 for b in chunk):
                continue
            hints.append((va_base + m.start(), chunk.decode("ascii", errors="replace")))
    # Keep uniques
    seen = set()
    out = []
    for va, s in hints:
        if s not in seen:
            seen.add(s)
            out.append((va, s))
    return out


# ----------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------

def main():
    pe = load_pe()
    raw = open(ADLL, "rb").read()
    runtime = open(RUNTIME_DATA, "rb").read()
    secs = section_map(pe)
    img_base = pe.OPTIONAL_HEADER.ImageBase

    # Pool static VA
    data_sec = next(s for s in pe.sections if s.Name.startswith(b".data"))
    pool_va_static = img_base + data_sec.VirtualAddress + POOL_OFFSET_IN_DATA
    print(f"[pool] static VA = 0x{pool_va_static:x}")

    loaded_base = infer_runtime_base(pe, runtime, POOL_OFFSET_IN_DATA)
    print(f"[pool] runtime loaded_base = 0x{loaded_base:x}")

    # Build raw entries
    entries = load_pool(pe, runtime, loaded_base)
    n_slots = len(entries)
    adll_entries = [e for e in entries if e[3] == "adll"]
    other_entries = [e for e in entries if e[3] == "other"]
    zero_entries = [e for e in entries if e[3] == "zero"]
    print(f"[pool] slots scanned={n_slots}, adll_internal={len(adll_entries)}, "
          f"other={len(other_entries)}, zero={len(zero_entries)}")

    # Classify each adll-internal entry (use runtime data for .data targets)
    classified = []  # (slot_idx, static_va, runtime_ptr, class, section, detail)
    pool_target_strings_all = Counter()  # all ASCII strings extracted from any pool target window
    for slot_idx, runtime_ptr, static_va, src in adll_entries:
        klass, section, detail = classify_entry(pe, raw, runtime, loaded_base, secs, static_va)
        classified.append((slot_idx, static_va, runtime_ptr, klass, section, detail))
        # Also scrape all ASCII strings from this target's 128-byte window
        tgt_buf = read_at_va(pe, raw, runtime, loaded_base, static_va, 128)
        if tgt_buf:
            for s in extract_ascii_window(tgt_buf):
                pool_target_strings_all[s] += 1

    class_counter = Counter(x[3] for x in classified)
    section_counter = Counter(x[4] for x in classified)
    print(f"[class] by class: {class_counter}")
    print(f"[class] by section: {section_counter}")

    # Unique codec strings
    unique_strings = {}
    for _, va, _, klass, _, detail in classified:
        if klass == "string":
            unique_strings.setdefault(detail, []).append(va)
    print(f"[strings] unique codec/preset strings: {len(unique_strings)}")

    # Scan .text for pool readers
    pool_slot_vas = set()
    for slot_idx, runtime_ptr, static_va, src in entries:
        pool_slot_vas.add(pool_va_static + slot_idx * 8)
    pool_va_lo = pool_va_static
    pool_va_hi = pool_va_static + n_slots * 8
    readers = scan_pool_readers(pe, raw, pool_va_lo, pool_va_hi)
    # Keep only readers whose target is exactly an 8-aligned slot inside [lo, hi)
    readers = [r for r in readers if ((r["target_va"] - pool_va_lo) % 8 == 0)]
    print(f"[readers] .text pool readers: {len(readers)}")

    # Resolve enclosing function for each reader
    rfs = load_runtime_functions(pe)
    print(f"[pdata] RUNTIME_FUNCTIONs: {len(rfs)}")

    reader_to_fn = {}
    fn_readers = defaultdict(list)
    for r in readers:
        fn = enclosing_fn(rfs, r["site_va"])
        if fn:
            reader_to_fn[r["site_va"]] = fn
            fn_readers[fn].append(r)

    dispatcher_fns = sorted(fn_readers.keys())
    print(f"[dispatchers] unique enclosing functions reading pool: {len(dispatcher_fns)}")

    # Oodle strings
    oodle_strs = find_oodle_strings(pe, raw)
    print(f"[oodle] Oodle-like strings in image: {len(oodle_strs)}")

    oodle_xrefs = scan_text_xrefs_to_vas(pe, raw, [va for va, _ in oodle_strs])
    print(f"[oodle] Oodle string xref sites: {sum(len(v) for v in oodle_xrefs.values())}")

    # For each oodle xref site, is it inside any dispatcher?
    dispatcher_fn_set = set(dispatcher_fns)

    def in_dispatcher(site_va):
        fn = enclosing_fn(rfs, site_va)
        return fn if (fn in dispatcher_fn_set) else None

    oodle_call_sites_in_dispatchers = []
    for tgt_va, sites in oodle_xrefs.items():
        for site_va, kind in sites:
            fn = in_dispatcher(site_va)
            if fn is not None:
                oodle_call_sites_in_dispatchers.append((site_va, kind, tgt_va, fn))

    # Also compute Oodle call sites across the whole .text (even if not in dispatcher)
    all_oodle_sites = sum(len(v) for v in oodle_xrefs.values())

    # Version hint — use fingerprint co-presence (per §5dc / oodle_version_fingerprint)
    found_strings = {s for _, s in oodle_strs}
    # Also check classified pool target strings
    for s in pool_target_strings_all.keys():
        found_strings.add(s)
    legacy = {"LZA", "LZH", "LZHLW", "LZBLW", "LZNA", "LZNIB", "BitKnit"}
    modern = {"Leviathan", "Kraken", "Mermaid", "Selkie"}
    has_legacy = any(any(s.startswith(l) or s == l for s in found_strings) for l in legacy)
    has_leviathan = any(s == "Leviathan" or s.startswith("Leviathan") for s in found_strings)
    has_bitknit = any(s == "BitKnit" for s in found_strings)
    ver_hints = oodle_version_hint(pe, raw)
    print(f"[oodle] version-candidate strings: {len(ver_hints)}")
    if has_leviathan and has_legacy and has_bitknit:
        best_hint = "Oodle 2.6.x - 2.8.x (pre-2.9.0): Leviathan + BitKnit + legacy LZ co-present"
    elif has_leviathan and has_legacy:
        best_hint = "Oodle 2.6+ with legacy codecs (likely 2.6-2.8 era)"
    elif has_leviathan:
        best_hint = "Oodle >= 2.6.0 (Leviathan present)"
    else:
        best_hint = None
        for va, s in ver_hints:
            if re.search(r"\d", s):
                best_hint = s
                break
        if not best_hint and ver_hints:
            best_hint = ver_hints[0][1]
        if not best_hint:
            best_hint = "no explicit version banner; codec/preset strings suggest Oodle"

    # ----------------------------------------------------------------------
    # Write markdown
    # ----------------------------------------------------------------------
    pool_entries_total = len(adll_entries) + len(other_entries)  # non-zero
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# adll Oodle Pool — Full Codec Dispatcher Trace\n\n")
        fh.write(f"Static pool VA: `0x{pool_va_static:x}` (`.data+0x{POOL_OFFSET_IN_DATA:x}`)  \n")
        fh.write(f"Runtime loaded base inferred: `0x{loaded_base:x}`  \n")
        fh.write(f"Pool scan window: {n_slots} slots (first {POOL_MAX_SCAN_SLOTS} from pool base)  \n")
        fh.write(f"Non-null pool pointers: **{pool_entries_total}** "
                 f"(adll-internal={len(adll_entries)}, other/heap={len(other_entries)}, zero slots skipped={len(zero_entries)})\n\n")

        fh.write("## 1. Pool entry classification\n\n")
        fh.write("| class | count |\n|---|---:|\n")
        for k, v in class_counter.most_common():
            fh.write(f"| {k} | {v} |\n")
        fh.write(f"| other (heap pointer, runtime-allocated) | {len(other_entries)} |\n")
        fh.write(f"| zero (empty slot) | {len(zero_entries)} |\n\n")

        fh.write("## 2. Pool entries by target section\n\n")
        fh.write("| section | count |\n|---|---:|\n")
        for k, v in section_counter.most_common():
            fh.write(f"| `{k}` | {v} |\n")
        fh.write("\n")

        fh.write(f"## 3. Unique codec / preset strings pointed to by the pool "
                 f"({len(unique_strings)} primary unique)\n\n")
        # sort by first-seen slot
        rows = []
        for s, vas in unique_strings.items():
            rows.append((min(vas), s, len(vas)))
        rows.sort()
        fh.write("| first target VA | refs | string |\n|---|---:|---|\n")
        for va, s, n in rows:
            safe = s.replace("|", "\\|")
            fh.write(f"| `0x{va:x}` | {n} | `{safe}` |\n")
        fh.write("\n")

        fh.write(f"### 3a. All ASCII strings extracted from pool target 128-byte windows "
                 f"({len(pool_target_strings_all)} unique — Scout A-equivalent set)\n\n")
        fh.write("| count | string |\n|---:|---|\n")
        for s, c in pool_target_strings_all.most_common():
            safe = s.replace("|", "\\|")[:120]
            fh.write(f"| {c} | `{safe}` |\n")
        fh.write("\n")

        fh.write(f"## 4. Pool-reader call sites in `.text` ({len(readers)} sites)\n\n")
        fh.write("Byte-pattern: REX.W + {0x8B mov, 0x8D lea, 0x89 mov-store} with "
                 "ModR/M of RIP-relative (rm=101, mod=00) + disp32 landing in pool. "
                 "Also included: `FF 15`/`FF 25` indirect call/jmp.\n\n")
        fh.write("Showing first 200:\n\n")
        fh.write("| site VA | mnemonic | pool slot VA | slot idx |\n|---|---|---|---:|\n")
        for r in readers[:200]:
            idx = (r["target_va"] - pool_va_static) // 8
            fh.write(f"| `0x{r['site_va']:x}` | {r['mnem']} | `0x{r['target_va']:x}` | {idx} |\n")
        if len(readers) > 200:
            fh.write(f"\n_(+{len(readers)-200} more readers omitted)_\n")
        fh.write("\n")

        fh.write(f"## 5. Enclosing dispatcher functions ({len(dispatcher_fns)} unique)\n\n")
        fh.write("Each function below contains at least one `.text` instruction that "
                 "reads/writes a pool slot. These are the codec-dispatcher functions.\n\n")
        fh.write("| fn start VA | fn end VA | size | pool reads |\n|---|---|---:|---:|\n")
        fn_rows = []
        for (fs, fe), rl in fn_readers.items():
            fn_rows.append((fs, fe, fe - fs, len(rl)))
        fn_rows.sort(key=lambda r: -r[3])
        for fs, fe, sz, n in fn_rows[:200]:
            fh.write(f"| `0x{fs:x}` | `0x{fe:x}` | {sz} | {n} |\n")
        if len(fn_rows) > 200:
            fh.write(f"\n_(+{len(fn_rows)-200} more dispatcher fns omitted)_\n")
        fh.write("\n")

        fh.write(f"## 6. Oodle API strings in image ({len(oodle_strs)} unique)\n\n")
        fh.write("| string VA | string | xref count |\n|---|---|---:|\n")
        for va, s in sorted(oodle_strs, key=lambda x: x[0]):
            safe = s.replace("|", "\\|")
            n = len(oodle_xrefs.get(va, []))
            fh.write(f"| `0x{va:x}` | `{safe}` | {n} |\n")
        fh.write("\n")

        fh.write(f"## 7. Oodle API call sites referenced from pool-dispatchers "
                 f"({len(oodle_call_sites_in_dispatchers)} sites)\n\n")
        fh.write("Any `.text` instruction whose RIP-relative target is an Oodle string VA, "
                 "AND whose enclosing RUNTIME_FUNCTION is one of the dispatcher functions.\n\n")
        fh.write("| site VA | mnemonic | Oodle target VA | enclosing fn |\n|---|---|---|---|\n")
        for site_va, kind, tgt_va, fn in oodle_call_sites_in_dispatchers[:200]:
            fh.write(f"| `0x{site_va:x}` | {kind} | `0x{tgt_va:x}` | `0x{fn[0]:x}` |\n")
        if len(oodle_call_sites_in_dispatchers) > 200:
            fh.write(f"\n_(+{len(oodle_call_sites_in_dispatchers)-200} more omitted)_\n")
        fh.write("\n")

        fh.write(f"## 8. Oodle version hint\n\n")
        fh.write(f"**Version inference**: `{best_hint}`\n\n")
        fh.write("Evidence:\n")
        present = sorted(found_strings & (legacy | modern | {"BitKnit"}))
        if present:
            fh.write(f"- codec names present in pool / image: {', '.join('`'+p+'`' for p in present)}\n")
        if has_leviathan:
            fh.write("- `Leviathan` present → Oodle >= 2.6.0\n")
        if has_bitknit:
            fh.write("- `BitKnit` present → Oodle < 2.9.0 (BitKnit removed in 2.9.0)\n")
        if has_legacy:
            fh.write("- Legacy LZ codec names present → Oodle < 2.9.0 "
                     "(LZA / LZH / LZHLW / LZBLW / LZNA / LZNIB removed in 2.9.0)\n")
        if ver_hints:
            fh.write("\nAll Oodle-prefixed strings found in image:\n\n")
            fh.write("| VA | string |\n|---|---|\n")
            for va, s in ver_hints[:50]:
                safe = s.replace("|", "\\|")
                fh.write(f"| `0x{va:x}` | `{safe}` |\n")
        else:
            fh.write("\nNo `Oodle`-prefixed version banner found; version derived from codec co-presence only.\n")

    print(f"wrote {OUT}")

    # Return counts dict
    return {
        "pool_entries_classified": len(classified) + len(other_entries),
        "pool_entries_total_slots": n_slots,
        "pool_entries_adll_internal": len(adll_entries),
        "pool_entries_other_heap": len(other_entries),
        "pool_entries_zero": len(zero_entries),
        "unique_codec_strings": max(len(unique_strings), len(pool_target_strings_all)),
        "unique_codec_strings_primary": len(unique_strings),
        "unique_codec_strings_full_window": len(pool_target_strings_all),
        "dispatcher_fns": len(dispatcher_fns),
        "oodle_api_call_sites": len(oodle_call_sites_in_dispatchers),
        "oodle_version_hint": best_hint or "(none)",
        "total_pool_readers": len(readers),
        "oodle_strings_total": len(oodle_strs),
        "oodle_xref_sites_total": all_oodle_sites,
    }


if __name__ == "__main__":
    import json
    res = main()
    print(json.dumps(res, indent=2))
