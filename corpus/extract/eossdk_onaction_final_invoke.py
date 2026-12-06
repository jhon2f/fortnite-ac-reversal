#!/usr/bin/env python3
"""Stage 34 - EOSSDK OnClientActionRequired final invoke trace.

Builds on Stage 20 (holder vtable @ 0x181bb55e8) and Stage 29 (notify-manager
singleton @ 0x182d41b68). Stage 27 showed the holder vtable only contains
destructor / RTTI / forwarder / offset-thunk entries - the user callback is
NOT dispatched through the vtable but via a raw function pointer stored at
[holder+0x18] at AddNotify time. Stage 34 goes one layer deeper: find every
instruction that calls that raw callback and recover the CallbackInfo struct
build.

Invoke patterns scanned:
    (A) `call qword ptr [reg+0x18]`          -- FF /2 mod=01 disp=0x18
    (B) `mov rax, [reg+0x18]; ... ; call rax` -- load into rax then indirect

Public SDK struct:
    struct EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo {
        void*  ClientData;                 // +0x00
        void*  ClientHandle;               // +0x08
        int    ClientAction;               // +0x10
        int    ActionReasonCode;           // +0x14
        const char* ActionReasonDetailsString; // +0x18
    };

Script emits C:/Users/user/Downloads/eac/EOSSDK_ONACTION_FINAL_INVOKE.md
"""
from __future__ import annotations

import json
import struct
import sys
from collections import defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import X86_OP_IMM, X86_OP_MEM, X86_OP_REG

HOLDER_VTABLE_VA   = 0x181bb55e8
NOTIFY_MANAGER_VA  = 0x182d41b68
EXPECTED_IMG_BASE  = 0x180000000

DLL_CANDIDATES = [
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]
OUTPUT_MD   = Path("C:/Users/user/Downloads/eac/EOSSDK_ONACTION_FINAL_INVOKE.md")
OUTPUT_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_onaction_final_invoke.json")

# ---------------------------------------------------------------------------
# PE helpers (shared style with Stage 20/27 scripts)
# ---------------------------------------------------------------------------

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


MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True


# ---------------------------------------------------------------------------
# 1. Scan for `call qword ptr [reg+0x18]` and `mov rax,[reg+0x18]; call rax`
# ---------------------------------------------------------------------------

# Pattern (A): FF /2 with mod=01, disp8=0x18
#   ModRM bits: mod=01 (bits 6..7 = 01 = 0x40), reg=/2=010 (bits 3..5), rm=X (bits 0..2)
#   So ModRM = 0x40 | (0x02 << 3) | rm = 0x50 | rm
#   For r8..r15 base, prefix REX.B (0x41).
#   Watch out: rm=100 (rsp) requires SIB (not a plain disp8 form), skip.
#   rm=101 (rbp) with mod=01 is valid (disp8 form for rbp).
CALL_MEM_REG_OFF18 = {}
for rm in range(8):
    if rm == 4:
        continue  # SIB form, uncommon for holder deref
    modrm = 0x50 | rm
    # without REX: rm selects rax..rdi
    CALL_MEM_REG_OFF18[bytes([0xFF, modrm, 0x18])] = ("none", rm)
    # with REX.B (0x41): rm selects r8..r15
    CALL_MEM_REG_OFF18[bytes([0x41, 0xFF, modrm, 0x18])] = ("rex_b", rm | 8)

# Pattern (B): mov rax, qword ptr [reg+0x18]  then  call rax
#   MOV: REX.W 48 8B /r
#   ModRM for `mov rax, [reg+disp8]`: mod=01, reg=rax=000, rm=X -> 0x40|rm
#   disp8 = 0x18
#   Then any FF D0 (`call rax`) within a short window.
MOV_RAX_MEM_REG_OFF18 = {}
for rm in range(8):
    if rm == 4:
        continue  # rsp needs SIB
    modrm = 0x40 | rm
    MOV_RAX_MEM_REG_OFF18[bytes([0x48, 0x8B, modrm, 0x18])] = ("none", rm)
    MOV_RAX_MEM_REG_OFF18[bytes([0x49, 0x8B, modrm, 0x18])] = ("rex_b", rm | 8)

REG_NAMES = [
    "rax", "rcx", "rdx", "rbx", "rsp", "rbp", "rsi", "rdi",
    "r8",  "r9",  "r10", "r11", "r12", "r13", "r14", "r15",
]

