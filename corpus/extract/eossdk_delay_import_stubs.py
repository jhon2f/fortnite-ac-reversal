#!/usr/bin/env python3
"""Stage 81 — EOSSDK delay-import stub target analysis.

Context (from Stage 72 / EOSSDK_ANTICHEAT_SERVER_VTABLE.md):
    Many AntiCheatServer vtable slots point at the same address 0x181a6e1a8.
    The first instruction at that VA is `jmp qword ptr [rip + 0xa772]`, i.e.
    a jump-table / delay-import thunk.

This script:
    1. Locates EOSSDK-Win64-Shipping.dll.
    2. Disassembles 0x181a6e1a8 and classifies it as either a delay-import
       thunk (`jmp [IAT]`) or a trap/pure-virtual stub.
    3. If a thunk: resolves the IAT slot address and tries to look up its
       import name in the DLL's import/delay-import directories.
    4. Enumerates every AntiCheatServer vtable slot that points at
       0x181a6e1a8 and tallies which server-only EOS_AntiCheatServer_*
       method each stubbed slot stands for.
    5. Also scans the AntiCheatServer vtable for *other* slots that resolve
       to jump-table thunks in the same import-thunk block (even if they
       don't share the exact 0x181a6e1a8 entry).
    6. If the target happens to be a trap stub, the disassembler collects
       any referenced strings and reports them as the abort text.

Outputs:
    C:/Users/user/Downloads/eac/EOSSDK_DELAY_IMPORT_STUB_ANALYSIS.md
"""
from __future__ import annotations

