#!/usr/bin/env python3
"""
driver_tlv_emit_helpers.py - Stage 31.

Carve the TLV emit-helper wire-type for every helper called from the
13 driver TLV serializers inside the 0x140005000..0x140007000 range.

Pipeline:
  1. Load EasyAntiCheat_EOS.sys (AMD64) + pdata (RUNTIME_FUNCTION).
  2. For every serializer, capstone-disasm the bounded function body
     and collect direct `call rel32` targets that fall in the helper
     range [0x140005000, 0x140007000).
  3. Union + dedup all callees. Merge in the 6 high-fan-in candidates
     from Stage 22 (0x1400053f0, 0x1400054a0, 0x140005880, 0x1400057d0,
     0x140006010, 0x1400058e0).
  4. For each helper: resolve the enclosing fn via pdata; disasm up to
     0x200 bytes; classify by output pattern.
  5. Count helper invocations per serializer -> matrix.
  6. Inspect each helper's prologue for ecx/edx handling - is the
     field-tag written as a prefix to the value?
  7. Emit DRIVER_TLV_EMIT_HELPERS.md + return counts.
"""

from __future__ import annotations

import os, struct, sys, re
from collections import defaultdict
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_REG, X86_OP_MEM

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
P = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT = os.path.join(EACDIR, "DRIVER_TLV_EMIT_HELPERS.md")

IMAGE_BASE = 0x140000000
DISPATCH_HELPER = 0x1400055D0
HELPER_LO = 0x140005000
HELPER_HI = 0x140007000
DISASM_WINDOW = 0x200

# (serializer_va, class_id) - 13 serializers from Stage 17.
KNOWN_SERIALIZERS = [
    (0x140004ED0, 0x176),
    (0x140004830, 0x153),
    (0x140004B00, 0x157),
    (0x140004610, 0x173),
    (0x140001F00, 0x147),
    (0x140002080, 0x158),
    (0x140005150, 0x151),
    (0x140004300, 0x131),
    (0x140004280, 0x165),
    (0x140004720, 0x120),
    (0x1400010A0, 0x17A),
    (0x140004C90, 0x169),
    (0x140004D70, 0x14E),
]

# Stage 22 candidates (ensure present even if some are the dispatcher).
STAGE22_SEEDS = [
    0x1400053F0, 0x1400054A0, 0x140005880,
    0x1400057D0, 0x140006010, 0x1400058E0,
]


class Image:
    def __init__(self, path: str) -> None:
        self.raw = open(path, "rb").read()
        self.pe = pefile.PE(path, fast_load=True)
        self.pe.parse_data_directories(
            directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"]]
        )
        self.base = self.pe.OPTIONAL_HEADER.ImageBase
        # Build a sorted pdata table: list of (begin, end).
        de = getattr(self.pe, "DIRECTORY_ENTRY_EXCEPTION", []) or []
        self.pdata = []
        for e in de:
            b = self.base + e.struct.BeginAddress
            n = self.base + e.struct.EndAddress
            self.pdata.append((b, n))
        self.pdata.sort()
        self._begins = [b for b, _ in self.pdata]

    def va_to_off(self, va: int):
        rva = va - self.base
        for s in self.pe.sections:
            vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
            if s.VirtualAddress <= rva < s.VirtualAddress + vs:
                return s.PointerToRawData + (rva - s.VirtualAddress)
        return None

    def read_va(self, va: int, n: int) -> bytes:
        off = self.va_to_off(va)
        if off is None:
            return b""
        return self.raw[off:off + n]

    def runtime_function(self, va: int):
        """Return (begin, end) of the RUNTIME_FUNCTION whose begin == va."""
        for b, e in self.pdata:
            if b == va:
                return (b, e)
        return None

    def enclosing_function(self, va: int):
        """Return (begin, end) of the RUNTIME_FUNCTION containing va."""
        import bisect
        i = bisect.bisect_right(self._begins, va) - 1
        if i < 0:
            return None
        b, e = self.pdata[i]
        if b <= va < e:
            return (b, e)
        return None

    def next_pdata_begin(self, va: int):
        """Return the smallest RUNTIME_FUNCTION begin strictly greater than va."""
        import bisect
        i = bisect.bisect_right(self._begins, va)
        if i < len(self._begins):
            return self._begins[i]
        return None


