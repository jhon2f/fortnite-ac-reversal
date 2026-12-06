"""
Stage 66 - Full enumeration of the EOSSDK notify-subject vtable 0x181bb4930.

Context:
  Stage 56 pinned 0x181bb4930 as the parent subject-class vtable:
    - 38 subject instances share it (one per Add/RemoveNotifyXXX family).
    - Known slot: `[vtable+0x260]` = clone/AddHolder helper (0x180a28920).
    - Stage 10/27/54 holder base vtable: 0x181bb55e8 (Holder = list entry).
  Here we enumerate N=128 qwords, disasm each target's first 0x40 bytes, and
  classify every slot (AddHolder / RemoveHolder / FireAll / Clear / getter /
  setter / allocator / destructor / rtti / stub / other).

Outputs:
  C:/Users/user/Downloads/eac/EOSSDK_SUBJECT_VTABLE_FULL.md
"""

from __future__ import annotations

import os
import struct
from collections import Counter

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DLL_PATH   = r"C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"
VTABLE_VA  = 0x181bb4930                 # parent subject-class vtable (Stage 56)
HOLDER_VT  = 0x181bb55e8                 # holder base vtable (Stage 10/27/54)
NUM_SLOTS  = 128
DISASM_LEN = 0x40
ADD_SLOT   = 0x260                       # known AddHolder slot (Stage 56)
ADD_SLOT_IDX = ADD_SLOT // 8             # 76
OUT_MD     = r"C:/Users/user/Downloads/eac/EOSSDK_SUBJECT_VTABLE_FULL.md"

# --------------------------------------------------------------------------
# PE helpers
# --------------------------------------------------------------------------
pe = pefile.PE(DLL_PATH, fast_load=True)
pe.parse_data_directories(directories=[
    pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT'],
    pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_DELAY_IMPORT'],
])
IMAGE_BASE = pe.OPTIONAL_HEADER.ImageBase


def va_to_section(va: int):
    rva = va - IMAGE_BASE
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s
    return None


def va_to_file_offset(va: int):
    sec = va_to_section(va)
    if not sec:
        return None
    return sec.PointerToRawData + (va - IMAGE_BASE - sec.VirtualAddress)


def section_name(va: int):
    sec = va_to_section(va)
    if not sec:
        return "?"
    return sec.Name.rstrip(b"\x00").decode("latin-1", "replace")


def read_bytes(va: int, n: int):
    off = va_to_file_offset(va)
    if off is None:
        return b""
    return pe.__data__[off:off + n]


# --------------------------------------------------------------------------
# Read 128 qwords of the subject vtable
# --------------------------------------------------------------------------
vtable_blob = read_bytes(VTABLE_VA, NUM_SLOTS * 8)
assert len(vtable_blob) == NUM_SLOTS * 8, f"short read {len(vtable_blob)}"
slot_fn_va = [struct.unpack_from("<Q", vtable_blob, i * 8)[0] for i in range(NUM_SLOTS)]
vtable_section = section_name(VTABLE_VA)
assert vtable_section == ".rdata", f"vtable not in .rdata, got {vtable_section}"

# Also peek the holder vtable (first 16 slots) for the relationship diagram.
holder_blob  = read_bytes(HOLDER_VT, 16 * 8)
holder_slots = [struct.unpack_from("<Q", holder_blob, i * 8)[0] for i in range(16)] if len(holder_blob) == 128 else []


# --------------------------------------------------------------------------
# Import thunks (delay + regular) for RTTI/thunk detection
# --------------------------------------------------------------------------
import_thunk_vas: set[int] = set()
for mod in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []) or []:
    for imp in mod.imports:
        if imp.address:
            import_thunk_vas.add(imp.address)
for mod in getattr(pe, "DIRECTORY_ENTRY_DELAY_IMPORT", []) or []:
    for imp in mod.imports:
        if imp.address:
            import_thunk_vas.add(imp.address)


# --------------------------------------------------------------------------
# Disassembler
# --------------------------------------------------------------------------
md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True


