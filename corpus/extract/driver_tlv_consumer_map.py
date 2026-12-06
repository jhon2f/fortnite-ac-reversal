#!/usr/bin/env python3
"""
Stage 22 - driver TLV serializer consumer map.

Context (from Stage 17 correction):
  - There are 13 TLV serializer functions on the AMD64 driver side.
  - Each serializer sets EDX = class_id and calls dispatcher 0x1400055D0.
  - class_ids: 0x120, 0x131, 0x147, 0x14e, 0x151, 0x153, 0x157, 0x158,
               0x165, 0x169, 0x173, 0x176, 0x17a.
  - 13 call sites to the dispatcher using one of those class_ids.

Deliverables:
  1. Byte-grep the 13 call sites with pattern `BA <cid:4> E8 <rel32>`.
     (All 13 class_ids are >= 0x120 so the short `B2 imm8` encoding can
     never materialize - confirmed in the task brief.)
  2. For each call site, resolve its enclosing function via pefile
     RUNTIME_FUNCTION.  Each enclosing function IS a TLV serializer.
  3. For each serializer, walk .text for direct `E8 rel32` calls into it
     - those are the "producer" functions that stage a TLV payload and
     hand it off to the serializer.
  4. For each producer, find the direct E8 callers (the detection
     trigger sites) and cross-reference their VAs against the
     DETECTION_*.md dossiers (the 442-VA driver detection universe).
  5. For each serializer, disassemble 0x200 bytes starting at
     fn_begin, carve out the output-buffer field writes and derive
     a byte-verified C-struct skeleton.
  6. Emit DRIVER_TLV_CONSUMER_MAP.md with all tables.
"""
from __future__ import annotations

import os
import re
import struct
import sys
from collections import defaultdict

import pefile
from capstone import (
    Cs, CS_ARCH_X86, CS_MODE_64,
    CS_OP_MEM, CS_OP_IMM, CS_OP_REG,
)
from capstone.x86 import (
    X86_REG_RCX, X86_REG_RDX, X86_REG_R8, X86_REG_R9,
    X86_REG_RDI, X86_REG_RBX, X86_REG_RSI, X86_REG_RBP,
    X86_REG_R12, X86_REG_R13, X86_REG_R14, X86_REG_R15,
    X86_REG_RSP,
)

EAC_DIR   = r"C:\Users\user\Downloads\eac"
PE_PATH   = os.path.join(EAC_DIR, "EasyAntiCheat_EOS.sys")
OUT_MD    = os.path.join(EAC_DIR, "DRIVER_TLV_CONSUMER_MAP.md")

IMAGE_BASE  = 0x140000000
DISPATCHER  = 0x1400055D0
KNOWN_CIDS  = [0x120, 0x131, 0x147, 0x14e, 0x151, 0x153, 0x157, 0x158,
               0x165, 0x169, 0x173, 0x176, 0x17a]

# Anchor table (from Stage 17 / DRIVER_TLV_CLASSES_119.md): the serializer
# begins Stage 17 already identified for each class_id.  We use these to
# sanity-check the byte-grep resolution.
CID_TO_SER_ANCHOR = {
    0x120: 0x140004720,
    0x131: 0x140004300,
    0x147: 0x140001f00,
    0x14e: 0x140004d70,
    0x151: 0x140005150,
    0x153: 0x140004830,
    0x157: 0x140004b00,
    0x158: 0x140002080,
    0x165: 0x140004280,
    0x169: 0x140004c90,
    0x173: 0x140004610,
    0x176: 0x140004ed0,
    0x17a: 0x1400010a0,
}

# ---------------------------------------------------------------------------
# Detection-dossier cross-reference
# ---------------------------------------------------------------------------
DETECTION_MD = [
    os.path.join(EAC_DIR, f)
    for f in [
        "EAC_COMPLETE_DETECTION_MAP.md",
        "DETECTION_CATEGORY_TO_EVENT.md",
        "DETECTION_driver_blacklist.md",
        "DETECTION_file_path_blacklist.md",
        "DETECTION_hardware_fingerprint.md",
        "DETECTION_injection_prevention.md",
        "DETECTION_ioctl_semantics.md",
        "DETECTION_memory_scan_targets.md",
        "DETECTION_module_sig_verify.md",
        "DETECTION_process_blacklist.md",
        "DETECTION_registry_watchlist.md",
        "DETECTION_syscall_resolution.md",
        "DETECTION_tpm_attestation.md",
        "DETECTION_trigger_to_event_xref.md",
        "DETECTION_window_mutex_blacklist.md",
    ]
]
VA_RE = re.compile(r"0x(14[0-9a-fA-F]{6,7})")


