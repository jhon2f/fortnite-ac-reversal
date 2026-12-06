#!/usr/bin/env python3
"""Stage 112 - EOS_Platform interface-tree carve.

Prior stages pinned the AntiCheatServer sub-interface (stage 10) and the full
AntiCheatServer impl vtable (stages 61, 66, 72). This stage generalises the
stage-10 trick to every EOS_Platform_Get*Interface factory thunk and emits the
full Platform-level interface tree:

  1. Locate EOSSDK-Win64-Shipping.dll.
  2. Enumerate every EOS_Platform_Get*Interface export (Auth, Lobby, P2P,
     Sessions, Stats, Leaderboards, Achievements, Connect, UserInfo,
     UserPermissions, Metrics, RTC, Ecom, Friends, Presence, UI, Logging,
     AntiCheatClient / AntiCheatServer / AntiCheatCommon, PlayerDataStorage,
     TitleStorage, Mods, CustomInvites, ProgressionSnapshot, Sanctions,
     Reports, ...).
  3. For each thunk, parse the slot offset from
         test rcx,rcx
         mov  rax,[rcx]
         mov  rax,[rax]
         call qword ptr [rax+SLOT]   (or jmp)
  4. Signature-match the Platform vtable in .rdata (every slot populated,
     slot after the max offset not a .text ptr). Identical approach to stage
     10's pin_platform_vtable.
  5. For each resolved Platform-vtable[slot] body (the real factory):
         scan the first ~0x200 bytes for `lea rXX, [rip+disp32]` to a
         .rdata target that itself is >= 8 slots of .text pointers; this is
         the sub-interface's static vtable base. Count sub-interface vtable
         slots for width.
  6. Also re-pin all EOS_AntiCheat{Client,Server,Common}_* sub-interface
     vtables and count their exports (so we can sanity-check the three
     AntiCheat* sub-interfaces against their public export sets).

Output:
  C:/Users/user/Downloads/eac/EOS_PLATFORM_INTERFACE_TREE.md

Return (for the harness):
  counts.platform_exports
  counts.subinterface_factories
  counts.subinterface_vtables_pinned
  counts.anticheat_subinterfaces
  counts.total_slot_offsets
  notes.widest_subinterface
"""
from __future__ import annotations