def disasm_at(va: int, length: int = DISASM_LEN):
    buf = read_bytes(va, length)
    if not buf:
        return []
    return list(md.disasm(buf, va))


# --------------------------------------------------------------------------
# Classifier (subject-specific)
# --------------------------------------------------------------------------
def classify(va: int, slot_idx: int) -> tuple[str, str]:
    """Return (op_type, note) for the function at `va`.

    Operation vocabulary:
      addholder    - clones a template and stores it as a new holder in the list
                     (Stage 56 confirmed at slot 0x260 for the parent subject)
      removeholder - looks up a holder by id/handle and unlinks + releases it
      fire         - iterates holders, calls qword ptr [holder+0x18] on each
      clear        - loops over holders and tears them all down
      getter       - mov rax, [rcx+N]; ret
      setter       - mov [rcx+N], rdx; ret
      allocator    - size load + direct call to allocator vtable helper
      destructor   - refcount dec / lock insn / interlocked ops
      rtti         - jmp [rip+X] -> import thunk
      thunk        - jmp [rip+X] -> internal fn
      stub-zero    - xor eax,eax; ret
      stub-ret     - bare ret
      helper-call  - plain direct call wrapper
      memcpy-ish   - pure stores
      null         - slot is zero
      non-text     - target outside .text
      unknown      - couldn't decode / no pattern matched
    """
    if va == 0:
        return ("null", "slot is zero")
    sec = section_name(va)
    if sec != ".text":
        return ("non-text", f"target in section {sec}")

    insns = disasm_at(va)
    if not insns:
        return ("unknown", "no insns decoded")

    first  = insns[0]
    second = insns[1] if len(insns) > 1 else None
    mnems  = [i.mnemonic for i in insns]
    ops    = [i.op_str   for i in insns]

    # ---- getter: mov rax, [rcx+N]; ret ----
    if (first.mnemonic == "mov"
            and first.op_str.startswith("rax, qword ptr [rcx")
            and second is not None and second.mnemonic == "ret"):
        return ("getter", f"mov rax,[rcx+..]; ret -> {first.op_str}")

    # ---- setter: mov [rcx+N], rdx; ret ----
    if (first.mnemonic == "mov"
            and first.op_str.startswith("qword ptr [rcx")
            and ", rdx" in first.op_str
            and second is not None and second.mnemonic == "ret"):
        return ("setter", f"mov [rcx+..],rdx; ret -> {first.op_str}")

    # ---- degenerate stubs ----
    if (first.mnemonic == "xor" and first.op_str in ("eax, eax", "rax, rax")
            and second is not None and second.mnemonic == "ret"):
        return ("stub-zero", "xor eax,eax; ret")
    if first.mnemonic == "ret":
        return ("stub-ret", "bare ret")

    # ---- RTTI / import thunk sled ----
    if first.mnemonic == "jmp":
        op = first.op_str
        if "qword ptr [rip" in op:
            try:
                disp = first.operands[0].mem.disp
                target = first.address + first.size + disp
                if target in import_thunk_vas:
                    return ("rtti", f"jmp [rip+0x{disp:x}] -> import thunk 0x{target:x}")
                return ("thunk", f"jmp [rip+0x{disp:x}] -> 0x{target:x}")
            except Exception:
                return ("thunk", op)
        if op.startswith("0x"):
            return ("thunk", f"tail-call jmp {op}")
        return ("thunk", f"jmp {op}")

    # ---- Collect calls ----
    direct_calls: list[int] = []
    indirect_mem_calls: list[str] = []
    for ins in insns:
        if ins.mnemonic == "call":
            op = ins.op_str
            if op.startswith("0x"):
                try:
                    direct_calls.append(int(op, 16))
                except ValueError:
                    pass
            else:
                indirect_mem_calls.append(op)

    # ---- fire: calls qword ptr [reg + 0x18] (confirmed Stage 40/54 holder dispatch) ----
    for op in indirect_mem_calls:
        if "+ 0x18]" in op or "+0x18]" in op:
            return ("fire", f"indirect call via [reg+0x18]: {op}")

    # ---- Known AddHolder slot (Stage 56) ----
    # Clone helper: calls arena vtable [rax+0x10] for size 0x28, stores holder
    # vtable via `lea rax,[rip+0x118cc93]`, copies template into holder.
    if slot_idx == ADD_SLOT_IDX:
        return ("addholder", f"Stage-56 clone helper (slot 0x{ADD_SLOT:x})")

    # ---- addholder (generic): allocator pattern + holder-vtable store ----
    sees_size_const = False
    for ins in insns[:6]:
        if ins.mnemonic == "mov" and ins.op_str.startswith("edx,"):
            # mov edx, 0x?? passing size to arena allocator
            toks = ins.op_str.replace(",", " ").split()
            if any(t.startswith("0x") for t in toks):
                sees_size_const = True
                break

    has_holder_vtable_store = False
    for ins in insns:
        if (ins.mnemonic == "lea"
                and ", qword ptr [rip" in ins.op_str
                and ins.op_str.startswith("rax")):
            try:
                disp = ins.operands[1].mem.disp
                target = ins.address + ins.size + disp
                # Stage-10 holder vtable (or any .rdata vtable) -> strong AddHolder tell
                if target == HOLDER_VT or (
                    section_name(target) == ".rdata" and va_to_section(target)):
                    has_holder_vtable_store = True
                    break
            except Exception:
                pass

    if sees_size_const and (direct_calls or indirect_mem_calls):
        if has_holder_vtable_store:
            return ("addholder", f"size-load + holder vtable lea (allocator pattern)")
        return ("allocator", f"size load + call")

    if has_holder_vtable_store and direct_calls:
        return ("addholder", f"direct call + holder vtable lea")

    # ---- removeholder: no holder-vtable store, but calls [vt+0x30] on manager,
    #      often an xor edx,edx + call [rax+0x18] pattern (Stage 56 Remove impl).
    removeholder_hint = False
    for ins in insns:
        if ins.mnemonic == "xor" and ins.op_str in ("edx, edx", "rdx, rdx"):
            removeholder_hint = True
            break
    uses_vt30 = any("+ 0x30]" in op or "+0x30]" in op for op in indirect_mem_calls)
    if removeholder_hint and uses_vt30:
        return ("removeholder", f"xor edx + [reg+0x30] dispatch (Stage-56 Remove shape)")
    if uses_vt30 and not has_holder_vtable_store:
        return ("removeholder", f"[reg+0x30] dispatch (no holder vtable store)")

    # ---- destructor / ref-count ----
    for ins in insns:
        if ins.mnemonic.startswith("lock"):
            return ("destructor", f"ref-count insn: {ins.mnemonic} {ins.op_str}")
        if "lock" in ins.mnemonic:
            return ("destructor", f"ref-count insn: {ins.mnemonic} {ins.op_str}")
        if ins.mnemonic == "dec" and "[" in ins.op_str:
            return ("destructor", f"ref-count insn: {ins.mnemonic} {ins.op_str}")

    # ---- clear: typically iterates a list (loop + call) with no new allocation ----
    has_loop = any(m in ("jne", "jnz", "je", "jz") for m in mnems)
    if has_loop and indirect_mem_calls and not has_holder_vtable_store:
        return ("clear", f"loop + indirect call: {indirect_mem_calls[0]}")

    # ---- fallbacks ----
    if direct_calls:
        return ("helper-call", f"direct call 0x{direct_calls[0]:x}")
    if any(m == "mov" and "qword ptr" in o for m, o in zip(mnems, ops)):
        return ("memcpy-ish", "pure memory moves")
    return ("unknown", mnems[0] if mnems else "?")