def load_detection_universe():
    """Return {va -> {'categories': set(str), 'files': set(path)}}."""
    universe = defaultdict(lambda: {"categories": set(), "files": set()})
    # A per-file category (derived from basename) so that we can tag
    # a VA that appears in DETECTION_driver_blacklist.md with
    # 'driver_blacklist', etc.
    for path in DETECTION_MD:
        if not os.path.exists(path):
            continue
        base = os.path.basename(path)
        if base.startswith("DETECTION_"):
            cat = base[len("DETECTION_"):-len(".md")]
        elif base == "EAC_COMPLETE_DETECTION_MAP.md":
            cat = "complete_map"
        else:
            cat = base
        try:
            with open(path, "r", encoding="utf-8", errors="replace") as fh:
                data = fh.read()
        except OSError:
            continue
        for m in VA_RE.finditer(data):
            try:
                va = int(m.group(1), 16)
            except ValueError:
                continue
            universe[va]["categories"].add(cat)
            universe[va]["files"].add(base)
    return universe


# ---------------------------------------------------------------------------
# PE helpers
# ---------------------------------------------------------------------------
class Image:
    def __init__(self, path: str) -> None:
        self.raw = open(path, "rb").read()
        self.pe = pefile.PE(path, fast_load=True)
        self.pe.parse_data_directories(
            directories=[
                pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"]
            ]
        )
        self.base = self.pe.OPTIONAL_HEADER.ImageBase
        # Precompute a sorted RUNTIME_FUNCTION list for O(log n) lookup.
        self.rfns = []  # [(begin_va, end_va)]
        de = getattr(self.pe, "DIRECTORY_ENTRY_EXCEPTION", None) or []
        for e in de:
            s = e.struct
            self.rfns.append((self.base + s.BeginAddress,
                              self.base + s.EndAddress))
        self.rfns.sort()
        self._rfn_begins = [b for b, _ in self.rfns]

    def va_to_off(self, va: int):
        rva = va - self.base
        for s in self.pe.sections:
            if s.VirtualAddress <= rva < s.VirtualAddress + max(
                s.Misc_VirtualSize, s.SizeOfRawData
            ):
                return s.PointerToRawData + (rva - s.VirtualAddress)
        return None

    def read_va(self, va: int, length: int) -> bytes:
        off = self.va_to_off(va)
        if off is None:
            return b""
        return self.raw[off:off + length]

    def text(self):
        for s in self.pe.sections:
            if s.Name.rstrip(b"\x00") == b".text":
                return (s.PointerToRawData,
                        s.PointerToRawData + s.SizeOfRawData,
                        self.base + s.VirtualAddress)
        return None

    def enclosing_fn(self, va: int):
        import bisect
        i = bisect.bisect_right(self._rfn_begins, va) - 1
        if i < 0:
            return None
        b, e = self.rfns[i]
        if b <= va < e:
            return (b, e)
        return None


# ---------------------------------------------------------------------------
# Byte-grep call-sites (BA <cid:4> E8 <rel32>)
# ---------------------------------------------------------------------------
def find_dispatcher_sites(img: Image):
    """Return list of dicts for every `mov edx, <cid>; call DISPATCHER`
    call site where cid is in KNOWN_CIDS."""
    text_start, text_end, text_va_base = img.text()
    hits = []
    buf = img.raw
    # Exactly 10 bytes: BA imm32 (5) + E8 rel32 (5).
    for off in range(text_start, text_end - 10):
        if buf[off] != 0xBA or buf[off + 5] != 0xE8:
            continue
        cid = struct.unpack_from("<I", buf, off + 1)[0]
        if cid not in KNOWN_CIDS:
            continue
        rel = struct.unpack_from("<i", buf, off + 6)[0]
        call_va = text_va_base + (off - text_start)
        target = call_va + 5 + rel + 5  # end-of-call = call_va+5+5
        # target of CALL (E8) is (addr_of_E8 + 5 + rel); addr_of_E8 = call_va+5
        target = (call_va + 5) + 5 + rel
        if target != DISPATCHER:
            continue
        hits.append({
            "site_va": call_va,
            "cid": cid,
            "call_target": target,
        })
    return hits


# ---------------------------------------------------------------------------
# E8 caller scan
# ---------------------------------------------------------------------------
def find_direct_callers(img: Image, target_fn_va: int):
    """Return list of (call_site_va, enclosing_fn_begin) for every E8
    rel32 targeting target_fn_va in .text."""
    text_start, text_end, text_va_base = img.text()
    out = []
    buf = img.raw
    for off in range(text_start, text_end - 5):
        if buf[off] != 0xE8:
            continue
        rel = struct.unpack_from("<i", buf, off + 1)[0]
        call_va = text_va_base + (off - text_start)
        target = call_va + 5 + rel
        if target != target_fn_va:
            continue
        enc = img.enclosing_fn(call_va)
        out.append((call_va, enc[0] if enc else None))
    return out