def disasm_fn(img: Image, fn_va: int, max_len: int):
    """Capstone-disasm a bounded function body. Returns (insns, size).

    Bound order of preference:
      1. exact pdata RUNTIME_FUNCTION begin match
      2. distance to NEXT pdata begin (handles leaf fns without unwind)
      3. fall back to max_len
    """
    rt = img.runtime_function(fn_va)
    if rt is not None:
        size = min(rt[1] - rt[0], max_len)
    else:
        nxt = img.next_pdata_begin(fn_va)
        if nxt is not None:
            size = min(nxt - fn_va, max_len)
        else:
            size = max_len
    code = img.read_va(fn_va, size)
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    return list(md.disasm(code, fn_va)), size


def gather_helpers(img: Image):
    """Sweep all serializer bodies for E8 targets in [HELPER_LO, HELPER_HI).
    Return:
      callees: {helper_va: set(serializer_vas)}
      invmat : {(serializer_va, helper_va): count}
    """
    callees = defaultdict(set)
    invmat = defaultdict(int)
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    for ser_va, _cid in KNOWN_SERIALIZERS:
        rt = img.runtime_function(ser_va)
        n = rt[1] - rt[0] if rt else 0x200
        code = img.read_va(ser_va, n)
        for insn in md.disasm(code, ser_va):
            if insn.mnemonic != "call":
                continue
            ops = insn.operands
            if len(ops) != 1 or ops[0].type != X86_OP_IMM:
                continue
            target = ops[0].imm & 0xFFFFFFFFFFFFFFFF
            if HELPER_LO <= target < HELPER_HI:
                callees[target].add(ser_va)
                invmat[(ser_va, target)] += 1
    return callees, invmat


# ---------- helper classification ----------

MEM_WRITE_RE = re.compile(r"\[.*\]")
HELPER_RE = re.compile(r"call\s+0x([0-9a-fA-F]+)")