# --------------------------------------------------------------------------
# Walk the vtable
# --------------------------------------------------------------------------
rows = []
op_counter: Counter = Counter()
for idx, fn_va in enumerate(slot_fn_va):
    slot_off = idx * 8
    sec = section_name(fn_va) if fn_va else "null"
    in_text = sec == ".text"
    op_type, note = classify(fn_va, idx)
    op_counter[op_type] += 1
    rows.append({
        "idx":    idx,
        "off":    slot_off,
        "fn_va":  fn_va,
        "section": sec,
        "in_text": in_text,
        "op_type": op_type,
        "note":    note,
    })


# --------------------------------------------------------------------------
# Adjacent-slot pair map: pair each addholder with its nearest removeholder
# --------------------------------------------------------------------------
pairs: list[tuple[int, int]] = []     # (add_idx, remove_idx)
used_removes: set[int] = set()
for r in rows:
    if r["op_type"] != "addholder":
        continue
    i = r["idx"]
    best = None
    for j in range(max(0, i - 4), min(NUM_SLOTS, i + 5)):
        if j == i or j in used_removes:
            continue
        if rows[j]["op_type"] in ("removeholder", "destructor", "helper-call"):
            if best is None or abs(j - i) < abs(best - i):
                best = j
    if best is not None:
        pairs.append((i, best))
        used_removes.add(best)


