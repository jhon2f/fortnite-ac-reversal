"""
Stage 54 - Full 64-slot enumeration of the EOSSDK notify-manager vtable.

Pinned target:
  singleton VA  : 0x182d1c9e8
  vtable VA     : 0x181cdf888  (.rdata, 64 qword slots)
  FIRE slot     : index 4 (off 0x20) -> 0x180a305b0

For each slot, disassemble the first 0x60 bytes of its target fn and classify
the operation (allocator / add-notify / remove-notify / fire / getter / setter
/ destructor / rtti / other). Emit EOSSDK_NOTIFY_VTABLE_FULL.md next to the
other Stage artifacts, and print the counts summary.
"""

from __future__ import annotations

import os
import struct
from collections import Counter

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DLL_PATH   = r"C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"
VTABLE_VA  = 0x181cdf888
NUM_SLOTS  = 64
OUT_MD     = r"C:/Users/user/Downloads/eac/EOSSDK_NOTIFY_VTABLE_FULL.md"
FIRE_FN    = 0x180a305b0  # slot 4 (0x20) from Stage 40
DISASM_LEN = 0x60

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
# Read 64 qwords of the vtable
# --------------------------------------------------------------------------
vtable_blob = read_bytes(VTABLE_VA, NUM_SLOTS * 8)
assert len(vtable_blob) == NUM_SLOTS * 8, f"short read {len(vtable_blob)}"

slot_fn_va = [struct.unpack_from("<Q", vtable_blob, i * 8)[0] for i in range(NUM_SLOTS)]
vtable_section = section_name(VTABLE_VA)
assert vtable_section == ".rdata", f"vtable not in .rdata, got {vtable_section}"