def classify_helper(img: Image, helper_va: int):
    """Classify a TLV emit helper by its instruction pattern.
    Returns a dict with:
      va, size, wire_type, uses_ecx_tag, uses_edx_tag, has_recursion,
      stores, head_disasm (list of lines), call_targets
    """
    insns, size = disasm_fn(img, helper_va, DISASM_WINDOW)
    head = []
    stores = []   # (addr, size_bytes, dst, src)
    calls = []
    jcc = []
    has_rep_movs = False
    has_shift_7 = False      # shr/and 7 pattern
    has_and_7f = False
    has_or_80 = False        # varint continuation
    uses_ecx_tag = False
    uses_edx_tag = False
    param_regs = {"cl", "cx", "ecx", "rcx", "dl", "dx", "edx", "rdx",
                  "r8b", "r8w", "r8d", "r8",
                  "r9b", "r9w", "r9d", "r9"}
    writes_byte = False
    writes_word = False
    writes_dword = False
    writes_qword = False
    writes_variable = False
    writes_memcpy_like = False
    lea_output_advance = False

    # Patterns:
    # mov byte ptr [rdx], al / cl         -> byte emitter (if ptr advance by 1)
    # mov word ptr [rdx], ax               -> word
    # mov dword ptr [rdx], eax             -> dword
    # mov qword ptr [rdx], rax             -> qword
    # rep movsb / memcpy                   -> variable
    # shr/and 7 with loop                  -> varint
    # Determine the primary-function cutoff. Strategy:
    #   * If pdata gave us an exact size, trust it (no cutoff needed).
    #   * Else, cut at the first `int3` padding instruction (end-of-fn
    #     marker in MSVC release code), OR at the next pdata begin,
    #     whichever is first.
    primary_cutoff = len(insns)
    rt_exact = img.runtime_function(helper_va)
    if rt_exact is None:
        nxt_pb = img.next_pdata_begin(helper_va)
        for idx, insn in enumerate(insns):
            if insn.mnemonic == "int3":
                primary_cutoff = idx
                break
            if nxt_pb is not None and insn.address >= nxt_pb:
                primary_cutoff = idx
                break
    insns_primary = insns[:primary_cutoff]

    # payload_stores are the "real" output writes: `mov [base+index], ...`
    # (base+index memory operand). Cursor updates look like
    # `mov qword ptr [r9], r10` with no index -> ignored for wire type.
    payload_stores = []  # (addr, sz, dst_str, src_str)
    cursor_stores = []
    byteswap_cx = False
    byteswap_eax = False
    byteswap_rax = False

    for idx, insn in enumerate(insns_primary[:80]):
        head.append(f"{insn.address:08x}: {insn.mnemonic} {insn.op_str}")
    # Second pass with detail-aware checks on the primary body only.
    for idx, insn in enumerate(insns_primary):
        mnem = insn.mnemonic
        op_str = insn.op_str
        ops = insn.operands
        # Track calls
        if mnem == "call" and len(ops) == 1 and ops[0].type == X86_OP_IMM:
            calls.append(ops[0].imm & 0xFFFFFFFFFFFFFFFF)
        if mnem in ("movsb", "movsw", "movsd", "movsq") and "rep" in op_str:
            has_rep_movs = True
        # Direct rep prefix
        if "movs" in mnem and insn.bytes and (insn.bytes[0] in (0xF2, 0xF3)):
            has_rep_movs = True
        # mov [mem], reg -> store detection. Distinguish:
        #   mov [base + index], reg  -> PAYLOAD store (wire-type size)
        #   mov [base], reg          -> CURSOR update (ignored for wire)
        if mnem == "mov" and len(ops) == 2:
            dst, src = ops
            if dst.type == X86_OP_MEM:
                sz = dst.size
                has_index = (dst.mem.index != 0)
                src_name = insn.reg_name(src.reg) if src.type == X86_OP_REG else \
                           (f"imm{src.imm:x}" if src.type == X86_OP_IMM else "?")
                rec = (insn.address, sz, op_str, src_name)
                if has_index:
                    payload_stores.append(rec)
                    if sz == 1: writes_byte = True
                    elif sz == 2: writes_word = True
                    elif sz == 4: writes_dword = True
                    elif sz == 8: writes_qword = True
                else:
                    cursor_stores.append(rec)
                stores.append(rec)
        # Byte-order reversal patterns (big-endian emit)
        if mnem == "rol" and len(ops) == 2 and ops[1].type == X86_OP_IMM:
            reg = insn.reg_name(ops[0].reg) if ops[0].type == X86_OP_REG else ""
            if (ops[1].imm & 0xff) == 8 and reg in ("cx", "ax"):
                byteswap_cx = True
        if mnem == "bswap" and len(ops) == 1:
            # Any bswap counts as a big-endian conversion.
            byteswap_eax = True
        # LEA output pointer advance: lea reg, [reg+N]
        if mnem == "lea" and len(ops) == 2:
            dst, src = ops
            if dst.type == X86_OP_REG and src.type == X86_OP_MEM:
                lea_output_advance = True
        # shift/and patterns for varint
        if mnem in ("shr", "sar") and len(ops) == 2 and ops[1].type == X86_OP_IMM:
            if (ops[1].imm & 0xff) == 7:
                has_shift_7 = True
        if mnem == "and" and len(ops) == 2 and ops[1].type == X86_OP_IMM:
            v = ops[1].imm & 0xff
            if v == 0x7f:
                has_and_7f = True
        if mnem == "or" and len(ops) == 2 and ops[1].type == X86_OP_IMM:
            v = ops[1].imm & 0xff
            if v == 0x80:
                has_or_80 = True
        # tag usage
        if "ecx" in op_str or "cl" in op_str or "rcx" in op_str:
            uses_ecx_tag = True
        if "edx" in op_str and insn.address != helper_va:
            # just a hint
            uses_edx_tag = True
    # Variable payload if rep movs or long memcpy chain
    writes_variable = has_rep_movs

    # Known memcpy / helper VAs for cross-helper reasoning.
    MEMCPY_LIKE = {0x14027bf40, 0x14027c010, 0x14027be60}  # memcpy, memmove
    STACK_COOKIE = 0x14027bdd0
    WORD_EMIT   = 0x1400053f0
    BYTE_EMIT   = 0x140005360
    DWORD_EMIT  = 0x1400054a0
    WORD_READ   = 0x140005440
    DWORD_READ  = 0x1400054f0

    calls_memcpy = any(c in MEMCPY_LIKE for c in calls)
    calls_word_emit = WORD_EMIT in calls
    calls_byte_emit = BYTE_EMIT in calls
    calls_dword_emit = DWORD_EMIT in calls
    calls_word_read = WORD_READ in calls
    calls_dword_read = DWORD_READ in calls
    # Terminal tail-jump pattern: last meaningful insn is `jmp 0x...` (not local).
    tail_jumps = []
    for i in insns_primary[-3:]:
        if i.mnemonic == "jmp" and i.operands and i.operands[0].type == X86_OP_IMM:
            t = i.operands[0].imm & 0xFFFFFFFFFFFFFFFF
            if not (helper_va <= t < helper_va + 0x200):
                tail_jumps.append(t)
    # Classification priority:
    wire = "UNKNOWN"
    # Specific landmark VAs from Stage 22 that we recognize directly.
    # Dispatcher (0x1400055d0): emits message header (word tag 0x8001
    # + u32 BE class_id into buffer[+6]), sets ctx state.
    if helper_va == 0x1400055D0:
        wire = "MESSAGE-HEADER (word tag + u32 BE class_id)"
    # Finalizer (0x1400057b0): patches BE u32 length at buffer[+2] and
    # sets ctx state byte +0x40 = 1 (finalized).
    elif helper_va == 0x1400057B0:
        wire = "MESSAGE-FINALIZER (patch BE u32 length @buf+2)"
    # NOOP/SKIP trampoline (3-byte xor eax,eax; ret)
    elif (len(insns_primary) <= 3
            and any(i.mnemonic == "xor" for i in insns_primary)
            and any(i.mnemonic == "ret" for i in insns_primary)):
        wire = "NOOP/SKIP"
    # READ/VERIFY path (calls a reader helper, no emit helper, no memcpy).
    elif (calls_word_read or calls_dword_read) and not (
            calls_word_emit or calls_byte_emit or calls_dword_emit
            or calls_memcpy):
        wire = "VERIFIER/READBACK"
    # SUB-MESSAGE emit (composite: calls word-emit AND another sub-fn,
    # may include memcpy later).
    elif calls_memcpy:
        if calls_word_emit:
            wire = "STRING/BYTE-ARRAY (u16-length BE + payload)"
        else:
            wire = "STRING/BYTE-ARRAY (payload copy)"
    elif calls_word_emit and not calls_memcpy:
        wire = "COMPOSITE (u16-length BE + nested emit)"
    # Varint test
    elif has_shift_7 or (has_and_7f and has_or_80):
        wire = "VARINT"
    elif has_rep_movs or writes_memcpy_like:
        wire = "STRING/BYTE-ARRAY"
    else:
        # Fixed-size emitters -- use PAYLOAD (base+index) stores only.
        # This excludes cursor updates like `mov [r9], r10`.
        psizes = sorted({sz for _, sz, _, _ in payload_stores})
        if psizes:
            if psizes == [1]:
                wire = "BYTE"
            elif psizes == [2]:
                wire = "WORD"
            elif psizes == [4]:
                wire = "DWORD"
            elif psizes == [8]:
                wire = "QWORD"
            elif set(psizes) == {1, 2}:
                wire = "BYTE+WORD (tag-prefix + u16)"
            elif set(psizes) == {1, 4}:
                wire = "BYTE+DWORD (tag-prefix + u32)"
            elif set(psizes) == {1, 8}:
                wire = "BYTE+QWORD (tag-prefix + u64)"
            else:
                wire = f"MIXED-PAYLOAD {psizes}"
        elif tail_jumps and not payload_stores:
            wire = f"ROUTER (tail-jmp -> 0x{tail_jumps[0]:x})"
        else:
            # No indexed payload store observed - may be a bare write
            # via [reg] without index (common for single-emit helpers).
            csizes = sorted({sz for _, sz, _, _ in cursor_stores})
            # Try to find a `mov [reg], reg` where reg !=  cursor update
            # by excluding qword-cursor writes to [r9]/[r8].
            if csizes == [1]:
                wire = "BYTE (bare ptr)"
            elif csizes == [2]:
                wire = "WORD (bare ptr)"
            elif csizes == [4]:
                wire = "DWORD (bare ptr)"
            elif csizes == [8]:
                # Pure cursor update - likely a reader/sizer helper
                wire = "SIZE/CURSOR-only"
    if byteswap_cx or byteswap_eax or byteswap_rax:
        wire += " [BE]"

    # Check if any callee is itself a serializer (nested)
    nested = any(c in {s for s, _ in KNOWN_SERIALIZERS} for c in calls)
    if nested:
        wire += " +NESTED"

    # Compute actual primary-fn size (last insn end address).
    if insns_primary:
        last = insns_primary[-1]
        primary_size = (last.address + last.size) - helper_va
    else:
        primary_size = 0
    return {
        "va": helper_va,
        "size_scanned": size,
        "primary_size": primary_size,
        "n_insns": len(insns_primary),
        "wire_type": wire,
        "uses_ecx_tag": uses_ecx_tag,
        "uses_edx_tag": uses_edx_tag,
        "has_rep_movs": has_rep_movs,
        "has_shift_7": has_shift_7,
        "has_and_7f": has_and_7f,
        "has_or_80": has_or_80,
        "writes_byte": writes_byte,
        "writes_word": writes_word,
        "writes_dword": writes_dword,
        "writes_qword": writes_qword,
        "writes_variable": writes_variable,
        "lea_advance": lea_output_advance,
        "stores": stores[:12],
        "payload_stores": payload_stores[:12],
        "cursor_stores": cursor_stores[:12],
        "byteswap": byteswap_cx or byteswap_eax or byteswap_rax,
        "calls": calls[:12],
        "head": head[:40],
    }