# --------------------------------------------------------------------------
# Semantic labels
# --------------------------------------------------------------------------
semantic_labels = [""] * NUM_SLOTS
for a, rm in pairs:
    semantic_labels[a]  = "AddHolder (Add family)"
    semantic_labels[rm] = "RemoveHolder (Remove family)"
if semantic_labels[ADD_SLOT_IDX] in ("", "AddHolder (Add family)"):
    semantic_labels[ADD_SLOT_IDX] = "AddHolder (Stage 56 confirmed, slot 0x260)"

for r in rows:
    if semantic_labels[r["idx"]]:
        continue
    op = r["op_type"]
    if op == "fire":
        semantic_labels[r["idx"]] = "FIRE (fanout via holder[0x18])"
    elif op == "clear":
        semantic_labels[r["idx"]] = "Clear (teardown all holders)"
    elif op == "allocator":
        semantic_labels[r["idx"]] = "allocator / arena new"
    elif op == "destructor":
        semantic_labels[r["idx"]] = "destructor / refcount"
    elif op == "rtti":
        semantic_labels[r["idx"]] = "RTTI / delay-import sled"
    elif op == "thunk":
        semantic_labels[r["idx"]] = "tail-call thunk"
    elif op == "getter":
        semantic_labels[r["idx"]] = "getter"
    elif op == "setter":
        semantic_labels[r["idx"]] = "setter"
    elif op == "addholder":
        semantic_labels[r["idx"]] = "AddHolder (candidate, unpaired)"
    elif op == "removeholder":
        semantic_labels[r["idx"]] = "RemoveHolder (candidate, unpaired)"
    elif op == "stub-zero":
        semantic_labels[r["idx"]] = "degenerate stub (xor eax,eax; ret)"
    elif op == "stub-ret":
        semantic_labels[r["idx"]] = "degenerate stub (ret)"
    elif op == "helper-call":
        semantic_labels[r["idx"]] = "helper wrapper"
    elif op == "memcpy-ish":
        semantic_labels[r["idx"]] = "pure memory op"
    elif op == "null":
        semantic_labels[r["idx"]] = "(null)"
    elif op == "non-text":
        semantic_labels[r["idx"]] = f"non-.text ({r['section']})"
    else:
        semantic_labels[r["idx"]] = op


# --------------------------------------------------------------------------
# Signature string of the vtable class (helpful for future cross-matching)
# --------------------------------------------------------------------------
sig_tokens = []
for r in rows:
    t = r["op_type"]
    short = {
        "addholder": "A", "removeholder": "R", "fire": "F", "clear": "C",
        "getter": "g", "setter": "s", "allocator": "a", "destructor": "d",
        "rtti": "T", "thunk": "t", "stub-zero": "z", "stub-ret": "r",
        "helper-call": "h", "memcpy-ish": "m", "null": "0",
        "non-text": "X", "unknown": "?",
    }.get(t, "?")
    sig_tokens.append(short)
vtable_class_signature = "".join(sig_tokens)


