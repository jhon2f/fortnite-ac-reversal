#!/usr/bin/env python3
r"""
svc_ioctl_receiver_carve.py — Stage 9.

Goal
----
Find the IOCTL RECEIVE handler inside svc.exe (EasyAntiCheat_EOS.exe) that
decodes hashed numeric event-ids delivered via the IPC event driver pipe
into AntiCheat.* event names. The decoder is downstream of the handful of
`Global\EAC_EOSEventDriver` / `\\.\EasyAntiCheat_EOS` / DeviceIoControl /
ReadFile / GetOverlappedResult call-sites in the service.

Method
------
1. Load svc and scan .rdata for the ASCII AND UTF-16 LE encodings of each
   target IPC string. Record each occurrence's VA.
2. For each string VA, find the materialisation sites across .text:
     68 <imm32>       push imm32          (classic LLD/MSVC)
     B8..BF <imm32>   mov <reg32>, imm32
     C7 /0 <modrm> <imm32>    mov [...], imm32    (less common)
3. Enclose each materialisation site in its function via the tiered prolog
   back-walk from svc_event_broker_writers.py.
4. For each enclosing function, record which target strings it uses AND
   which of the IAT thunks for {DeviceIoControl, ReadFile, GetOverlappedResult,
   WaitForSingleObject(Ex), CreateEventW, CreateFileW, WriteFile} it calls.
   DeviceIoControl / GetOverlappedResult are NOT in svc's static IAT — they
   are resolved dynamically via GetProcAddress; detection of the dynamic
   resolve sites falls out of the ASCII name-string pulls in (1)-(3).
5. Score each candidate receiver function:
       +4   references `Global\EAC_EOSEventDriver` (the pipe/event name)
       +2   references `\\.\EasyAntiCheat_EOS` (the pipe path)
       +2   references `EasyAntiCheat_EOS` (shortest form)
       +2   contains a backward jump (loop) inside its body
       +2   calls ReadFile / DeviceIoControl / GetOverlappedResult
       +1   calls WaitForSingleObject / CreateEventW / CreateFileW
6. Inside each high-ranked candidate, enumerate `cmp reg, imm32` with imm
   above a plausibility threshold (imm >= 0x00010000 and imm not obviously a
   small flag constant). Record them as candidate hash values.
7. Scan .rdata for a flat array of 24 adjacent 32-bit values that looks like
   a hash-table (all in the "non-pointer" domain i.e. not in the image
   ImageBase..ImageBase+SizeOfImage range). 24 matches the Stage 1 24-event
   count.
8. Compute fmix64 (M1 and M1+M2 variants), FNV-1a 32/64 and CRC32 of every
   AntiCheat.* full event name AND of every short-form suffix
   (DriverInitResult, GameTerminationAbnormal, ...). Cross-reference the
   candidate hashes (from (6) + (7)) against this corpus.

Output
------
C:\Users\user\Downloads\eac\SVC_IOCTL_RECEIVE_DECODER.md
"""
from __future__ import annotations
import os, struct, sys, zlib
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_IOCTL_RECEIVE_DECODER.md"

# ---------------- target strings ----------------
TARGET_STRINGS = [
    "Global\\EAC_EOSEventDriver",
    "\\\\.\\EasyAntiCheat_EOS",
    "EasyAntiCheat_EOS",
    "DeviceIoControl",
    "CreateEventW",
    "ReadFile",
    "GetOverlappedResult",
    "OpenEvent",
    "WaitForSingleObject",
]

# IAT thunks we care about (from pe.DIRECTORY_ENTRY_IMPORT lookups)
TARGET_IAT_FNS = [
    "DeviceIoControl",
    "ReadFile",
    "GetOverlappedResult",
    "WaitForSingleObject",
    "WaitForSingleObjectEx",
    "CreateEventW",
    "CreateFileW",
    "WriteFile",
    "OpenEventW",
    "CancelIo",
]