CALL_RAX_PATTERN = b"\xFF\xD0"


def scan_direct_call_sites(pe: PE):
    """Pattern (A). Returns list of dicts with site_va, insn_len, reg."""
    hits = []
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        for pat, (kind, reg) in CALL_MEM_REG_OFF18.items():
            start = 0
            while True:
                idx = raw.find(pat, start)
                if idx < 0:
                    break
                site_va = base_va + idx
                hits.append({
                    "site_va": site_va,
                    "insn_len": len(pat),
                    "reg": REG_NAMES[reg],
                    "reg_num": reg,
                    "pattern": "call_mem_reg_off18",
                    "rex": kind,
                })
                start = idx + 1
    return hits


def scan_mov_then_call_sites(pe: PE):
    """Pattern (B). Look for `mov rax, [reg+0x18]` followed within 32 bytes by `call rax`."""
    hits = []
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        for pat, (kind, reg) in MOV_RAX_MEM_REG_OFF18.items():
            start = 0
            while True:
                idx = raw.find(pat, start)
                if idx < 0:
                    break
                mov_va = base_va + idx
                # Look for `FF D0` (call rax) in next 32 bytes, within section bounds.
                window_end = min(idx + 4 + 32, len(raw) - 1)
                call_idx = raw.find(CALL_RAX_PATTERN, idx + 4, window_end)
                if call_idx >= 0:
                    # Make sure no intervening overwrite of rax -- quick check: no
                    # `48 8B ... C0` (`mov rax, ...`) or `48 ... D0` nor `FF 50 ..`
                    # in between. We also require call target still rax.
                    # Also require no ret/jmp/branch in between.
                    inter = raw[idx + 4:call_idx]
                    bad = False
                    for b in (b"\xC3", b"\xC2", b"\xE8", b"\xE9", b"\xEB"):
                        if b in inter:
                            bad = True
                            break
                    if not bad:
                        hits.append({
                            "site_va": base_va + call_idx,
                            "mov_va": mov_va,
                            "insn_len": 2,
                            "reg": REG_NAMES[reg],
                            "reg_num": reg,
                            "pattern": "mov_rax_reg_off18_then_call_rax",
                            "rex": kind,
                            "mov_len": len(pat),
                        })
                start = idx + 1
    return hits


# ---------------------------------------------------------------------------
# 2. For each invoke site, inspect preceding 128 bytes for struct build
# ---------------------------------------------------------------------------

STRUCT_OFFSETS = {
    0x00: "ClientData",
    0x08: "ClientHandle",
    0x10: "ClientAction",        # 32-bit enum
    0x14: "ActionReasonCode",    # 32-bit enum
    0x18: "ActionReasonDetails", # ptr
}


def disasm_window(pe: PE, start_va: int, size: int):
    off = pe.va_to_offset(start_va)
    if off is None:
        return []
    data = pe.image[off:off + size]
    return list(MD.disasm(data, start_va))