# --------------------------------------------------------------------------
# Emit markdown
# --------------------------------------------------------------------------
lines: list[str] = []
lines.append("# EOSSDK notify-subject vtable 0x181bb4930 - full enumeration (Stage 66)")
lines.append("")
lines.append(f"- DLL: `{DLL_PATH}`")
lines.append(f"- image base: `0x{IMAGE_BASE:x}`")
lines.append(f"- subject vtable VA: `0x{VTABLE_VA:x}` (section `{vtable_section}`)")
lines.append(f"- subject vtable file offset: `0x{va_to_file_offset(VTABLE_VA):x}`")
lines.append(f"- holder base vtable VA: `0x{HOLDER_VT:x}` (Stage 10/27/54)")
lines.append(f"- slot count: {NUM_SLOTS}")
lines.append(f"- disasm window per slot: 0x{DISASM_LEN:x} bytes")
lines.append(f"- Stage-56 confirmed AddHolder slot: `0x{ADD_SLOT:x}` (idx {ADD_SLOT_IDX})")
lines.append("")

in_text_count = sum(1 for r in rows if r["in_text"])
lines.append(f"- slots targeting `.text`: **{in_text_count} / {NUM_SLOTS}**")
lines.append("")

# -- Full table -----------------------------------------------------------
lines.append("## Full 128-slot table")
lines.append("")
lines.append("| idx | offset | fn VA | sec | op type | semantic | disasm note |")
lines.append("|---|---|---|---|---|---|---|")
for r in rows:
    lines.append(
        f"| {r['idx']} "
        f"| `0x{r['off']:x}` "
        f"| `0x{r['fn_va']:x}` "
        f"| `{r['section']}` "
        f"| `{r['op_type']}` "
        f"| {semantic_labels[r['idx']]} "
        f"| {r['note']} |"
    )
lines.append("")

# -- Histogram ------------------------------------------------------------
lines.append("## Operation-type histogram")
lines.append("")
lines.append("| op type | count |")
lines.append("|---|---|")
for op, cnt in op_counter.most_common():
    lines.append(f"| `{op}` | {cnt} |")
lines.append("")

# -- Pair map -------------------------------------------------------------
lines.append("## Add/Remove companion-slot pair map")
lines.append("")
lines.append("Pairing rule: each `addholder` slot is paired with the closest "
             "`removeholder`/`destructor`/`helper-call` slot within +-4 indices.")
lines.append("")
lines.append("| pair | Add slot (off / fn) | Remove slot (off / fn) | |Add-Remove| |")
lines.append("|---|---|---|---|")
for a, rm in pairs:
    da = f"0x{rows[a]['off']:x} / 0x{rows[a]['fn_va']:x}"
    dr = f"0x{rows[rm]['off']:x} / 0x{rows[rm]['fn_va']:x}"
    lines.append(f"| #{a:3d}/{rm:3d} | {da} | {dr} | {abs(rm - a)} |")
lines.append("")

# -- Stage 56 slot anchor -------------------------------------------------
lines.append("## Stage-56 anchor")
lines.append("")
lines.append("```")
lines.append(f"subject vtable @ 0x{VTABLE_VA:x}")
lines.append(f"  [vtable+0x260]  (idx {ADD_SLOT_IDX})  -> 0x{slot_fn_va[ADD_SLOT_IDX]:x}")
lines.append( "                   AddHolder (clone helper): allocates holder from arena,")
lines.append(f"                   stores holder base vtable 0x{HOLDER_VT:x} into [holder+0]")
lines.append("```")
lines.append("")