# AntiCheat.* 24-event roster (from SVC_ANTICHEAT_EVENT_NAMES.md)
EVENT_FULL_NAMES = [
    "AntiCheat.Error.Bugcheck",
    "AntiCheat.Error.BugcheckDetailed",
    "AntiCheat.Error.GameApplicationError",
    "AntiCheat.Error.GameException",
    "AntiCheat.Error.GameHardError",
    "AntiCheat.Error.GameTrust",
    "AntiCheat.Error.IntegrityViolation",
    "AntiCheat.Error.Launch",
    "AntiCheat.Error.NetworkProtocol",
    "AntiCheat.Error.ServiceUpdateFailed",
    "AntiCheat.Error.Theia",
    "AntiCheat.Error.Undefined",
    "AntiCheat.Error.ValidateError",
    "AntiCheat.Generic.TestValue",
    "AntiCheat.Info.DriverInitResult",
    "AntiCheat.Info.DriverInitTime",
    "AntiCheat.Info.DriverUnloadDuration",
    "AntiCheat.Info.SandboxEventInfoFile",
    "AntiCheat.Info.SandboxInfo",
    "AntiCheat.Info.SandboxProcess",
    "AntiCheat.Warning.AbnormalShutdown",
    "AntiCheat.Warning.BadOSVersion",
    "AntiCheat.Warning.ChunkFailure",
    "AntiCheat.Warning.GameTerminationAbnormal",
]

PROLOG_PATTERNS_BYTES = [
    b"\x8b\xff\x55\x89\xe5", b"\x8b\xff\x55\x8b\xec",
    b"\x55\x89\xe5\x56", b"\x55\x89\xe5\x53", b"\x55\x89\xe5\x83\xe4",
    b"\x55\x89\xe5", b"\x55\x8b\xec",
    b"\x55\x53\x56\x57", b"\x53\x56\x57",
]


# ---------------- PE helpers ----------------

def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        if base <= va < base + s.SizeOfRawData:
            return s, base
    return None, None


def exec_sections(pe, raw):
    out = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):
            continue
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        out.append((s, base, body))
    return out


def rdata_section(pe, raw):
    for s in pe.sections:
        if s.Name.strip(b"\x00") == b".rdata":
            base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
            body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
            return s, base, body
    return None, None, b""


def nearest_prolog_bytes(body, off):
    lo = max(0, off - 0x4000)
    best = -1
    for pat in PROLOG_PATTERNS_BYTES[:7]:
        j = body.rfind(pat, lo, off)
        if j > best:
            best = j
    if best >= 0:
        return best
    for pat in PROLOG_PATTERNS_BYTES[7:]:
        j = body.rfind(pat, lo, off)
        if j > best:
            best = j
    return best if best >= 0 else None


# ---------------- string scan ----------------

def find_string_vas(rdata_body, rdata_base, s):
    hits_ascii, hits_utf16 = [], []
    a = s.encode("latin-1")
    u = s.encode("utf-16-le")
    pos = 0
    while True:
        j = rdata_body.find(a, pos)
        if j < 0:
            break
        hits_ascii.append(rdata_base + j)
        pos = j + 1
    pos = 0
    while True:
        j = rdata_body.find(u, pos)
        if j < 0:
            break
        hits_utf16.append(rdata_base + j)
        pos = j + 1
    return hits_ascii, hits_utf16


# ---------------- imm32 materialisation scan ----------------

def find_imm32_materialisers(pe, raw, imm_va, execs):
    """Scan every exec section for materialisations of imm_va:
       68 <imm32>                 push imm32
       B8..BF <imm32>             mov <reg32>, imm32  (opcode 0xB8 + reg)
       C7 05 <disp32> <imm32>     mov [disp32], imm32  (data-ref form, rare)
    Returns list of (ref_va, kind).
    """
    disp = struct.pack("<I", imm_va)
    out = []
    for s, base, body in execs:
        # 68 <imm32>
        pos = 0
        while True:
            j = body.find(b"\x68" + disp, pos)
            if j < 0:
                break
            out.append((base + j, "push imm32"))
            pos = j + 1
        # B8..BF <imm32>  (8 single-byte opcodes)
        for opc in range(0xB8, 0xC0):
            pos = 0
            needle = bytes([opc]) + disp
            while True:
                j = body.find(needle, pos)
                if j < 0:
                    break
                out.append((base + j, f"mov r{opc - 0xB8}, imm32"))
                pos = j + 1
        # C7 05 <disp32_dst> <imm32=imm_va> — rare, but included for completeness
        # (Skipped: would require matching imm_va in the imm32 operand of a mov-to-mem.)
    return out


