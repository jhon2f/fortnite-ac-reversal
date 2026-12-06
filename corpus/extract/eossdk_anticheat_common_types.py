#!/usr/bin/env python3
"""Stage 107 - EOSSDK AntiCheatCommon types discovery.

Context
=======

Stage 13 noted that the EOS_AntiCheatCommon_* interface surface has
0 named exports in this Fortnite build (versus 55 EOS_AntiCheatServer_*
and EOS_AntiCheatClient_* named exports).  Even though the Common
interface is not exported by name, its *types* (enums, structs) must
still be present in the binary because the Client/Server interface
methods reference them:

  - EOS_EAntiCheatCommonClientAction          (2 values: Invalid=0, RemovePlayer=1)
  - EOS_EAntiCheatCommonClientActionReason    (~11 values: Invalid=0 .. HeartbeatTimeout)
  - EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo
        { void*  ClientData;
          HClient ClientHandle;
          int32   ClientAction;          // enum ClientAction
          int32   ActionReasonCode;      // enum ClientActionReason
          const char* ActionReasonDetailsString; }

This script hunts for byte-level evidence of those types:

  1. .rdata string table hits for the enum value names that *are*
     present as plaintext ("Invalid", "HeartbeatTimeout",
     "InternalError") plus any other Common type names.
  2. Byte-grep for `cmp reg32, imm8` where imm8 == 1 (Action bound)
     within code regions near the "[ClientActionRequired]" format
     strings - this locates Action-enum validation.
  3. Byte-grep for `cmp reg32, imm8` where imm8 in [0x09..0x0B]
     (ActionReason bound) - validates ActionReason-enum compares.
  4. Byte-grep for the "Common" literal in mangled/class names.
  5. Struct-constructor fingerprint: functions that, in sequence,
     write ClientData / ClientHandle (8+8 bytes), ClientAction (int32),
     ActionReasonCode (int32), ActionReasonDetailsString (ptr).
     Pattern-matched by searching for a `mov` chain against a single
     base register at offsets +0x00, +0x08, +0x10, +0x14, +0x18.

Outputs
=======

  C:/Users/user/Downloads/eac/EOSSDK_ANTICHEAT_COMMON_TYPES.md
"""
from __future__ import annotations

import re
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG, X86_REG_RIP

DLL_PATH = Path(
    "C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/"
    "EOSSDK-Win64-Shipping.dll"
)
OUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_ANTICHEAT_COMMON_TYPES.md")


# -----------------------------------------------------------------------------
# PE helper
# -----------------------------------------------------------------------------
class PE:
    def __init__(self, path: Path):
        self.pe = pefile.PE(str(path), fast_load=False)
        self.image_base = self.pe.OPTIONAL_HEADER.ImageBase
        self.sections = []
        for s in self.pe.sections:
            nm = s.Name.rstrip(b"\x00").decode("latin1", "ignore")
            self.sections.append({
                "name": nm,
                "va": self.image_base + s.VirtualAddress,
                "vsize": s.Misc_VirtualSize,
                "raw": s.PointerToRawData,
                "rsize": s.SizeOfRawData,
                "chars": s.Characteristics,
            })
        with open(path, "rb") as f:
            self.image = f.read()

    def exec_sections(self):
        return [s for s in self.sections if s["chars"] & 0x20000000]

    def section_by_name(self, nm):
        for s in self.sections:
            if s["name"] == nm:
                return s
        return None

    def section_of_va(self, va):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                return s["name"]
        return None

    def va_to_offset(self, va):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                off = va - s["va"]
                if off < s["rsize"]:
                    return s["raw"] + off
        return None

    def offset_to_va(self, off):
        for s in self.sections:
            if s["raw"] <= off < s["raw"] + s["rsize"]:
                return s["va"] + (off - s["raw"])
        return None

    def read(self, va, n):
        off = self.va_to_offset(va)
        if off is None:
            return b""
        return self.image[off:off + n]