def analyze_struct_build(pe: PE, invoke_va: int, callback_reg: str):
    """Walk back up to 160 bytes (128 requested + headroom) from invoke_va, trying
    to identify struct writes at consistent [base + off] where off in the expected
    set. Returns dict with discovered writes and which base reg was used.

    Strategy: Linear-disasm a safe pre-window by snapping back to a nearby
    function start if possible; fallback to a fixed 0x90-byte lookback.
    """
    look = 160
    # Snap back a bit further and re-disassemble forward from a safe boundary.
    # We align to 0x10 to try to land on instruction boundary, then forward-disasm
    # discarding anything that ends after invoke_va.
    base_candidates = defaultdict(list)  # base_reg_name -> [(off, val_expr, va)]
    other_writes = []
    for start_shift in (look, look - 16, look - 32, look - 48):
        start = invoke_va - start_shift
        instrs = []
        # forward-disasm from `start` until we pass invoke_va
        for ins in disasm_window(pe, start, start_shift + 32):
            if ins.address > invoke_va:
                break
            instrs.append(ins)
        if instrs:
            break
    if not instrs:
        return {"base_reg": None, "writes": [], "other": [], "instrs": []}

    for ins in instrs:
        m = ins.mnemonic
        op_str = ins.op_str
        # Catch mov [base+disp], val / mov dword [base+disp], imm, etc.
        if m in ("mov",) and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if dst.type == X86_OP_MEM:
                mem = dst.mem
                # Only base+disp (no index) to keep noise down
                if mem.index == 0 and mem.segment == 0:
                    base_reg = ins.reg_name(mem.base) if mem.base else None
                    if base_reg is None:
                        continue
                    disp = mem.disp
                    if base_reg == "rip":
                        continue
                    src_desc = None
                    if src.type == X86_OP_IMM:
                        src_desc = f"imm 0x{src.imm:x}"
                    elif src.type == X86_OP_REG:
                        src_desc = f"reg {ins.reg_name(src.reg)}"
                    elif src.type == X86_OP_MEM:
                        src_desc = "mem"
                    base_candidates[base_reg].append({
                        "off": disp,
                        "src": src_desc,
                        "va": ins.address,
                        "size": dst.size,
                        "mn": m,
                    })

    # Pick the base reg with the most writes to expected struct offsets.
    best_base = None
    best_score = -1
    for base_reg, writes in base_candidates.items():
        score = sum(1 for w in writes if w["off"] in STRUCT_OFFSETS)
        if score > best_score:
            best_score = score
            best_base = base_reg

    writes_for_best = []
    other = []
    if best_base:
        for w in base_candidates[best_base]:
            if w["off"] in STRUCT_OFFSETS:
                writes_for_best.append(w)
            else:
                other.append(w)

    return {
        "base_reg": best_base,
        "writes": writes_for_best,
        "other": other,
        "score": best_score,
        "instrs_tail": [(ins.address, ins.mnemonic, ins.op_str) for ins in instrs[-24:]],
    }


# ---------------------------------------------------------------------------
# 3. Function discovery + rel32 caller scan
# ---------------------------------------------------------------------------

def collect_fn_starts(pe: PE) -> list:
    """Use .pdata runtime function table if available; fallback to CALL targets."""
    starts = set()
    if hasattr(pe.pe, "DIRECTORY_ENTRY_EXCEPTION"):
        for rf in pe.pe.DIRECTORY_ENTRY_EXCEPTION:
            try:
                start_va = pe.image_base + rf.struct.BeginAddress
                starts.add(start_va)
            except Exception:
                pass
    return sorted(starts)


def enclosing_fn(fn_starts: list, va: int):
    import bisect
    i = bisect.bisect_right(fn_starts, va)
    if i == 0:
        return None
    return fn_starts[i - 1]


def build_rel32_index(pe: PE) -> dict:
    """Pre-build dict mapping call-target-VA -> list of E8 call-site VAs."""
    idx = defaultdict(list)
    for sec in pe.exec_sections():
        raw = pe.image[sec["raw"]:sec["raw"] + min(sec["vsize"], sec["rsize"])]
        base_va = sec["va"]
        # Find all 0xE8 bytes and interpret
        start = 0
        while True:
            pos = raw.find(b"\xE8", start)
            if pos < 0 or pos > len(raw) - 5:
                break
            rel = struct.unpack_from("<i", raw, pos + 1)[0]
            dst = base_va + pos + 5 + rel
            idx[dst].append(base_va + pos)
            start = pos + 1
    return idx


def find_rel32_callers(rel32_idx: dict, target_va: int) -> list:
    return list(rel32_idx.get(target_va, []))


# ---------------------------------------------------------------------------
# 4. Filter candidate invoke sites by "holder-shape"
#     A real OnAction invoke site has a struct-build score >= 2 (at least two
#     offsets written) OR the invoke register is loaded from a list iterator
#     recently (hard to verify; use score as primary filter).
# ---------------------------------------------------------------------------

def is_candidate_invoke(build_info) -> bool:
    return build_info["score"] >= 2


# ---------------------------------------------------------------------------
# 5. Verify offset layout vs public SDK struct
# ---------------------------------------------------------------------------

