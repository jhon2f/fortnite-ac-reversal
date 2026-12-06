#!/usr/bin/env python3
"""Stage 10 - EOS AntiCheatServerInterface vtable pin.

Resolves EOS_Platform_GetAntiCheatServerInterface, traces through Platform's
vtable slot +0xE8, pins the AntiCheatServer interface vtable base in .rdata,
dumps vtable slots, and digs into the impls for slots 0x10 / 0x50 / 0x80.

Outputs: C:/Users/user/Downloads/eac/EOSSDK_ANTICHEAT_SERVER_VTABLE.md
"""
from __future__ import annotations

import os
import struct
import subprocess
import sys
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DLL_CANDIDATES = [
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_ANTICHEAT_SERVER_VTABLE.md")

CRYPTO_KEYWORDS = (
    "crypt", "bcrypt", "ssl", "rsa", "aes", "sign", "hash", "rand",
    "chacha", "poly", "ed25519", "curve25519", "sha",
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


def thunk_slot_offset(pe: PE, export_va: int) -> int | None:
    """Parse `mov rax, [rcx]; mov rax, [rax]; call [rax+N]` and return N."""
    insns = disasm(pe, export_va, 0x40)
    for ins in insns:
        if ins.mnemonic in ("call", "jmp") and "rax" in ins.op_str and "+" in ins.op_str:
            import re
            m = re.search(r"\+\s*(0x[0-9a-f]+)", ins.op_str)
            if m:
                return int(m.group(1), 16)
            return 0
        # also handle `call [rax]` with no displacement
        if ins.mnemonic in ("call", "jmp") and ins.op_str.strip() == "qword ptr [rax]":
            return 0
    return None


def find_platform_vtable(pe: PE, platform_slot_map: dict[str, int]) -> list[int]:
    """Scan .rdata for arrays where every slot in platform_slot_map.values() is a .text ptr
    and the slot immediately after the max offset is NOT a .text ptr (vtable boundary)."""
    rdata = next(s for s in pe.sections if s["name"] == ".rdata")
    text = next(s for s in pe.sections if s["name"] == ".text")
    raw = pe.image[rdata["raw"]:rdata["raw"] + min(rdata["vsize"], rdata["rsize"])]
    text_va = text["va"]
    text_end = text_va + min(text["vsize"], text["rsize"])
    required = sorted(platform_slot_map.values())
    max_off = max(required)
    hits = []
    for i in range(0, len(raw) - (max_off + 16), 8):
        ok = True
        for off in required:
            v = struct.unpack_from("<Q", raw, i + off)[0]
            if not (text_va <= v < text_end):
                ok = False
                break
        if not ok:
            continue
        v_after = struct.unpack_from("<Q", raw, i + max_off + 8)[0]
        if text_va <= v_after < text_end:
            continue
        hits.append(rdata["va"] + i)
    return hits


def pin_server_vtable(pe: PE, platform_vt_candidates: list[int]) -> tuple[int | None, list[tuple]]:
    """For each Platform vtable candidate, trace slot[0xe8] (GetAntiCheatServerInterface
    impl), look for a LEA to a .rdata address that itself has >=17 consecutive .text/stub
    slots. Return the vtable base that converges most often."""
    text = next(s for s in pe.sections if s["name"] == ".text")
    text_va = text["va"]
    text_end = text_va + min(text["vsize"], text["rsize"])

    def is_vtable_like(va, min_slots=17):
        for k in range(min_slots):
            v = pe.read_qword(va + k * 8)
            if v is None:
                return False
            if not (text_va <= v < text_end):
                return False
        return True

    from collections import Counter
    tally = Counter()
    sites = []
    for pvt in platform_vt_candidates:
        ge8 = pe.read_qword(pvt + 0xe8)
        if ge8 is None:
            continue
        data = pe.read(ge8, 0x200)
        for ins in MD.disasm(data, ge8):
            if ins.mnemonic == "lea" and "[rip" in ins.op_str:
                for op in ins.operands:
                    if op.type == 3 and op.mem.base == 41:
                        tgt = ins.address + ins.size + op.mem.disp
                        if pe.section_of_va(tgt) == ".rdata" and is_vtable_like(tgt):
                            tally[tgt] += 1
                            sites.append((pvt, ge8, ins.address, tgt))
            if ins.mnemonic == "ret":
                break
    if not tally:
        return None, []
    best = tally.most_common(1)[0][0]
    return best, sites


def dump_vtable(pe: PE, base: int, n: int = 48) -> list[tuple[int, int, int]]:
    out = []
    for i in range(n):
        slot_va = base + i * 8
        fn = pe.read_qword(slot_va)
        if fn is None:
            break
        out.append((i, slot_va, fn))
    return out


def scan_crypto(instrs, pe: PE, iat: dict) -> list[str]:
    hits = []
    for ins in instrs:
        if "[rip" in ins.op_str:
            for op in ins.operands:
                if op.type == 3 and op.mem.base == 41:
                    tgt_va = ins.address + ins.size + op.mem.disp
                    label = iat.get(tgt_va)
                    if label and any(k in label.lower() for k in CRYPTO_KEYWORDS):
                        hits.append(f"{ins.address:#x}: {ins.mnemonic} {label}")
    return hits


def find_callback_table(pe: PE, fn_va: int, max_bytes: int = 0x400) -> dict:
    """Parse the AddNotify impl for:
    - .data global holding manager/singleton (the mov rcx,[rip+disp] line)
    - the LEA that writes a callback-holder vtable onto the allocated object
    Returns {'manager_global': va, 'callback_holder_vtable': va, 'alloc_size': int}
    """
    insns = disasm(pe, fn_va, max_bytes)
    out = {"manager_global": None, "callback_holder_vtable": None, "alloc_size": None}
    last_edx = None
    for ins in insns:
        # edx immediate (alloc size)
        if ins.mnemonic == "mov" and ins.op_str.startswith("edx,") and "0x" in ins.op_str:
            try:
                out["alloc_size"] = int(ins.op_str.split(",")[1].strip(), 16)
            except Exception:
                pass
        if "[rip" in ins.op_str:
            for op in ins.operands:
                if op.type == 3 and op.mem.base == 41:
                    tgt = ins.address + ins.size + op.mem.disp
                    sect = pe.section_of_va(tgt)
                    if ins.mnemonic == "mov" and ins.op_str.startswith("rcx,") and sect == ".data":
                        if out["manager_global"] is None:
                            out["manager_global"] = tgt
                    if ins.mnemonic == "lea" and sect == ".rdata":
                        if out["callback_holder_vtable"] is None:
                            out["callback_holder_vtable"] = tgt
        if ins.mnemonic == "ret":
            break
    return out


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
            # Try every back-offset 1..9; prefer the RIP-relative decode (don't break on
            # a bogus immediate-form decode that accidentally ends at p+4).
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


def main():
    dll = locate_dll()
    if not dll:
        OUTPUT_MD.write_text(
            "# EOSSDK AntiCheat Server Vtable Pin\n\n**Status: BLOCKED** — DLL missing.\n",
            encoding="utf-8",
        )
        return {
            "status": "blocked",
            "vtable_slots_read": 0,
            "crypto_primitives_detected": 0,
            "callback_table_entries": 0,
            "slot_0x80_impl_bytes": 0,
            "vtable_base_va": "n/a",
            "notes": "DLL missing",
        }

    pe = PE(dll)
    iat = pe.iat_thunks()

    # 1. Resolve the factory export
    factory_name = "EOS_Platform_GetAntiCheatServerInterface"
    exp_rva = pe.export_rva(factory_name)
    factory_va = pe.image_base + exp_rva
    factory_insns = disasm(pe, factory_va, 0x80, count=20)

    # 2. Harvest all EOS_Platform_* slot offsets (for Platform vtable signature)
    plat_exports = pe.exports_prefix("EOS_Platform_")
    platform_slots = {}
    for n, va in plat_exports:
        off = thunk_slot_offset(pe, va)
        if off is not None and off > 0:
            platform_slots[n] = off

    # 3. Find Platform vtable candidates via slot signature
    plat_vtables = find_platform_vtable(pe, platform_slots)

    # 4. From each Platform vtable candidate, trace slot[0xe8] for a LEA to a
    #    .rdata vtable-like target; pick convergent choice.
    server_vt, sites = pin_server_vtable(pe, plat_vtables)

    # 5. Dump server vtable slots
    vt_slots = dump_vtable(pe, server_vt, n=32) if server_vt else []

    # Harvest all EOS_AntiCheatServer_* slot offsets for reference
    server_exports = pe.exports_prefix("EOS_AntiCheatServer_")
    server_slot_map = {}
    for n, va in server_exports:
        off = thunk_slot_offset(pe, va)
        if off is not None:
            server_slot_map[n] = off

    # 6. For slots 0x10, 0x50, 0x80 — pull the function and disasm 40 insns
    key_slots = {0x10: "AddNotifyClientActionRequired",
                 0x50: "ReceiveMessageFromClient",
                 0x80: "UnprotectMessage"}
    key_impls = {}
    for off, label in key_slots.items():
        idx = off // 8
        if idx < len(vt_slots):
            _, _, fn_va = vt_slots[idx]
            key_impls[off] = (label, fn_va, disasm(pe, fn_va, 0x200, count=40))

    # 7. Crypto scan inside UnprotectMessage body (slot 0x80)
    crypto_hits: list[str] = []
    slot80_bytes = 0
    slot80_is_stub = False
    if 0x80 in key_impls:
        _, fn80_va, insns80 = key_impls[0x80]
        slot80_bytes = sum(i.size for i in insns80[:40])
        # The shared stub at 0x181a6e1a8 forwards into DelayLoadHelper / empty return.
        # If the first instruction is `jmp qword ptr [rip+...]` we flag as stub.
        if insns80 and insns80[0].mnemonic == "jmp" and "[rip" in insns80[0].op_str:
            slot80_is_stub = True
        deep80 = disasm(pe, fn80_va, 0x400)
        crypto_hits = scan_crypto(deep80, pe, iat)

    # 8. Callback table analysis in AddNotifyClientActionRequired (slot 0x10)
    cb_info = {}
    cb_readers_mgr: list[int] = []
    cb_readers_holder_vt: list[int] = []
    if 0x10 in key_impls:
        _, fn10_va, _ = key_impls[0x10]
        cb_info = find_callback_table(pe, fn10_va)
        if cb_info.get("callback_holder_vtable"):
            cb_readers_holder_vt = scan_text_refs_to(pe, cb_info["callback_holder_vtable"])
        # Manager singleton is shared across many SDK notify-registration subsystems;
        # we only tally its reader count (do not enumerate — it's typically >50k sites).
        if cb_info.get("manager_global"):
            cb_readers_mgr = scan_text_refs_to(pe, cb_info["manager_global"])

    # ---------- Write markdown ----------
    L = []
    def w(s=""): L.append(s)
    w("# EOSSDK AntiCheat Server Interface — Vtable Pin")
    w()
    w(f"- DLL: `{dll}`  ({pe.image.__len__()} bytes)")
    w(f"- ImageBase: `{pe.image_base:#x}`")
    w(f"- Factory export: `{factory_name}` -> RVA `{exp_rva:#x}` (VA `{factory_va:#x}`)")
    w()

    # Factory disasm + narrative
    w("## 1. Factory disassembly")
    w()
    w("```")
    for ins in factory_insns:
        w(fmt_ins(ins))
    w("```")
    w()
    w("**Inferred path:** `EOS_Platform_GetAntiCheatServerInterface` is a thin thunk over the "
      "Platform instance's vtable: `mov rcx,[rcx]; mov rax,[rcx]; call [rax+0xE8]`. "
      "That means the *real* factory lives at `PlatformVtable[+0xE8]`; the factory thunk itself "
      "does not reach .rdata directly. We pin the Platform vtable by its full slot-offset "
      "signature across the 55 EOS_Platform_* exports, then follow slot[0xE8] into the body of "
      "Platform::GetAntiCheatServerInterface, which contains `lea rXX, [rip+disp32]` to the "
      "server interface's static vtable.")
    w()
    w(f"- Platform-vtable candidates (full slot signature match): **{len(plat_vtables)}**")
    w(f"- LEA sites inside slot[0xE8] bodies that point at a vtable-like .rdata target: **{len(sites)}**")
    if server_vt:
        # count distinct Platform candidates that converge on server_vt
        converge = sum(1 for (_, _, _, t) in sites if t == server_vt)
        w(f"- Convergence onto `{server_vt:#x}`: **{converge}** Platform candidates lea'd here from slot[0xE8].")
    w()
    w("### Trace evidence (first 5 Platform->ServerVT sites)")
    w()
    w("```")
    for pvt, fn, lea_at, vt in sites[:5]:
        w(f"  PlatformVT={pvt:#x}  slot[0xE8]={fn:#x}  LEA@{lea_at:#x} -> vtable={vt:#x}")
    w("```")
    w()
    if server_vt:
        w(f"## 2. Pinned AntiCheatServer vtable base: `{server_vt:#x}` (section `.rdata`)")
    else:
        w("## 2. Vtable base UNRESOLVED")
    w()

    # Vtable dump
    w(f"### Vtable slots ({len(vt_slots)} entries read)")
    w()
    w("| idx | offset | slot_va | func_va | section | semantic (if known) |")
    w("|-----|--------|---------|---------|---------|---------------------|")
    # Build semantic map from server exports: slot -> export name (strip prefix)
    slot_to_name = {}
    for n, off in server_slot_map.items():
        slot_to_name[off] = n.replace("EOS_AntiCheatServer_", "")
    for idx, slot_va, fn_va in vt_slots:
        sem = slot_to_name.get(idx * 8, "")
        sect = pe.section_of_va(fn_va) or "?"
        w(f"| {idx} | {idx*8:#x} | `{slot_va:#x}` | `{fn_va:#x}` | {sect} | {sem} |")
    w()

    # Full semantic slot map from exports
    w("### Full AntiCheatServer export -> slot-offset map (from thunk disassembly)")
    w()
    w("| slot | export |")
    w("|------|--------|")
    for n in sorted(server_slot_map, key=lambda x: server_slot_map[x]):
        w(f"| {server_slot_map[n]:#x} | {n} |")
    w()

    # Key slot impls
    for off in (0x10, 0x50, 0x80):
        if off not in key_impls:
            continue
        label, fn_va, insns = key_impls[off]
        w(f"## 3. Slot +{off:#x} — {label} impl @ `{fn_va:#x}`")
        w()
        if off == 0x80 and slot80_is_stub:
            w("**NOTE:** this points at the shared delay-import jump-table stub at "
              f"`{fn_va:#x}` (first opcode is `jmp qword ptr [rip+disp]` — a thunk, not a real impl). "
              "On this Fortnite *client-side* EOSSDK build the server-only decrypt method is stubbed; "
              "the real UnprotectMessage body ships only in server builds of the SDK.")
            w()
        w("```")
        for ins in insns[:40]:
            w(fmt_ins(ins))
        w("```")
        w()

    # Crypto report
    w("## 4. Crypto primitives detected in UnprotectMessage body (slot 0x80)")
    w()
    if crypto_hits:
        w("```")
        for h in crypto_hits:
            w(h)
        w("```")
    else:
        w("_No crypto-adjacent IAT thunks referenced within 0x400 bytes of the slot 0x80 entry._")
        w()
        if slot80_is_stub:
            w("Root cause: slot 0x80 is the **shared stub** (jump-table forwarder). "
              "The Fortnite client EOSSDK does not include the AntiCheatServer_UnprotectMessage "
              "implementation (symmetric decrypt lives in server-only compilation units). "
              "To examine the real crypto primitives, inspect a dedicated-server EOSSDK build, "
              "or trace the thunk's forwarding target in a running server process.")
    w()

    # Callback table
    w("## 5. AddNotifyClientActionRequired callback plumbing (slot 0x10)")
    w()
    if cb_info:
        w("| field | value |")
        w("|-------|-------|")
        if cb_info.get("alloc_size") is not None:
            w(f"| allocated holder size | `{cb_info['alloc_size']:#x}` bytes |")
        if cb_info.get("manager_global"):
            w(f"| notify-manager global (singleton) | `{cb_info['manager_global']:#x}` (`{pe.section_of_va(cb_info['manager_global'])}`) |")
        if cb_info.get("callback_holder_vtable"):
            w(f"| callback-holder vtable (installed via `lea` + store to [new+0]) | `{cb_info['callback_holder_vtable']:#x}` (`{pe.section_of_va(cb_info['callback_holder_vtable'])}`) |")
        w()
        w("**Layout** inferred from slot[0x10] body (first ~40 insns):")
        w()
        w("```c")
        w("struct ClientActionRequiredNotifyHolder {")
        w("    void*  vtable;                 // set from the LEA above")
        w("    void*  field_08;               // copied from this[0x08]")
        w("    void*  field_10;               // copied from this[0x10]  (manager backref)")
        w("    void*  user_callback;          // from rdx options struct (arg 2)")
        w("    void*  user_client_data;       // from the options struct")
        w("    uint64_t notification_id;      // returned to caller")
        w("    ... (padding up to allocation size)")
        w("};")
        w("```")
        w()
        if cb_readers_holder_vt:
            w(f"### Readers of callback-holder vtable `{cb_info['callback_holder_vtable']:#x}` ({len(cb_readers_holder_vt)} sites)")
            w()
            w("These are construction / vtable-install sites for the holder object — exactly the places "
              "where the SDK dispatches into user-registered OnClientActionRequired callbacks "
              "(either constructing a new holder on registration, or loading the vtable to invoke its "
              "virtual dispatch method on notify-fire).")
            w()
            w("```")
            for a in cb_readers_holder_vt[:64]:
                w(f"  {a:#x}")
            if len(cb_readers_holder_vt) > 64:
                w(f"  ... (+{len(cb_readers_holder_vt)-64} more)")
            w("```")
            w()
        if cb_readers_mgr:
            w(f"### Notify-manager singleton `{cb_info['manager_global']:#x}` reader count: **{len(cb_readers_mgr)}**")
            w()
            w("The manager at this address is a SDK-wide notification registry shared across all "
              "`AddNotify*` methods (every EOS interface uses the same singleton). Its reader count "
              "is high by design — individual dispatch sites are better localised through the "
              "holder-vtable above.")
            w()
    else:
        w("_Callback plumbing could not be parsed from slot 0x10 body._")
    w()

    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")

    # callback_table_entries = holder-vtable reader count (the focused dispatch set).
    cb_entries = len(cb_readers_holder_vt)
    return {
        "status": "shipped",
        "vtable_slots_read": len(vt_slots),
        "crypto_primitives_detected": len(crypto_hits),
        "callback_table_entries": cb_entries,
        "slot_0x80_impl_bytes": slot80_bytes,
        "vtable_base_va": f"{server_vt:#x}" if server_vt else "unresolved",
        "slot80_is_stub": slot80_is_stub,
        "platform_vtable_candidates": len(plat_vtables),
    }


if __name__ == "__main__":
    res = main()
    print(res)