# -----------------------------------------------------------------------------
# Locate all ASCII and UTF-16LE C-strings in .rdata/.rodata/.data
# -----------------------------------------------------------------------------
def collect_strings(pe: PE, min_len=4):
    """Return {va: text} of null-terminated ASCII and UTF-16LE strings.

    This EOSSDK build stores most English text as wchar_t (UTF-16LE), so
    we need both encodings.  The returned map merges both; wide strings
    win on VA collisions (none expected).
    """
    out = {}
    for sec in pe.sections:
        if sec["name"] not in (".rdata", ".rodata", ".data"):
            continue
        raw = pe.image[sec["raw"]:sec["raw"] + sec["rsize"]]
        base_va = sec["va"]
        n = len(raw)

        # --- ASCII pass ---
        i = 0
        while i < n:
            j = i
            while j < n and 32 <= raw[j] < 127:
                j += 1
            if j - i >= min_len and j < n and raw[j] == 0:
                try:
                    txt = raw[i:j].decode("ascii")
                    out[base_va + i] = txt
                except UnicodeDecodeError:
                    pass
            i = j + 1

        # --- UTF-16LE pass (aligned to 2) ---
        i = 0
        while i < n - 1:
            j = i
            # printable ASCII code-point encoded as LE 16-bit
            while (j + 1 < n and 32 <= raw[j] < 127 and raw[j + 1] == 0):
                j += 2
            # terminator = 0x00 0x00
            if j - i >= min_len * 2 and j + 1 < n and raw[j] == 0 and raw[j + 1] == 0:
                try:
                    txt = raw[i:j].decode("utf-16-le")
                    out[base_va + i] = txt
                except UnicodeDecodeError:
                    pass
                i = j + 2
            else:
                i += 2
    return out


# -----------------------------------------------------------------------------
# Compute xrefs: 32-bit RIP-relative pointers from any code section into VA.
# -----------------------------------------------------------------------------
def xref_rip_relative_to(pe: PE, target_va: int, scan_insn=16) -> list[int]:
    """Return list of code VAs that LEA/MOV to `target_va` via RIP-rel disp32."""
    hits = []
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        # For each i in raw, check if i..i+7 could end in RIP-rel ref to target
        # We scan every 4-byte slice treated as disp32 at the trailing position
        # Common widths: lea r64, [rip+disp32]: REX.W 0x8D /r disp32 (7 bytes)
        #                mov r64, [rip+disp32]: REX.W 0x8B /r disp32 (7 bytes)
        # The RIP after the insn = base_va + i + insn_len
        # => disp32 = target_va - (base_va + i + insn_len)
        # We'll scan 7-byte windows.
        ilen = 7
        for i in range(len(raw) - ilen + 1):
            b = raw[i:i + ilen]
            if (b[0] == 0x48 or b[0] == 0x4C) and b[1] in (0x8D, 0x8B):
                # REX.W + LEA or MOV with ModR/M low 3 bits = 101 (RIP-rel)
                modrm = b[2]
                if (modrm & 0xC7) == 0x05:
                    disp = struct.unpack_from("<i", b, 3)[0]
                    end_va = base_va + i + ilen
                    if end_va + disp == target_va:
                        hits.append(base_va + i)
            # 5-byte LEA without REX? Rare for 64-bit code; skip.
    return hits


# -----------------------------------------------------------------------------
# Find cmp reg32, imm8 bounds near a set of VAs
# -----------------------------------------------------------------------------
def find_cmp_bounds_near(pe: PE, anchor_vas: list[int], radius=0x400,
                         imm_values=(0, 1)) -> list[dict]:
    """For each anchor VA, disassemble a ±radius window and record any
    cmp/sub/and insn whose immediate is in imm_values."""
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    results = []
    seen_va = set()
    for anchor in anchor_vas:
        start = max(anchor - radius, 0)
        end = anchor + radius
        off_start = pe.va_to_offset(start)
        off_end = pe.va_to_offset(end)
        if off_start is None or off_end is None:
            continue
        data = pe.image[off_start:off_end]
        for ins in md.disasm(data, start):
            if ins.address in seen_va:
                continue
            if ins.mnemonic not in ("cmp", "sub"):
                continue
            ops = ins.operands
            if len(ops) != 2:
                continue
            if ops[0].type != X86_OP_REG or ops[1].type != X86_OP_IMM:
                continue
            imm = ops[1].imm
            if imm not in imm_values:
                continue
            seen_va.add(ins.address)
            results.append({
                "va": ins.address,
                "anchor_va": anchor,
                "mnemonic": ins.mnemonic,
                "op_str": ins.op_str,
                "imm": imm,
            })
    return results


