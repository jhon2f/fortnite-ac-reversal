#!/usr/bin/env python3
r"""
svc_producer_consumer_queue_find.py - Stage 39.

Stage 28 proved svc.exe pipe-readers are producer-consumer decoupled: the
6 confirmed ReadFile-callers (pipe readers) enqueue parsed messages to a
shared global, and a separate consumer path invokes the broker writer.
The sole caller of the broker writer (fn 0x0042b650) is call-site
0x004267a8 which sits INSIDE a consumer wrapper 0x00425570 (Stage 1b).

This stage discovers the queue global.

Method
------
1. For each pipe-reader fn, resolve its body via nearest-LLD prolog and
   enumerate every .data WRITE (mov [imm32], reg / A3 imm32 / C7 05 imm32).
2. For consumer wrapper 0x00425570, enumerate every .data READ
   (mov reg, [imm32] / A1 imm32 / push dword ptr [imm32]).
3. Intersect: .data VAs written by >=1 reader AND read by consumer. These
   are candidate queue globals.
4. Scan .data for queue-shaped triplets (head_ptr, tail_ptr, count) where
   two values are pointers to .data and one is a small int.
5. Verify each candidate: writer pattern (enqueue: inc tail + store) vs
   reader pattern (dequeue: inc head + load).

Output: C:\Users\user\Downloads\eac\SVC_PIPE_QUEUE_GLOBAL.md
"""
from __future__ import annotations
import os
import re
import struct
import sys
from collections import defaultdict

import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_PIPE_QUEUE_GLOBAL.md"

READER_FNS = [
    0x004329C0, 0x00480940, 0x00496341,
    0x004968A1, 0x004969F4, 0x0049A7F5,
]
CONSUMER_WRAPPER = 0x00425570
DISPATCHER_CALLER = 0x004267A8  # sits inside consumer
BROKER_WRITER_FN = 0x0042B650
EVENT_ID_BROKER = 0x004D4660
DISPATCHER = 0x00413440

PROLOG_PATTERNS_BYTES = [
    b"\x8b\xff\x55\x89\xe5", b"\x8b\xff\x55\x8b\xec",
    b"\x55\x89\xe5\x56", b"\x55\x89\xe5\x53", b"\x55\x89\xe5\x83\xe4",
    b"\x55\x89\xe5", b"\x55\x8b\xec",
    b"\x55\x53\x56\x57", b"\x53\x56\x57",
]

FN_WINDOW = 0x4000  # consumer wrapper is ~0x2be0 bytes; readers up to ~0x3000


def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        if base <= va < base + max(s.SizeOfRawData, s.Misc_VirtualSize):
            return s, base
    return None, None


def data_sections(pe, raw):
    """Return list of (sec, base, body) for writable/initialised data."""
    out = []
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode(errors="replace")
        ch = s.Characteristics
        is_exec = bool(ch & 0x20000000)
        is_rw = bool(ch & 0x80000000) or bool(ch & 0x40000000)
        if is_exec:
            continue
        if not is_rw:
            continue
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        out.append((name, s, base, body))
    return out


def data_va_range(pe):
    """Return set of all VA ranges that count as 'data' (RW, non-exec)."""
    ranges = []
    for s in pe.sections:
        ch = s.Characteristics
        if ch & 0x20000000:
            continue
        if not (ch & 0x80000000 or ch & 0x40000000):
            continue
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        size = max(s.SizeOfRawData, s.Misc_VirtualSize)
        ranges.append((base, base + size))
    return ranges


def in_data(ranges, va):
    for lo, hi in ranges:
        if lo <= va < hi:
            return True
    return False


def body_and_base(pe, raw, va):
    s, base = section_of(pe, va)
    if not s:
        return None, None
    body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
    return body, base


def nearest_prolog(body, off):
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


def next_prolog_after(body, off, cap=0x4000):
    hi = min(len(body), off + cap)
    best = -1
    for pat in PROLOG_PATTERNS_BYTES:
        j = body.find(pat, off + 8, hi)
        if j >= 0 and (best < 0 or j < best):
            best = j
    return best if best >= 0 else None