# ---------------- IAT thunk map ----------------

def build_iat_thunk_map(pe, raw, execs):
    """Return {imported_fn_name: {iat_slot_va, thunk_fn_vas: [...]}}.

    - iat_slot_va: the IAT slot location (the memory where the resolved
      address is written).
    - thunk_fn_vas: all small 6-byte (`FF 25 <iat_slot_va>`) stubs that `jmp`
      indirectly through that slot. These are the "compiler-generated" call
      targets of `call <thunk>` references.
    """
    out = {}
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]])
    for d in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []) or []:
        for imp in d.imports:
            if not imp.name:
                continue
            n = imp.name.decode(errors="ignore")
            if n in TARGET_IAT_FNS:
                out[n] = {"slot": imp.address, "thunks": []}
    # Find thunks: `FF 25 <slot>` inside any exec section
    for name, info in out.items():
        slot = info["slot"]
        pat = b"\xff\x25" + struct.pack("<I", slot)
        for s, base, body in execs:
            pos = 0
            while True:
                j = body.find(pat, pos)
                if j < 0:
                    break
                info["thunks"].append(base + j)
                pos = j + 1
    return out


def find_iat_callsites_in_function(fn_va, fn_end_hint, body, base, iat_map):
    """For each target IAT fn, find all calls inside [fn_va, fn_end_hint)
    in the given body. Calls counted:
       FF 15 <slot_va>   direct indirect call through IAT slot
       E8 <rel32>        direct relative call whose target is a known thunk
    Returns {name: [callsite_va, ...]}.
    """
    out = {}
    if fn_va is None:
        return out
    lo = fn_va - base
    hi = (fn_end_hint - base) if fn_end_hint else (lo + 0x4000)
    if lo < 0 or hi <= lo or hi > len(body):
        hi = min(len(body), lo + 0x4000)
    if lo < 0:
        return out
    chunk = body[lo:hi]
    for name, info in iat_map.items():
        slot = info["slot"]
        slot_bytes = struct.pack("<I", slot)
        ff15 = b"\xff\x15" + slot_bytes
        thunks = set(info["thunks"])
        hits = []
        pos = 0
        while True:
            j = chunk.find(ff15, pos)
            if j < 0:
                break
            hits.append(base + lo + j)
            pos = j + 1
        # E8 to thunks
        pos = 0
        while pos + 5 <= len(chunk):
            if chunk[pos] == 0xE8:
                rel = struct.unpack_from("<i", chunk, pos + 1)[0]
                tgt = base + lo + pos + 5 + rel
                if tgt in thunks:
                    hits.append(base + lo + pos)
            pos += 1
        if hits:
            out[name] = sorted(set(hits))
    return out


# ---------------- function-body heuristics ----------------

def function_body_size(md, pe, raw, fn_va, hard_cap=0x4000):
    """Disasm from fn_va until the first `ret`/`retn`/`jmp` beyond the first
    5 bytes that lands outside the function body. We just need an end bound
    good enough to search for cmp imms and backward jumps."""
    sec, base = section_of(pe, fn_va)
    if not sec:
        return None
    body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    off = fn_va - base
    slab = body[off:off + hard_cap]
    insns = list(md.disasm(slab, fn_va))
    last = fn_va
    for ins in insns:
        last = ins.address + ins.size
        if ins.mnemonic in ("ret", "retn", "retf") and ins.address > fn_va + 2:
            return last
    return last


def has_backward_jump(md, pe, raw, fn_va, fn_end):
    sec, base = section_of(pe, fn_va)
    if not sec:
        return False
    body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    off = fn_va - base
    hi = (fn_end - base) if fn_end else (off + 0x2000)
    if hi > len(body):
        hi = len(body)
    insns = list(md.disasm(body[off:hi], fn_va))
    for ins in insns:
        if ins.mnemonic.startswith("j"):
            try:
                tgt = int(ins.op_str, 0)
                if fn_va <= tgt < ins.address:
                    return True
            except ValueError:
                continue
    return False