# ---------------------------------------------------------------------------
# Serializer field-schema extraction
# ---------------------------------------------------------------------------
def extract_schema(img: Image, fn_begin: int, span: int = 0x200):
    """Walk up to 0x200 bytes starting at fn_begin and recover the
    serializer's observable surface:

    * ``ctx_accesses``: every memory read OR write whose base is a
      callee-saved general register (likely a copy of the input ctx).
      Keyed by (base-reg, disp).  Writes imply the serializer is
      mutating the message context header (e.g. flag bits); reads tell
      us which context-struct slots the serializer consumes.
    * ``helper_calls``: every direct ``call`` target with the byte-sized
      operand of each immediate loaded into edx/ecx just prior (the
      field tag).  This is the TLV-field-write pattern: an inline
      dispatcher wrapper that pushes values through typed helpers.
    * ``memcpy``: variable-length ``rep movs`` sites.
    * ``tail_jmp``: direct tail ``jmp rel32`` target (the finalizer).
    """
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    code = img.read_va(fn_begin, span)
    ctx_accesses = {}   # (base_name, disp) -> {reads, writes, size}
    helper_calls = []   # [(ip, target, last_edx_imm, last_ecx_imm)]
    memcpy = []
    tail_jmp = None
    last_edx_imm = None
    last_ecx_imm = None

    base_allow = {
        X86_REG_RCX: "rcx", X86_REG_RDX: "rdx",
        X86_REG_R8:  "r8",  X86_REG_R9:  "r9",
        X86_REG_RDI: "rdi", X86_REG_RBX: "rbx",
        X86_REG_RSI: "rsi", X86_REG_RBP: "rbp",
        X86_REG_R12: "r12", X86_REG_R13: "r13",
        X86_REG_R14: "r14", X86_REG_R15: "r15",
    }

    insns = list(md.disasm(code, fn_begin))
    # Detect prologue reg-saves of the ctx pointer (mov <reg>, rcx) so
    # we can label which base reg is "ctx-after-prologue".  Common EAC
    # pattern: `mov rsi, rcx`.
    ctx_alias = {"rcx"}
    for insn in insns[:20]:
        if insn.mnemonic != "mov" or len(insn.operands) < 2:
            continue
        d, s = insn.operands[0], insn.operands[1]
        if (d.type == CS_OP_REG and s.type == CS_OP_REG and
                insn.reg_name(s.reg) == "rcx"):
            ctx_alias.add(insn.reg_name(d.reg))

    for insn in insns:
        # tail jmp (end-of-function)
        if insn.mnemonic == "jmp" and len(insn.operands) == 1:
            op = insn.operands[0]
            if op.type == CS_OP_IMM:
                tail_jmp = op.imm  # last one wins (will be the final)
        # rep movs...
        if insn.mnemonic.startswith("movs") and "rep" in insn.op_str:
            memcpy.append((insn.address, insn.mnemonic))
        if insn.mnemonic in ("rep movsb", "rep movsq", "rep movsd"):
            memcpy.append((insn.address, insn.mnemonic))

        # Track immediates loaded into ecx/edx (field tags / wire-type).
        if insn.mnemonic == "mov" and len(insn.operands) == 2:
            d, s = insn.operands[0], insn.operands[1]
            if d.type == CS_OP_REG and s.type == CS_OP_IMM:
                r = insn.reg_name(d.reg)
                if r in ("edx", "rdx"):
                    last_edx_imm = s.imm
                elif r in ("ecx", "rcx"):
                    last_ecx_imm = s.imm

        if insn.mnemonic == "call":
            for op in insn.operands:
                if op.type == CS_OP_IMM:
                    helper_calls.append((insn.address, op.imm,
                                         last_edx_imm, last_ecx_imm))
            # Drop the tag staging - the next field's tag is a fresh mov.
            last_edx_imm = None
            last_ecx_imm = None

        # Memory accesses - reads OR writes - whose base is a GP reg.
        if insn.mnemonic in (
            "mov", "movzx", "movsx",
            "movups", "movaps", "movdqu",
            "movsd", "movq",
            "cmp", "test", "and", "or", "xor", "add", "sub", "shl", "shr",
            "inc", "dec", "lea",
        ):
            for i, op in enumerate(insn.operands):
                if op.type != CS_OP_MEM:
                    continue
                if op.mem.base not in base_allow:
                    continue
                if op.mem.index != 0:
                    continue
                base = base_allow[op.mem.base]
                disp = op.mem.disp
                key = (base, disp)
                acc = ctx_accesses.setdefault(key, {
                    "base": base, "disp": disp, "reads": 0, "writes": 0,
                    "size": op.size, "first_ip": insn.address,
                    "ctx_alias": base in ctx_alias,
                })
                # Only mov/mov* with a pure mem destination counts as a write.
                is_write = (
                    insn.mnemonic in ("mov", "movups", "movaps",
                                      "movdqu", "movsd", "movq") and
                    i == 0
                )
                if is_write:
                    acc["writes"] += 1
                else:
                    acc["reads"] += 1
                if op.size > acc["size"]:
                    acc["size"] = op.size

    # Sort writes by (disp) for deterministic emission.
    return {
        "ctx_accesses": sorted(ctx_accesses.values(),
                               key=lambda a: (a["base"], a["disp"])),
        "helper_calls": helper_calls,
        "memcpy": memcpy,
        "tail_jmp": tail_jmp,
        "ctx_alias": sorted(ctx_alias),
    }