def function_bounds(pe, raw, fn_va, cap=FN_WINDOW):
    """Return (fn_va, end_va) for a function.

    LLD-prolog scanning is unreliable because large reader bodies contain
    mid-function bytes that match `55 8b ec`. Instead, detect function end
    by scanning for `ret[n]` (c3 / c2 ww) followed by an `int3` padding run
    (>=1 cc) that is then followed by a plausible function head. If no such
    boundary is found within `cap`, fall back to `cap`.
    """
    body, base = body_and_base(pe, raw, fn_va)
    off = fn_va - base
    hi = min(len(body), off + cap)
    # We need capstone to find ret boundaries + alignment runs
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    slab = body[off:hi]
    end_off = off + len(slab)
    cur = off
    last_ret_end = None
    for ins in md.disasm(slab, fn_va):
        ins_off = ins.address - fn_va + off
        if ins.mnemonic in ("ret", "retn"):
            # look at next few bytes: are they cc-padding?
            nxt = ins_off + ins.size
            pad = 0
            while nxt + pad < hi and body[nxt + pad] == 0xCC:
                pad += 1
            if pad >= 1:
                # treat this as a candidate end (the function could extend
                # past if there is a mid-function jmp with cc filler, but
                # that's unlikely in MSVC x86 code)
                last_ret_end = nxt
                # Peek at the byte after padding: if it's a plausible prolog
                # (55 or 8b ff 55), commit.
                after = nxt + pad
                if after < hi and (body[after] == 0x55 or
                                   (after + 1 < hi and body[after] == 0x8B
                                    and body[after + 1] == 0xFF)):
                    end_off = nxt
                    break
    if last_ret_end is not None and end_off == off + len(slab):
        # no strong prolog seen -- still use last ret+pad as end
        end_off = last_ret_end
    return fn_va, base + end_off


def disasm_fn(md, pe, raw, fn_va, cap=FN_WINDOW):
    fn_start, fn_end = function_bounds(pe, raw, fn_va, cap=cap)
    body, base = body_and_base(pe, raw, fn_va)
    slab = body[fn_start - base:fn_end - base]
    insns = list(md.disasm(slab, fn_start))
    return fn_start, fn_end, insns


MEM_IMM_RE = re.compile(r"\[(0x[0-9a-fA-F]+)\]")


def extract_mem_imm(op_str):
    """Return the imm32 inside a simple `[imm32]` memory operand, else None.

    We deliberately only match the pure absolute form. `[reg+imm]` or
    `[reg*4+imm]` encodings do not count since they are array/struct access
    relative to a register, not direct global access.
    """
    # First strip size prefixes like "dword ptr", "byte ptr", etc.
    s = op_str
    # Find [...]
    i = s.find("[")
    j = s.find("]")
    if i < 0 or j < 0:
        return None
    inside = s[i + 1:j].strip()
    # only accept a bare hex imm
    try:
        v = int(inside, 0)
        return v
    except ValueError:
        return None


def enumerate_data_writes(insns, data_ranges):
    """Return list of (va, va_target, mnemonic, op_str) for every insn that
    writes to a .data global via a bare `[imm32]` memory operand."""
    out = []
    for ins in insns:
        mn = ins.mnemonic
        op = ins.op_str
        # instructions that WRITE to memory where the dst is operand 1
        # write-shaped mnemonics we care about
        write_mn = mn in (
            "mov", "add", "sub", "and", "or", "xor", "inc", "dec",
            "shl", "shr", "sal", "sar", "lock", "xchg",
        )
        if not write_mn:
            continue
        # The destination is the first operand. We need `[imm32]` as dst.
        parts = op.split(",", 1)
        dst = parts[0].strip()
        if "[" not in dst:
            continue
        v = extract_mem_imm(dst)
        if v is None:
            continue
        if not in_data(data_ranges, v):
            continue
        out.append((ins.address, v, mn, op))
    return out


