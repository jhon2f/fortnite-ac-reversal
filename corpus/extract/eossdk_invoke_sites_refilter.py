#!/usr/bin/env python3
"""Stage 86 - EOSSDK OnAction invoke sites re-filter with Stage 76 pattern.

Stage 34 scanned 1,393 "invoke" sites using the raw `call qword ptr [reg+0x18]`
pattern (direct + simple mov->call), yielding 365 candidates and 268 struct-
build matches.  Stage 76 carved the actual fire method at VA 0x180a12200 and
observed that the ONLY real invoke site uses a two-step pattern:

    mov r9, qword ptr [rcx]      ; r9 = holder vtable pointer
    ...                          ; (possibly other insns inside 32 bytes)
    call qword ptr [r9 + 0x18]   ; virtual dispatch via vtable slot 3

The vtable pointer is loaded from `[rcx]` (holder base) into a general 64-bit
register, and later a `call [reg+0x18]` fires through it.  Stage 86 re-scans
the entire DLL executable sections for that specific two-step signature and
cross-references the hits with Stage 34's raw list to split the 1,393 raw
sites into:

    - true fire sites (the overlap, matching the Stage 76 pattern)
    - false positives (Stage 34 sites that lack the preceding `mov rX, [rcx]`
      load)

For every true fire site we also look backwards to verify that a CallbackInfo
struct build precedes the call - writes at `[rax+0x00]`, `[rax+0x08]`,
`[rax+0x10]`, `[rax+0x14]`, `[rax+0x18]` (ClientData / ClientHandle /
ClientAction / ActionReasonCode / ActionReasonDetails).

Emits C:/Users/user/Downloads/eac/EOSSDK_INVOKE_SITES_REFILTER.md.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_MEM, X86_OP_REG

EXPECTED_IMG_BASE = 0x180000000

DLL_CANDIDATES = [
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]

STAGE34_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_onaction_final_invoke.json")
OUTPUT_MD = Path("C:/Users/user/Downloads/eac/EOSSDK_INVOKE_SITES_REFILTER.md")
OUTPUT_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_invoke_sites_refilter.json")

# Pattern geometry constants
WINDOW_BYTES = 32
STRUCT_BUILD_LOOKBACK_BYTES = 256

# CallbackInfo field layout (matches Stage 34 / Stage 76)
CALLBACKINFO_FIELDS = {
    0x00: ("ClientData", 8),
    0x08: ("ClientHandle", 8),
    0x10: ("ClientAction", 4),
    0x14: ("ActionReasonCode", 4),
    0x18: ("ActionReasonDetails", 8),
}

# Full-width 64-bit GPRs that the vtable pointer may be loaded into.
GP64_NAMES = {
    "rax", "rbx", "rcx", "rdx", "rsi", "rdi", "rbp",
    "r8", "r9", "r10", "r11", "r12", "r13", "r14", "r15",
}


def locate_dll() -> Path:
    for c in DLL_CANDIDATES:
        if c.exists():
            return c
    raise FileNotFoundError("EOSSDK-Win64-Shipping.dll not found")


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
                "chars": s.Characteristics,
            })
        with open(path, "rb") as f:
            self.image = f.read()

    def exec_sections(self):
        return [s for s in self.sections if s["chars"] & 0x20000000]

    def va_to_offset(self, va: int):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                off = va - s["va"]
                if off < s["rsize"]:
                    return s["raw"] + off
        return None

    def read(self, va: int, n: int) -> bytes:
        off = self.va_to_offset(va)
        if off is None:
            return b""
        return self.image[off:off + n]


def is_mov_reg_from_rcx(insn) -> int | None:
    """Return destination reg index if insn is `mov r?, qword ptr [rcx]` else None."""
    if insn.mnemonic != "mov":
        return None
    if len(insn.operands) != 2:
        return None
    dst, src = insn.operands
    if dst.type != X86_OP_REG:
        return None
    if src.type != X86_OP_MEM:
        return None
    if src.mem.base == 0 or src.mem.index != 0 or src.mem.disp != 0:
        return None
    if src.size != 8:
        return None
    base_name = insn.reg_name(src.mem.base)
    if base_name != "rcx":
        return None
    reg_name = insn.reg_name(dst.reg)
    if reg_name not in GP64_NAMES:
        return None
    # Must be a true 64-bit destination
    if dst.size != 8:
        return None
    return dst.reg, reg_name


def is_call_reg_plus_18(insn):
    """Return reg_name used as base if insn is `call qword ptr [reg+0x18]` else None."""
    if insn.mnemonic != "call":
        return None
    if len(insn.operands) != 1:
        return None
    op = insn.operands[0]
    if op.type != X86_OP_MEM:
        return None
    if op.mem.base == 0 or op.mem.index != 0:
        return None
    if op.mem.disp != 0x18:
        return None
    if op.size != 8:
        return None
    base = insn.reg_name(op.mem.base)
    if base not in GP64_NAMES:
        return None
    return base


def find_struct_build_before(md: Cs, pe: PE, call_va: int):
    """Look backwards up to STRUCT_BUILD_LOOKBACK_BYTES for `mov [base+off], <src>`
    writes matching the CallbackInfo field offsets. Returns dict {offset: insn_va}
    and the base register used most often."""
    start_va = call_va - STRUCT_BUILD_LOOKBACK_BYTES
    data = pe.read(start_va, STRUCT_BUILD_LOOKBACK_BYTES)
    if not data:
        return {}, None
    writes = {}
    base_counter = Counter()
    # Iterate forward because capstone can't disasm backwards reliably; scan multiple starts.
    # Simpler: decode starting at start_va and collect all writes in the window.
    # To be robust to misaligned starts, try several offsets 0..7 and keep the longest chain.
    best_writes = {}
    best_base = None
    for skew in range(0, 8):
        tryv = start_va + skew
        tryd = data[skew:]
        local_writes = {}
        local_counter = Counter()
        for insn in md.disasm(tryd, tryv):
            if insn.address >= call_va:
                break
            if insn.id == 0:
                continue
            if insn.mnemonic != "mov":
                continue
            if len(insn.operands) != 2:
                continue
            dst, src = insn.operands
            if dst.type != X86_OP_MEM:
                continue
            if dst.mem.base == 0 or dst.mem.index != 0:
                continue
            disp = dst.mem.disp
            if disp not in CALLBACKINFO_FIELDS:
                continue
            base_name = insn.reg_name(dst.mem.base)
            if base_name not in GP64_NAMES:
                continue
            local_writes[disp] = {
                "va": insn.address,
                "insn": f"{insn.mnemonic} {insn.op_str}",
                "base": base_name,
                "size": dst.size,
            }
            local_counter[base_name] += 1
        if len(local_writes) > len(best_writes):
            best_writes = local_writes
            best_base = local_counter.most_common(1)[0][0] if local_counter else None
    return best_writes, best_base


def scan_section(md: Cs, pe: PE, sec: dict):
    """Scan a single executable section for the Stage 76 two-step pattern.
    Returns list of (call_va, vtable_reg, mov_va, mov_insn, call_insn).
    """
    data = pe.image[sec["raw"]:sec["raw"] + sec["rsize"]]
    base_va = sec["va"]

    hits = []
    all_calls = []  # For cross-ref with Stage 34: all `call [reg+0x18]` in the DLL.

    # Pending vtable loads: reg_name -> (mov_va, mov_insn_str)
    # We invalidate a pending load once the register is overwritten OR after 32 bytes.
    pending: dict[str, tuple[int, str]] = {}

    for insn in md.disasm(data, base_va):
        # Skip SKIPDATA synthetic "instructions" (id == 0 means data in skipdata mode)
        if insn.id == 0:
            continue
        # Expire pending loads older than 32 bytes
        pending = {
            r: (va, s)
            for r, (va, s) in pending.items()
            if insn.address - va <= WINDOW_BYTES
        }

        # Check mov r?, [rcx]
        res = is_mov_reg_from_rcx(insn)
        if res is not None:
            _reg_id, reg_name = res
            pending[reg_name] = (insn.address, f"{insn.mnemonic} {insn.op_str}")

        # Check call [reg+0x18]
        call_reg = is_call_reg_plus_18(insn)
        if call_reg is not None:
            all_calls.append(insn.address)
            if call_reg in pending:
                mov_va, mov_insn = pending[call_reg]
                if 0 < insn.address - mov_va <= WINDOW_BYTES:
                    hits.append({
                        "call_va": insn.address,
                        "vtable_reg": call_reg,
                        "mov_va": mov_va,
                        "mov_insn": mov_insn,
                        "call_insn": f"{insn.mnemonic} {insn.op_str}",
                        "section": sec["name"],
                    })
                # Consume the pending load once matched to a call.
                del pending[call_reg]
            # In-flight: a `call [X+0x18]` where X wasn't loaded from [rcx] -> false positive.

        # Overwrites: if this insn has a register destination that matches a pending load,
        # invalidate it (the vtable pointer has been clobbered before the call).
        if insn.operands and insn.mnemonic in {"mov", "lea", "xor", "and", "or", "add", "sub",
                                                "pop", "movzx", "movsx", "movsxd", "shl", "shr",
                                                "sar", "neg", "not", "test", "cmovne", "cmove",
                                                "cmovs", "cmovns", "cmovl", "cmovg", "cmovle",
                                                "cmovge", "cmova", "cmovb", "cmovae", "cmovbe",
                                                "inc", "dec", "imul", "mul", "div", "idiv",
                                                "xchg"}:
            # Determine destination reg (first operand for most of the above; mov/lea semantics).
            if insn.mnemonic != "test" and insn.operands[0].type == X86_OP_REG:
                dst_name = insn.reg_name(insn.operands[0].reg)
                # Only invalidate if the destination name maps to a 64-bit alias of a pending reg
                # (e.g. eax writes to rax). We'll check by lower-case stem match.
                for r in list(pending.keys()):
                    if _reg_aliases(r, dst_name):
                        # Don't invalidate on the very mov that created it.
                        if insn.address != pending[r][0]:
                            del pending[r]

    return hits, all_calls


# Lower-case register alias check for pending-load invalidation.
_ALIAS_GROUPS = [
    {"rax", "eax", "ax", "ah", "al"},
    {"rbx", "ebx", "bx", "bh", "bl"},
    {"rcx", "ecx", "cx", "ch", "cl"},
    {"rdx", "edx", "dx", "dh", "dl"},
    {"rsi", "esi", "si", "sil"},
    {"rdi", "edi", "di", "dil"},
    {"rbp", "ebp", "bp", "bpl"},
    {"rsp", "esp", "sp", "spl"},
    {"r8", "r8d", "r8w", "r8b"},
    {"r9", "r9d", "r9w", "r9b"},
    {"r10", "r10d", "r10w", "r10b"},
    {"r11", "r11d", "r11w", "r11b"},
    {"r12", "r12d", "r12w", "r12b"},
    {"r13", "r13d", "r13w", "r13b"},
    {"r14", "r14d", "r14w", "r14b"},
    {"r15", "r15d", "r15w", "r15b"},
]
_ALIAS_LOOKUP: dict[str, set[str]] = {}
for g in _ALIAS_GROUPS:
    for n in g:
        _ALIAS_LOOKUP[n] = g


def _reg_aliases(a: str, b: str) -> bool:
    ga = _ALIAS_LOOKUP.get(a)
    if ga is None:
        return False
    return b in ga


def main() -> int:
    dll_path = locate_dll()
    print(f"[Stage 86] DLL: {dll_path}", file=sys.stderr)
    pe = PE(dll_path)
    if pe.image_base != EXPECTED_IMG_BASE:
        print(f"[Stage 86] WARN image_base={pe.image_base:#x}", file=sys.stderr)

    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    md.skipdata = True  # Allow linear sweep through data interleaved in .text

    all_hits = []
    all_raw_calls = []
    for sec in pe.exec_sections():
        print(f"[Stage 86] scanning {sec['name']} va={sec['va']:#x} size={sec['rsize']:#x}", file=sys.stderr)
        hits, calls = scan_section(md, pe, sec)
        all_hits.extend(hits)
        all_raw_calls.extend(calls)

    print(f"[Stage 86] raw [reg+0x18] calls = {len(all_raw_calls)}", file=sys.stderr)
    print(f"[Stage 86] Stage-76-pattern hits = {len(all_hits)}", file=sys.stderr)

    # Load Stage 34 output for cross-reference.
    stage34 = None
    stage34_vas: set[int] = set()
    if STAGE34_JSON.exists():
        stage34 = json.loads(STAGE34_JSON.read_text())
        for c in stage34.get("candidates", []):
            stage34_vas.add(int(c["site_va"]))
    stage34_raw_count = int(stage34.get("all_sites_scanned", 0)) if stage34 else 0

    true_fire_vas = {h["call_va"] for h in all_hits}
    overlap = sorted(true_fire_vas & stage34_vas)
    only_stage86 = sorted(true_fire_vas - stage34_vas)
    only_stage34 = stage34_vas - true_fire_vas  # Stage 34 hits WITHOUT the [rcx]->vtable load

    # Verify struct-build for each true fire site
    per_site = []
    struct_builds_verified = 0
    reg_counter = Counter()
    for hit in all_hits:
        reg_counter[hit["vtable_reg"]] += 1
        writes, base_reg = find_struct_build_before(md, pe, hit["call_va"])
        covered = [off for off in CALLBACKINFO_FIELDS if off in writes]
        if len(covered) >= 3:  # 3+ CallbackInfo fields observed -> count as verified
            struct_builds_verified += 1
        per_site.append({
            "call_va": hit["call_va"],
            "vtable_reg": hit["vtable_reg"],
            "mov_va": hit["mov_va"],
            "mov_insn": hit["mov_insn"],
            "call_insn": hit["call_insn"],
            "section": hit["section"],
            "in_stage34": hit["call_va"] in stage34_vas,
            "struct_build_base": base_reg,
            "struct_writes": {
                f"0x{off:x}": writes[off] for off in sorted(writes)
            },
            "struct_fields_covered": [f"0x{o:x}" for o in sorted(covered)],
        })

    vtable_through_rcx = len(all_hits)  # All Stage-76-pattern hits load from [rcx] by definition
    vtable_through_other = 0  # Script only accepts [rcx] loads for Stage 76 pattern.

    report = {
        "dll": str(dll_path),
        "image_base": pe.image_base,
        "raw_call_reg_plus_18_sites": len(all_raw_calls),
        "stage34_all_sites_scanned": stage34_raw_count,
        "stage34_candidate_sites": len(stage34_vas),
        "true_fire_sites": len(all_hits),
        "overlap_with_stage34_candidates": len(overlap),
        "only_stage86": only_stage86,
        "stage34_only_count": len(only_stage34),
        "vtable_reg_distribution": dict(reg_counter.most_common()),
        "struct_builds_verified": struct_builds_verified,
        "sites": per_site,
    }

    OUTPUT_JSON.write_text(json.dumps(report, indent=2))

    # ----- Markdown -----
    lines = []
    lines.append("# EOSSDK OnAction invoke-site re-filter (Stage 86)")
    lines.append("")
    lines.append(f"- DLL: `{dll_path}`")
    lines.append(f"- ImageBase: `{pe.image_base:#x}`")
    lines.append("")
    lines.append("## Pattern")
    lines.append("")
    lines.append("Stage 76 observed the true fire-call signature:")
    lines.append("")
    lines.append("```")
    lines.append("mov  <r>, qword ptr [rcx]        ; load holder vtable ptr")
    lines.append("...                              ; <= 32 bytes, <r> unclobbered")
    lines.append("call qword ptr [<r> + 0x18]      ; virtual slot 3 dispatch")
    lines.append("```")
    lines.append("")
    lines.append("## Counts")
    lines.append("")
    lines.append(f"- Raw `call qword ptr [reg+0x18]` sites in exec sections: **{len(all_raw_calls)}**")
    lines.append(f"- Stage 34 all_sites_scanned: **{stage34_raw_count}**")
    lines.append(f"- Stage 34 candidate sites (post-filter): **{len(stage34_vas)}**")
    lines.append(f"- Stage 76 two-step pattern hits (TRUE fire sites): **{len(all_hits)}**")
    lines.append(f"- Overlap with Stage 34 candidates: **{len(overlap)}**")
    lines.append(f"- Stage 34 candidates not matching Stage 76 pattern: **{len(only_stage34)}** (false positives)")
    lines.append(f"- Stage 86 sites not in Stage 34 candidate set: **{len(only_stage86)}**")
    lines.append(f"- Struct builds verified (>=3 CallbackInfo field writes before site): **{struct_builds_verified}**")
    lines.append("")
    lines.append("## Vtable-register distribution")
    lines.append("")
    lines.append("| reg | count |")
    lines.append("|-----|-------|")
    for reg, cnt in reg_counter.most_common():
        lines.append(f"| `{reg}` | {cnt} |")
    lines.append("")
    most_common_reg = reg_counter.most_common(1)[0][0] if reg_counter else "(none)"
    lines.append(f"Most common vtable-register: **`{most_common_reg}`**")
    lines.append("")
    lines.append("## Cross-reference with Stage 34")
    lines.append("")
    lines.append(f"- Stage 34 counted **{stage34_raw_count}** raw `[reg+0x18]` call sites.")
    lines.append(f"- Of its **{len(stage34_vas)}** post-filter candidates, **{len(overlap)}** also match the Stage 76 pattern.")
    lines.append(f"- The remaining **{len(only_stage34)}** Stage-34 candidates are false positives -")
    lines.append(f"  they are `call [reg+0x18]` dispatches whose base reg was NOT loaded from `[rcx]` within 32 bytes,")
    lines.append(f"  i.e. generic C++ virtual-slot-3 calls on arbitrary objects.")
    lines.append("")
    lines.append("## Sample fire sites (first 10)")
    lines.append("")
    for i, site in enumerate(per_site[:10]):
        lines.append(f"### {i+1}. `{site['call_va']:#x}` (section `{site['section']}`)")
        lines.append("")
        lines.append(f"- `mov {site['vtable_reg']}, [rcx]` @ `{site['mov_va']:#x}` ({site['mov_insn']})")
        lines.append(f"- `call qword ptr [{site['vtable_reg']}+0x18]` @ `{site['call_va']:#x}` ({site['call_insn']})")
        lines.append(f"- In Stage 34 candidate set: {site['in_stage34']}")
        lines.append(f"- CallbackInfo struct-build base: `{site['struct_build_base']}`")
        lines.append(f"- Fields covered: {', '.join(site['struct_fields_covered']) or '(none)'}")
        if site["struct_writes"]:
            lines.append("")
            lines.append("| offset | field | size | write VA | insn | base |")
            lines.append("|--------|-------|------|----------|------|------|")
            for off_str, w in site["struct_writes"].items():
                off_int = int(off_str, 16)
                name, _sz = CALLBACKINFO_FIELDS[off_int]
                lines.append(f"| `{off_str}` | {name} | {w['size']} | `{w['va']:#x}` | `{w['insn']}` | `{w['base']}` |")
        lines.append("")

    if only_stage86:
        lines.append("## Stage 86 sites NOT in Stage 34 candidate set")
        lines.append("")
        lines.append("These exact `[reg+0x18]` dispatches match the Stage-76 two-step pattern but were")
        lines.append("filtered out by Stage 34's build-score check (likely because the surrounding struct")
        lines.append("build writes do not match the CallbackInfo layout).")
        lines.append("")
        for va in only_stage86[:40]:
            lines.append(f"- `{va:#x}`")
        lines.append("")

    OUTPUT_MD.write_text("\n".join(lines))

    # Print a summary for the harness
    summary = {
        "raw_sites_from_stage34": stage34_raw_count,
        "true_fire_sites": len(all_hits),
        "vtable_through_rcx": vtable_through_rcx,
        "vtable_through_other": vtable_through_other,
        "struct_builds_verified": struct_builds_verified,
        "most_common_vtable_reg": most_common_reg,
    }
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