# -- Relationship diagram -------------------------------------------------
lines.append("## Relationship diagram: Subject -> List -> Holder -> Callback")
lines.append("")
lines.append("```text")
lines.append("  Subject instance (one of 38 using this class)")
lines.append(f"    [+0x00] vtable  = 0x{VTABLE_VA:x}   <-- this table (128 slots)")
lines.append("    [+0x??] list head / tail / size   (owned list of Holders)")
lines.append("    [+0x??] id_counter (next NotificationId)")
lines.append("    [+0x??] map(id -> Holder*)       (populated by AddHolder)")
lines.append("")
lines.append("  vtable[0x260] AddHolder(subject, template)")
lines.append("      -> arena_alloc(0x28) via allocator-vtable[0x10]")
lines.append(f"      -> *(new_holder) = 0x{HOLDER_VT:x}  (holder base vtable)")
lines.append("      -> memcpy(new_holder, template, 0x28)")
lines.append("      -> link new_holder into subject.list")
lines.append("      -> return &new_holder[+8]  (user-visible NotificationId)")
lines.append("")
lines.append("  vtable[??] RemoveHolder(subject, id)")
lines.append("      -> xor edx,edx; call [subject.vtable+0x30]  (map lookup)")
lines.append("      -> unlink + release holder back to arena")
lines.append("")
lines.append("  vtable[??] FireAll(subject, event_args)")
lines.append("      -> for holder in subject.list:")
lines.append("             call qword ptr [holder+0x18]   (user callback trampoline)")
lines.append("")
lines.append("  Holder entry layout (base vtable 0x181bb55e8)")
lines.append("    [+0x00] vtable       = 0x181bb55e8")
lines.append("    [+0x08] next/list ptr")
lines.append("    [+0x10] ClientData / user ptr")
lines.append("    [+0x18] callback fn pointer  <-- FIRE invokes [holder+0x18]")
lines.append("    [+0x20] secondary ctx")
lines.append("```")
lines.append("")

# -- Holder vtable peek ---------------------------------------------------
if holder_slots:
    lines.append("## Holder base vtable 0x181bb55e8 (first 16 slots)")
    lines.append("")
    lines.append("| idx | offset | fn VA | section |")
    lines.append("|---|---|---|---|")
    for i, v in enumerate(holder_slots):
        s = section_name(v) if v else "null"
        lines.append(f"| {i} | `0x{i*8:x}` | `0x{v:x}` | `{s}` |")
    lines.append("")

# -- Class signature ------------------------------------------------------
lines.append("## Class signature")
lines.append("")
lines.append("One-character per slot (A=AddHolder R=RemoveHolder F=Fire C=Clear "
             "g=getter s=setter a=alloc d=dtor T=rtti t=thunk z=xor-ret r=ret "
             "h=helper m=memcpy 0=null X=non-text ?=unknown):")
lines.append("")
lines.append(f"```")
for chunk_start in range(0, NUM_SLOTS, 32):
    lines.append(f"[0x{chunk_start*8:03x}] " + vtable_class_signature[chunk_start:chunk_start+32])
lines.append("```")
lines.append("")

os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
with open(OUT_MD, "w", encoding="utf-8") as fp:
    fp.write("\n".join(lines))


# --------------------------------------------------------------------------
# Counts summary (reported back to orchestrator)
# --------------------------------------------------------------------------
counts = {
    "slots_enumerated":    NUM_SLOTS,
    "addholder_slots":     op_counter.get("addholder", 0),
    "removeholder_slots":  op_counter.get("removeholder", 0),
    "fire_slots":          op_counter.get("fire", 0),
    "getter_setter_slots": op_counter.get("getter", 0) + op_counter.get("setter", 0),
    "destructor_slots":    op_counter.get("destructor", 0),
    "rtti_slots":          op_counter.get("rtti", 0),
    "unknown_slots":       op_counter.get("unknown", 0)
                           + op_counter.get("non-text", 0)
                           + op_counter.get("null", 0),
}

print("== Stage 66: subject-vtable enumeration ==")
print(f"vtable @ 0x{VTABLE_VA:x}, file offset 0x{va_to_file_offset(VTABLE_VA):x}")
print(f"in-.text slots: {in_text_count}/{NUM_SLOTS}")
print("operation histogram:")
for op, cnt in op_counter.most_common():
    print(f"  {op:16s} {cnt}")
print("counts:")
for k, v in counts.items():
    print(f"  {k:24s} {v}")
print(f"signature: {vtable_class_signature}")
print(f"output: {OUT_MD}")