import re
import struct
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DLL_CANDIDATES = [
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD = Path("C:/Users/user/Downloads/eac/EOS_PLATFORM_INTERFACE_TREE.md")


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


def thunk_slot_offset(pe: PE, export_va: int) -> int | None:
    """Parse `test rcx,rcx; mov rax,[rcx]; mov rax,[rax]; call [rax+SLOT]`
    (or jmp) and return SLOT. Returns 0 when the dispatch is `call [rax]`."""
    insns = disasm(pe, export_va, 0x40)
    for ins in insns:
        if ins.mnemonic in ("call", "jmp") and "rax" in ins.op_str and "+" in ins.op_str:
            m = re.search(r"\+\s*(0x[0-9a-f]+)", ins.op_str)
            if m:
                return int(m.group(1), 16)
            return 0
        if ins.mnemonic in ("call", "jmp") and ins.op_str.strip() == "qword ptr [rax]":
            return 0
    return None


def find_platform_vtable(pe: PE, platform_slot_map: dict[str, int]) -> list[int]:
    """Scan .rdata for arrays where every slot in platform_slot_map.values() is a
    .text ptr and the slot immediately after the max offset is NOT a .text ptr
    (vtable boundary)."""
    rdata = next(s for s in pe.sections if s["name"] == ".rdata")
    text = next(s for s in pe.sections if s["name"] == ".text")
    raw = pe.image[rdata["raw"]:rdata["raw"] + min(rdata["vsize"], rdata["rsize"])]
    text_va = text["va"]
    text_end = text_va + min(text["vsize"], text["rsize"])
    required = sorted(set(platform_slot_map.values()))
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


def pin_subinterface_vtable(pe: PE, platform_vt_candidates: list[int], slot_offset: int,
                            min_slots: int = 4) -> tuple[int | None, list[tuple]]:
    """For each Platform vtable candidate, read slot[slot_offset] (the impl of
    one Platform::GetXxxInterface) and scan its body for `lea rXX,[rip+disp]`
    to a .rdata target that looks like a vtable (>= min_slots consecutive
    .text pointers). Return the convergent sub-interface vtable base and the
    witness list."""
    text = next(s for s in pe.sections if s["name"] == ".text")
    text_va = text["va"]
    text_end = text_va + min(text["vsize"], text["rsize"])

    def is_vtable_like(va, k):
        for i in range(k):
            v = pe.read_qword(va + i * 8)
            if v is None:
                return False
            if not (text_va <= v < text_end):
                return False
        return True

    tally = Counter()
    sites = []
    for pvt in platform_vt_candidates:
        impl = pe.read_qword(pvt + slot_offset)
        if impl is None or not (text_va <= impl < text_end):
            continue
        data = pe.read(impl, 0x240)
        for ins in MD.disasm(data, impl):
            if ins.mnemonic == "lea" and "[rip" in ins.op_str:
                for op in ins.operands:
                    if op.type == 3 and op.mem.base == 41:  # rip
                        tgt = ins.address + ins.size + op.mem.disp
                        if pe.section_of_va(tgt) == ".rdata" and is_vtable_like(tgt, min_slots):
                            tally[tgt] += 1
                            sites.append((pvt, impl, ins.address, tgt))
            if ins.mnemonic == "ret":
                break
    if not tally:
        return None, sites
    best = tally.most_common(1)[0][0]
    return best, sites


def count_vtable_width(pe: PE, base: int) -> int:
    """Count contiguous .text pointers starting at `base` (vtable width)."""
    text = next(s for s in pe.sections if s["name"] == ".text")
    text_va = text["va"]
    text_end = text_va + min(text["vsize"], text["rsize"])
    n = 0
    for i in range(0, 256):
        v = pe.read_qword(base + i * 8)
        if v is None:
            break
        if not (text_va <= v < text_end):
            break
        n += 1
    return n


SUBINTERFACE_HINTS = (
    "Auth", "Lobby", "P2P", "Sessions", "Stats", "Leaderboards", "Achievements",
    "Connect", "UserInfo", "UserPermissions", "Metrics", "RTC", "RTCAdmin", "Ecom",
    "Friends", "Presence", "UI", "Logging", "AntiCheatClient", "AntiCheatServer",
    "AntiCheatCommon", "PlayerDataStorage", "TitleStorage", "Mods", "CustomInvites",
    "ProgressionSnapshot", "Sanctions", "Reports", "KWS", "IntegratedPlatform",
    "Platform",
)


def classify_export(name: str) -> str | None:
    """Return the sub-interface family for an EOS_Platform_GetXxxInterface
    export, or None if the export name does not match the factory pattern."""
    m = re.match(r"^EOS_Platform_Get(.+)Interface$", name)
    if not m:
        return None
    return m.group(1)


def main():
    dll = locate_dll()
    if not dll:
        OUTPUT_MD.write_text(
            "# EOS_Platform Interface Tree\n\n**Status: BLOCKED** — DLL missing.\n",
            encoding="utf-8",
        )
        return {
            "status": "blocked",
            "counts": {
                "platform_exports": 0,
                "subinterface_factories": 0,
                "subinterface_vtables_pinned": 0,
                "anticheat_subinterfaces": 0,
                "total_slot_offsets": 0,
            },
            "notes": {"widest_subinterface": "n/a"},
        }

    pe = PE(dll)

    # ------- Pass 1: harvest every EOS_Platform_* export + slot offset -------
    plat_exports = pe.exports_prefix("EOS_Platform_")
    plat_slot_map: dict[str, int] = {}      # full map (for vtable signature)
    factory_slot_map: dict[str, int] = {}   # just Get*Interface
    factory_families: dict[str, str] = {}   # fam -> export name
    for n, va in plat_exports:
        off = thunk_slot_offset(pe, va)
        if off is None or off <= 0:
            continue
        plat_slot_map[n] = off
        fam = classify_export(n)
        if fam is not None:
            factory_slot_map[n] = off
            factory_families[fam] = n

    # ------- Pass 2: find the Platform vtable by full slot-offset signature ---
    plat_vtables = find_platform_vtable(pe, plat_slot_map)

    # ------- Pass 3: for each Get*Interface, pin the sub-interface vtable ----
    pinned: dict[str, dict] = {}  # fam -> {slot, factory_export, vtable, width, n_sites}
    for fam, exp_name in sorted(factory_families.items()):
        slot = factory_slot_map[exp_name]
        vt, sites = pin_subinterface_vtable(pe, plat_vtables, slot, min_slots=4)
        info = {
            "export": exp_name,
            "slot": slot,
            "vtable": vt,
            "width": count_vtable_width(pe, vt) if vt else 0,
            "n_candidates": sum(1 for s in sites if s[3] == vt) if vt else 0,
            "total_sites": len(sites),
        }
        pinned[fam] = info

    # ------- Cross-check AntiCheat* public export counts ----------------------
    ac_export_counts = {
        "AntiCheatClient":  len(pe.exports_prefix("EOS_AntiCheatClient_")),
        "AntiCheatServer":  len(pe.exports_prefix("EOS_AntiCheatServer_")),
        "AntiCheatCommon":  len(pe.exports_prefix("EOS_AntiCheatCommon_")),
    }

    subif_pinned_count = sum(1 for v in pinned.values() if v["vtable"])
    anticheat_count = sum(
        1 for fam in pinned
        if fam.startswith("AntiCheat") and pinned[fam]["vtable"]
    )
    widest_fam, widest_w = "n/a", 0
    for fam, info in pinned.items():
        if info["width"] > widest_w:
            widest_w = info["width"]
            widest_fam = fam
    widest_note = f"{widest_fam} ({widest_w} slots at " \
                  f"{pinned[widest_fam]['vtable']:#x})" if widest_w and widest_fam != "n/a" else "n/a"

    # ------- Emit markdown ----------------------------------------------------
    L: list[str] = []
    def w(s: str = ""):
        L.append(s)

    w("# EOS_Platform Interface Tree")
    w()
    w(f"- DLL: `{dll}`  ({len(pe.image)} bytes)")
    w(f"- ImageBase: `{pe.image_base:#x}`")
    w(f"- Total `EOS_Platform_*` exports with a parsed slot offset: **{len(plat_slot_map)}**")
    w(f"- Of those, `EOS_Platform_Get*Interface` factories: **{len(factory_slot_map)}**")
    w(f"- Platform-vtable candidates (full slot-signature match): **{len(plat_vtables)}**")
    if plat_vtables:
        preview = ", ".join(f"{v:#x}" for v in plat_vtables[:4])
        more = "" if len(plat_vtables) <= 4 else f" (+{len(plat_vtables)-4} more)"
        w(f"- Candidate addresses (first 4): {preview}{more}")
    w()

    # --- Section 1: full Get*Interface -> slot map --------------------------
    w("## 1. `EOS_Platform_Get*Interface` export -> slot-offset map")
    w()
    w("Each export is a thin thunk `test rcx,rcx; mov rax,[rcx]; mov rax,[rax]; "
      "call [rax+SLOT]`. The SLOT below is the offset inside the EOS_Platform "
      "C-API vtable that holds the real `Platform::GetXxxInterface` member fn.")
    w()
    w("| family | export | slot |")
    w("|--------|--------|------|")
    for fam in sorted(factory_families):
        info = pinned[fam]
        w(f"| `{fam}` | `{info['export']}` | `{info['slot']:#x}` |")
    w()

    # --- Section 2: full Platform export slot map (all 55+) -----------------
    w("## 2. Full `EOS_Platform_*` export -> slot map (all parsed thunks)")
    w()
    w("Used as the Platform-vtable signature in step 3. Non-factory thunks "
      "(`Create`, `Release`, `Tick`, `SetApplicationStatus`, ...) also live in "
      "this same vtable — their presence anchors the base.")
    w()
    w("| slot | export |")
    w("|------|--------|")
    for n in sorted(plat_slot_map, key=lambda x: plat_slot_map[x]):
        w(f"| `{plat_slot_map[n]:#x}` | {n} |")
    w()

    # --- Section 3: Platform vtable pin + sub-interface factories -----------
    w("## 3. Platform vtable -> sub-interface vtable tree")
    w()
    if plat_vtables:
        w(f"**Platform vtable candidate(s):** `{plat_vtables[0]:#x}` "
          f"(and {len(plat_vtables)-1} equivalently-signatured sibling(s))")
    else:
        w("**Platform vtable NOT RESOLVED** — no .rdata array matched every exported slot.")
    w()
    w("For each `Get*Interface` slot we read `PlatformVT[slot]`, disassemble "
      "the first ~0x240 bytes, and locate the `lea rXX, [rip+disp32]` that "
      "points at a vtable-like `.rdata` target. The LEA target is the sub-"
      "interface's static C-API vtable base. Width = contiguous `.text` pointers "
      "from the pinned base.")
    w()
    w("| family | slot | sub-interface vtable | width | converging Platform candidates / total LEA sites |")
    w("|--------|------|----------------------|-------|-------------------------------------------------|")
    for fam in sorted(factory_families):
        info = pinned[fam]
        vt = f"`{info['vtable']:#x}`" if info["vtable"] else "_unresolved_"
        w(f"| `{fam}` | `{info['slot']:#x}` | {vt} | {info['width']} | "
          f"{info['n_candidates']} / {info['total_sites']} |")
    w()

    # --- Section 4: AntiCheat cross-check -----------------------------------
    w("## 4. AntiCheat sub-interface cross-check")
    w()
    w("The three `AntiCheat*` sub-interfaces each expose a public C-API "
      "(`EOS_AntiCheat{Client,Server,Common}_*` exports). The export count "
      "should match (or closely match) the pinned sub-interface vtable width.")
    w()
    w("| family | pinned vtable | width (slots of .text ptrs) | public exports |")
    w("|--------|---------------|-----------------------------|----------------|")
    for fam in ("AntiCheatClient", "AntiCheatServer", "AntiCheatCommon"):
        info = pinned.get(fam, {})
        vt = info.get("vtable")
        vt_s = f"`{vt:#x}`" if vt else "_unresolved_"
        w(f"| `{fam}` | {vt_s} | {info.get('width', 0)} | "
          f"{ac_export_counts.get(fam, 0)} |")
    w()

    # --- Section 5: Sub-interface vtable dump heads -------------------------
    w("## 5. First 8 slots of each pinned sub-interface vtable")
    w()
    for fam in sorted(factory_families):
        info = pinned[fam]
        if not info["vtable"]:
            continue
        w(f"### `{fam}` @ `{info['vtable']:#x}` (width = {info['width']})")
        w()
        w("| slot | addr | func |")
        w("|------|------|------|")
        for i in range(min(8, info["width"])):
            slot_va = info["vtable"] + i * 8
            fn = pe.read_qword(slot_va)
            w(f"| `{i*8:#x}` | `{slot_va:#x}` | `{fn:#x}` |")
        w()

    w("## 6. Summary")
    w()
    w(f"- `EOS_Platform_Get*Interface` factories enumerated: **{len(factory_slot_map)}**")
    w(f"- Sub-interface vtables pinned (LEA convergence): **{subif_pinned_count}**")
    w(f"- AntiCheat* sub-interfaces resolved: **{anticheat_count}** / 3")
    w(f"- Widest sub-interface: **{widest_note}**")
    w()
    w("Each pinned vtable is the static C-API vtable in `.rdata` whose slot "
      "offsets correspond 1:1 to the matching `EOS_<family>_*` exported thunks "
      "— extend this tree with the stage-10/stage-72 technique on any family of "
      "interest to recover the full semantic slot map and (where present) the "
      "C++ impl-class vtable.")

    OUTPUT_MD.write_text("\n".join(L), encoding="utf-8")

    return {
        "status": "shipped",
        "counts": {
            "platform_exports": len(plat_slot_map),
            "subinterface_factories": len(factory_slot_map),
            "subinterface_vtables_pinned": subif_pinned_count,
            "anticheat_subinterfaces": anticheat_count,
            "total_slot_offsets": len(plat_slot_map),
        },
        "notes": {
            "widest_subinterface": widest_note,
        },
    }


if __name__ == "__main__":
    res = main()
    print(res)