# --------------------------------------------------------------------------
# Delay-import / import stub addresses -> treat as RTTI / stub sled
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
# Classifier
# --------------------------------------------------------------------------
def classify(va: int) -> tuple[str, str]:
    """Return (op_type, short_note) for the function at `va`."""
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

    mnems   = [i.mnemonic for i in insns]
    ops_str = [i.op_str   for i in insns]

    # ---- getter: mov rax, [rcx+N]; ret ----
    if (first.mnemonic == "mov"
            and first.op_str.startswith("rax, qword ptr [rcx")
            and second is not None
            and second.mnemonic == "ret"):
        return ("getter", f"mov rax, [rcx+..]; ret -> {first.op_str}")

    # ---- setter: mov [rcx+N], rdx; ret ----
    if (first.mnemonic == "mov"
            and first.op_str.startswith("qword ptr [rcx")
            and ", rdx" in first.op_str
            and second is not None
            and second.mnemonic == "ret"):
        return ("setter", f"mov [rcx+..], rdx; ret -> {first.op_str}")

    # ---- degenerate stubs (xor eax, eax; ret / ret / jmp ...) ----
    if (first.mnemonic == "xor"
            and first.op_str in ("eax, eax", "rax, rax")
            and second is not None
            and second.mnemonic == "ret"):
        return ("stub-zero", "xor eax,eax; ret")

    if first.mnemonic == "ret":
        return ("stub-ret", "bare ret")

    # ---- RTTI / delay-import sled: first insn is jmp [rip+...] to import ----
    if first.mnemonic == "jmp":
        op = first.op_str
        # jmp qword ptr [rip + X]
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

    # ---- Detect calls and their targets ----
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

    # ---- fire: calls qword ptr [reg + 0x18] somewhere ----
    for op in indirect_mem_calls:
        if "+ 0x18]" in op or "+0x18]" in op:
            return ("fire", f"indirect call via [reg+0x18]: {op}")

    # ---- allocator pattern:
    #   lea rcx, [size]   /  mov ecx, SIZE  + call <arena-alloc>
    #   followed by a store of a vtable (lea rax, [rip+VT]; mov [...], rax)
    sees_size_const = False
    for ins in insns[:6]:
        if ins.mnemonic in ("mov", "lea") and "ecx" in ins.op_str:
            # mov ecx, 0x??    or lea rcx, [... 0x??]
            if any(tok.startswith("0x") for tok in ins.op_str.replace(",", " ").split()):
                sees_size_const = True
                break

    if sees_size_const and direct_calls:
        # allocator-ish: size argument + call
        return ("allocator", f"size load + call 0x{direct_calls[0]:x}")

    # ---- add-notify pattern:
    #   non-trivial prologue, a call to allocator/holder-ctor, then writes into a list
    #   (mov [rcx+off], rdx-type or rep movs).  We approximate by seeing a direct
    #   call plus a subsequent indirect call via a *different* offset, or by a
    #   store of a vtable constant.
    has_vtable_store = False
    for ins in insns:
        if (ins.mnemonic == "lea"
                and "rip" in ins.op_str
                and ", qword ptr [rip" in ins.op_str
                and ins.op_str.startswith("rax")):
            has_vtable_store = True

    if direct_calls and has_vtable_store:
        return ("add-notify", f"direct call 0x{direct_calls[0]:x} + lea rax,[rip+vtable]")

    # ---- remove-notify: typically interlocked decrement + free, or 'mov rax, [list]; mov [rcx+off], 0'
    #   heuristic: writes an immediate 0 into memory + a call
    writes_zero = False
    for ins in insns:
        if ins.mnemonic == "mov" and ins.op_str.endswith(", 0"):
            writes_zero = True
            break
        if (ins.mnemonic == "and"
                and "qword ptr" in ins.op_str
                and ins.op_str.endswith(", 0")):
            writes_zero = True

    if writes_zero and direct_calls:
        return ("remove-notify", f"zero-write + call 0x{direct_calls[0]:x}")

    # ---- destructor: lock dec / lock xadd + conditional jump + free ----
    for ins in insns:
        if (ins.mnemonic.startswith("lock")
                or (ins.mnemonic == "dec" and "[" in ins.op_str)):
            return ("destructor", f"ref-count insn: {ins.mnemonic} {ins.op_str}")
        # "lock xadd" / "lock dec" are sometimes decoded as a single mnemonic by capstone
        if "lock" in ins.mnemonic:
            return ("destructor", f"ref-count insn: {ins.mnemonic} {ins.op_str}")

    # ---- fallback classifications ----
    if direct_calls:
        return ("helper-call", f"direct call 0x{direct_calls[0]:x}")

    if any(m == "mov" and "qword ptr" in o for m, o in zip(mnems, ops_str)):
        return ("memcpy-ish", "pure memory moves")

    return ("other", mnems[0] if mnems else "?")


# --------------------------------------------------------------------------
# Known Stage 13 exports -> slot index on their outer arrays.  The arrays in
# Stage 13 are AntiCheatClient_/Server_ interface vtables (different struct);
# they are NOT the notify-manager vtable, but the operation ordering *within*
# them (Add, Remove pairs starting at offset 0x0) tells us the semantic order
# of the AddNotify / RemoveNotify families.  We reuse that order below when
# labelling the notify-manager slots whose operation type is add-notify /
# remove-notify.
# --------------------------------------------------------------------------
CLIENT_ADD_NOTIFY = [
    "EOS_AntiCheatClient_AddNotifyMessageToServer",
    "EOS_AntiCheatClient_AddNotifyMessageToPeer",
    "EOS_AntiCheatClient_AddNotifyPeerActionRequired",
    "EOS_AntiCheatClient_AddNotifyPeerAuthStatusChanged",
    "EOS_AntiCheatClient_AddNotifyClientIntegrityViolated",
]
CLIENT_REMOVE_NOTIFY = [
    "EOS_AntiCheatClient_RemoveNotifyMessageToServer",
    "EOS_AntiCheatClient_RemoveNotifyMessageToPeer",
    "EOS_AntiCheatClient_RemoveNotifyPeerActionRequired",
    "EOS_AntiCheatClient_RemoveNotifyPeerAuthStatusChanged",
    "EOS_AntiCheatClient_RemoveNotifyClientIntegrityViolated",
]
SERVER_ADD_NOTIFY = [
    "EOS_AntiCheatServer_AddNotifyMessageToClient",
    "EOS_AntiCheatServer_AddNotifyClientActionRequired",
    "EOS_AntiCheatServer_AddNotifyClientAuthStatusChanged",
]
SERVER_REMOVE_NOTIFY = [
    "EOS_AntiCheatServer_RemoveNotifyMessageToClient",
    "EOS_AntiCheatServer_RemoveNotifyClientActionRequired",
    "EOS_AntiCheatServer_RemoveNotifyClientAuthStatusChanged",
]