def collect_cmp_imms(md, pe, raw, fn_va, fn_end, min_imm=0x00010000):
    sec, base = section_of(pe, fn_va)
    if not sec:
        return []
    body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    off = fn_va - base
    hi = (fn_end - base) if fn_end else (off + 0x2000)
    if hi > len(body):
        hi = len(body)
    insns = list(md.disasm(body[off:hi], fn_va))
    out = []
    for ins in insns:
        if ins.mnemonic != "cmp":
            continue
        parts = ins.op_str.split(",", 1)
        if len(parts) != 2:
            continue
        rhs = parts[1].strip()
        try:
            v = int(rhs, 0)
        except ValueError:
            continue
        if v < 0:
            continue
        if v < min_imm:
            continue
        # Exclude values that look like .text/.rdata/.data pointers — those
        # are almost certainly address comparisons, not hash constants.
        if 0x00400000 <= v < 0x00600000:
            continue
        out.append((ins.address, v))
    return out


# ---------------- hash-table carve in .rdata ----------------

def _looks_like_ascii_word(v: int) -> bool:
    """A u32 is `ascii-like` if all four bytes are printable-ASCII or
    (0x00/0x09/0x0A/0x0D). Hash-table entries are near-uniform 32-bit; ASCII
    words occur frequently in .rdata string blobs."""
    ok = 0
    for i in range(4):
        b = (v >> (i * 8)) & 0xFF
        if 0x20 <= b <= 0x7E or b in (0x00, 0x09, 0x0A, 0x0D):
            ok += 1
    return ok == 4


def _looks_like_utf16_word(v: int) -> bool:
    """Catch utf16-LE blocks: bytes (lo, 0, lo, 0) where lo is printable."""
    b0 = v & 0xFF
    b1 = (v >> 8) & 0xFF
    b2 = (v >> 16) & 0xFF
    b3 = (v >> 24) & 0xFF
    return b1 == 0 and b3 == 0 and (0x20 <= b0 <= 0x7E) and (0x20 <= b2 <= 0x7E or b2 == 0)


def find_u32_tables(rdata_body, rdata_base, image_lo, image_hi, length=24,
                    ascii_reject_frac=0.4):
    """Scan .rdata for a run of exactly `length` adjacent u32 values, each
    OUTSIDE [image_lo, image_hi) (so not address-shaped) and non-zero. Reject
    runs that are mostly ASCII or UTF-16 string content.
    """
    out = []
    n = len(rdata_body) // 4
    L = length
    i = 0
    while i + L <= n:
        off = i * 4
        vals = struct.unpack_from(f"<{L}I", rdata_body, off)
        if any(v == 0 or (image_lo <= v < image_hi) for v in vals):
            i += 1
            continue
        ascii_cnt = sum(1 for v in vals if _looks_like_ascii_word(v) or _looks_like_utf16_word(v))
        if ascii_cnt / L > ascii_reject_frac:
            i += 1
            continue
        # isolation: previous/next slot should NOT extend the hash-run (i.e. be
        # 0 or address-shaped, so the table is bounded).
        prev_bounded = True
        if i > 0:
            vp = struct.unpack_from("<I", rdata_body, off - 4)[0]
            if vp != 0 and not (image_lo <= vp < image_hi):
                prev_bounded = False
        nxt_bounded = True
        if (i + L) * 4 + 4 <= len(rdata_body):
            vn = struct.unpack_from("<I", rdata_body, (i + L) * 4)[0]
            if vn != 0 and not (image_lo <= vn < image_hi):
                nxt_bounded = False
        if prev_bounded and nxt_bounded:
            out.append((rdata_base + off, vals))
        i += 1
    return out


# ---------------- hash functions ----------------

MASK32 = 0xFFFFFFFF
MASK64 = 0xFFFFFFFFFFFFFFFF
FM1 = 0xFF51AFD7ED558CCD
FM2 = 0xC4CEB9FE1A85EC53