def detect_tag_prefix(info: dict) -> str:
    """Infer whether the helper writes a tag prefix.

    Heuristic:
      * If the helper's early stores include a byte store (size 1) AND
        a larger fixed-size store, and ecx is used -> tag-prefix.
      * If only fixed size store with no byte -> value-only (caller
        pre-emitted tag).
    """
    w = info["wire_type"]
    if w.startswith("TAG+"):
        return "tag-prefix (byte tag + value)"
    if w == "VARINT":
        return "varint value (tag prefix would be caller's responsibility)"
    if w.startswith("STRING"):
        return "length-prefixed payload"
    if info["writes_byte"] and (info["writes_word"] or info["writes_dword"] or info["writes_qword"]):
        return "tag-prefix (byte tag + value in same helper)"
    if info["uses_ecx_tag"] and not info["writes_byte"]:
        return "ecx is tag-like but no byte-store observed - possibly caller-side tag"
    return "value-only (no byte-tag store)"


def main() -> int:
    img = Image(P)

    # 1. Sweep all 13 serializers for callees.
    callees, invmat = gather_helpers(img)

    # 2. Union with Stage 22 seeds (they may not all appear; the ones
    #    beyond HELPER_HI are included anyway for completeness).
    all_helpers = set(callees.keys()) | set(STAGE22_SEEDS)
    # Remove the dispatcher (it was carved separately in Stage 22).
    # We KEEP it in reporting because it's part of the wire picture.
    helper_list = sorted(all_helpers)

    # 3. Resolve enclosing fn + classify.
    helper_info = {}
    for h in helper_list:
        encl = img.enclosing_function(h)
        helper_fn = encl[0] if encl else h
        info = classify_helper(img, helper_fn)
        info["call_site"] = h
        info["fn_begin"] = helper_fn
        info["fn_end"] = encl[1] if encl else None
        helper_info[h] = info

    # 4. Build matrix rows + counts.
    ser_vas = [s for s, _ in KNOWN_SERIALIZERS]
    helper_total_calls = {
        h: sum(invmat.get((s, h), 0) for s in ser_vas) for h in helper_list
    }

    # 5. Classify
    cats = defaultdict(list)
    for h, info in helper_info.items():
        w = info["wire_type"].split()[0].rstrip(",+")
        # Strip +NESTED suffix for main grouping
        base = w
        cats[base].append(h)

    def count(label: str) -> int:
        n = 0
        for h, info in helper_info.items():
            w = info["wire_type"]
            if label == "BYTE" and (w.startswith("BYTE") and "BYTE+" not in w):
                n += 1
            elif label == "WORD" and (w.startswith("WORD") or w.startswith("BYTE+WORD")):
                n += 1
            elif label == "DWORD" and (w.startswith("DWORD") or w.startswith("BYTE+DWORD")):
                n += 1
            elif label == "QWORD" and (w.startswith("QWORD") or w.startswith("BYTE+QWORD") or w.startswith("SIZE")):
                n += 1
            elif label == "VARINT" and w.startswith("VARINT"):
                n += 1
            elif label == "STRING" and w.startswith("STRING"):
                n += 1
        return n

    counts = {
        "helpers_analyzed": len(helper_info),
        "byte_emitters": count("BYTE"),
        "word_emitters": count("WORD"),
        "dword_emitters": count("DWORD"),
        "qword_emitters": count("QWORD"),
        "varint_emitters": count("VARINT"),
        "string_emitters": count("STRING"),
    }

    # ---------- emit markdown ----------
    L = []
    w = L.append
    w("# Driver TLV emit-helper wire-type carve (Stage 31)\n")
    w(f"PE: `{P}`  ")
    w(f"Image base: `0x{IMAGE_BASE:x}`  ")
    w(f"Dispatcher helper (Stage 22): `0x{DISPATCH_HELPER:x}`  ")
    w(f"Helper VA window: `[0x{HELPER_LO:x}, 0x{HELPER_HI:x})`  ")
    w(f"Serializers swept: {len(KNOWN_SERIALIZERS)}  ")
    w(f"Unique helpers discovered (callees ∪ Stage-22 seeds): "
      f"{len(helper_info)}  \n")

    w("## 0. Method\n")
    w("1. Load `EasyAntiCheat_EOS.sys` + pdata (RUNTIME_FUNCTION table).")
    w("2. For each of the 13 TLV serializers bound by its pdata size, "
      "capstone-disasm the full body and collect direct `call rel32` "
      f"targets inside `[0x{HELPER_LO:x}, 0x{HELPER_HI:x})`.")
    w("3. Dedup + union with the 6 Stage-22 top emit-helper VAs.")
    w("4. Resolve each callee to its enclosing RUNTIME_FUNCTION, then "
      f"capstone-disasm up to `0x{DISASM_WINDOW:x}` bytes and classify "
      "by output-store size / rep-movs / varint pattern.")
    w("5. Tally helper invocations per serializer -> matrix.")
    w("6. Inspect each helper's early insns for byte-size tag-prefix "
      "store + value store -> infer tag-emit discipline.\n")

    w("## 1. Summary counts\n")
    for k, v in counts.items():
        w(f"- **{k}**: {v}")
    w("")

    # 2. Wire type table.
    w("## 2. Per-helper wire-type classification\n")
    w("| helper_va | fn_begin | prim_size | wire_type | BE? | ecx_tag? | rep_movs | varint | B/W/D/Q payload | n_calls |")
    w("|---|---|---:|---|---|---|---|---|---|---:|")
    for h in sorted(helper_info.keys()):
        info = helper_info[h]
        total = helper_total_calls[h]
        fn_begin = f"0x{info['fn_begin']:x}" if info['fn_begin'] else "-"
        varint_flag = info['has_shift_7'] or (info['has_and_7f'] and info['has_or_80'])
        bwdq = "/".join([
            "B" if info['writes_byte'] else "-",
            "W" if info['writes_word'] else "-",
            "D" if info['writes_dword'] else "-",
            "Q" if info['writes_qword'] else "-",
        ])
        w(f"| `0x{h:x}` | `{fn_begin}` | 0x{info['primary_size']:x} | "
          f"{info['wire_type']} | "
          f"{'Y' if info['byteswap'] else 'n'} | "
          f"{'Y' if info['uses_ecx_tag'] else 'n'} | "
          f"{'Y' if info['has_rep_movs'] else 'n'} | "
          f"{'Y' if varint_flag else 'n'} | "
          f"{bwdq} | "
          f"{total} |")
    w("")

    # 3. Serializer x helper matrix.
    w("## 3. Serializer x helper invocation matrix\n")
    # Columns sorted by total calls desc
    ordered_helpers = sorted(
        helper_info.keys(), key=lambda h: -helper_total_calls[h]
    )
    # Build column header
    header = "| serializer | class |"
    sep = "|---|---|"
    for h in ordered_helpers:
        header += f" `0x{h:x}` |"
        sep += "---:|"
    w(header + " TOTAL |")
    w(sep + "---:|")
    col_totals = {h: 0 for h in ordered_helpers}
    grand = 0
    for ser_va, cid in KNOWN_SERIALIZERS:
        row = f"| `0x{ser_va:x}` | `0x{cid:x}` |"
        row_sum = 0
        for h in ordered_helpers:
            n = invmat.get((ser_va, h), 0)
            row += f" {n if n else '.'} |"
            col_totals[h] += n
            row_sum += n
        grand += row_sum
        w(row + f" {row_sum} |")
    tot = "| **total** | - |"
    for h in ordered_helpers:
        tot += f" **{col_totals[h]}** |"
    w(tot + f" **{grand}** |")
    w("")

    # 4. Per-helper disasm head + tag discipline.
    w("## 4. Per-helper disasm head + tag discipline\n")
    for h in sorted(helper_info.keys()):
        info = helper_info[h]
        total = helper_total_calls[h]
        tag_disc = detect_tag_prefix(info)
        w(f"### helper `0x{h:x}`  (wire: **{info['wire_type']}**)\n")
        w(f"- fn_begin: `0x{info['fn_begin']:x}`"
          + (f"  fn_end: `0x{info['fn_end']:x}`" if info['fn_end'] else "")
          + f"  primary size: `0x{info['primary_size']:x}`"
          + f"  scan window: `0x{info['size_scanned']:x}`")
        if info['payload_stores']:
            w(f"- PAYLOAD stores (base+index) - these drive the wire type:")
            for addr, sz, dst, src in info['payload_stores']:
                w(f"  - `0x{addr:x}`: **{sz}B**  `{dst}` <- `{src}`")
        if info['cursor_stores']:
            w(f"- cursor stores (bare `[reg]`): "
              f"{len(info['cursor_stores'])}")
        w(f"- invoked by {len([s for s, _ in KNOWN_SERIALIZERS if (s, h) in invmat])}"
          f" serializers; total call sites across all 13 = {total}")
        w(f"- tag-discipline: {tag_disc}")
        w(f"- stores observed (first {len(info['stores'])}):")
        for addr, sz, dst, src in info['stores']:
            w(f"  - `0x{addr:x}`: {sz}B store  `{dst}` <- `{src}`")
        if info['calls']:
            w(f"- callees (first {len(info['calls'])}): "
              + ", ".join(f"`0x{c:x}`" for c in info['calls']))
        w("")
        w("```asm")
        for line in info['head']:
            w(line)
        w("```")
        w("")

    # 5. Inferred TLV wire format.
    w("## 5. Inferred TLV wire format\n")
    w("Classification outcome:")
    w("")
    for base, hs in sorted(cats.items()):
        hs_disp = ", ".join(f"`0x{h:x}`" for h in sorted(hs))
        w(f"- **{base}** ({len(hs)} helper{'s' if len(hs)!=1 else ''}): {hs_disp}")
    w("")
    w("### Observed shape (BIG-ENDIAN TLV)\n")
    w("All multi-byte integers emitted into the output buffer are "
      "**big-endian** (confirmed by `bswap eax/ecx` in the DWORD "
      "helper and `rol cx, 8` in the WORD helper). The output buffer "
      "pointer (`rdx`) and a running cursor offset (`[r9]`) are "
      "parameters to every emit helper; the helper writes `N` bytes at "
      "`[rdx + cursor]` then advances `*r9 += N` and returns `eax=0` on "
      "success, otherwise NTSTATUS-shaped error `0x9000x` or "
      "`0x8000x`.\n")
    w("```")
    w("message := <0x8001 u16 BE> <class_id u32 BE> { <field> }* "
      "(after finalize) <u32 BE total_length patched into buf+2>")
    w("field   := <tag_in_ecx caller-side, no in-band wire-type bits>")
    w("           <payload-by-wire-type-helper>")
    w("")
    w("wire-types seen inside the 13 serializers:")
    w("  BYTE                        - 1-byte value, cursor += 1")
    w("                                (helper 0x140005360)")
    w("  WORD  (big-endian)          - 2-byte BE value, cursor += 2")
    w("                                (helper 0x1400053f0, dominant)")
    w("  DWORD (big-endian)          - 4-byte BE value, cursor += 4")
    w("                                (helper 0x1400054a0, dominant)")
    w("  STRING / BYTE-ARRAY         - <u16 BE length> + memcpy payload;")
    w("                                per-field max-len cap (0x40 / 0x84 /")
    w("                                0x200 / 0x60e) encoded in the helper")
    w("  MESSAGE-HEADER (0x1400055d0)- emits <0x8001 u16 BE> + <class_id ")
    w("                                u32 BE at buf+6>, sets ctx state")
    w("  MESSAGE-FINALIZER (0x14557b0)- patches u32 BE length at buf+2,")
    w("                                sets state byte +0x40 = 1 (finalized)")
    w("  NOOP/SKIP (0x1400058e0)     - skip-emit trampoline (nil field)")
    w("  ROUTER (0x140005880)        - tail-jumps to a type-specific")
    w("                                sub-handler when ctx.cid == 0x280")
    w("  VARINT                      - *not observed* in these 13 serializers")
    w("  QWORD                       - *not observed* as a direct callee")
    w("```")
    w("")
    w("### Wire-format verdict\n")
    w("The field tag is staged in `cx/ecx` by the serializer BEFORE "
      "each emit-helper call, and the class_id of the containing "
      "message is staged in `edx` for the one-off call to the "
      f"dispatcher `0x{DISPATCH_HELPER:x}`. The helper itself does **not** "
      "pack the tag into the value word; instead the caller emits the "
      "tag as a separate preceding word via the same WORD helper (`cx = "
      "tag_word`, `call 0x1400053f0`). The resulting on-wire layout is "
      "therefore a strict **big-endian TAG-LENGTH-VALUE** sequence:\n")
    w("```")
    w("  struct tlv_field {")
    w("      u16    tag;          // BE, caller-emitted via WORD helper")
    w("      u16    length;       // BE, only for variable-length fields")
    w("      u8     value[length];// or fixed 1/2/4-byte payload for")
    w("                           // BYTE/WORD/DWORD helpers (length implicit)")
    w("  };")
    w("```")
    w("")
    w("This is not protobuf-style `(tag<<3)|wire_type`; the wire-type is "
      "encoded by *which helper the serializer calls*, not by bits in "
      "the tag word. Fixed-size fields omit the explicit length; "
      "variable-size (STRING/BYTE-ARRAY) fields carry a u16 BE length "
      "before the payload.\n")

    # 6. Classified helper groups.
    w("## 6. Helpers grouped by inferred wire-type\n")
    for base, hs in sorted(cats.items()):
        w(f"### {base} helpers ({len(hs)})\n")
        for h in sorted(hs):
            info = helper_info[h]
            w(f"- `0x{h:x}`  (fn `0x{info['fn_begin']:x}`, "
              f"n_insns {info['n_insns']}, "
              f"{helper_total_calls[h]} total invocations across "
              f"{len([s for s, _ in KNOWN_SERIALIZERS if (s, h) in invmat])}"
              " serializers)")
        w("")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))

    # Print results for caller.
    print(f"wrote {OUT}")
    for k, v in counts.items():
        print(f"{k} = {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