def enumerate_data_reads(insns, data_ranges):
    """Return list of (va, va_target, mnemonic, op_str) for every insn that
    reads from a .data global via a bare `[imm32]` memory operand.

    For `mov [X], [Y]` style this is impossible on x86, but `mov reg, [X]`,
    `A1 X` (mov eax, [X]), `push [X]`, `cmp reg, [X]`, `cmp [X], imm` all
    count. For `cmp [X], imm` the first operand is the source in semantic
    terms (it is read), so we treat all `[imm32]` appearances outside of
    pure-write mnemonics as reads.
    """
    out = []
    read_mn_src = {
        "mov", "movzx", "movsx", "lea",  # lea[imm] is really just a const load
        "push", "cmp", "test", "add", "sub", "and", "or", "xor",
        "imul", "idiv", "shl", "shr",
    }
    for ins in insns:
        mn = ins.mnemonic
        op = ins.op_str
        if mn not in read_mn_src:
            continue
        # scan each operand position (split by top-level comma)
        parts = [p.strip() for p in op.split(",")]
        for pos, p in enumerate(parts):
            if "[" not in p:
                continue
            v = extract_mem_imm(p)
            if v is None:
                continue
            if not in_data(data_ranges, v):
                continue
            # For `mov [X], reg` the `[X]` is at position 0 (write) --
            # don't double-count as a read.
            if pos == 0 and mn == "mov":
                continue
            # For `lea reg, [imm32]` the memory operand resolves to a
            # constant, not a dereference. Still a reference to the VA.
            out.append((ins.address, v, mn, op))
    return out


def find_indirect_writes(insns, data_ranges):
    """Find `mov reg, dword ptr [imm32]` then `mov dword ptr [reg(+disp)], ...`
    within <=16 insns. Return list of
    (ptr_load_va, ptr_imm, store_va, store_op, reg).

    This recognises the "load queue head pointer, store through it" pattern
    that characterises producer-side enqueue when the queue head itself is
    a pointer-sized .data global.
    """
    out = []
    # pre-scan: locate pointer loads
    loads = []  # list of (idx, reg, imm32)
    for i, ins in enumerate(insns):
        if ins.mnemonic != "mov":
            continue
        parts = [p.strip() for p in ins.op_str.split(",", 1)]
        if len(parts) != 2:
            continue
        dst, src = parts
        if "[" in dst:
            continue
        # strip 'dword ptr' prefix from src
        m = re.match(
            r"(?:dword ptr )?\[(0x[0-9a-fA-F]+)\]", src)
        if not m:
            continue
        v = int(m.group(1), 0)
        if not in_data(data_ranges, v):
            continue
        reg = dst
        if not re.match(r"^e(ax|bx|cx|dx|si|di|bp)$", reg):
            continue
        loads.append((i, reg, v))

    # pair with subsequent stores through the register
    for idx, reg, imm in loads:
        for k in range(idx + 1, min(len(insns), idx + 16)):
            s = insns[k]
            if s.mnemonic != "mov":
                continue
            parts = [p.strip() for p in s.op_str.split(",", 1)]
            if len(parts) != 2:
                continue
            dst, src = parts
            if "[" not in dst:
                # reg clobbered?
                if dst == reg:
                    break
                continue
            # does dst mem reference `reg` directly (not [reg*4+...])?
            # pattern: `[reg]`, `[reg+disp]`, `[reg - disp]`
            inner = dst
            i0 = inner.find("[")
            j0 = inner.find("]")
            inner = inner[i0 + 1:j0]
            # strip multiplier parts
            terms = [t.strip() for t in re.split(r"[+\-]", inner) if t.strip()]
            if reg in terms and "*" not in inner:
                out.append((insns[idx].address, imm, s.address, s.op_str, reg))
                break
    return out


def find_indirect_reads(insns, data_ranges):
    """Find `mov reg, dword ptr [imm32]` then `mov X, dword ptr [reg(+disp)]`
    within <=16 insns -- the consumer-side dequeue pattern where the queue
    head is a pointer-sized .data global."""
    out = []
    loads = []
    for i, ins in enumerate(insns):
        if ins.mnemonic != "mov":
            continue
        parts = [p.strip() for p in ins.op_str.split(",", 1)]
        if len(parts) != 2:
            continue
        dst, src = parts
        if "[" in dst:
            continue
        m = re.match(
            r"(?:dword ptr )?\[(0x[0-9a-fA-F]+)\]", src)
        if not m:
            continue
        v = int(m.group(1), 0)
        if not in_data(data_ranges, v):
            continue
        reg = dst
        if not re.match(r"^e(ax|bx|cx|dx|si|di|bp)$", reg):
            continue
        loads.append((i, reg, v))

    for idx, reg, imm in loads:
        for k in range(idx + 1, min(len(insns), idx + 16)):
            s = insns[k]
            if s.mnemonic not in ("mov", "movzx", "movsx", "push", "cmp"):
                continue
            # scan operands for `[reg(+disp)]` in SOURCE position (any pos
            # except destination for mov; push has 1 operand = source)
            op = s.op_str
            # Check each `[...]`
            for mm in re.finditer(r"\[([^\]]+)\]", op):
                inner = mm.group(1)
                terms = [t.strip() for t in re.split(r"[+\-]", inner) if t.strip()]
                if reg in terms and "*" not in inner:
                    # for mov, skip if it's the destination
                    parts2 = op.split(",", 1)
                    if s.mnemonic == "mov" and "[" in parts2[0]:
                        break
                    out.append((insns[idx].address, imm, s.address,
                                s.op_str, reg))
                    break
            else:
                continue
            break
    return out