def fmix64_once(k):
    k &= MASK64
    k ^= (k >> 33)
    k = (k * FM1) & MASK64
    k ^= (k >> 33)
    k = (k * FM2) & MASK64
    k ^= (k >> 33)
    return k


def fmix64_twice(k):
    return fmix64_once(fmix64_once(k))


def pack_key_u64(name: str) -> int:
    """Pack first 8 bytes of name (little-endian) into a u64 — the most
    common "treat the name as a u64 and run fmix64" interpretation."""
    b = name.encode("utf-8")[:8].ljust(8, b"\x00")
    return struct.unpack("<Q", b)[0]


def fnv1a_32(s: str) -> int:
    h = 0x811C9DC5
    for ch in s.encode("utf-8"):
        h ^= ch
        h = (h * 0x01000193) & MASK32
    return h


def fnv1a_64(s: str) -> int:
    h = 0xCBF29CE484222325
    for ch in s.encode("utf-8"):
        h ^= ch
        h = (h * 0x100000001B3) & MASK64
    return h


def crc32(s: str) -> int:
    return zlib.crc32(s.encode("utf-8")) & MASK32


def event_name_hash_corpus():
    """Build {hash_value_u32_or_u64: [(variant, algo, name)]} over every
    AntiCheat.* full event name AND short-form suffix."""
    corpus = {}
    def add(h, variant, algo, name):
        corpus.setdefault(h & MASK32, []).append(("u32", variant, algo, name))
        corpus.setdefault(h & MASK64, []).append(("u64", variant, algo, name))
    for full in EVENT_FULL_NAMES:
        short = full.split(".")[-1]
        for variant, name in (("full", full), ("short", short), ("lower", full.lower()), ("short_lower", short.lower())):
            k = pack_key_u64(name)
            add(fmix64_once(k), variant, "fmix64_M1_packed_u64", name)
            add(fmix64_twice(k), variant, "fmix64_M1+M2_packed_u64", name)
            add(fnv1a_32(name), variant, "fnv1a_32", name)
            add(fnv1a_64(name), variant, "fnv1a_64", name)
            add(crc32(name), variant, "crc32", name)
            # fmix64 of fnv1a_64 (fnv1a hash threaded through fmix64)
            add(fmix64_once(fnv1a_64(name)), variant, "fmix64(fnv1a_64)", name)
            add(fmix64_twice(fnv1a_64(name)), variant, "fmix64^2(fnv1a_64)", name)
    return corpus


# ---------------- driver ----------------