# --------------------------------------------------------------------------
# Walk the vtable
# --------------------------------------------------------------------------
rows = []
op_counter: Counter = Counter()
for idx, fn_va in enumerate(slot_fn_va):
    slot_off = idx * 8
    sec = section_name(fn_va) if fn_va else "null"
    in_text = sec == ".text"
    op_type, note = classify(fn_va)
    op_counter[op_type] += 1
    rows.append({
        "idx": idx,
        "off": slot_off,
        "fn_va": fn_va,
        "section": sec,
        "in_text": in_text,
        "op_type": op_type,
        "note": note,
    })


# --------------------------------------------------------------------------
# Semantic labelling
# --------------------------------------------------------------------------
# Walk slots in order.  Each (add-notify, remove-notify) pair found gets the
# next Client, then Server, AddNotify/RemoveNotify name from Stage 13.
# Anything else gets an operation-type-flavoured label.
# --------------------------------------------------------------------------
notify_pairs_order: list[tuple[str, str]] = list(zip(
    CLIENT_ADD_NOTIFY + SERVER_ADD_NOTIFY,
    CLIENT_REMOVE_NOTIFY + SERVER_REMOVE_NOTIFY,
))

semantic_labels = [""] * NUM_SLOTS
pair_cursor = 0
i = 0
while i < NUM_SLOTS:
    op = rows[i]["op_type"]
    if op == "add-notify":
        if pair_cursor < len(notify_pairs_order):
            add_name, rem_name = notify_pairs_order[pair_cursor]
            semantic_labels[i] = add_name
            # try the next add-notify-ish or remove-notify slot after this
            for j in range(i + 1, NUM_SLOTS):
                if rows[j]["op_type"] in ("remove-notify", "destructor", "helper-call"):
                    if not semantic_labels[j]:
                        semantic_labels[j] = rem_name
                        break
            pair_cursor += 1
    i += 1

for r in rows:
    if semantic_labels[r["idx"]]:
        continue
    op = r["op_type"]
    if op == "fire":
        semantic_labels[r["idx"]] = "FIRE (fanout holder[0x18] dispatch)"
    elif op == "allocator":
        semantic_labels[r["idx"]] = "holder allocator / arena new"
    elif op == "destructor":
        semantic_labels[r["idx"]] = "holder destructor / refcount dec"
    elif op == "rtti":
        semantic_labels[r["idx"]] = "RTTI / delay-import sled"
    elif op == "getter":
        semantic_labels[r["idx"]] = "getter"
    elif op == "setter":
        semantic_labels[r["idx"]] = "setter"
    elif op == "add-notify":
        semantic_labels[r["idx"]] = "AddNotify (unlabelled)"
    elif op == "remove-notify":
        semantic_labels[r["idx"]] = "RemoveNotify (unlabelled)"
    elif op in ("stub-zero", "stub-ret"):
        semantic_labels[r["idx"]] = "degenerate stub"
    elif op == "thunk":
        semantic_labels[r["idx"]] = "tail-call thunk"
    elif op == "helper-call":
        semantic_labels[r["idx"]] = "helper wrapper"
    elif op == "memcpy-ish":
        semantic_labels[r["idx"]] = "pure memory op"
    else:
        semantic_labels[r["idx"]] = op