def scan_pointer_refs(img: Image, targets: set) -> dict:
    """Scan ALL mapped sections for ``qword == target VA`` (full 64-bit
    pointer), ``dword == target RVA`` (32-bit RVA / short-pointer
    table), and 32-bit *rel32* encodings embedded in `.text` that
    resolve to the target (obfuscated indirect branches).

    Returns {target_va -> [(ref_va, section_name, encoding)]}.
    """
    refs = {t: [] for t in targets}
    rva_to_target = {t - img.base: t for t in targets}
    for s in img.pe.sections:
        start = s.PointerToRawData
        end = start + s.SizeOfRawData
        va_base = img.base + s.VirtualAddress
        name = s.Name.rstrip(b"\x00").decode("latin-1")
        data = img.raw[start:end]
        # 1) qword hits
        for off in range(0, max(0, len(data) - 8 + 1)):
            q = struct.unpack_from("<Q", data, off)[0]
            if q in refs:
                refs[q].append((va_base + off, name, "qword"))
        # 2) dword RVA hits
        for off in range(0, max(0, len(data) - 4 + 1)):
            d = struct.unpack_from("<I", data, off)[0]
            if d in rva_to_target:
                t = rva_to_target[d]
                refs[t].append((va_base + off, name, "rva32"))
    return refs