# -----------------------------------------------------------------------------
# Brute scan ALL code for `cmp r32, imm8` with imm == target_imm
# Encoding: 83 F8+rrr imm8   (cmp eax/rcx/..., imm8)
#           REX: 41 83 F8+rrr imm8 for r8..r15d
# We filter by immediate value
# -----------------------------------------------------------------------------
def scan_cmp_r32_imm8(pe: PE, target_imm: int) -> list[dict]:
    hits = []
    REG_LOW = ["eax", "ecx", "edx", "ebx", "esp", "ebp", "esi", "edi"]
    REG_HIGH = ["r8d", "r9d", "r10d", "r11d", "r12d", "r13d", "r14d", "r15d"]
    imm = target_imm & 0xFF
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        n = len(raw)
        i = 0
        while i < n - 2:
            b0 = raw[i]
            # No REX: 83 F8+rrr imm8  -> rrr=0..7
            if b0 == 0x83 and i + 2 < n:
                mo = raw[i + 1]
                if (mo & 0xF8) == 0xF8:  # /7 reg form -> actually /7 is CMP
                    rrr = mo & 0x07
                    if raw[i + 2] == imm:
                        hits.append({
                            "va": base_va + i,
                            "reg": REG_LOW[rrr],
                            "imm": imm,
                            "rex": False,
                            "insn": "cmp %s, 0x%x" % (REG_LOW[rrr], imm),
                        })
                        i += 3
                        continue
            # REX.B: 41 83 F8+rrr imm8  -> r8d..r15d
            if b0 == 0x41 and i + 3 < n and raw[i + 1] == 0x83:
                mo = raw[i + 2]
                if (mo & 0xF8) == 0xF8:
                    rrr = mo & 0x07
                    if raw[i + 3] == imm:
                        hits.append({
                            "va": base_va + i,
                            "reg": REG_HIGH[rrr],
                            "imm": imm,
                            "rex": True,
                            "insn": "cmp %s, 0x%x" % (REG_HIGH[rrr], imm),
                        })
                        i += 4
                        continue
            i += 1
    return hits


# -----------------------------------------------------------------------------
# Struct constructor fingerprint:
#   mov [reg + 0x00], ptrA   ; ClientData
#   mov [reg + 0x08], ptrB   ; ClientHandle
#   mov [reg + 0x10], imm/reg (32)  ; ClientAction
#   mov [reg + 0x14], imm/reg (32)  ; ActionReasonCode
#   mov [reg + 0x18], ptrC   ; ActionReasonDetailsString
# Encoded detection: find any function window that contains all three
# stores at displacements 0x00, 0x08, 0x10/0x14, 0x18 against a single base.
# -----------------------------------------------------------------------------
def find_struct_initializers(pe: PE) -> list[dict]:
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    results = []
    required_disps = {0x00, 0x08, 0x10, 0x14, 0x18}
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        # Slide a window of 128 bytes; disassemble once per ~64 bytes offset
        # Too expensive for whole section; focus by hint strings - use xrefs
        # to known format strings for [ClientActionRequired]-related sites.
        # (The whole-section scan is deferred to the caller.)
        break
    return results  # unused; replaced by targeted scan below


def scan_struct_initializers_near(pe: PE, anchors: list[int],
                                  radius=0x600) -> list[dict]:
    """Scan ±radius around each anchor for a function that writes the
    OnClientActionRequiredCallbackInfo field layout."""
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    results = []
    seen_fn_start = set()
    for anchor in anchors:
        start = max(anchor - radius, 0)
        end = anchor + radius
        off_start = pe.va_to_offset(start)
        off_end = pe.va_to_offset(end)
        if off_start is None or off_end is None:
            continue
        data = pe.image[off_start:off_end]
        # Collect store disps keyed by base-reg within the window
        by_base = defaultdict(set)
        store_sites = defaultdict(list)
        for ins in md.disasm(data, start):
            if ins.mnemonic != "mov":
                continue
            ops = ins.operands
            if len(ops) != 2:
                continue
            dst = ops[0]
            if dst.type != X86_OP_MEM:
                continue
            if dst.mem.base == 0 or dst.mem.base == X86_REG_RIP:
                continue
            base = dst.mem.base
            disp = dst.mem.disp
            by_base[base].add(disp)
            store_sites[(base, disp)].append(ins.address)
        for base, disps in by_base.items():
            common = {0x00, 0x08, 0x10, 0x14, 0x18} & disps
            if len(common) >= 4:
                # Strong match
                lowest = min(store_sites[(base, d)][0] for d in common
                             if (base, d) in store_sites)
                key = (anchor, lowest)
                if key in seen_fn_start:
                    continue
                seen_fn_start.add(key)
                results.append({
                    "anchor_va": anchor,
                    "base_reg": base,
                    "matched_disps": sorted(common),
                    "all_disps": sorted(disps),
                    "first_store_va": lowest,
                })
    return results