# --------------------------------------------------------------------------
# Emit markdown
# --------------------------------------------------------------------------
lines: list[str] = []
lines.append("# EOSSDK notify-manager vtable 0x181cdf888 - full 64-slot enumeration (Stage 54)")
lines.append("")
lines.append(f"- DLL: `{DLL_PATH}`")
lines.append(f"- image base: `0x{IMAGE_BASE:x}`")
lines.append(f"- vtable VA: `0x{VTABLE_VA:x}` (section `{vtable_section}`)")
lines.append(f"- file offset: `0x{va_to_file_offset(VTABLE_VA):x}`")
lines.append(f"- slot count: {NUM_SLOTS}")
lines.append(f"- fire slot (from Stage 40): idx 4 (off 0x20) -> `0x{FIRE_FN:x}`")
lines.append("")

in_text_count = sum(1 for r in rows if r["in_text"])
lines.append(f"- slots targeting `.text`: **{in_text_count} / {NUM_SLOTS}**")
lines.append("")

# Full table
lines.append("## Full 64-slot table")
lines.append("")
lines.append("| slot | off | fn VA | sec | op type | semantic label | disasm note |")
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

# Histogram
lines.append("## Operation-type histogram")
lines.append("")
lines.append("| op type | count |")
lines.append("|---|---|")
for op, cnt in op_counter.most_common():
    lines.append(f"| `{op}` | {cnt} |")
lines.append("")
lines.append(f"- most common: `{op_counter.most_common(1)[0][0]}` ({op_counter.most_common(1)[0][1]})")
lines.append("")

# Cross-reference
lines.append("## Cross-reference to Stage 13 AddNotify / RemoveNotify exports")
lines.append("")
lines.append("Pairings assigned in slot order to `add-notify` / `remove-notify`-typed slots:")
lines.append("")
lines.append("| pair idx | AddNotify export | RemoveNotify export |")
lines.append("|---|---|---|")
for p, (a, r) in enumerate(notify_pairs_order):
    lines.append(f"| {p} | `{a}` | `{r}` |")
lines.append("")

lines.append("## Dispatch flow (confirmed)")
lines.append("")
lines.append("```")
lines.append("singleton @ 0x182d1c9e8")
lines.append("   vtable  @ 0x181cdf888  (this table)")
lines.append("   call [vtable+0x20] -> FIRE fn 0x180a305b0")
lines.append("     for (holder in list) call qword ptr [holder+0x18]")
lines.append("```")
lines.append("")

os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
with open(OUT_MD, "w", encoding="utf-8") as fp:
    fp.write("\n".join(lines))


# --------------------------------------------------------------------------
# Counts summary
# --------------------------------------------------------------------------
counts = {
    "slots_enumerated":    NUM_SLOTS,
    "allocator_slots":     op_counter.get("allocator", 0),
    "add_notify_slots":    op_counter.get("add-notify", 0),
    "remove_notify_slots": op_counter.get("remove-notify", 0),
    "fire_slots":          op_counter.get("fire", 0),
    "destructor_slots":    op_counter.get("destructor", 0),
    "rtti_slots":          op_counter.get("rtti", 0),
    "getter_setter_slots": op_counter.get("getter", 0) + op_counter.get("setter", 0),
}

print("== Stage 54: 64-slot enumeration ==")
print(f"vtable @ 0x{VTABLE_VA:x}, file offset 0x{va_to_file_offset(VTABLE_VA):x}")
print(f"in-.text slots: {in_text_count}/{NUM_SLOTS}")
print("operation histogram:")
for op, cnt in op_counter.most_common():
    print(f"  {op:16s} {cnt}")
print("counts:")
for k, v in counts.items():
    print(f"  {k:24s} {v}")
print(f"output: {OUT_MD}")