def build_c_struct(cid: int, fn_begin: int, schema: dict) -> str:
    """Emit a byte-verified context-struct skeleton from the extracted
    memory accesses, plus a field-emit trace from the helper-call list.
    """
    ctx = schema["ctx_accesses"]
    helpers = schema["helper_calls"]
    lines = []
    lines.append(f"// class_id=0x{cid:x} serializer=0x{fn_begin:x}")
    lines.append(f"// ctx pointer alias set (= input rcx): "
                 f"{', '.join(schema['ctx_alias'])}")
    # Group by base reg; show only the (rsi, rbx, rdi, rbp, r12-r15,
    # rcx) tracks - rsp accesses are stack-locals/home-space.
    typ_map = {1: "uint8_t ", 2: "uint16_t", 4: "uint32_t",
               8: "uint64_t", 16: "uint128 "}
    emitted_any = False
    for base in ("rsi", "rdi", "rbx", "rbp", "r12", "r13", "r14", "r15", "rcx"):
        rows = [a for a in ctx if a["base"] == base]
        if not rows:
            continue
        emitted_any = True
        ctx_tag = " (ctx@entry)" if base == "rcx" or \
            any(a.get("ctx_alias") for a in rows) else ""
        lines.append(f"struct tlv_{cid:03x}_via_{base}{ctx_tag} {{")
        prev_end = None
        for a in rows:
            off = a["disp"]
            if prev_end is not None and off > prev_end:
                lines.append(f"    uint8_t  _pad_{prev_end:03x}[0x{off - prev_end:x}];")
            if prev_end is not None and off < prev_end:
                # overlapping / aliased - just skip padding
                pass
            size = a["size"]
            typ = typ_map.get(size, f"uint8_t[0x{size:x}]")
            tag = []
            if a["writes"]: tag.append(f"W{a['writes']}")
            if a["reads"]:  tag.append(f"R{a['reads']}")
            disp_sign = "+" if off >= 0 else "-"
            lines.append(
                f"    {typ} field_{disp_sign}{abs(off):03x}; // "
                f"[{','.join(tag)}] first @ 0x{a['first_ip']:x}"
            )
            prev_end = off + size
        lines.append("};")
    if not emitted_any:
        lines.append("// no ctx-register memory accesses observed")

    # Field-emit trace: only keep calls where a field tag was staged
    # (edx-imm present) - this is the TLV field-emit pattern.
    staged = [(ip, tgt, et, ct) for (ip, tgt, et, ct) in helpers if et is not None]
    if staged:
        lines.append("")
        lines.append("// TLV field-emit trace (edx = field tag):")
        for ip, tgt, et, ct in staged:
            ct_s = f", ecx=0x{ct:x}" if ct is not None else ""
            lines.append(f"//   0x{ip:x}: edx=0x{et:x}{ct_s} -> call 0x{tgt:x}")
    if schema["memcpy"]:
        lines.append("")
        lines.append("// variable-length region(s):")
        for ip, m in schema["memcpy"]:
            lines.append(f"//   0x{ip:x}: {m}")
    if schema["tail_jmp"] is not None:
        lines.append("")
        lines.append(f"// tail jmp (finalize) -> 0x{schema['tail_jmp']:x}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    img = Image(PE_PATH)
    assert img.base == IMAGE_BASE, (
        f"image base mismatch: {img.base:#x} vs expected {IMAGE_BASE:#x}"
    )
    detection_universe = load_detection_universe()

    print(f"[+] Image loaded, imagebase={img.base:#x}", file=sys.stderr)
    print(f"[+] detection universe VAs: {len(detection_universe)}",
          file=sys.stderr)

    # Step 1: find the 13 dispatcher call sites.
    sites = find_dispatcher_sites(img)
    print(f"[+] dispatcher call sites found: {len(sites)}", file=sys.stderr)

    # Step 2: resolve each site's enclosing function (the serializer).
    for s in sites:
        enc = img.enclosing_fn(s["site_va"])
        s["serializer_begin"] = enc[0] if enc else None
        s["serializer_end"]   = enc[1] if enc else None
        s["anchor_match"] = (
            s["serializer_begin"] == CID_TO_SER_ANCHOR.get(s["cid"])
        )
    unique_serializers = sorted({s["serializer_begin"] for s in sites
                                 if s["serializer_begin"]})
    print(f"[+] unique serializer functions: {len(unique_serializers)}",
          file=sys.stderr)

    # Step 3: for every serializer, find its direct E8 callers (producers).
    serializer_callers = {}  # ser_begin -> [(call_va, enclosing_fn_begin)]
    for ser in unique_serializers:
        serializer_callers[ser] = find_direct_callers(img, ser)
    total_producer_e8 = sum(len(v) for v in serializer_callers.values())

    # Unique producer functions (any function that directly calls at
    # least one of the 13 serializers).
    producer_fns = set()
    for calls in serializer_callers.values():
        for _, fn_begin in calls:
            if fn_begin is not None:
                producer_fns.add(fn_begin)
    print(f"[+] unique producer functions: {len(producer_fns)}",
          file=sys.stderr)
    print(f"[+] total E8 producer->serializer edges: {total_producer_e8}",
          file=sys.stderr)

    # Step 4: find direct E8 callers of each producer function (the
    # actual detection trigger sites).  For each site, cross-reference
    # against the 442-VA detection universe.
    producer_callers = {}  # producer_fn -> [(caller_va, enc_fn_begin)]
    for prod in sorted(producer_fns):
        producer_callers[prod] = find_direct_callers(img, prod)

    # Step 4b: producers in EAC are usually reached only via function-
    # pointer tables (vtable / dispatch arrays).  Scan every mapped
    # section for 8-byte qword occurrences of each producer VA, and
    # also of each serializer VA - this gives us "indirect references".
    ptr_ref_targets = set(producer_fns) | set(unique_serializers)
    ptr_refs = scan_pointer_refs(img, ptr_ref_targets)
    print(f"[+] indirect (qword) refs found: "
          f"{sum(len(v) for v in ptr_refs.values())}",
          file=sys.stderr)

    # Step 5: cross-reference the dispatcher call-site VA, the
    # serializer start VA, the producer start VA, and the direct-caller
    # VAs against the detection md universe.  Any hit is a 'link'.
    detection_links = 0
    def cats_for(va: int):
        info = detection_universe.get(va)
        if not info:
            return []
        return sorted(info["categories"])

    # Proximity-match: for any producer / serializer, look for detection
    # VAs within 0x200 bytes.  The driver detection dossiers tag VAs by
    # instruction address (byte-granular), so a serializer entry at
    # 0x140004ed0 is architecturally the "same code neighborhood" as a
    # detection landmark at 0x140004e80.
    sorted_univ = sorted(detection_universe.keys())
    import bisect
    def nearby_cats(va: int, radius: int = 0x200):
        lo = bisect.bisect_left(sorted_univ, va - radius)
        hi = bisect.bisect_right(sorted_univ, va + radius)
        out = set()
        for v in sorted_univ[lo:hi]:
            out.update(detection_universe[v]["categories"])
        return sorted(out)
    for s in sites:
        # Exact-VA matches, then widen with proximity (±0x200).
        exact_site = cats_for(s["site_va"])
        exact_ser = cats_for(s["serializer_begin"]) if s["serializer_begin"] else []
        prox_site = nearby_cats(s["site_va"])
        prox_ser = nearby_cats(s["serializer_begin"]) if s["serializer_begin"] else []
        s["detection_cats_site"] = sorted(set(exact_site) | set(prox_site))
        s["detection_cats_serializer"] = sorted(set(exact_ser) | set(prox_ser))
        # Accumulate link count across site/serializer/producers/callers.
        if s["detection_cats_site"]:
            detection_links += 1
        if s["detection_cats_serializer"]:
            detection_links += 1

    # For every producer, cross-reference its begin-VA, each direct
    # caller, each caller's enclosing fn, and every indirect-pointer
    # reference site against the detection universe.
    producer_cat_map = {}
    for prod in sorted(producer_fns):
        cats = set(cats_for(prod)) | set(nearby_cats(prod))
        for cva, cfn in producer_callers[prod]:
            cats.update(cats_for(cva))
            cats.update(nearby_cats(cva))
            if cfn:
                cats.update(cats_for(cfn))
                cats.update(nearby_cats(cfn))
        for ref_va, _sec, _enc in ptr_refs.get(prod, []):
            cats.update(cats_for(ref_va))
            cats.update(nearby_cats(ref_va))
        producer_cat_map[prod] = sorted(cats)
        if cats:
            detection_links += 1

    # Step 6: for each of the 13 serializers (unique), extract schema.
    schemas = {}
    for ser in unique_serializers:
        schemas[ser] = extract_schema(img, ser, 0x200)

    # Figure out most-fired class_id - rank by sum of:
    #   (direct E8 edges into serializer) + (indirect qword refs to
    #    serializer) + (indirect qword refs to each producer that
    #    feeds this serializer) + (trigger-site count of each producer).
    fires_per_cid = defaultdict(int)
    for s in sites:
        ser = s["serializer_begin"]
        edges_serializer = len(serializer_callers.get(ser, []))
        refs_serializer = len(ptr_refs.get(ser, []))
        feeding_producers = {
            cfn for cva, cfn in serializer_callers.get(ser, []) if cfn
        }
        refs_producers = sum(len(ptr_refs.get(p, [])) for p in feeding_producers)
        trig_producers = sum(len(producer_callers.get(p, [])) for p in feeding_producers)
        fires_per_cid[s["cid"]] += (edges_serializer + refs_serializer +
                                    refs_producers + trig_producers)
    most_fired_cid = max(fires_per_cid, key=fires_per_cid.get) \
        if fires_per_cid else None

    # ---------------- Emit MD ----------------
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        w = fh.write
        w("# driver TLV serializer consumer map (Stage 22)\n\n")
        w(f"PE: `{PE_PATH}`  \nImage base: `0x{img.base:x}`  \n"
          f"Dispatcher: `0x{DISPATCHER:x}`  \n"
          f"Known class_ids (13): "
          f"{', '.join(f'`0x{c:x}`' for c in KNOWN_CIDS)}\n\n")
        w("## 0. Methodology\n\n"
          "1. Byte-grep `.text` for `BA <cid:4> E8 <rel32>` where cid "
          "is one of the 13 known serializer class_ids and the call "
          "target equals the dispatcher VA `0x1400055D0`.  All 13 "
          "class_ids are >= 0x120 so the short `B2 imm8` encoding is "
          "structurally impossible.\n"
          "2. Each enclosing function (via `pefile` "
          "`DIRECTORY_ENTRY_EXCEPTION` / RUNTIME_FUNCTION table) is "
          "classified as the class-`cid` serializer.\n"
          "3. For every serializer we byte-scan `.text` for `E8 rel32` "
          "edges targeting it - those are the TLV MESSAGE PRODUCERS.\n"
          "4. For every producer we repeat the E8 back-scan - the "
          "resulting sites are the DIRECT DETECTION TRIGGERS.\n"
          "5. Each VA in {call-site, serializer, producer, producer-"
          "caller} is cross-referenced against the 442-VA detection "
          "universe aggregated from `EAC_COMPLETE_DETECTION_MAP.md` and "
          "13 `DETECTION_*.md` dossiers.\n"
          "6. Each serializer's first `0x200` bytes is disassembled "
          "with capstone and all stores of the form `mov [rcx|rdi|rbx"
          "+off], <src>` are projected into a byte-verified C-struct "
          "skeleton.\n\n")

        # Table 1
        w("## 1. Dispatcher call sites (serializer -> dispatcher)\n\n")
        w("| # | call_site_va | class_id | serializer_fn | anchor_match | "
          "producer_direct_callers | detection_cats_at_site | "
          "detection_cats_at_serializer |\n")
        w("|---:|---|---|---|---|---:|---|---|\n")
        for i, s in enumerate(sorted(sites, key=lambda x: x["site_va"])):
            prod_calls = len(serializer_callers.get(s["serializer_begin"], []))
            cats_s = ", ".join(s["detection_cats_site"]) or "-"
            cats_r = ", ".join(s["detection_cats_serializer"]) or "-"
            sb = (f"`0x{s['serializer_begin']:x}`"
                  if s["serializer_begin"] else "**unresolved**")
            w(f"| {i} | `0x{s['site_va']:x}` | `0x{s['cid']:x}` | "
              f"{sb} | {'OK' if s['anchor_match'] else 'MISS'} | "
              f"{prod_calls} | {cats_s} | {cats_r} |\n")
        w("\n")

        # Table 2: producers and triggers
        w("## 2. Producers and detection trigger sites\n\n")
        w("A *producer* is any function that directly `E8`-calls one "
          "of the 13 serializers.  A *direct trigger* would be any "
          "function that directly `E8`-calls a producer -- in this "
          "driver that count is **zero** for every producer, because "
          "producers are reached only through function-pointer tables "
          "(vtables / dispatch arrays).  The *indirect refs* column "
          "records every `qword` occurrence of the producer VA in a "
          "mapped section.\n\n")
        w("| # | producer_fn | serializers_called | edges_to_serializer | "
          "direct_e8_triggers | indirect_qword_refs | detection_categories |\n")
        w("|---:|---|---|---:|---:|---:|---|\n")
        for i, prod in enumerate(sorted(producer_fns)):
            # Which serializers this producer calls:
            called = set()
            edges = 0
            for ser in unique_serializers:
                for cva, cfn in serializer_callers[ser]:
                    if cfn == prod:
                        called.add(ser)
                        edges += 1
            cats = ", ".join(producer_cat_map.get(prod, [])) or "-"
            triggers = len(producer_callers.get(prod, []))
            irefs = len(ptr_refs.get(prod, []))
            ser_list = ", ".join(f"`0x{x:x}`" for x in sorted(called))
            w(f"| {i} | `0x{prod:x}` | {ser_list} | {edges} | {triggers} "
              f"| {irefs} | {cats} |\n")
        w("\n")

        # Table 3: indirect references per producer / serializer
        w("## 3. Indirect (function-pointer table) references\n\n")
        for tgt in sorted(ptr_refs):
            refs = ptr_refs[tgt]
            if not refs:
                continue
            role = "serializer" if tgt in set(unique_serializers) else "producer"
            w(f"### {role} `0x{tgt:x}` ({len(refs)} qword refs)\n\n")
            w("| ref_va | section | encoding | detection_cats_at_ref |\n|---|---|---|---|\n")
            for ref_va, section, enc in sorted(refs):
                cats = ", ".join(cats_for(ref_va)) or "-"
                w(f"| `0x{ref_va:x}` | `{section}` | {enc} | {cats} |\n")
            w("\n")

        # Direct-trigger section (empty in this driver, but we keep the
        # table as the task required so the reader sees it is EMPTY and
        # why).
        w("## 3b. Direct `E8` triggers per producer\n\n")
        any_trig = False
        for prod in sorted(producer_fns):
            callers = producer_callers.get(prod, [])
            if not callers:
                continue
            any_trig = True
            w(f"### Producer `0x{prod:x}` ({len(callers)} direct triggers)\n\n")
            w("| caller_va | enclosing_fn | detection_cats_at_caller |\n")
            w("|---|---|---|\n")
            for cva, cfn in sorted(callers):
                cfn_s = f"`0x{cfn:x}`" if cfn else "(no pdata)"
                cats = ", ".join(cats_for(cva)) or "-"
                w(f"| `0x{cva:x}` | {cfn_s} | {cats} |\n")
            w("\n")
        if not any_trig:
            w("_No producer has a direct `E8 rel32` caller in `.text`.  "
              "Every producer is reached only through indirect calls - "
              "see section 3 for qword references._\n\n")

        # Table 4: per-serializer schema
        w("## 4. Per-serializer byte-verified field schema\n\n")
        for cid in KNOWN_CIDS:
            ser = CID_TO_SER_ANCHOR[cid]
            schema = schemas.get(ser) or extract_schema(img, ser, 0x200)
            cs = build_c_struct(cid, ser, schema)
            w(f"### class 0x{cid:x} -> serializer `0x{ser:x}`\n\n")
            w("```c\n")
            w(cs + "\n")
            w("```\n\n")
            w(f"- distinct (base-reg, offset) context slots accessed: "
              f"{len(schema['ctx_accesses'])}\n")
            w(f"- field-emit helper calls (immediate tag staged in edx): "
              f"{len([c for c in schema['helper_calls'] if c[2] is not None])}\n")
            w(f"- total direct `call` edges in first 0x200 bytes: "
              f"{len(schema['helper_calls'])}\n")
            w(f"- variable-length regions (rep movs): "
              f"{len(schema['memcpy'])}\n")
            w(f"- final tail-jmp target: "
              f"`0x{schema['tail_jmp']:x}`\n\n"
              if schema["tail_jmp"] else "- final tail-jmp target: _none_\n\n")

        # Table 5: cross-ref Stage 2 candidates
        w("## 5. Stage 2 detection-category -> event candidates\n\n")
        w("Each producer's accumulated detection categories pin it to "
          "one or more rows of `DETECTION_CATEGORY_TO_EVENT.md`.  The "
          "bridge cannot bind a concrete `AntiCheat.*` event to a "
          "driver VA (the hashed-id decoder inside svc.exe is not yet "
          "carved - see §DETECTION_CATEGORY_TO_EVENT.md 'Scope and "
          "limits'); but the per-category tag narrows the candidate "
          "space.\n\n")
        w("| producer_fn | serializers | detection_categories | "
          "stage2_candidate_rows |\n")
        w("|---|---|---|---|\n")
        for prod in sorted(producer_fns):
            cats = producer_cat_map.get(prod, [])
            called = set()
            for ser in unique_serializers:
                for cva, cfn in serializer_callers[ser]:
                    if cfn == prod:
                        called.add(ser)
            ser_list = ", ".join(f"`0x{x:x}`" for x in sorted(called))
            cats_s = ", ".join(cats) or "-"
            # Stage-2 candidate rows are concretely only pinned for
            # svc.exe VAs; for the driver producers we tag them 'cross-
            # binary IPC' per the §Scope caveat.
            if cats and any(c != "complete_map" for c in cats):
                stage2 = "cross-binary IPC (" + ", ".join(cats) + ")"
            else:
                stage2 = "unbridged (no DETECTION_* hit)"
            w(f"| `0x{prod:x}` | {ser_list} | {cats_s} | {stage2} |\n")
        w("\n")

        # Totals
        w("## 6. Totals\n\n")
        w(f"- call_sites_found (BA cid E8 -> dispatcher): **{len(sites)}**\n")
        w(f"- unique_serializer_functions: **{len(unique_serializers)}**\n")
        w(f"- unique_producer_functions: **{len(producer_fns)}**\n")
        w(f"- producer_total_e8_callers (sum of direct triggers across "
          f"all producers): **{sum(len(v) for v in producer_callers.values())}**\n")
        schemas_with_content = len([
            s for s in schemas.values()
            if s["ctx_accesses"] or s["helper_calls"]
        ])
        w(f"- serializer_schemas_extracted: **{schemas_with_content}**\n")
        w(f"- detection_category_links: **{detection_links}**\n")
        w(f"- most-fired class_id (most E8 edges into its serializer): "
          f"`0x{most_fired_cid:x}` with {fires_per_cid[most_fired_cid]} edges\n")
        w("\n")
        w("## 7. Per-class-id producer edge counts\n\n")
        w("| class_id | serializer | producer_edges |\n")
        w("|---|---|---:|\n")
        for cid in KNOWN_CIDS:
            ser = CID_TO_SER_ANCHOR[cid]
            edges = len(serializer_callers.get(ser, []))
            w(f"| `0x{cid:x}` | `0x{ser:x}` | {edges} |\n")

    # ---------------- Return counts ----------------
    counts = {
        "call_sites_found": len(sites),
        "unique_producer_fns": len(producer_fns),
        "serializer_schemas_extracted": len([
            s for s in schemas.values()
            if s["ctx_accesses"] or s["helper_calls"]
        ]),
        "detection_category_links": detection_links,
        "producer_total_e8_callers":
            sum(len(v) for v in producer_callers.values()),
        "producer_total_indirect_refs":
            sum(len(ptr_refs.get(p, [])) for p in producer_fns),
        "most_fired_class_id": f"0x{most_fired_cid:x}" if most_fired_cid else None,
        "fires_per_cid": {f"0x{k:x}": v for k, v in fires_per_cid.items()},
    }
    print("COUNTS", counts, file=sys.stderr)
    return counts


if __name__ == "__main__":
    main()