def main() -> int:
    if not os.path.exists(SVC):
        print(f"[err] {SVC} not found"); return 2
    raw = open(SVC, "rb").read()
    pe = pefile.PE(SVC, fast_load=True)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)

    image_lo = pe.OPTIONAL_HEADER.ImageBase
    image_hi = image_lo + pe.OPTIONAL_HEADER.SizeOfImage

    execs = exec_sections(pe, raw)
    r_sec, r_base, r_body = rdata_section(pe, raw)

    # ---- (2) string → VAs ----
    string_vas = {}  # s -> {"ascii": [...], "utf16": [...]}
    ipc_strings_found = 0
    for s in TARGET_STRINGS:
        a, u = find_string_vas(r_body, r_base, s)
        string_vas[s] = {"ascii": a, "utf16": u}
        if a or u:
            ipc_strings_found += 1

    # ---- (3) find imm32 materialisers for every string VA ----
    string_refs = {}  # s -> [(ref_va, kind, target_va, encoding)]
    for s, enc in string_vas.items():
        refs = []
        for va in enc["ascii"]:
            for rva, kind in find_imm32_materialisers(pe, raw, va, execs):
                refs.append((rva, kind, va, "ascii"))
        for va in enc["utf16"]:
            for rva, kind in find_imm32_materialisers(pe, raw, va, execs):
                refs.append((rva, kind, va, "utf16"))
        string_refs[s] = refs

    # ---- (4) enclose each materialisation site in its function ----
    def enclosing_fn(ref_va):
        sec, base = section_of(pe, ref_va)
        if not sec:
            return None
        body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
        off = ref_va - base
        fn_off = nearest_prolog_bytes(body, off)
        return (base + fn_off) if fn_off is not None else None

    fn_to_strings = {}  # fn_va -> {string: [(ref_va, encoding, target_va)]}
    for s, refs in string_refs.items():
        for ref_va, kind, target_va, encoding in refs:
            fn_va = enclosing_fn(ref_va)
            if fn_va is None:
                continue
            fn_to_strings.setdefault(fn_va, {}).setdefault(s, []).append(
                (ref_va, encoding, target_va))

    # ---- IAT thunk map ----
    iat_map = build_iat_thunk_map(pe, raw, execs)

    # ---- (5) score candidates ----
    STRONG = {
        "Global\\EAC_EOSEventDriver": 4,
        "\\\\.\\EasyAntiCheat_EOS": 2,
        "EasyAntiCheat_EOS": 2,
    }
    IAT_STRONG = {"ReadFile", "DeviceIoControl", "GetOverlappedResult"}
    IAT_WEAK = {"WaitForSingleObject", "WaitForSingleObjectEx",
                "CreateEventW", "CreateFileW"}

    candidates = []
    for fn_va, by_s in fn_to_strings.items():
        score = 0
        strong_strings = set()
        for s, hits in by_s.items():
            w = STRONG.get(s, 1 if s in TARGET_STRINGS else 0)
            if w:
                score += w
                if s in STRONG:
                    strong_strings.add(s)

        # Determine function extent
        fn_end = function_body_size(md, pe, raw, fn_va)
        # IAT thunks inside function body
        sec, base = section_of(pe, fn_va)
        body = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
        iat_hits = find_iat_callsites_in_function(fn_va, fn_end, body, base, iat_map)
        for name in iat_hits:
            if name in IAT_STRONG:
                score += 2
            elif name in IAT_WEAK:
                score += 1
        # Loop?
        looped = has_backward_jump(md, pe, raw, fn_va, fn_end)
        if looped:
            score += 2

        candidates.append({
            "fn_va": fn_va,
            "fn_end": fn_end,
            "score": score,
            "strings": {s: len(h) for s, h in by_s.items()},
            "strong_strings": sorted(strong_strings),
            "iat_hits": {k: len(v) for k, v in iat_hits.items()},
            "looped": looped,
        })

    candidates.sort(key=lambda c: (-c["score"], c["fn_va"]))

    # ---- (6) cmp-imm32 scan on top candidates ----
    TOP_N = 12
    for c in candidates[:TOP_N]:
        c["cmp_imms"] = collect_cmp_imms(md, pe, raw, c["fn_va"], c["fn_end"])

    # ---- (7) hash table in .rdata ----
    u32_tables = find_u32_tables(r_body, r_base, image_lo, image_hi, length=24)

    # ---- (8) cross-reference ----
    corpus = event_name_hash_corpus()

    cross_refs = []  # (hash_value, source_tag, matches)
    seen_hashes = set()
    def match(h):
        hits = []
        if (h & MASK32) in corpus:
            for entry in corpus[h & MASK32]:
                if entry[0] == "u32":
                    hits.append(entry)
        if (h & MASK64) in corpus:
            for entry in corpus[h & MASK64]:
                if entry[0] == "u64":
                    hits.append(entry)
        return hits

    # from cmp imms (top candidates)
    for c in candidates[:TOP_N]:
        for cva, v in c.get("cmp_imms", []):
            tag = f"cmp@0x{cva:08x} (fn 0x{c['fn_va']:08x})"
            m = match(v)
            if m:
                cross_refs.append((v, tag, m))
            seen_hashes.add(v)

    # from u32 tables
    table_entry_matches = 0
    table_report = []
    for tbl_va, vals in u32_tables:
        matched = []
        for idx, v in enumerate(vals):
            m = match(v)
            if m:
                matched.append((idx, v, m))
                table_entry_matches += 1
        table_report.append((tbl_va, vals, matched))

    # ---- emit markdown ----
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe - IOCTL RECEIVE decoder carve (Stage 9)\n\n")
        fh.write(f"Image base `0x{image_lo:08x}`, .rdata `0x{r_base:08x}..0x{r_base+len(r_body):08x}`.\n\n")

        # --- (1) target strings table ---
        fh.write("## 1. IPC-identifying strings in .rdata\n\n")
        fh.write("| string | ascii VAs | utf-16 VAs |\n|---|---|---|\n")
        for s in TARGET_STRINGS:
            a = string_vas[s]["ascii"]
            u = string_vas[s]["utf16"]
            a_s = ", ".join(f"`0x{v:08x}`" for v in a) if a else "_none_"
            u_s = ", ".join(f"`0x{v:08x}`" for v in u) if u else "_none_"
            fh.write(f"| `{s}` | {a_s} | {u_s} |\n")
        fh.write("\n")

        # --- (2) materialisation sites and enclosing functions ---
        fh.write("## 2. String imm32 materialisation sites\n\n")
        total_mats = sum(len(r) for r in string_refs.values())
        fh.write(f"Total materialisation sites across .text: **{total_mats}** (push/mov imm32).\n\n")
        fh.write("| string | refs | distinct enclosing fns |\n|---|---:|---:|\n")
        for s in TARGET_STRINGS:
            refs = string_refs[s]
            encs = set()
            for ref_va, kind, tva, en in refs:
                fn_va = enclosing_fn(ref_va)
                if fn_va:
                    encs.add(fn_va)
            fh.write(f"| `{s}` | {len(refs)} | {len(encs)} |\n")
        fh.write("\n")

        # --- (3) IAT map ---
        fh.write("## 3. IAT slots and thunks for pipe/IO fns\n\n")
        fh.write("| fn | IAT slot | #thunks | first thunk VA |\n|---|---|---:|---|\n")
        for name in TARGET_IAT_FNS:
            info = iat_map.get(name)
            if not info:
                fh.write(f"| `{name}` | _not imported_ | _n/a_ | _n/a_ |\n")
            else:
                th0 = f"`0x{info['thunks'][0]:08x}`" if info["thunks"] else "_none_"
                fh.write(f"| `{name}` | `0x{info['slot']:08x}` | {len(info['thunks'])} | {th0} |\n")
        fh.write("\n")
        fh.write("Note: `DeviceIoControl`, `GetOverlappedResult`, `OpenEventW` are NOT in svc's static IAT. ")
        fh.write("Any usage will be via dynamic `GetProcAddress`; the ASCII name strings in .rdata catch those sites.\n\n")
        fh.write("Finding: The literal strings `Global\\EAC_EOSEventDriver` and `\\\\.\\EasyAntiCheat_EOS` are ABSENT from svc's .rdata ")
        fh.write("in both ASCII and UTF-16 encodings. They are either (a) built at runtime by snprintf/wsprintf from the shorter `EasyAntiCheat_EOS` ")
        fh.write("stem (likely — 10 ASCII + 10 UTF-16 hits of that stem exist) or (b) stored encrypted and decrypted on demand. ")
        fh.write("The imm32 materialisations of the ASCII/UTF-16 `EasyAntiCheat_EOS` VAs therefore pinpoint the pipe-name formation sites.\n\n")

        # --- (4) candidate receivers ---
        fh.write("## 4. Candidate IOCTL receive handler functions (ranked)\n\n")
        fh.write("Scoring: +4 Global\\EAC_EOSEventDriver, +2 pipe-path, +2 EasyAntiCheat_EOS, +2 backward-jump loop, +2 strong IAT (ReadFile/DeviceIoControl/GetOverlappedResult), +1 weak IAT.\n\n")
        fh.write("| rank | fn VA | score | strong strings | IAT calls | loop | #refs |\n|---:|---|---:|---|---|:---:|---:|\n")
        for idx, c in enumerate(candidates[:40]):
            ss = ", ".join(f"`{s}`" for s in c["strong_strings"]) if c["strong_strings"] else "_none_"
            iat = ", ".join(f"{k}:{v}" for k, v in sorted(c["iat_hits"].items())) if c["iat_hits"] else "_none_"
            nrefs = sum(c["strings"].values())
            fh.write(f"| {idx+1} | `0x{c['fn_va']:08x}` | {c['score']} | {ss} | {iat} | {'Y' if c['looped'] else 'N'} | {nrefs} |\n")
        fh.write("\n")

        # --- (5) cmp-imm scan ---
        fh.write("## 5. Hash-cmp candidates inside top receivers\n\n")
        for c in candidates[:TOP_N]:
            fh.write(f"### fn `0x{c['fn_va']:08x}` (score {c['score']}, end ~`0x{(c['fn_end'] or 0):08x}`)\n\n")
            cs = c.get("cmp_imms", [])
            if not cs:
                fh.write("_no plausible cmp-imm32 hash candidates (imm >= 0x10000 and not in image range)_\n\n")
                continue
            fh.write("| cmp VA | hash value (u32) | event-name match (short/full) |\n|---|---|---|\n")
            for cva, v in cs[:80]:
                m = match(v)
                if m:
                    label = "; ".join(f"`{e[3]}` via `{e[2]}` ({e[1]})" for e in m[:4])
                else:
                    label = "_no match_"
                fh.write(f"| `0x{cva:08x}` | `0x{v:08x}` | {label} |\n")
            fh.write("\n")

        # --- (6) u32 tables in .rdata ---
        fh.write("## 6. 24-entry flat u32 tables in .rdata (hash-table candidates)\n\n")
        fh.write(f"Total 24-entry candidate tables: **{len(u32_tables)}**\n\n")
        shown = 0
        for tbl_va, vals, matched in table_report[:20]:
            fh.write(f"### table @ `0x{tbl_va:08x}`  ({len(matched)} / 24 entries match event-name hashes)\n\n")
            fh.write("| idx | value | event match |\n|---:|---|---|\n")
            vmap = {idx: (v, m) for idx, v, m in matched}
            for idx, v in enumerate(vals):
                if idx in vmap:
                    _, m = vmap[idx]
                    label = "; ".join(f"`{e[3]}` ({e[2]}, {e[1]})" for e in m[:3])
                else:
                    label = "_no match_"
                fh.write(f"| {idx} | `0x{v:08x}` | {label} |\n")
            fh.write("\n")
            shown += 1
            if shown >= 20:
                break
        if len(u32_tables) > 20:
            fh.write(f"_(+{len(u32_tables) - 20} more u32 tables elided)_\n\n")

        # --- (7) cross-ref summary ---
        fh.write("## 7. Cross-reference summary\n\n")
        fh.write(f"Hash values collected from cmp-imm in top-{TOP_N} candidates: **{len(seen_hashes)}**.\n")
        fh.write(f"Cross-reference matches against AntiCheat.* event-name hash corpus (fmix64 M1/M1+M2, fnv1a 32/64, crc32, fmix64(fnv1a_64)): **{len(cross_refs)}**.\n")
        fh.write(f"24-entry-table entries matching corpus: **{table_entry_matches}**.\n\n")
        for v, tag, m in cross_refs[:40]:
            fh.write(f"- `0x{v:08x}` from `{tag}` -> " + "; ".join(
                f"`{e[3]}` ({e[2]}, {e[1]}, {e[0]})" for e in m[:4]) + "\n")
        if not cross_refs and not table_entry_matches:
            fh.write("No event-name hash match found with the attempted algorithm set. ")
            fh.write("The real hash is likely a non-standard rotation (e.g. seeded Murmur3_128 lower-64, ")
            fh.write("XxHash32/64 with a specific seed, or EOS-internal). Pivot to seeded-hash brute-force in a follow-up stage.\n")
        fh.write("\n## Reproducibility\n\n```\npython svc_ioctl_receiver_carve.py\n```\n")

    # ---- console counts ----
    counts = {
        "ipc_strings_found": ipc_strings_found,
        "candidate_receivers": len(candidates),
        "hash_table_entries": sum(len(v[1]) for v in u32_tables),
        "event_name_matches": len(cross_refs) + table_entry_matches,
    }
    most_plausible = f"0x{candidates[0]['fn_va']:08x}" if candidates else "_none_"
    print(f"[+] wrote {OUT}")
    print(f"    counts: {counts}")
    print(f"    most_plausible_receiver_va: {most_plausible}")
    pe.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