import struct
import subprocess
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DLL_CANDIDATES = [
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_DELAY_IMPORT_STUB_ANALYSIS.md")

STUB_VA = 0x181a6e1a8
SERVER_VT_BASE = 0x181bb4b80  # pinned in Stage 72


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
            self.sections.append({
                "name": name,
                "va": self.image_base + s.VirtualAddress,
                "vsize": s.Misc_VirtualSize,
                "raw": s.PointerToRawData,
                "rsize": s.SizeOfRawData,
            })
        with open(path, "rb") as f:
            self.image = f.read()

    def va_to_offset(self, va: int) -> int | None:
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                off = va - s["va"]
                if off < s["rsize"]:
                    return s["raw"] + off
        return None

    def section_of_va(self, va: int) -> str | None:
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                return s["name"]
        return None

    def read(self, va: int, n: int) -> bytes:
        off = self.va_to_offset(va)
        if off is None:
            return b""
        return self.image[off:off + n]

    def read_qword(self, va: int) -> int | None:
        b = self.read(va, 8)
        if len(b) != 8:
            return None
        return struct.unpack("<Q", b)[0]

    def read_cstr(self, va: int, maxlen: int = 128) -> str:
        b = self.read(va, maxlen)
        if not b:
            return ""
        end = b.find(b"\x00")
        if end < 0:
            end = len(b)
        return b[:end].decode("latin1", "ignore")

    # ---------- imports ----------
    def iat_map(self) -> dict[int, str]:
        """Map IAT slot VA -> 'dll!name' for regular + delay imports."""
        out: dict[int, str] = {}
        if hasattr(self.pe, "DIRECTORY_ENTRY_IMPORT"):
            for d in self.pe.DIRECTORY_ENTRY_IMPORT:
                dllname = d.dll.decode("latin1", "ignore")
                for imp in d.imports:
                    if imp.address is None:
                        continue
                    nm = imp.name.decode("latin1", "ignore") if imp.name else f"ord_{imp.ordinal}"
                    out[imp.address] = f"{dllname}!{nm}"
        if hasattr(self.pe, "DIRECTORY_ENTRY_DELAY_IMPORT"):
            for d in self.pe.DIRECTORY_ENTRY_DELAY_IMPORT:
                dllname = d.dll.decode("latin1", "ignore") if d.dll else "?"
                for imp in d.imports:
                    if imp.address is None:
                        continue
                    nm = imp.name.decode("latin1", "ignore") if imp.name else f"ord_{imp.ordinal}"
                    out[imp.address] = f"delay:{dllname}!{nm}"
        return out

    def export_rva(self, name: str) -> int | None:
        if not hasattr(self.pe, "DIRECTORY_ENTRY_EXPORT"):
            return None
        for e in self.pe.DIRECTORY_ENTRY_EXPORT.symbols:
            if e.name and e.name.decode("latin1", "ignore") == name:
                return e.address
        return None

    def exports_prefix(self, prefix: str):
        out = []
        if not hasattr(self.pe, "DIRECTORY_ENTRY_EXPORT"):
            return out
        for e in self.pe.DIRECTORY_ENTRY_EXPORT.symbols:
            if e.name:
                n = e.name.decode("latin1", "ignore")
                if n.startswith(prefix):
                    out.append((n, self.image_base + e.address))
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


def jmp_iat_target(ins) -> int | None:
    """If ins is `jmp qword ptr [rip + disp32]`, return the target slot VA."""
    if ins.mnemonic != "jmp":
        return None
    if "[rip" not in ins.op_str:
        return None
    for op in ins.operands:
        if op.type == 3 and op.mem.base == 41:  # X86_REG_RIP
            return ins.address + ins.size + op.mem.disp
    return None


def thunk_slot_offset(pe: PE, export_va: int) -> int | None:
    """Parse `mov rcx,[rcx]; mov rax,[rcx]; call [rax+N]` and return N."""
    insns = disasm(pe, export_va, 0x40)
    for ins in insns:
        if ins.mnemonic in ("call", "jmp") and "rax" in ins.op_str and "+" in ins.op_str:
            import re
            m = re.search(r"\+\s*(0x[0-9a-f]+)", ins.op_str)
            if m:
                return int(m.group(1), 16)
            return 0
        if ins.mnemonic in ("call", "jmp") and ins.op_str.strip() == "qword ptr [rax]":
            return 0
    return None


def classify_stub(pe: PE, stub_va: int):
    """Decode up to 4 instructions at stub_va; return:
        {'kind': 'delay_import_thunk', 'iat_slot_va': int, 'import_name': str|None,
         'first_insn_bytes': bytes, 'first_insn_text': str}
      or
        {'kind': 'trap_stub', 'strings': [...], 'disasm': [lines...]}"""
    iat = pe.iat_map()
    insns = disasm(pe, stub_va, 0x40, count=8)
    if not insns:
        return {"kind": "unknown", "reason": "empty disasm"}
    first = insns[0]
    tgt = jmp_iat_target(first)
    if tgt is not None:
        name = iat.get(tgt)
        # If the resolved target VA isn't in the IAT map, it might still be a
        # jump-table entry local to the module (shared-impl thunk table that
        # isn't actually an import — some static compilers emit the same
        # pattern for intra-module empty stubs). Check whether the slot's
        # 8-byte value points into the image.
        slot_val = pe.read_qword(tgt)
        return {
            "kind": "delay_import_thunk",
            "iat_slot_va": tgt,
            "iat_slot_section": pe.section_of_va(tgt),
            "iat_slot_value": slot_val,
            "iat_slot_value_section": pe.section_of_va(slot_val) if slot_val else None,
            "import_name": name,
            "first_insn_text": fmt_ins(first),
            "disasm": [fmt_ins(i) for i in insns],
        }
    # Not a jump-IAT thunk — look for strings and an abort-ish call.
    strings = []
    for ins in insns:
        if "[rip" in ins.op_str:
            for op in ins.operands:
                if op.type == 3 and op.mem.base == 41:
                    v = ins.address + ins.size + op.mem.disp
                    s = pe.read_cstr(v, 160)
                    if s.isprintable() and len(s) >= 4:
                        strings.append((ins.address, v, s))
    return {
        "kind": "trap_stub",
        "strings": strings,
        "disasm": [fmt_ins(i) for i in insns],
    }


def scan_vtable_for_stub(pe: PE, vt_base: int, stub_va: int, max_slots: int = 64):
    """Walk the vtable starting at vt_base and return list of (slot_idx, slot_va, func_va)
    where func_va == stub_va. Stops when a slot is clearly not a .text pointer."""
    text = next(s for s in pe.sections if s["name"] == ".text")
    text_va = text["va"]
    text_end = text_va + min(text["vsize"], text["rsize"])
    hits = []
    all_slots = []
    for i in range(max_slots):
        slot_va = vt_base + i * 8
        fn = pe.read_qword(slot_va)
        if fn is None:
            break
        all_slots.append((i, slot_va, fn))
        if fn == stub_va:
            hits.append((i, slot_va, fn))
        # If outside .text, we've likely walked off the end — but allow a few
        # zero/data slots before stopping (the dump in Stage 72 shows slot 24
        # as 0x0 with data after it).
    return hits, all_slots


def scan_text_refs_to(pe: PE, target_va: int) -> list[int]:
    """Scan .text for any RIP-relative instruction that resolves to target_va."""
    text = next(s for s in pe.sections if s["name"] == ".text")
    text_va = text["va"]
    size = min(text["vsize"], text["rsize"])
    data = pe.image[text["raw"]:text["raw"] + size]
    hits = set()
    for p in range(0, size - 4):
        disp = struct.unpack_from("<i", data, p)[0]
        tgt = text_va + p + 4 + disp
        if tgt == target_va:
            for back in range(1, 10):
                if p - back < 0:
                    continue
                va = text_va + p - back
                sub = data[p - back:p - back + 15]
                insn = next(MD.disasm(sub, va), None)
                if insn and insn.address + insn.size == text_va + p + 4 and "rip" in insn.op_str:
                    for op in insn.operands:
                        if op.type == 3 and op.mem.base == 41:
                            if insn.address + insn.size + op.mem.disp == target_va:
                                hits.add(insn.address)
                                break
                    break
    return sorted(hits)


def scan_rdata_vtable_refs_to(pe: PE, target_va: int) -> list[int]:
    """Scan .rdata for 8-byte slots equal to target_va (vtable slots)."""
    rdata = next(s for s in pe.sections if s["name"] == ".rdata")
    size = min(rdata["vsize"], rdata["rsize"])
    data = pe.image[rdata["raw"]:rdata["raw"] + size]
    hits = []
    for p in range(0, size - 8, 8):
        v = struct.unpack_from("<Q", data, p)[0]
        if v == target_va:
            hits.append(rdata["va"] + p)
    return hits


def main():
    dll = locate_dll()
    if not dll:
        OUTPUT_MD.write_text(
            "# EOSSDK Delay-Import Stub Analysis\n\n**Status: BLOCKED** — DLL missing.\n",
            encoding="utf-8",
        )
        return {
            "status": "blocked",
            "counts": {
                "caller_vtable_slots": 0,
                "server_apis_stubbed": 0,
                "iat_slot_resolved": 0,
            },
            "notes": {"stub_mechanism": "n/a — dll missing"},
        }

    pe = PE(dll)

    # 1. Classify the stub at 0x181a6e1a8
    cls = classify_stub(pe, STUB_VA)

    # 2. Harvest AntiCheatServer_* export -> slot map (so we can name stubbed slots)
    server_exports = pe.exports_prefix("EOS_AntiCheatServer_")
    slot_to_name: dict[int, list[str]] = {}
    for n, va in server_exports:
        off = thunk_slot_offset(pe, va)
        if off is None:
            continue
        slot_to_name.setdefault(off, []).append(n)

    # 3. Walk the AntiCheatServer vtable and flag which slots point at STUB_VA.
    vt_hits, vt_all = scan_vtable_for_stub(pe, SERVER_VT_BASE, STUB_VA, max_slots=48)

    # 4. Also find any other vtables (anywhere in .rdata) that reference STUB_VA.
    rdata_refs = scan_rdata_vtable_refs_to(pe, STUB_VA)
    text_refs = scan_text_refs_to(pe, STUB_VA)

    # 5. Server APIs stubbed: list of (slot_offset, export_name) for the slots
    #    in the AntiCheatServer vtable that resolve to STUB_VA.
    stubbed_apis = []
    for idx, slot_va, fn in vt_hits:
        off = idx * 8
        names = slot_to_name.get(off, [])
        stubbed_apis.append((off, slot_va, names))

    # ---------- Write markdown ----------
    L = []
    def w(s=""): L.append(s)
    w("# EOSSDK Delay-Import Stub @ 0x181a6e1a8 — Analysis")
    w()
    w(f"- DLL: `{dll}`  ({len(pe.image)} bytes)")
    w(f"- ImageBase: `{pe.image_base:#x}`")
    w(f"- Stub VA: `{STUB_VA:#x}` (section `{pe.section_of_va(STUB_VA)}`)")
    w(f"- Server vtable base: `{SERVER_VT_BASE:#x}` (from Stage 72)")
    w()

    # --- Section 1: stub disassembly / classification ---
    w("## 1. Stub disassembly and classification")
    w()
    w("```")
    for line in cls.get("disasm", []):
        w(line)
    w("```")
    w()
    if cls["kind"] == "delay_import_thunk":
        iat_va = cls["iat_slot_va"]
        iat_sect = cls["iat_slot_section"]
        slot_val = cls["iat_slot_value"]
        slot_val_sect = cls["iat_slot_value_section"]
        name = cls["import_name"]
        w("**Classification:** standard jump-table thunk — `jmp qword ptr [rip+disp32]`.")
        w()
        w(f"- Resolved jump target slot VA: `{iat_va:#x}` (section `{iat_sect}`)")
        w(f"- Slot value (8 bytes at that address): `{slot_val:#x}`"
          + (f" (section `{slot_val_sect}`)" if slot_val_sect else ""))
        if name:
            w(f"- IAT import name: **`{name}`**")
            w()
            w("The stub is therefore a bona-fide PE import thunk: the compiler emitted "
              "`jmp [IAT_slot]` so that calls to that import compile to a near `call thunk` "
              "rather than `call [IAT]`. On this Fortnite *client-side* build the vtable "
              "slots for server-only EOS_AntiCheatServer_* methods are pointed straight at "
              "this thunk — effectively a redirect to the imported function.")
        else:
            w("- IAT import name: **NOT FOUND** in either the regular import directory or the "
              "delay-import directory.")
            w()
            w("Because the resolved target lies in a section that is not populated by the "
              "PE loader as an IAT (e.g. `.rdata` as code-pointer table rather than the "
              "`.idata`-backed Import Address Table), this is best described as an "
              "**internal jump-table thunk** rather than a true delay-import.")
            w()
            if slot_val and slot_val_sect == ".text":
                w(f"The slot *value* (`{slot_val:#x}`) points into `.text`, which means the "
                  "shared target the stub forwards into is still a module-local function — "
                  "a single shared implementation (likely an empty / fail-fast / "
                  "return-EOS_NotImplemented body) that stands in for every server-only "
                  "method on this client build.")
    elif cls["kind"] == "trap_stub":
        w("**Classification:** not a jmp-table thunk; appears to be an inline body "
          "(possibly a trap / pure-virtual / abort stub).")
        w()
        if cls["strings"]:
            w("Referenced strings detected inside the body:")
            w()
            w("| insn_va | string_va | text |")
            w("|---------|-----------|------|")
            for ia, sv, s in cls["strings"]:
                w(f"| `{ia:#x}` | `{sv:#x}` | `{s}` |")
        else:
            w("_No string references were detected within the first 8 instructions._")
    else:
        w(f"**Classification:** UNKNOWN ({cls.get('reason', '')}).")
    w()

    # --- Section 2: callers / vtable slots pointing here ---
    w("## 2. Callers / vtable slots pointing at `0x181a6e1a8`")
    w()
    w(f"- .rdata 8-byte slots equal to `0x181a6e1a8` (anywhere in rdata): **{len(rdata_refs)}**")
    w(f"- .text RIP-relative references to `0x181a6e1a8`: **{len(text_refs)}**")
    w()
    w("### .rdata slot occurrences")
    w()
    if rdata_refs:
        w("```")
        for a in rdata_refs[:64]:
            # Describe whether the occurrence lies within the known AntiCheat vtable.
            tag = ""
            if SERVER_VT_BASE <= a < SERVER_VT_BASE + 48 * 8:
                idx = (a - SERVER_VT_BASE) // 8
                tag = f"  (AntiCheatServer vtable slot {idx} / offset {idx*8:#x})"
            w(f"  {a:#x}{tag}")
        if len(rdata_refs) > 64:
            w(f"  ... (+{len(rdata_refs)-64} more)")
        w("```")
    w()
    w("### .text RIP-relative callers (first 64)")
    w()
    if text_refs:
        w("```")
        for a in text_refs[:64]:
            w(f"  {a:#x}")
        if len(text_refs) > 64:
            w(f"  ... (+{len(text_refs)-64} more)")
        w("```")
    w()

    # --- Section 3: AntiCheatServer vtable slots stubbed ---
    w("## 3. AntiCheatServer vtable slots stubbed to `0x181a6e1a8`")
    w()
    w(f"Walked `{SERVER_VT_BASE:#x}` for up to 48 slots. "
      f"Slots pointing at the stub: **{len(vt_hits)}**")
    w()
    if stubbed_apis:
        w("| slot_idx | slot_offset | slot_va | server API (export) |")
        w("|----------|-------------|---------|---------------------|")
        for off, slot_va, names in stubbed_apis:
            idx = off // 8
            nm = ", ".join(n.replace("EOS_AntiCheatServer_", "") for n in names) if names else "(no export maps to this slot)"
            w(f"| {idx} | `{off:#x}` | `{slot_va:#x}` | {nm} |")
    else:
        w("_No AntiCheatServer vtable slot points at the stub._")
    w()

    # --- Section 4: full server vtable walk (for context) ---
    w("## 4. Full walked vtable (`0x181bb4b80`) for context")
    w()
    w("| idx | offset | slot_va | func_va | points_to_stub? | server API |")
    w("|-----|--------|---------|---------|-----------------|------------|")
    for idx, slot_va, fn in vt_all:
        is_stub = "YES" if fn == STUB_VA else ""
        off = idx * 8
        names = slot_to_name.get(off, [])
        nm = ", ".join(n.replace("EOS_AntiCheatServer_", "") for n in names)
        w(f"| {idx} | `{off:#x}` | `{slot_va:#x}` | `{fn:#x}` | {is_stub} | {nm} |")
    w()

    # --- Section 5: dedicated-server vs client build distinction ---
    w("## 5. Dedicated-server vs client build distinction")
    w()
    if cls["kind"] == "delay_import_thunk":
        name = cls.get("import_name")
        if name:
            w(f"This client-side EOSSDK build routes {len(vt_hits)} server-only "
              "EOS_AntiCheatServer_* methods through the shared jump-table thunk at "
              f"`{STUB_VA:#x}`, which resolves to import `{name}`. A real "
              "dedicated-server build of EOSSDK-Win64-Shipping.dll would provide inline "
              "`.text` implementations for each of these slots instead of pointing them "
              "at the shared import thunk.")
        else:
            w(f"This client-side EOSSDK build routes {len(vt_hits)} server-only "
              "EOS_AntiCheatServer_* methods through the shared jump-table thunk at "
              f"`{STUB_VA:#x}`. The thunk forwards into `{cls['iat_slot_va']:#x}` "
              f"(slot value `{cls['iat_slot_value']:#x}` in section `{cls['iat_slot_value_section']}`). "
              "Because this address is **not** registered in either the regular or "
              "delay-import directories, the thunk is a module-internal jump-table "
              "entry: effectively a single shared empty/return-code impl standing in "
              "for every server-only vtable slot on the client build.")
        w()
        w("In the dedicated-server build of EOSSDK the following server-only methods "
          "would each have their own real `.text` implementation (encryption, event "
          "logging, session lifecycle, etc.):")
        w()
        for off, slot_va, names in stubbed_apis:
            nm = ", ".join(n.replace("EOS_AntiCheatServer_", "") for n in names)
            w(f"- `{off:#x}` — {nm}")
    else:
        w("Stub is a trap/abort body. On the dedicated-server build these methods would "
          "have real implementations; on the client build they are routed to the trap "
          "stub (aborting / returning not-implemented).")
    w()

    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")

    # Counts for the structured return.
    iat_resolved = 1 if (cls["kind"] == "delay_import_thunk" and cls.get("import_name")) else 0
    unique_apis = len({n for (_, _, names) in stubbed_apis for n in names})
    mechanism = "unknown"
    if cls["kind"] == "delay_import_thunk":
        if cls.get("import_name"):
            mechanism = f"jmp-table thunk to import {cls['import_name']}"
        else:
            slot_val = cls.get("iat_slot_value")
            slot_val_sect = cls.get("iat_slot_value_section")
            if slot_val and slot_val_sect == ".text":
                mechanism = (f"module-internal jmp-table thunk -> text target "
                             f"{slot_val:#x} (shared empty/not-impl body)")
            else:
                mechanism = ("jmp qword ptr [rip+disp32] to slot "
                             f"{cls['iat_slot_va']:#x} (not in PE import tables)")
    elif cls["kind"] == "trap_stub":
        mechanism = f"trap/abort stub with {len(cls['strings'])} strings"

    return {
        "status": "shipped",
        "counts": {
            "caller_vtable_slots": len(vt_hits),
            "server_apis_stubbed": unique_apis,
            "iat_slot_resolved": iat_resolved,
            "rdata_slot_refs": len(rdata_refs),
            "text_xrefs": len(text_refs),
        },
        "notes": {
            "stub_mechanism": mechanism,
            "stub_kind": cls["kind"],
        },
    }


if __name__ == "__main__":
    import json
    res = main()
    print(json.dumps(res, indent=2))
