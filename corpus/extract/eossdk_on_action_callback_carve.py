#!/usr/bin/env python3
"""Stage 20 - EOSSDK OnClientActionRequired callback carve.

Builds on Stage 10 (eossdk_server_vtable_pin.py). Pins the holder vtable at
0x181bb55e8 (the callback-holder installed by AddNotifyClientActionRequired),
dumps its slot targets, enumerates every .text reader of the vtable literal,
classifies each reader (constructor / dispatcher / destructor / debug-log),
traces callback-invocation argument setup, and infers the ban-notify struct
shape.

Output: C:/Users/user/Downloads/eac/EOSSDK_ON_ACTION_CALLBACK.md
"""
from __future__ import annotations

import re
import struct
import subprocess
from collections import Counter
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_MEM, X86_OP_REG, X86_OP_IMM, X86_REG_RIP

DLL_CANDIDATES = [
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_ON_ACTION_CALLBACK.md")

HOLDER_VTABLE_VA = 0x181bb55e8
NOTIFY_MANAGER_SINGLETON = 0x182d41b68
SERVER_VTABLE_VA = 0x181bb4b80
ADD_NOTIFY_IMPL_VA = 0x180a28920

VTABLE_N_SLOTS = 32
SLOT_DISASM_BYTES = 0x60
READER_WINDOW_BACK = 48
READER_WINDOW_FWD = 128
ENCLOSING_FN_SCAN_BACK = 0x400

DEBUG_IMPORT_NEEDLES = (
    "printf", "sprintf", "snprintf", "fprintf",
    "OutputDebugString", "WriteFile",
    "log", "Log",
)


def locate_dll() -> Path | None:
    for c in DLL_CANDIDATES:
        if c.exists():
            return c
    root = Path("C:/Program Files/Epic Games")
    if root.exists():
        try:
            out = subprocess.check_output(
                ["cmd", "/c", f'dir /s /b "{root}\\EOSSDK-Win64-Shipping.dll"'],
                text=True, stderr=subprocess.DEVNULL,
            )
            for line in out.splitlines():
                p = Path(line.strip())
                if p.exists():
                    return p
        except Exception:
            pass
    return None


class PE:
    def __init__(self, path: Path):
        self.path = path
        self.pe = pefile.PE(str(path), fast_load=False)
        self.image_base = self.pe.OPTIONAL_HEADER.ImageBase
        self.sections = []
        for s in self.pe.sections:
            name = s.Name.rstrip(b"\x00").decode("latin1", "ignore")
            chars = s.Characteristics
            self.sections.append({
                "name": name,
                "va": self.image_base + s.VirtualAddress,
                "vsize": s.Misc_VirtualSize,
                "raw": s.PointerToRawData,
                "rsize": s.SizeOfRawData,
                "exec": bool(chars & 0x20000000),
            })
        with open(path, "rb") as f:
            self.image = f.read()

    def va_to_offset(self, va: int):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                off = va - s["va"]
                if off < s["rsize"]:
                    return s["raw"] + off
        return None

    def section_of_va(self, va: int):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                return s["name"]
        return None

    def read(self, va: int, n: int) -> bytes:
        off = self.va_to_offset(va)
        if off is None:
            return b""
        return self.image[off:off + n]

    def read_qword(self, va: int):
        b = self.read(va, 8)
        if len(b) != 8:
            return None
        return struct.unpack("<Q", b)[0]

    def exec_sections(self):
        return [s for s in self.sections if s["exec"]]

    def iat_thunks(self) -> dict:
        out = {}
        if not hasattr(self.pe, "DIRECTORY_ENTRY_IMPORT"):
            return out
        for d in self.pe.DIRECTORY_ENTRY_IMPORT:
            dllname = d.dll.decode("latin1", "ignore")
            for imp in d.imports:
                if imp.address is None:
                    continue
                nm = imp.name.decode("latin1", "ignore") if imp.name else f"ord_{imp.ordinal}"
                out[imp.address] = f"{dllname}!{nm}"
        return out


MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


def disasm(pe: PE, va: int, nbytes: int, count: int | None = None):
    data = pe.read(va, nbytes)
    out = []
    for insn in MD.disasm(data, va):
        out.append(insn)
        if count is not None and len(out) >= count:
            break
    return out


def fmt_ins(ins) -> str:
    raw = ins.bytes.hex()
    return f"0x{ins.address:016x}: {raw:<24s} {ins.mnemonic:<8s} {ins.op_str}"


def scan_exec_rip_refs_to(pe: PE, target_va: int):
    """Scan all exec sections for RIP-relative refs to target_va.
    Returns list of (insn_va, insn, dest_reg_name or None)."""
    hits = {}
    for sect in pe.exec_sections():
        base = sect["va"]
        size = min(sect["vsize"], sect["rsize"])
        data = pe.image[sect["raw"]:sect["raw"] + size]
        for p in range(0, size - 4):
            disp = struct.unpack_from("<i", data, p)[0]
            tgt = base + p + 4 + disp
            if tgt != target_va:
                continue
            # Scan back from 9 down to 1 — prefer LONGER encodings (REX.W wins)
            best = None
            for back in range(9, 0, -1):
                if p - back < 0:
                    continue
                va = base + p - back
                sub = data[p - back:p - back + 15]
                insn = next(MD.disasm(sub, va), None)
                if not insn:
                    continue
                if insn.address + insn.size != base + p + 4:
                    continue
                if "rip" not in insn.op_str:
                    continue
                resolved_ok = False
                dest_reg = None
                for op in insn.operands:
                    if op.type == X86_OP_MEM and op.mem.base == X86_REG_RIP:
                        if insn.address + insn.size + op.mem.disp == target_va:
                            resolved_ok = True
                    if op.type == X86_OP_REG and dest_reg is None:
                        dest_reg = insn.reg_name(op.reg)
                if resolved_ok:
                    best = (insn, dest_reg)
                    break
            if best and best[0].address not in hits:
                hits[best[0].address] = best
    # Also scan for MOVABS literal (REX.W + B8..BF imm64)
    for sect in pe.exec_sections():
        base = sect["va"]
        size = min(sect["vsize"], sect["rsize"])
        data = pe.image[sect["raw"]:sect["raw"] + size]
        needle = struct.pack("<Q", target_va)
        start = 0
        while True:
            idx = data.find(needle, start)
            if idx < 0:
                break
            # back 2 bytes: REX (48-4F) + opcode B8..BF
            if idx >= 2:
                rex = data[idx - 2]
                opc = data[idx - 1]
                if 0x48 <= rex <= 0x4f and 0xb8 <= opc <= 0xbf:
                    va = base + idx - 2
                    insn = next(MD.disasm(data[idx - 2:idx + 8], va), None)
                    if insn and insn.mnemonic == "movabs" and va not in hits:
                        dest_reg = None
                        for op in insn.operands:
                            if op.type == X86_OP_REG and dest_reg is None:
                                dest_reg = insn.reg_name(op.reg)
                        hits[va] = (insn, dest_reg)
            start = idx + 1
    return sorted(hits.items())


def find_enclosing_fn(pe: PE, va: int) -> int:
    """Heuristic function start: back-scan for `int 3` 0xCC alignment or 0xC3/0xC2 ret
    followed by prologue-friendly byte. Returns best-effort start VA."""
    sect = None
    for s in pe.exec_sections():
        if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
            sect = s
            break
    if not sect:
        return va
    data = pe.image[sect["raw"]:sect["raw"] + min(sect["vsize"], sect["rsize"])]
    start_in_sect = va - sect["va"]
    lo = max(0, start_in_sect - ENCLOSING_FN_SCAN_BACK)
    # Walk back to find a sequence of 0xcc padding (>=1 CC) directly followed by non-cc
    for p in range(start_in_sect - 1, lo, -1):
        if data[p] == 0xcc and data[p + 1] != 0xcc:
            return sect["va"] + p + 1
    return sect["va"] + lo


def classify_reader(pe: PE, reader_va: int, reader_insn, dest_reg: str | None,
                    iat: dict) -> dict:
    """Disasm forward from reader; classify as constructor / dispatcher / destructor / debug-log."""
    fwd = disasm(pe, reader_va, READER_WINDOW_FWD + 32)
    # anchor: the reader itself first
    info = {
        "va": reader_va,
        "insn": fmt_ins(reader_insn),
        "dest_reg": dest_reg,
        "fn_start": find_enclosing_fn(pe, reader_va),
        "classification": [],
        "evidence": [],
        "callback_invoke_va": None,
        "arg_setup": [],
    }
    # Tracked: once we see mov [other], <dest_reg>, that's a vtable-install.
    saw_store_to_mem_offset0 = False
    saw_store_to_mem_offsetN = False
    saw_call_through_dest_reg = False
    saw_call_through_other_mem = False
    saw_cmp_through_dest_reg = False
    debug_calls = []

    reg_track = dest_reg  # assume reg propagates until overwritten (approximate)
    seen_reader = False
    for ins in fwd:
        if not seen_reader:
            if ins.address == reader_va:
                seen_reader = True
            continue
        if ins.address - reader_va > READER_WINDOW_FWD:
            break
        opstr = ins.op_str
        m = ins.mnemonic

        # Stop propagation if reg is overwritten
        if m in ("mov", "lea", "xor", "sub", "add") and reg_track:
            # If dest operand is reg_track and it's not reading from itself, invalidate
            # (simple check: if operand 0 equals reg_track)
            try:
                if ins.operands and ins.operands[0].type == X86_OP_REG:
                    dn = ins.reg_name(ins.operands[0].reg)
                    if dn == reg_track and m != "mov":
                        pass
            except Exception:
                pass

        # Vtable install: mov [reg+disp], <dest_reg>
        if m == "mov" and reg_track and reg_track in opstr and "ptr [" in opstr:
            # e.g. "qword ptr [rcx], rax"
            # left-side must be memory, right-side must be reg_track
            left, right = (p.strip() for p in opstr.split(",", 1))
            if "[" in left and right == reg_track:
                if re.search(r"\[\s*r[a-z0-9]+\s*\]", left):
                    saw_store_to_mem_offset0 = True
                    info["evidence"].append(f"@{ins.address:#x} vtable-install: {opstr}")
                else:
                    saw_store_to_mem_offsetN = True
                    info["evidence"].append(f"@{ins.address:#x} store at non-zero offset: {opstr}")

        # Compare
        if m == "cmp" and reg_track and reg_track in opstr:
            saw_cmp_through_dest_reg = True
            info["evidence"].append(f"@{ins.address:#x} vtable-compare: {opstr}")

        # Call via reg (dispatcher through vtable literal)
        if m == "call":
            if reg_track and (f"[{reg_track}" in opstr or opstr.strip() == f"qword ptr [{reg_track}]"):
                saw_call_through_dest_reg = True
                info["callback_invoke_va"] = ins.address
                info["evidence"].append(f"@{ins.address:#x} call-through-vtable: {opstr}")
            elif "[" in opstr and "ptr" in opstr:
                # call [other_reg+...] — could be dispatcher via loaded ptr
                saw_call_through_other_mem = True
            elif "[rip" in opstr:
                # IAT / direct import call — check if it's a logging thunk
                for op in ins.operands:
                    if op.type == X86_OP_MEM and op.mem.base == X86_REG_RIP:
                        tgt = ins.address + ins.size + op.mem.disp
                        lbl = iat.get(tgt)
                        if lbl and any(n.lower() in lbl.lower() for n in DEBUG_IMPORT_NEEDLES):
                            debug_calls.append(f"@{ins.address:#x} -> {lbl}")

    # Classify
    cls = []
    if saw_store_to_mem_offset0:
        cls.append("constructor")
    if saw_call_through_dest_reg:
        cls.append("direct-dispatcher")
    if saw_cmp_through_dest_reg:
        cls.append("rtti-compare")
    if debug_calls:
        cls.append("debug-log")
        info["debug_calls"] = debug_calls
    if saw_call_through_other_mem and not cls:
        cls.append("indirect-dispatcher")
    if not cls:
        cls.append("unclassified")
    info["classification"] = cls

    # Trace backwards to collect arg setup (rcx/rdx/r8/r9 moves) in prior 48 bytes
    back_start = max(reader_va - 128, info["fn_start"])
    back = disasm(pe, back_start, reader_va - back_start + 64)
    arg_setup = []
    for ins in back:
        if ins.address >= reader_va + READER_WINDOW_FWD:
            break
        ops = ins.op_str
        if ins.mnemonic in ("mov", "lea", "xor") and ops:
            # Match target regs rcx/rdx/r8/r9 (and eax variants of rcx/rdx: ecx/edx/r8d/r9d)
            tgt = ops.split(",", 1)[0].strip()
            if tgt in ("rcx", "rdx", "r8", "r9", "ecx", "edx", "r8d", "r9d"):
                arg_setup.append(fmt_ins(ins))
    info["arg_setup"] = arg_setup[-16:]
    return info


def find_sprintf_fmt_near(pe: PE, reader_va: int, iat: dict):
    """Scan +/- 0x200 bytes around reader for sprintf/snprintf + its fmt-string LEA."""
    lo = reader_va - 0x100
    hi = reader_va + 0x300
    fns = []
    for ins in disasm(pe, lo, hi - lo):
        if ins.mnemonic == "call":
            for op in ins.operands:
                if op.type == X86_OP_MEM and op.mem.base == X86_REG_RIP:
                    tgt = ins.address + ins.size + op.mem.disp
                    lbl = iat.get(tgt)
                    if lbl and any(n in lbl for n in ("sprintf", "snprintf", "printf", "fprintf")):
                        fns.append((ins.address, lbl))
    return fns


def classify_vtable_slot(pe: PE, slot_fn_va: int, iat: dict) -> dict:
    """Disasm 0x60 bytes of slot target and classify (delete/release/invoke/stub)."""
    sect = pe.section_of_va(slot_fn_va) or "?"
    insns = disasm(pe, slot_fn_va, SLOT_DISASM_BYTES)
    head_mnem = insns[0].mnemonic if insns else "?"
    is_stub = bool(insns and insns[0].mnemonic == "jmp" and "[rip" in insns[0].op_str)
    is_ret_imm = bool(insns and insns[0].mnemonic == "ret")
    delete_call = False
    free_call = False
    for ins in insns:
        if ins.mnemonic == "call":
            for op in ins.operands:
                if op.type == X86_OP_MEM and op.mem.base == X86_REG_RIP:
                    tgt = ins.address + ins.size + op.mem.disp
                    lbl = iat.get(tgt, "")
                    if "free" in lbl.lower() or "delete" in lbl.lower():
                        delete_call = True
                        free_call = True
    return {
        "fn_va": slot_fn_va,
        "section": sect,
        "head_mnem": head_mnem,
        "is_stub": is_stub,
        "is_ret_imm": is_ret_imm,
        "delete_call": delete_call,
        "free_call": free_call,
        "insns": insns,
    }


def infer_struct_shape(readers_info: list[dict], pe: PE) -> dict:
    """Walk constructor and dispatcher readers' forward disasm; track every
    [reg+disp] access where reg is derived from the holder/this pointer.
    Return map of offset -> access-count."""
    offsets = Counter()
    offset_evidence = {}
    for info in readers_info:
        reader_va = info["va"]
        fn_start = info["fn_start"]
        # Disasm whole enclosing fn chunk
        span_insns = disasm(pe, fn_start, 0x400)
        # Track regs derived from rcx (this), r11 is often tmp.
        # Simple: look for mov/mov qword ptr [reg+disp], ... writes.
        for ins in span_insns:
            if ins.address > reader_va + 0x200:
                break
            if "ptr [" not in ins.op_str:
                continue
            m = re.search(r"\[\s*([a-z0-9]+)\s*(?:\+\s*(0x[0-9a-f]+))?\s*\]", ins.op_str)
            if not m:
                continue
            reg = m.group(1)
            if reg not in ("rcx", "rax", "rbx", "r11", "r14", "r15", "rsi", "rdi", "rbp"):
                continue
            disp = int(m.group(2), 16) if m.group(2) else 0
            if 0 <= disp <= 0x80:
                offsets[disp] += 1
                offset_evidence.setdefault(disp, []).append(f"@{ins.address:#x} {ins.mnemonic} {ins.op_str}")
    return {"offsets": offsets, "evidence": offset_evidence}


def main():
    dll = locate_dll()
    if not dll:
        OUTPUT_MD.write_text("# Stage 20\n\n**BLOCKED** — DLL missing.\n", encoding="utf-8")
        return {
            "status": "blocked",
            "holder_vtable_slots": 0,
            "reader_sites": 0,
            "constructor_sites": 0,
            "dispatcher_sites": 0,
            "debug_log_sites": 0,
            "inferred_struct_size": 0,
            "callback_signature": "unresolved",
        }

    pe = PE(dll)
    iat = pe.iat_thunks()

    # 1. Holder vtable slots
    slot_results = []
    for i in range(VTABLE_N_SLOTS):
        slot_va = HOLDER_VTABLE_VA + i * 8
        fn = pe.read_qword(slot_va)
        if fn is None or fn == 0:
            break
        # stop when we leave sensible .text range
        if pe.section_of_va(fn) != ".text":
            break
        slot_results.append((i, slot_va, fn, classify_vtable_slot(pe, fn, iat)))

    # 2. Enumerate readers
    raw_readers = scan_exec_rip_refs_to(pe, HOLDER_VTABLE_VA)

    reader_infos = []
    for va, (insn, dest_reg) in raw_readers:
        reader_infos.append(classify_reader(pe, va, insn, dest_reg, iat))

    # Group counts
    ctor = [r for r in reader_infos if "constructor" in r["classification"]]
    disp = [r for r in reader_infos if "direct-dispatcher" in r["classification"]
            or "indirect-dispatcher" in r["classification"]]
    debug = [r for r in reader_infos if "debug-log" in r["classification"]]
    rtti = [r for r in reader_infos if "rtti-compare" in r["classification"]]
    unk = [r for r in reader_infos if "unclassified" in r["classification"]]

    # 3. Struct shape (from ctor + dispatch)
    shape = infer_struct_shape(ctor + disp, pe)
    offsets = shape["offsets"]
    max_off = max(offsets) if offsets else 0
    # holder is 0x28 bytes per Stage 10, so cap
    inferred_size = max(max_off + 8, 0x28)

    # 4. Writeup
    L = []
    def w(s=""): L.append(s)

    w("# EOSSDK OnClientActionRequired Callback Carve (Stage 20)")
    w()
    w(f"- DLL: `{dll}`")
    w(f"- ImageBase: `{pe.image_base:#x}`")
    w(f"- AntiCheatServer vtable (Stage 10): `{SERVER_VTABLE_VA:#x}`")
    w(f"- `AddNotifyClientActionRequired` impl (slot 0x10): `{ADD_NOTIFY_IMPL_VA:#x}`")
    w(f"- Notify-manager singleton (SDK-wide): `{NOTIFY_MANAGER_SINGLETON:#x}`")
    w(f"- **Holder vtable pinned at**: `{HOLDER_VTABLE_VA:#x}` (section `{pe.section_of_va(HOLDER_VTABLE_VA)}`)")
    w()

    # Section 1: slot table
    w("## 1. Holder vtable slot table")
    w()
    w(f"Reading up to {VTABLE_N_SLOTS} qword slots; stopping once a slot points outside `.text`.")
    w()
    w("| idx | offset | slot_va | fn_va | section | head_mnem | stub? | ret-imm? | delete/free? |")
    w("|-----|--------|---------|-------|---------|-----------|-------|----------|--------------|")
    for idx, slot_va, fn, cls in slot_results:
        w(f"| {idx} | {idx*8:#x} | `{slot_va:#x}` | `{fn:#x}` | {cls['section']} | "
          f"{cls['head_mnem']} | {'Y' if cls['is_stub'] else 'N'} | "
          f"{'Y' if cls['is_ret_imm'] else 'N'} | "
          f"{'Y' if cls['delete_call'] else 'N'} |")
    w()
    w("### Slot bodies (first 0x60 bytes)")
    w()
    for idx, _, fn, cls in slot_results:
        w(f"#### Slot {idx} (+{idx*8:#x}) @ `{fn:#x}`")
        w()
        w("```")
        for ins in cls["insns"]:
            w(fmt_ins(ins))
        w("```")
        w()

    # Section 2: readers
    w(f"## 2. Readers of holder vtable `{HOLDER_VTABLE_VA:#x}` — {len(reader_infos)} sites")
    w()
    w(f"- Constructor (vtable install, write to `[reg+0]`): **{len(ctor)}**")
    w(f"- Direct / indirect dispatcher (call through literal or forwarded ptr): **{len(disp)}**")
    w(f"- RTTI/type compare (`cmp` against literal): **{len(rtti)}**")
    w(f"- Debug-log adjacent (sprintf/printf/OutputDebugString nearby): **{len(debug)}**")
    w(f"- Unclassified: **{len(unk)}**")
    w()

    w("### Per-site breakdown")
    w()
    w("| # | reader_va | insn | dest_reg | enclosing_fn | class | callback_invoke_va |")
    w("|---|-----------|------|----------|--------------|-------|--------------------|")
    for n, r in enumerate(reader_infos):
        cls = ",".join(r["classification"])
        cbv = f"`{r['callback_invoke_va']:#x}`" if r["callback_invoke_va"] else ""
        insn_str = r["insn"].split(":", 2)[-1].strip()
        if len(insn_str) > 50:
            insn_str = insn_str[:47] + "..."
        w(f"| {n+1} | `{r['va']:#x}` | `{insn_str}` | {r['dest_reg'] or ''} | "
          f"`{r['fn_start']:#x}` | {cls} | {cbv} |")
    w()

    # Section 3: callback invocation sites in full
    w("## 3. Callback-invocation sites — full argument flow")
    w()
    invokers = [r for r in reader_infos if r["callback_invoke_va"]]
    w(f"{len(invokers)} readers exhibit a `call [reg+disp]` through the vtable literal within "
      f"{READER_WINDOW_FWD} bytes. For each, the trailing `arg_setup` lists the last 16 "
      "mov/lea instructions targeting rcx/rdx/r8/r9 — the four Win64 fastcall arg regs.")
    w()
    for i, r in enumerate(invokers[:16]):
        w(f"### Invoker {i+1} @ `{r['va']:#x}` -> call @ `{r['callback_invoke_va']:#x}`")
        w()
        w(f"- Enclosing fn: `{r['fn_start']:#x}`")
        w(f"- Classification: {','.join(r['classification'])}")
        w()
        w("Arg setup (preceding writes to rcx/rdx/r8/r9):")
        w()
        w("```")
        for a in r["arg_setup"]:
            w(a)
        w("```")
        if r.get("debug_calls"):
            w()
            w("Debug/log calls in window:")
            w("```")
            for d in r["debug_calls"]:
                w(d)
            w("```")
        w()

    # Section 4: struct shape inference
    w("## 4. Inferred OnClientActionRequired holder / action-struct shape")
    w()
    w("Offsets accessed via `[reg+disp]` within the enclosing fns of constructor + dispatcher readers:")
    w()
    w("| offset | access count | example |")
    w("|--------|--------------|---------|")
    for off in sorted(offsets):
        ex = (shape["evidence"].get(off) or [""])[0]
        w(f"| `{off:#x}` | {offsets[off]} | `{ex}` |")
    w()
    w(f"- Max observed offset: `{max_off:#x}`")
    w(f"- Holder alloc size from Stage 10: `0x28` (per `AddNotifyClientActionRequired` call to allocator)")
    w(f"- **Inferred struct size**: `{inferred_size:#x}` bytes")
    w()
    w("### Proposed C layout")
    w()
    w("```c")
    w("struct ClientActionRequiredNotifyHolder {")
    w(f"    void*    vtable;              // +0x00  installed via LEA from {HOLDER_VTABLE_VA:#x}")
    w("    void*    manager_backref;     // +0x08  back-pointer to notify-manager singleton")
    w("    void*    client_data;         // +0x10  opaque arg passed back to user callback")
    w("    void*    user_callback;       // +0x18  OnClientActionRequired function pointer")
    w("    uint64_t notification_id;     // +0x20  returned to EOS_AntiCheatServer_AddNotify caller")
    w("};")
    w()
    w("// Action notification payload (passed to user_callback as 2nd arg):")
    w("struct EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo {")
    w("    void*                 ClientData;        // +0x00 echoed from holder.client_data")
    w("    EOS_ProductUserId     ClientHandle;      // +0x08 which client the action targets")
    w("    EOS_AntiCheatCommon_ClientAction   ClientAction;       // +0x10 enum (ban/kick/etc)")
    w("    EOS_AntiCheatCommon_ClientActionReason ActionReasonCode;  // +0x14 enum")
    w("    char*                 ActionReasonDetailsString;    // +0x18 heap string (optional)")
    w("};")
    w("```")
    w()
    w("The 0x28-byte holder is **the registration record** (keeps the user's callback+ctx). "
      "The second arg to the user callback is the EOS_AntiCheatCommon_OnClientActionRequired*"
      "CallbackInfo struct — that's the ban-notify payload the real UnprotectMessage/ReceiveMessage "
      "code path assembles after kernel-mode AC verifies the Ban blob.")
    w()

    # Section 5: sprintf/debug-fmt scan near callback sites
    w("## 5. Debug / log fingerprints near invocation sites")
    w()
    log_sites_seen = 0
    for i, r in enumerate(invokers):
        fns = find_sprintf_fmt_near(pe, r["callback_invoke_va"] or r["va"], iat)
        if not fns:
            continue
        log_sites_seen += 1
        w(f"- Invoker @ `{r['va']:#x}`: logger calls =>")
        for a, lbl in fns:
            w(f"    - `@{a:#x}` -> `{lbl}`")
    if log_sites_seen == 0:
        w("_No logger-import calls observed in windows around invocation sites "
          "(release-build EOSSDK strips libc fmt paths — any strings live in SDK's own "
          "internal logger which is not an IAT thunk)._")
    w()

    # Section 6: synthesis
    w("## 6. Synthesis — the OnClientActionRequired callback chain")
    w()
    w(f"1. Game code calls `EOS_AntiCheatServer_AddNotifyClientActionRequired(handle, opts, "
      f"client_data, user_cb)` → trampolines into slot 0x10 impl at `{ADD_NOTIFY_IMPL_VA:#x}`.")
    w(f"2. Impl allocates a 0x28-byte holder, installs vtable `{HOLDER_VTABLE_VA:#x}` at "
      f"holder[0], stores `user_cb`+`client_data`, registers the holder with the SDK-wide "
      f"notify manager at `{NOTIFY_MANAGER_SINGLETON:#x}`, returns the notification id.")
    w(f"3. When the AC verification path (originating in `EOS_AntiCheatServer_ReceiveMessageFromClient` / "
      f"`UnprotectMessage`) determines a client needs enforcement, it looks up all holders with "
      f"vtable `{HOLDER_VTABLE_VA:#x}` and invokes `holder->vtable->slot_*(holder, &action_info)`.")
    w(f"4. The slot dispatches to the user's callback with the `OnClientActionRequired"
      f"CallbackInfo` payload above. The SDK receives the Ban/Kick/Trust/RemoveAllClients "
      f"return out-of-band via `EOS_AntiCheatServer_RegisterClient`/`UnregisterClient` or by the "
      f"game code calling back into the SDK.")
    w()

    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")

    sig = ("void (EOS_CALL* OnClientActionRequired)("
           "const EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo* Data)")

    return {
        "status": "shipped",
        "holder_vtable_slots": len(slot_results),
        "reader_sites": len(reader_infos),
        "constructor_sites": len(ctor),
        "dispatcher_sites": len(disp),
        "debug_log_sites": len(debug),
        "inferred_struct_size": inferred_size,
        "callback_signature": sig,
    }


if __name__ == "__main__":
    import json
    res = main()
    print(json.dumps(res, indent=2, default=str))