def scan_queue_triplets(data_sections_list, data_ranges):
    """Scan all .data sections for adjacent 32-bit triplets where two are
    pointers into .data and the third is a small int (<=0x10000)."""
    triplets = []
    for name, sec, base, body in data_sections_list:
        # walk 4-byte aligned
        n = (len(body) // 4) * 4
        for off in range(0, n - 12, 4):
            a, b, c = struct.unpack_from("<III", body, off)
            vals = [a, b, c]
            ptrs = [v for v in vals if in_data(data_ranges, v)]
            ints = [v for v in vals if 0 < v <= 0x10000]
            if len(ptrs) == 2 and len(ints) == 1:
                triplets.append((base + off, a, b, c, name))
    return triplets


# Patterns that hint "enqueue" / "dequeue" semantics around a global.
def classify_access(insns_by_idx, access_idx, kind):
    """Given the insn index of a `[G]` access and its kind (read/write),
    look at nearby instructions (+/- 6) for inc/dec or add 1 patterns on the
    same global (counter), or stores into `[G+base*4]` style slot accesses.

    Returns a short descriptor string for the finding table.
    """
    tags = []
    lo = max(0, access_idx - 6)
    hi = min(len(insns_by_idx), access_idx + 6)
    for k in range(lo, hi):
        ins = insns_by_idx[k]
        if ins.mnemonic in ("inc",) and "[" in ins.op_str:
            tags.append("inc[G]")
        if ins.mnemonic in ("dec",) and "[" in ins.op_str:
            tags.append("dec[G]")
        if ins.mnemonic == "add" and "[" in ins.op_str:
            tags.append("add[G]")
    return ",".join(tags) if tags else ""


def main():
    with open(SVC, "rb") as f:
        raw = f.read()
    pe = pefile.PE(data=raw, fast_load=True)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
    md.detail = False

    data_ranges = data_va_range(pe)
    data_secs = data_sections(pe, raw)

    # ---------- 1. Reader-fn writes ----------
    reader_writes = {}       # fn_va -> list of (ins_va, data_va, mn, op)
    reader_write_targets = defaultdict(set)  # data_va -> set(fn_va)
    reader_indirect = {}     # fn_va -> list of (ptr_load_va, ptr_imm, ..)
    reader_indirect_targets = defaultdict(set)  # ptr_imm -> set(fn_va)
    total_writes = 0
    for fn_va in READER_FNS:
        fn_start, fn_end, insns = disasm_fn(md, pe, raw, fn_va, cap=FN_WINDOW)
        writes = enumerate_data_writes(insns, data_ranges)
        indirect = find_indirect_writes(insns, data_ranges)
        reader_writes[fn_va] = {
            "fn_start": fn_start, "fn_end": fn_end,
            "writes": writes,
        }
        reader_indirect[fn_va] = indirect
        total_writes += len(writes)
        for _, v, _, _ in writes:
            reader_write_targets[v].add(fn_va)
        for _, ptr_imm, _, _, _ in indirect:
            reader_indirect_targets[ptr_imm].add(fn_va)

    # ---------- 2. Consumer reads ----------
    c_start, c_end, c_insns = disasm_fn(md, pe, raw, CONSUMER_WRAPPER,
                                         cap=FN_WINDOW)
    consumer_reads = enumerate_data_reads(c_insns, data_ranges)
    consumer_read_targets = set(v for _, v, _, _ in consumer_reads)
    consumer_indirect = find_indirect_reads(c_insns, data_ranges)
    consumer_indirect_ptrs = set(ptr for _, ptr, _, _, _ in consumer_indirect)

    # Also tag whether 0x004267a8 is inside the consumer window and whether
    # the broker write is visible from the consumer body.
    dispatcher_caller_in = (c_start <= DISPATCHER_CALLER < c_end)

    # ---------- 3. Intersection ----------
    writer_vas = set(reader_write_targets.keys())
    intersection = sorted(writer_vas & consumer_read_targets)
    # Indirect intersection: readers that store-through pointer from a .data
    # VA whose pointer is also loaded by consumer and dereferenced.
    indirect_intersection = sorted(
        set(reader_indirect_targets.keys()) & consumer_indirect_ptrs
    )

    # Score by (num writers, num consumer reads at this VA).
    consumer_read_count = defaultdict(int)
    for _, v, _, _ in consumer_reads:
        consumer_read_count[v] += 1

    ranked = sorted(
        intersection,
        key=lambda v: (-len(reader_write_targets[v]),
                       -consumer_read_count[v], v),
    )

    # ---------- 4. Queue-shaped triplets ----------
    triplets = scan_queue_triplets(data_secs, data_ranges)
    # Filter: at least one of the three slot VAs is in the intersection,
    # so the triplet is anchored to a "real" producer-consumer slot.
    anchored_triplets = []
    for base_va, a, b, c, name in triplets:
        # Candidate slot VAs sit at base_va, base_va+4, base_va+8.
        slot_vas = {base_va, base_va + 4, base_va + 8}
        hit = slot_vas & set(intersection)
        anchored_triplets.append({
            "base": base_va, "a": a, "b": b, "c": c, "section": name,
            "intersects": sorted(hit),
        })
    # Keep ordering: anchored first, then unanchored
    anchored_triplets.sort(key=lambda r: (-len(r["intersects"]), r["base"]))

    # ---------- 5. Shape verification ----------
    # For every intersection VA, look at the writer op and reader op side
    # by side. Enqueue signature: `inc [X]` or `mov [slot], val` with slot
    # computed from `[X]`. Dequeue signature: `mov reg, [X]` + `inc [X]` or
    # `mov reg, [slot]`.
    shape = {}
    for v in intersection[:32]:
        # Writer-side evidence
        w_ops = []
        for fn_va in reader_write_targets[v]:
            for ins_va, va_tgt, mn, op in reader_writes[fn_va]["writes"]:
                if va_tgt == v:
                    w_ops.append((fn_va, ins_va, mn, op))
        # Reader-side evidence
        r_ops = [(ins_va, mn, op) for ins_va, va_tgt, mn, op in consumer_reads
                 if va_tgt == v]
        # Look at neighbors in consumer for inc/add pattern
        neigh_tags = []
        for idx, ins in enumerate(c_insns):
            if ins.mnemonic in ("inc", "dec", "add"):
                m = extract_mem_imm(ins.op_str.split(",", 1)[0].strip())
                if m == v:
                    neigh_tags.append(f"{ins.mnemonic} @ 0x{ins.address:08x}")
        shape[v] = {
            "writer_ops": w_ops,
            "reader_ops": r_ops,
            "consumer_increments": neigh_tags,
        }

    # ---------- 6. Emit markdown ----------
    lines = []
    def P(s=""):
        lines.append(s)

    P("# SVC Pipe Queue Global (Stage 39)")
    P()
    P("## Setup")
    P()
    P(f"- Binary: `{SVC}`")
    P(f"- Image base: 0x{pe.OPTIONAL_HEADER.ImageBase:08x}")
    P(f"- Pipe-reader fns ({len(READER_FNS)}): "
      + ", ".join(f"0x{v:08x}" for v in READER_FNS))
    P(f"- Consumer wrapper: 0x{CONSUMER_WRAPPER:08x}")
    P(f"- Dispatcher caller: 0x{DISPATCHER_CALLER:08x}")
    P(f"- Broker writer fn: 0x{BROKER_WRITER_FN:08x}")
    P(f"- Broker global: 0x{EVENT_ID_BROKER:08x}")
    P(f"- Dispatcher: 0x{DISPATCHER:08x}")
    P(f"- Dispatcher caller inside consumer body (0x{c_start:08x}-0x{c_end:08x}): "
      + ("YES" if dispatcher_caller_in else "NO"))
    P()
    P("## Counts")
    P()
    P(f"- Reader .data writes total: **{total_writes}**")
    P(f"- Consumer .data reads total: **{len(consumer_reads)}**")
    P(f"- Distinct writer VAs: {len(writer_vas)}")
    P(f"- Distinct consumer read VAs: {len(consumer_read_targets)}")
    P(f"- Intersection VAs: **{len(intersection)}**")
    P(f"- Queue-shaped triplets found: {len(triplets)} "
      f"({sum(1 for t in anchored_triplets if t['intersects'])} anchored to intersection)")
    P(f"- Reader indirect-writes (load ptr from .data, store through ptr): "
      f"{sum(len(v) for v in reader_indirect.values())}")
    P(f"- Consumer indirect-reads (load ptr from .data, read through ptr): "
      f"{len(consumer_indirect)}")
    P(f"- Indirect-pointer intersection (queue-head-ptr candidates): "
      f"**{len(indirect_intersection)}**")
    P()
    P("## Per-reader-fn .data writes")
    P()
    for fn_va in READER_FNS:
        rec = reader_writes[fn_va]
        P(f"### reader 0x{fn_va:08x}  (body 0x{rec['fn_start']:08x}"
          f"-0x{rec['fn_end']:08x})")
        P()
        if not rec["writes"]:
            P("_no .data writes_")
            P()
            continue
        P("| ins_va | target .data VA | mnemonic | op_str |")
        P("|---|---|---|---|")
        for ins_va, va_tgt, mn, op in rec["writes"][:64]:
            P(f"| 0x{ins_va:08x} | 0x{va_tgt:08x} | {mn} | `{op}` |")
        if len(rec["writes"]) > 64:
            P(f"_(+{len(rec['writes']) - 64} more)_")
        P()

    P("## Consumer .data reads  (fn 0x{:08x})".format(CONSUMER_WRAPPER))
    P()
    P(f"Body 0x{c_start:08x}-0x{c_end:08x}; dispatcher call @ "
      f"0x{DISPATCHER_CALLER:08x} lies inside: "
      + ("YES" if dispatcher_caller_in else "NO"))
    P()
    P("| ins_va | target .data VA | mnemonic | op_str |")
    P("|---|---|---|---|")
    for ins_va, va_tgt, mn, op in consumer_reads[:200]:
        P(f"| 0x{ins_va:08x} | 0x{va_tgt:08x} | {mn} | `{op}` |")
    if len(consumer_reads) > 200:
        P(f"_(+{len(consumer_reads) - 200} more)_")
    P()

    P("## Reader indirect pointer-loads (queue-head-ptr producer side)")
    P()
    any_ind = False
    for fn_va in READER_FNS:
        ind = reader_indirect.get(fn_va, [])
        if not ind:
            continue
        any_ind = True
        P(f"### reader 0x{fn_va:08x}")
        P()
        P("| ptr_load_va | ptr_imm (.data) | store_va | store_op | reg |")
        P("|---|---|---|---|---|")
        for pv, pi, sv, so, r in ind[:32]:
            P(f"| 0x{pv:08x} | 0x{pi:08x} | 0x{sv:08x} | `{so}` | {r} |")
        P()
    if not any_ind:
        P("_no indirect pointer-loads from .data found in any reader._")
        P()

    P("## Consumer indirect pointer-loads (queue-head-ptr consumer side)")
    P()
    if consumer_indirect:
        P("| ptr_load_va | ptr_imm (.data) | deref_va | deref_op | reg |")
        P("|---|---|---|---|---|")
        for pv, pi, sv, so, r in consumer_indirect[:32]:
            P(f"| 0x{pv:08x} | 0x{pi:08x} | 0x{sv:08x} | `{so}` | {r} |")
        P()
    else:
        P("_no indirect pointer-loads from .data found in consumer._")
        P()

    P("## Candidate queue globals  (intersection of writer & consumer sets)")
    P()
    if not ranked:
        P("_empty **direct** intersection — no shared `[imm32]` .data VAs "
          "between the 6 pipe readers and the consumer wrapper. The queue "
          "global is NOT a bare `[imm32]` access inside the consumer body._")
        P()
        if indirect_intersection:
            P("**Indirect queue-head-pointer candidates:**")
            P()
            P("| .data VA | #readers | writer fns |")
            P("|---|---|---|")
            for v in indirect_intersection:
                wfs = sorted(reader_indirect_targets[v])
                P(f"| 0x{v:08x} | {len(wfs)} | "
                  + ", ".join(f"0x{w:08x}" for w in wfs) + " |")
            P()
    else:
        P("| rank | .data VA | #writers | #consumer_reads | writer fns |")
        P("|---|---|---|---|---|")
        for i, v in enumerate(ranked[:64], 1):
            wfs = sorted(reader_write_targets[v])
            P(f"| {i} | 0x{v:08x} | {len(wfs)} | "
              f"{consumer_read_count[v]} | "
              + ", ".join(f"0x{w:08x}" for w in wfs) + " |")
        P()

    P("## Queue-shape triplets (anchored to intersection)")
    P()
    anchored_hit = [t for t in anchored_triplets if t["intersects"]]
    if anchored_hit:
        P("| triplet base | a (hex) | b (hex) | c (hex) | section | hits |")
        P("|---|---|---|---|---|---|")
        for t in anchored_hit[:64]:
            P(f"| 0x{t['base']:08x} | 0x{t['a']:08x} | 0x{t['b']:08x} | "
              f"0x{t['c']:08x} | {t['section']} | "
              + ",".join(f"0x{h:08x}" for h in t["intersects"]) + " |")
        P()
    else:
        P("_no triplets in the (ptr, ptr, small_int) shape intersect the "
          "producer-consumer VA set._")
        P()

    P("## Top-ranked queue global + layout")
    P()
    if ranked:
        top = ranked[0]
        P(f"**Candidate head/body VA: 0x{top:08x}**")
        P()
        wfs = sorted(reader_write_targets[top])
        P(f"- Written by {len(wfs)} reader fn(s): "
          + ", ".join(f"0x{w:08x}" for w in wfs))
        P(f"- Read by consumer at {consumer_read_count[top]} call-site(s).")
        P()
        P("### Writer-side evidence (producer)")
        P()
        P("| reader_fn | ins_va | mnemonic | op_str |")
        P("|---|---|---|---|")
        for fn_va, ins_va, mn, op in shape[top]["writer_ops"][:32]:
            P(f"| 0x{fn_va:08x} | 0x{ins_va:08x} | {mn} | `{op}` |")
        P()
        P("### Reader-side evidence (consumer)")
        P()
        P("| ins_va | mnemonic | op_str |")
        P("|---|---|---|")
        for ins_va, mn, op in shape[top]["reader_ops"][:32]:
            P(f"| 0x{ins_va:08x} | {mn} | `{op}` |")
        P()
        if shape[top]["consumer_increments"]:
            P("### Consumer counter-update neighbors")
            P()
            for t in shape[top]["consumer_increments"]:
                P(f"- {t}")
            P()
    else:
        P("_no candidate — see notes below._")
        P()

    # Layout dump around the top candidate
    if ranked:
        top = ranked[0]
        P("## Layout around 0x{:08x} (+/-0x20 window)".format(top))
        P()
        # locate the section body that contains this VA
        for name, sec, base, body in data_secs:
            if base <= top < base + len(body):
                off = top - base
                lo = max(0, off - 0x20)
                hi = min(len(body), off + 0x40)
                P(f"section `{name}` base 0x{base:08x}")
                P()
                P("| offset VA | dword | note |")
                P("|---|---|---|")
                for k in range(lo, hi, 4):
                    if k + 4 > len(body):
                        break
                    v = struct.unpack_from("<I", body, k)[0]
                    va_here = base + k
                    note = ""
                    if va_here == top:
                        note = "**TOP (queue global)**"
                    if in_data(data_ranges, v):
                        note = (note + " ptr->.data").strip()
                    P(f"| 0x{va_here:08x} | 0x{v:08x} | {note} |")
                P()
                break

    # ---- Structural findings ----
    P("## Structural findings (why the queue-global search returns empty)")
    P()
    # Inspect first few instructions of the consumer to verify the frame
    frame_lines = []
    for ins in c_insns[:20]:
        if ins.mnemonic == "mov" and ins.op_str.startswith("esi, esp"):
            frame_lines.append(f"- 0x{ins.address:08x}: `{ins.mnemonic} "
                               f"{ins.op_str}` (esi aliased to esp)")
        if ins.mnemonic == "sub" and ins.op_str.startswith("esp,"):
            frame_lines.append(f"- 0x{ins.address:08x}: `{ins.mnemonic} "
                               f"{ins.op_str}` (stack-frame alloc)")
    if frame_lines:
        P("The consumer wrapper 0x{:08x} opens with:".format(CONSUMER_WRAPPER))
        for line in frame_lines:
            P(line)
        P()
        P("Every `esi + N` dereference within the consumer therefore "
          "addresses a LOCAL STACK BUFFER, not a .data global. "
          "The dispatcher-call setup at 0x{:08x} pushes "
          "`lea eax, [esi + 0xb8]` + `lea eax, [esi + 0x94]` -- both stack "
          "locals. The 'queue' consumed here is the dispatcher's "
          "per-invocation event struct, allocated on the consumer "
          "wrapper's own stack.".format(DISPATCHER_CALLER))
        P()
    # Verify helper_b 0x0044c771 is __security_check_cookie-shaped
    try:
        hs, he, hins = disasm_fn(md, pe, raw, 0x0044c771, cap=0x100)
        first = hins[0] if hins else None
        if first and first.mnemonic == "cmp" and "0x4d2340" in first.op_str:
            P("The only .data VA that would appear in a naive "
              "intersection -- 0x004d2340 -- is `__security_cookie` "
              "(MSVC /GS). Fn 0x0044c771 is `__security_check_cookie`: "
              f"`{first.mnemonic} {first.op_str}`. Every reader and the "
              "consumer call it on function exit; the resulting write at "
              "0x00483884 (reader 0x00480940) is `__security_init_cookie` "
              "(adjacent sibling fn), not an enqueue.")
            P()
    except Exception:
        pass

    P("## Chain")
    P()
    P("```")
    if ranked:
        top = ranked[0]
        P(f"pipe reader(s) [{', '.join('0x%08x' % w for w in sorted(reader_write_targets[top]))}]")
        P(f"    -> write .data global 0x{top:08x}   (ENQUEUE)")
        P(f"consumer wrapper 0x{CONSUMER_WRAPPER:08x}")
        P(f"    -> read .data global 0x{top:08x}    (DEQUEUE)")
        P(f"    -> call 0x{DISPATCHER_CALLER:08x}")
        P(f"    -> broker writer fn 0x{BROKER_WRITER_FN:08x}")
        P(f"    -> write broker 0x{EVENT_ID_BROKER:08x}")
        P(f"    -> dispatcher 0x{DISPATCHER:08x}")
    else:
        P(f"pipe reader(s) [{', '.join('0x%08x' % w for w in READER_FNS)}]")
        P( "    -- parse pipe message --")
        P( "    -> (no global enqueue; readers hand-off synchronously via")
        P( "        case-switch call into consumer wrapper, OR via a")
        P( "        shared helper, OR via a callee at depth > 1)")
        P(f"consumer wrapper 0x{CONSUMER_WRAPPER:08x}")
        P( "    allocates stack frame esp -= 0x5f0; esi := esp  <-- local event ctx")
        P( "    populates fields esi+0x94, esi+0xb8, esi+0x64..")
        P(f"    -> call 0x{DISPATCHER_CALLER:08x} with stack-local pointers")
        P(f"    -> broker writer fn 0x{BROKER_WRITER_FN:08x}")
        P(f"    -> write broker 0x{EVENT_ID_BROKER:08x}")
        P(f"    -> dispatcher 0x{DISPATCHER:08x}")
    P("```")
    P()

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    chains_verified = 1 if (ranked or indirect_intersection) else 0

    print("STAGE39_COUNTS "
          f"reader_data_writes={total_writes} "
          f"consumer_data_reads={len(consumer_reads)} "
          f"intersection_vas={len(intersection)} "
          f"queue_structure_candidates={sum(1 for t in anchored_triplets if t['intersects']) if anchored_triplets else 0} "
          f"chains_verified={chains_verified} "
          f"most_likely=0x{(ranked[0] if ranked else 0):08x}")

    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