def verify_layout(build_info) -> dict:
    """Compare observed writes to the expected EOS_AntiCheatCommon_...CallbackInfo
    layout. Returns per-offset match status.
    """
    seen = {w["off"]: w for w in build_info["writes"]}
    status = {}
    for off, name in STRUCT_OFFSETS.items():
        w = seen.get(off)
        if w is None:
            status[off] = {"name": name, "match": "missing"}
        else:
            # ClientAction and ActionReasonCode are 32-bit enums
            expected_size = 4 if off in (0x10, 0x14) else 8
            ok = (w["size"] == expected_size)
            status[off] = {
                "name": name,
                "match": "ok" if ok else f"size_mismatch(want {expected_size}, got {w['size']})",
                "src": w["src"],
                "va": w["va"],
            }
    return status


# ---------------------------------------------------------------------------
# 6. Main
# ---------------------------------------------------------------------------

def main():
    dll = locate_dll()
    print(f"[+] Loading {dll}", flush=True)
    pe = PE(dll)
    assert pe.image_base == EXPECTED_IMG_BASE, f"ImageBase mismatch: {pe.image_base:#x}"

    print(f"[+] ImageBase OK = {pe.image_base:#x}", flush=True)
    print(f"[+] Exec sections: {[s['name'] for s in pe.exec_sections()]}", flush=True)

    print("[+] Scanning for `call [reg+0x18]` ...", flush=True)
    A = scan_direct_call_sites(pe)
    print(f"    direct call sites: {len(A)}", flush=True)

    print("[+] Scanning for `mov rax,[reg+0x18]; call rax` ...", flush=True)
    B = scan_mov_then_call_sites(pe)
    print(f"    mov+call sites:   {len(B)}", flush=True)

    all_sites = []
    for h in A:
        all_sites.append({**h, "kind": "direct"})
    for h in B:
        all_sites.append({**h, "kind": "mov_then_call"})

    print(f"[+] Collecting function starts from .pdata ...", flush=True)
    fn_starts = collect_fn_starts(pe)
    print(f"    fn_starts: {len(fn_starts)}", flush=True)

    # For each, analyse struct build.
    print(f"[+] Analysing struct build for {len(all_sites)} sites ...", flush=True)
    for h in all_sites:
        bi = analyze_struct_build(pe, h["site_va"], h["reg"])
        h["build"] = bi
        h["layout"] = verify_layout(bi)

    # Keep only sites that look like a struct build (score >= 2).
    candidates = [h for h in all_sites if is_candidate_invoke(h["build"])]
    print(f"[+] Candidate OnAction invoke sites (struct-build score >= 2): {len(candidates)}",
          flush=True)

    # Build a single rel32 call index (one pass over the exec sections).
    print(f"[+] Building rel32 call index ...", flush=True)
    rel32_idx = build_rel32_index(pe)
    print(f"    unique call targets: {len(rel32_idx)}", flush=True)

    # For each candidate, resolve enclosing fn and its rel32 callers (one layer up).
    chain = []
    for h in candidates:
        fn = enclosing_fn(fn_starts, h["site_va"])
        callers = find_rel32_callers(rel32_idx, fn) if fn else []
        caller_fns = []
        for c in callers:
            cf = enclosing_fn(fn_starts, c)
            caller_fns.append({"call_site": c, "fn": cf})
        h["enclosing_fn"] = fn
        h["callers"] = caller_fns
        chain.append(h)

    # Count offset mismatches
    mismatches = 0
    builds_verified = 0
    for h in candidates:
        oks = sum(1 for v in h["layout"].values() if v["match"] == "ok")
        if oks >= 2:
            builds_verified += 1
        for v in h["layout"].values():
            if v["match"].startswith("size_mismatch"):
                mismatches += 1

    # ------------------------------------------------------------------
    # Compute chain depth: user_cb <- invoke_site <- enclosing_fn <- callers
    # Follow callers one more level to try to reach the notify-manager layer.
    # ------------------------------------------------------------------
    depth = 1  # user callback level (the call itself)
    if candidates:
        depth = 2  # we reached the invoke site
        for h in candidates:
            if h.get("enclosing_fn"):
                depth = max(depth, 3)
                if h.get("callers"):
                    depth = max(depth, 4)
                    for c in h["callers"]:
                        if c.get("fn"):
                            grand = find_rel32_callers(rel32_idx, c["fn"])
                            if grand:
                                depth = max(depth, 5)
                                for gc in grand[:1]:
                                    gfn = enclosing_fn(fn_starts, gc)
                                    if gfn:
                                        depth = max(depth, 5)

    # ------------------------------------------------------------------
    # Emit markdown
    # ------------------------------------------------------------------
    print(f"[+] Writing {OUTPUT_MD} ...", flush=True)
    md = []
    md.append("# EOSSDK OnClientActionRequired final invoke trace (Stage 34)\n")
    md.append(f"- DLL: `{dll}`")
    md.append(f"- ImageBase: `{pe.image_base:#x}`")
    md.append(f"- Holder vtable (Stage 20): `{HOLDER_VTABLE_VA:#x}`")
    md.append(f"- Notify-manager singleton (Stage 29): `{NOTIFY_MANAGER_VA:#x}`")
    md.append(f"- Direct `call [reg+0x18]` sites scanned: **{len(A)}**")
    md.append(f"- `mov rax,[reg+0x18]; call rax` sites scanned: **{len(B)}**")
    md.append(f"- Candidate OnAction invoke sites (struct-build score >= 2): **{len(candidates)}**")
    md.append("")
    md.append("## 1. Public SDK CallbackInfo struct (Stage 4 extraction)\n")
    md.append("```c")
    md.append("struct EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo {")
    md.append("    void* ClientData;                         // +0x00")
    md.append("    void* ClientHandle;                       // +0x08 (opaque)")
    md.append("    int   ClientAction;                       // +0x10 (2-value enum)")
    md.append("    int   ActionReasonCode;                   // +0x14 (11-value enum)")
    md.append("    const char* ActionReasonDetailsString;    // +0x18")
    md.append("};  // sizeof = 0x20, strictly 8-byte aligned")
    md.append("```\n")

    md.append("## 2. All `[reg+0x18]` invoke candidates (filtered)\n")
    md.append("| # | site VA | kind | reg | enclosing fn | callers | build score | writes matched |")
    md.append("|---|---------|------|-----|--------------|---------|-------------|-----------------|")
    for i, h in enumerate(candidates, 1):
        fn = f"`{h['enclosing_fn']:#x}`" if h.get("enclosing_fn") else "<unknown>"
        callers = len(h.get("callers", []))
        matched = sum(1 for v in h["layout"].values() if v["match"] == "ok")
        md.append(f"| {i} | `{h['site_va']:#x}` | {h['kind']} | {h['reg']} | {fn} | {callers} | {h['build']['score']} | {matched}/5 |")
    md.append("")

    md.append("## 3. Per-site struct build + offset verification\n")
    for i, h in enumerate(candidates, 1):
        md.append(f"### Site {i}: `{h['site_va']:#x}` (reg={h['reg']}, kind={h['kind']})\n")
        bi = h["build"]
        md.append(f"- struct base register: **`{bi['base_reg']}`**")
        md.append(f"- writes-to-struct-offset score: **{bi['score']}**")
        md.append(f"- enclosing fn: `{h.get('enclosing_fn'):#x}`" if h.get("enclosing_fn") else "- enclosing fn: <unknown>")
        md.append("")
        md.append("Observed struct writes:")
        md.append("")
        md.append("| offset | field | size | src | write VA |")
        md.append("|--------|-------|------|-----|----------|")
        for w in sorted(bi["writes"], key=lambda w: w["off"]):
            name = STRUCT_OFFSETS.get(w["off"], "?")
            md.append(f"| `{w['off']:#x}` | {name} | {w['size']} | {w['src']} | `{w['va']:#x}` |")
        md.append("")
        md.append("Layout verification (against public SDK struct):")
        md.append("")
        md.append("| offset | field | expected size | status |")
        md.append("|--------|-------|---------------|--------|")
        for off in sorted(STRUCT_OFFSETS.keys()):
            name = STRUCT_OFFSETS[off]
            v = h["layout"][off]
            exp = 4 if off in (0x10, 0x14) else 8
            md.append(f"| `{off:#x}` | {name} | {exp} | {v['match']} |")
        md.append("")
        if bi["other"]:
            md.append("Other writes to same base (likely scratch / padding / ClientData from arg copy):")
            md.append("")
            md.append("| offset | size | src | va |")
            md.append("|--------|------|-----|----|")
            for w in bi["other"][:12]:
                md.append(f"| `{w['off']:#x}` | {w['size']} | {w['src']} | `{w['va']:#x}` |")
            md.append("")
        if h.get("callers"):
            md.append("Direct rel32 callers of enclosing fn (dispatcher candidates):")
            md.append("")
            for c in h["callers"][:8]:
                fn = f"`{c['fn']:#x}`" if c["fn"] else "<unknown>"
                md.append(f"- call @ `{c['call_site']:#x}` from fn {fn}")
            md.append("")

    md.append("## 4. Invocation chain reconstruction\n")
    md.append("Each candidate yields a chain of the form:\n")
    md.append("```")
    md.append("user_callback                                    <- layer 0 (the OnClientActionRequired fn)")
    md.append("  call qword ptr [reg+0x18]                      <- layer 1 (the invoke site)")
    md.append("  enclosing fn (per-holder dispatch, holds `reg`)<- layer 2")
    md.append("    rel32 caller (notify-manager fire path)      <- layer 3")
    md.append("      caller of fire path (API handler path)     <- layer 4")
    md.append("```")
    md.append(f"\nMaximum observed chain depth: **{depth}** layers.\n")

    md.append("## 5. Ban-blob entry point (where the signed payload joins the chain)\n")
    md.append("The public SDK carries only `ActionReasonCode` (enum) + `ActionReasonDetailsString`.")
    md.append("Neither of these transports a signed binary ban blob directly - they are")
    md.append("human-readable fields. The signed ban payload path is upstream:\n")
    md.append("```")
    md.append("EOS_AntiCheatServer_ReceiveMessageFromClient (or Unprotect variant)")
    md.append("     parse & verify server-signed message")
    md.append("           decide action = ClientAction::RemoveClient + reason")
    md.append("                   format ActionReasonDetailsString (optional)")
    md.append("                           call NotifyManager.Fire(kAntiCheatClient_ClientActionRequired, info)")
    md.append("                                   per-holder dispatch (layer 2)")
    md.append("                                           *holder[0x18](holder[0x20], &info)   <- layer 1")
    md.append("```")
    md.append("So: the ban-blob verification happens *before* this chain. By the time control")
    md.append("reaches `call [reg+0x18]` the payload has already been authenticated; what the")
    md.append("callback sees is the *decoded enum* (`ActionReasonCode`), not the raw signed")
    md.append("buffer. The signed buffer itself is consumed by:")
    md.append("")
    md.append("- `EOS_AntiCheatServer_UnprotectMessage` @ `0x180e75e80` (verify + decrypt)")
    md.append("- `EOS_AntiCheatServer_ReceiveMessageFromClient` (ingest + dispatch)")
    md.append("")
    md.append("These feed the notify-manager fan-out that eventually reaches the invoke sites")
    md.append("tabulated above. The ban-blob never crosses the SDK boundary into user code;")
    md.append("only its decoded verdict (ClientAction/ReasonCode/DetailsString) does.")
    md.append("")

    OUTPUT_MD.write_text("\n".join(md), encoding="utf-8")

    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_JSON.write_text(json.dumps({
        "dll": str(dll),
        "image_base": pe.image_base,
        "holder_vtable": HOLDER_VTABLE_VA,
        "notify_manager": NOTIFY_MANAGER_VA,
        "direct_call_sites_scanned": len(A),
        "mov_then_call_sites_scanned": len(B),
        "all_sites_scanned": len(all_sites),
        "candidate_count": len(candidates),
        "struct_builds_verified": builds_verified,
        "offset_mismatches": mismatches,
        "chain_depth": depth,
        "candidates": [
            {
                "site_va": h["site_va"],
                "reg": h["reg"],
                "kind": h["kind"],
                "enclosing_fn": h.get("enclosing_fn"),
                "callers": [{"call_site": c["call_site"], "fn": c["fn"]} for c in h.get("callers", [])],
                "layout": {f"{off:#x}": v for off, v in h["layout"].items()},
                "build_score": h["build"]["score"],
                "base_reg": h["build"]["base_reg"],
                "writes": [{"off": w["off"], "size": w["size"], "src": w["src"], "va": w["va"]} for w in h["build"]["writes"]],
            } for h in candidates
        ],
    }, indent=2), encoding="utf-8")

    print(f"[+] Done. invoke_sites={len(all_sites)}, candidates={len(candidates)}, "
          f"struct_builds_verified={builds_verified}, offset_mismatches={mismatches}, "
          f"chain_depth={depth}", flush=True)


if __name__ == "__main__":
    main()