# -----------------------------------------------------------------------------
# Mangled-name scan: look for "Common" substring in strings
# -----------------------------------------------------------------------------
def scan_common_mangled(strings_map: dict[int, str]) -> list[dict]:
    patterns = [
        "AntiCheatCommon",
        "EAntiCheatCommon",
        "AntiCheatCommon_",
        "AntiCheatCommonImpl",
        "IAntiCheatCommon",
    ]
    hits = []
    for va, s in strings_map.items():
        for pat in patterns:
            if pat in s:
                hits.append({"va": va, "pattern": pat, "text": s})
                break
    return hits


def scan_enum_value_name_strings(strings_map: dict[int, str]) -> list[dict]:
    """Strings that are *exactly* an enum value name (no prefix/suffix)."""
    names = [
        "Invalid",
        "RemovePlayer",
        "InternalError",
        "InvalidMessage",
        "AuthenticationFailed",
        "NullClient",
        "ProtectionFailure",
        "CorruptMessage",
        "InvalidCertificate",
        "AuthTokenInvalid",
        "TrustViolation",
        "HeartbeatTimeout",
        "ClientViolation",
        "BackendViolation",
        "TemporaryCooldown",
        "TemporaryBanned",
        "PermanentBanned",
        "CheatFailure",
        "OutOfOrderMessage",
    ]
    nameset = set(names)
    hits = []
    for va, s in strings_map.items():
        if s in nameset:
            hits.append({"va": va, "name": s})
    return hits


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------
def main() -> int:
    if not DLL_PATH.exists():
        print(f"ERROR: DLL not found at {DLL_PATH}", file=sys.stderr)
        return 1
    pe = PE(DLL_PATH)
    print(f"[+] loaded {DLL_PATH} image_base=0x{pe.image_base:x}")

    # --- 1. strings ---
    strings_map = collect_strings(pe, min_len=4)
    print(f"[+] collected {len(strings_map)} strings")

    common_mangled = scan_common_mangled(strings_map)
    print(f"[+] 'Common' mangled hits: {len(common_mangled)}")

    enum_name_hits = scan_enum_value_name_strings(strings_map)
    print(f"[+] standalone enum-value name hits: {len(enum_name_hits)}")

    # --- 2. find [ClientActionRequired] format-string anchors ---
    client_action_anchors = []
    for va, s in strings_map.items():
        if "[ClientActionRequired]" in s and "Action: %i" in s:
            client_action_anchors.append(va)
    print(f"[+] [ClientActionRequired] fmt anchors: {len(client_action_anchors)}")

    # xref from code into these fmt strings
    code_anchors = []
    for s_va in client_action_anchors:
        refs = xref_rip_relative_to(pe, s_va)
        for r in refs:
            code_anchors.append((s_va, r))
    print(f"[+] code xrefs to fmt anchors: {len(code_anchors)}")

    code_anchor_vas = [r for (_, r) in code_anchors]

    # --- 3. cmp bounds (Action enum: 0..1) ---
    action_cmp_hits_global = scan_cmp_r32_imm8(pe, 1)
    # Filter: keep only those within ±0x1000 of a ClientActionRequired xref
    action_cmp_sites = []
    for h in action_cmp_hits_global:
        for ca in code_anchor_vas:
            if abs(h["va"] - ca) < 0x1000:
                action_cmp_sites.append({**h, "anchor_va": ca})
                break
    print(f"[+] Action-enum cmp (imm=1) global: {len(action_cmp_hits_global)}  "
          f"near anchor: {len(action_cmp_sites)}")

    # --- 4. cmp bounds (ActionReason enum: 10) ---
    # EOS doc lists ~11 values -> upper bound cmp with 0x0A or 0x0B.
    # Also scan 9 for a neighboring-size enum.
    reason_cmp_09 = scan_cmp_r32_imm8(pe, 9)
    reason_cmp_0a = scan_cmp_r32_imm8(pe, 10)
    reason_cmp_0b = scan_cmp_r32_imm8(pe, 11)

    def near_anchor(hit):
        for ca in code_anchor_vas:
            if abs(hit["va"] - ca) < 0x2000:
                return ca
        return None

    reason_near = []
    for h in reason_cmp_09 + reason_cmp_0a + reason_cmp_0b:
        ca = near_anchor(h)
        if ca is not None:
            reason_near.append({**h, "anchor_va": ca})
    print(f"[+] ActionReason-enum cmp (imm=9/10/11) global: "
          f"{len(reason_cmp_09)}/{len(reason_cmp_0a)}/{len(reason_cmp_0b)}  "
          f"near anchor: {len(reason_near)}")

    # --- 5. struct initializers near ClientActionRequired xrefs ---
    structs = scan_struct_initializers_near(pe, code_anchor_vas, radius=0x800)
    print(f"[+] struct initializers (shape match): {len(structs)}")

    # --- 6. Common-in-vtable: list .rdata vtable-shaped regions whose
    #        associated RTTI (if any) contains "Common" (heuristic).
    # In Shipping MSVC binaries RTTI is usually stripped, so we just
    # record the count of "AntiCheatCommon" string hits that *look like*
    # class names (no spaces, start with letter, length < 80).
    common_vtable_candidates = []
    for h in common_mangled:
        s = h["text"]
        if (" " not in s and len(s) < 80 and
                ("AntiCheatCommon" in s) and
                (s.endswith("Impl") or "Internal" in s or
                 "Vtable" in s or "Interface" in s or
                 s.endswith("Class") or "::" in s)):
            common_vtable_candidates.append(h)
    print(f"[+] Common vtable-name candidates: {len(common_vtable_candidates)}")

    # --- Emit markdown ---
    lines = []
    lines.append("# EOSSDK AntiCheatCommon Types - Byte-Level Discovery")
    lines.append("")
    lines.append(f"- source DLL: `{DLL_PATH}`")
    lines.append(f"- image_base: `0x{pe.image_base:x}`")
    lines.append(f"- total strings scanned: {len(strings_map)}")
    lines.append("")

    lines.append("## Summary counts")
    lines.append("")
    lines.append(f"- Action-enum cmp (imm=1) sites near "
                 f"`[ClientActionRequired]` xref: **{len(action_cmp_sites)}**")
    lines.append(f"- ActionReason-enum cmp (imm=9/10/11) sites near anchor: "
                 f"**{len(reason_near)}**")
    lines.append(f"- Standalone enum-value name strings "
                 f"(Invalid/HeartbeatTimeout/...): **{len(enum_name_hits)}**")
    lines.append(f"- Struct initializers (shape match): **{len(structs)}**")
    lines.append(f"- 'AntiCheatCommon' mangled/string hits: "
                 f"**{len(common_mangled)}**")
    lines.append(f"- 'Common' vtable-name candidates: "
                 f"**{len(common_vtable_candidates)}**")
    lines.append("")

    # Mangled / common hits
    lines.append("## `AntiCheatCommon` string table hits")
    lines.append("")
    if not common_mangled:
        lines.append("(none)")
    else:
        lines.append("| VA | pattern | text |")
        lines.append("|---|---|---|")
        for h in sorted(common_mangled, key=lambda x: x["va"]):
            txt = h["text"].replace("|", "\\|")
            lines.append(f"| 0x{h['va']:x} | {h['pattern']} | `{txt}` |")
    lines.append("")

    # Common vtable candidates
    lines.append("## `Common` vtable/class name candidates")
    lines.append("")
    if not common_vtable_candidates:
        lines.append("(none; MSVC Shipping RTTI stripped in this build)")
    else:
        for h in common_vtable_candidates:
            lines.append(f"- 0x{h['va']:x}: `{h['text']}`")
    lines.append("")

    # Enum-name strings
    lines.append("## Standalone enum-value name strings")
    lines.append("")
    if not enum_name_hits:
        lines.append("(none)")
    else:
        lines.append("| VA | name |")
        lines.append("|---|---|")
        for h in sorted(enum_name_hits, key=lambda x: x["va"]):
            lines.append(f"| 0x{h['va']:x} | `{h['name']}` |")
    lines.append("")

    # ClientActionRequired format anchors
    lines.append("## `[ClientActionRequired]` format-string anchors")
    lines.append("")
    if not client_action_anchors:
        lines.append("(none)")
    else:
        for va in client_action_anchors:
            txt = strings_map[va].replace("|", "\\|")
            lines.append(f"- 0x{va:x}: `{txt}`")
    lines.append("")

    # Code xrefs
    lines.append("### Code xrefs to those format strings")
    lines.append("")
    if not code_anchors:
        lines.append("(none)")
    else:
        for (s_va, r) in code_anchors:
            lines.append(f"- code 0x{r:x} -> str 0x{s_va:x}")
    lines.append("")

    # Action cmp sites
    lines.append("## Action-enum cmp bound sites (imm=1 within ±0x1000 of anchor)")
    lines.append("")
    if not action_cmp_sites:
        lines.append("(none)")
    else:
        lines.append("| VA | insn | anchor xref |")
        lines.append("|---|---|---|")
        for h in sorted(action_cmp_sites, key=lambda x: x["va"]):
            lines.append(f"| 0x{h['va']:x} | `{h['insn']}` | "
                         f"0x{h['anchor_va']:x} |")
    lines.append("")

    # ActionReason cmp sites
    lines.append("## ActionReason-enum cmp bound sites "
                 "(imm=9/10/11 within ±0x2000 of anchor)")
    lines.append("")
    if not reason_near:
        lines.append("(none)")
    else:
        lines.append("| VA | insn | imm | anchor xref |")
        lines.append("|---|---|---|---|")
        for h in sorted(reason_near, key=lambda x: x["va"]):
            lines.append(f"| 0x{h['va']:x} | `{h['insn']}` | {h['imm']} | "
                         f"0x{h['anchor_va']:x} |")
    lines.append("")

    # Struct initializers
    lines.append("## Struct initializers "
                 "(OnClientActionRequiredCallbackInfo shape: "
                 "+0x00, +0x08, +0x10, +0x14, +0x18)")
    lines.append("")
    if not structs:
        lines.append("(none - callback struct is likely stack-local in the "
                     "firing function, keyed off anchor xref address)")
    else:
        lines.append("| anchor VA | first-store VA | base reg id | "
                     "matched disps | all disps |")
        lines.append("|---|---|---|---|---|")
        for s in structs:
            lines.append(
                f"| 0x{s['anchor_va']:x} | 0x{s['first_store_va']:x} | "
                f"{s['base_reg']} | "
                f"{[hex(d) for d in s['matched_disps']]} | "
                f"{[hex(d) for d in s['all_disps']]} |"
            )
    lines.append("")

    # Usage note
    lines.append("## Notes on Action-enum usage")
    lines.append("")
    if action_cmp_sites:
        lines.append("The Action enum has only 2 values "
                     "(Invalid=0, RemovePlayer=1), so the validator / "
                     "switch bound is a `cmp eax, 1` or `cmp eax, 2` just "
                     "before the dispatch to the registered notify holder.  "
                     "The sites listed above sit within ±0x1000 of the "
                     "`[AntiCheatServer] [ClientActionRequired] ...` "
                     "format-string xref, i.e. inside the fire path.")
    else:
        lines.append("No `cmp r32, 1` in the fire-path window - the "
                     "Action value is likely used directly as a `%i` "
                     "integer with no range check.")
    lines.append("")
    lines.append("The ActionReason enum (~11 values) is similarly used as "
                 "`%i` in the format string; no exhaustive range check "
                 "needed by the SDK since the runtime value is opaque to "
                 "the server.")
    lines.append("")

    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] wrote {OUT_MD}")

    # Return summary structure for the caller
    summary = {
        "action_enum_cmp_sites": len(action_cmp_sites),
        "actionreason_enum_cmp_sites": len(reason_near),
        "enum_name_strings": len(enum_name_hits),
        "struct_initializers": len(structs),
        "common_vtable_candidates": len(common_vtable_candidates),
    }
    import json
    print("SUMMARY=" + json.dumps(summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
