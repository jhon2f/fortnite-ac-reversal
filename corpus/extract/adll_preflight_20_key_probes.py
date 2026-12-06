#!/usr/bin/env python3
"""
Stage 95 - adll preflight 20 key probes via 2-depth E8 call-graph.

Starting at the preflight orchestrator 0x18008f1b6 build a 2-depth E8
(direct `call rel32`) call-graph.  For every function in the graph scan
its body (bounded by its RUNTIME_FUNCTION entry) for:

  - FF 15 disp32 IAT calls (resolve each by import name)
  - lea rcx/rdx/r8/r9,[rip+disp32] -> .rdata ASCII / wide string refs
  - CPUID / RDTSC / RDTSCP / RDMSR / SIDT / SGDT / SLDT / STR / SMSW

Classify "probe-like" functions as those whose body contains at least
one pattern of:

    IAT_CALL  ->  TEST/CMP on EAX/RAX  ->  conditional branch
                                           (jz / jnz / je / jne / ja /
                                            jae / jb / jbe / js / jns)

Count such patterns per function => probe-density.  Rank, take top 20.

Output: ADLL_PREFLIGHT_20_KEY_PROBES.md
"""
from __future__ import annotations

import re
import struct
from collections import defaultdict
from pathlib import Path

import capstone
import capstone.x86 as cx
import pefile

BIN  = Path(r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll")
RT_TXT = Path(r"C:\Users\user\Downloads\eac\RUNTIME_FUNCTIONS_adll.txt")
OUT_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_PREFLIGHT_20_KEY_PROBES.md")

IB   = 0x180000000
ORCH = 0x18008F1B6

# ---- PE / section map -------------------------------------------------------

print(f"[+] Loading {BIN.name}")
raw = BIN.read_bytes()
pe  = pefile.PE(str(BIN), fast_load=False)
assert pe.FILE_HEADER.Machine == 0x8664
assert pe.OPTIONAL_HEADER.ImageBase == IB

sections = []
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    sections.append(dict(
        name=nm,
        va=IB + s.VirtualAddress,
        vsize=s.Misc_VirtualSize,
        fileoff=s.PointerToRawData,
        fsize=s.SizeOfRawData,
    ))

TEXT = next(s for s in sections if s["name"] == ".text")
TEXT_LO = TEXT["va"]
TEXT_HI = TEXT["va"] + max(TEXT["vsize"], TEXT["fsize"])

def va2off(va: int):
    for s in sections:
        if s["va"] <= va < s["va"] + max(s["vsize"], s["fsize"]):
            return s["fileoff"] + (va - s["va"])
    return None

def va_section(va: int):
    for s in sections:
        if s["va"] <= va < s["va"] + max(s["vsize"], s["fsize"]):
            return s["name"]
    return None

def read_cstr_wide(va: int, max_chars: int = 96) -> str:
    off = va2off(va)
    if off is None:
        return ""
    out = []
    for i in range(max_chars):
        if off + 2*i + 1 >= len(raw):
            break
        c = raw[off + 2*i] | (raw[off + 2*i + 1] << 8)
        if c == 0:
            break
        if 0x20 <= c < 0x7f:
            out.append(chr(c))
        else:
            out.append(".")
    return "".join(out)

def read_cstr_ansi(va: int, max_chars: int = 96) -> str:
    off = va2off(va)
    if off is None:
        return ""
    out = []
    for i in range(max_chars):
        if off + i >= len(raw):
            break
        c = raw[off + i]
        if c == 0:
            break
        if 0x20 <= c < 0x7f:
            out.append(chr(c))
        else:
            out.append(".")
    return "".join(out)

def read_string_best(va: int) -> str:
    off = va2off(va)
    if off is None or off + 1 >= len(raw):
        return ""
    if raw[off] and 0x20 <= raw[off] < 0x7f and raw[off + 1] == 0:
        w = read_cstr_wide(va)
        if len(w) >= 2:
            return w
    return read_cstr_ansi(va)

# ---- RUNTIME_FUNCTION map ---------------------------------------------------

print("[+] Loading RUNTIME_FUNCTIONS_adll.txt")
rt_funcs: list[tuple[int, int]] = []  # (begin, end_exclusive)
rt_re = re.compile(r"^(0x[0-9a-fA-F]+)\s+(0x[0-9a-fA-F]+)\s+size=0x([0-9a-fA-F]+)")
for line in RT_TXT.read_text().splitlines():
    m = rt_re.match(line)
    if not m:
        continue
    b = int(m.group(1), 16)
    e = int(m.group(2), 16)
    rt_funcs.append((b, e))
rt_funcs.sort()
rt_begins = [b for b, _ in rt_funcs]
rt_set = set(rt_begins)
print(f"    {len(rt_funcs)} runtime funcs")

def enclosing_fn(va: int) -> int | None:
    # binary search
    import bisect
    idx = bisect.bisect_right(rt_begins, va) - 1
    if idx < 0:
        return None
    b, e = rt_funcs[idx]
    if b <= va < e:
        return b
    return None

def fn_size(fn_va: int) -> int:
    import bisect
    idx = bisect.bisect_left(rt_begins, fn_va)
    if idx >= len(rt_funcs) or rt_funcs[idx][0] != fn_va:
        return 0
    return rt_funcs[idx][1] - rt_funcs[idx][0]

# ---- IAT map ----------------------------------------------------------------

print("[+] Building IAT map")
iat_map: dict[int, str] = {}
if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        dll = entry.dll.decode("latin-1", errors="replace")
        for imp in entry.imports:
            if imp.name:
                iat_map[imp.address] = f"{dll}!{imp.name.decode('latin-1','replace')}"
            elif imp.ordinal:
                iat_map[imp.address] = f"{dll}!#{imp.ordinal}"
print(f"    {len(iat_map)} IAT slots")

# ---- Capstone ---------------------------------------------------------------

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

def disasm_fn(fn_va: int) -> list:
    sz = fn_size(fn_va)
    if sz == 0 or sz > 0x20000:  # cap at 128KB
        sz = min(sz if sz else 0x4000, 0x20000)
    off = va2off(fn_va)
    if off is None:
        return []
    data = raw[off : off + sz]
    return list(md.disasm(data, fn_va))

# ---- Build 2-depth E8 call graph --------------------------------------------

print(f"[+] Building 2-depth E8 call graph from {ORCH:#x}")

def direct_callees(fn_va: int) -> list[int]:
    out = []
    for ins in disasm_fn(fn_va):
        if ins.mnemonic == "call" and ins.op_str.startswith("0x"):
            try:
                tgt = int(ins.op_str, 16)
            except Exception:
                continue
            if TEXT_LO <= tgt < TEXT_HI:
                out.append(tgt)
    return out

depth0 = {ORCH}
depth1_raw = direct_callees(ORCH)
# Normalize to enclosing-fn start; keep uniques
depth1: set[int] = set()
for t in depth1_raw:
    f = enclosing_fn(t)
    if f is not None:
        depth1.add(f)
depth1.discard(ORCH)

print(f"    depth-1 fns: {len(depth1)}")

depth2: set[int] = set()
for f1 in sorted(depth1):
    for t in direct_callees(f1):
        f2 = enclosing_fn(t)
        if f2 is None:
            continue
        if f2 == ORCH or f2 in depth1:
            continue
        depth2.add(f2)
print(f"    depth-2 fns: {len(depth2)}")

graph = {ORCH: 0}
for f in depth1:
    graph[f] = 1
for f in depth2:
    graph[f] = graph.get(f, 2)

print(f"    graph nodes: {len(graph)}")

# ---- Per-fn scan ------------------------------------------------------------

ARG_REGS_MAP = {
    cx.X86_REG_RCX: "rcx", cx.X86_REG_ECX: "rcx",
    cx.X86_REG_RDX: "rdx", cx.X86_REG_EDX: "rdx",
    cx.X86_REG_R8:  "r8",  cx.X86_REG_R8D:  "r8",
    cx.X86_REG_R9:  "r9",  cx.X86_REG_R9D:  "r9",
}

CPU_INSNS = {"cpuid", "rdtsc", "rdtscp", "rdmsr", "sidt", "sgdt", "sldt", "str", "smsw", "in"}

MUTEX_APIS = {
    "CreateEventW", "CreateMutexW", "OpenMutexW", "CreateMutexExW",
    "OpenEventW", "CreateEventExW", "CreateSemaphoreW", "OpenSemaphoreW",
}
TIMING_APIS = {
    "GetSystemTimeAsFileTime", "QueryPerformanceCounter",
    "GetTickCount", "GetTickCount64", "timeGetTime",
}
ANTIDEBUG_APIS = {
    "IsDebuggerPresent", "CheckRemoteDebuggerPresent",
    "NtQueryInformationProcess", "OutputDebugStringA", "OutputDebugStringW",
    "GetThreadContext", "SetUnhandledExceptionFilter",
}
MODULE_APIS = {
    "LoadLibraryW", "LoadLibraryA", "LoadLibraryExW", "LoadLibraryExA",
    "GetModuleHandleW", "GetModuleHandleA", "GetModuleHandleExW",
    "GetProcAddress",
}
CPUFEAT_APIS = {
    "IsProcessorFeaturePresent", "GetNativeSystemInfo", "GetSystemInfo",
    "IsWow64Process", "IsWow64Process2", "GetSystemFirmwareTable",
    "GetLogicalProcessorInformation", "GetLogicalProcessorInformationEx",
}

def classify_api(api: str) -> str:
    base = api.split("!", 1)[-1]
    if base in MUTEX_APIS:    return "mutex"
    if base in TIMING_APIS:   return "timing"
    if base in ANTIDEBUG_APIS:return "antidebug"
    if base in MODULE_APIS:   return "module"
    if base in CPUFEAT_APIS:  return "cpu_feature"
    return "other"

BRANCHES = {"je","jz","jne","jnz","ja","jae","jb","jbe","jg","jge","jl","jle","js","jns","jc","jnc"}

def scan_fn(fn_va: int):
    insns = disasm_fn(fn_va)
    if not insns:
        return None
    iat_calls: list[tuple[int, str]] = []
    strings:   list[tuple[int, int, str]] = []   # (ins_va, tgt_va, s)
    specials:  list[tuple[int, str]] = []        # (va, mnem)
    probe_patterns: list[dict] = []
    rolling_args: dict[str, tuple[int, int]] = {}
    categories: set[str] = set()

    for i, ins in enumerate(insns):
        m  = ins.mnemonic
        op = ins.op_str

        # specials
        if m in CPU_INSNS:
            specials.append((ins.address, m))

        # lea reg, [rip+disp]
        if m == "lea" and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if (dst.type == cx.X86_OP_REG
                    and src.type == cx.X86_OP_MEM
                    and src.mem.base == cx.X86_REG_RIP):
                disp = src.mem.disp
                tgt  = ins.address + ins.size + disp
                reg  = ARG_REGS_MAP.get(dst.reg)
                if reg is not None:
                    rolling_args[reg] = (tgt, ins.address)
                sect = va_section(tgt)
                if sect in (".rdata", ".data"):
                    s = read_string_best(tgt)
                    if s and len(s) >= 3:
                        strings.append((ins.address, tgt, s))

        if m == "mov" and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if dst.type == cx.X86_OP_REG and src.type == cx.X86_OP_IMM:
                reg = ARG_REGS_MAP.get(dst.reg)
                if reg is not None:
                    rolling_args[reg] = (src.imm & 0xFFFFFFFFFFFFFFFF, ins.address)

        # IAT call
        if ins.bytes[:2] == b"\xff\x15" and len(ins.bytes) >= 6:
            disp32 = struct.unpack_from("<i", ins.bytes, 2)[0]
            slot   = ins.address + ins.size + disp32
            api    = iat_map.get(slot)
            if api:
                iat_calls.append((ins.address, api))
                categories.add(classify_api(api))

                # look-ahead window of 16 insns for test/cmp on eax/rax and conditional branch
                comp = None
                act  = None
                for j in range(i + 1, min(i + 17, len(insns))):
                    nxt = insns[j]
                    nm  = nxt.mnemonic
                    nop = nxt.op_str
                    if nm in ("test", "cmp"):
                        if comp is None:
                            # heuristic: must involve eax/rax/al or the IAT result register
                            if re.search(r"\b(eax|rax|al|ax|r0)\b", nop) or "," in nop:
                                comp = (nxt.address, f"{nm} {nop}")
                    elif nm in BRANCHES:
                        if comp is not None:
                            act = (nxt.address, f"{nm} {nop}")
                            break
                        # branch without preceding cmp/test still counts, but weaker
                        act = (nxt.address, f"{nm} {nop}")
                        break
                    elif nm in ("call", "jmp", "ret"):
                        break

                if comp is not None and act is not None:
                    probe_patterns.append(dict(
                        va=ins.address, api=api,
                        comp=comp[1], comp_va=comp[0],
                        act=act[1],   act_va=act[0],
                    ))

    # specials also count as probes (CPUID/RDTSC etc) - weaker, +1 each
    cpuid_rdtsc_count = sum(1 for _, m in specials)

    density = len(probe_patterns) + cpuid_rdtsc_count

    # Tag categories
    if cpuid_rdtsc_count:
        categories.add("vm_detect")

    return dict(
        fn_va=fn_va,
        depth=graph.get(fn_va, -1),
        size=fn_size(fn_va),
        iat_calls=iat_calls,
        strings=strings,
        specials=specials,
        probe_patterns=probe_patterns,
        density=density,
        categories=categories,
    )

print("[+] Scanning functions in graph")
scanned = {}
for f, d in graph.items():
    r = scan_fn(f)
    if r is not None:
        scanned[f] = r
print(f"    scanned {len(scanned)} fns")

# ---- Rank by probe-density --------------------------------------------------

probe_fns = [r for r in scanned.values() if r["density"] > 0]
probe_fns.sort(key=lambda r: (-r["density"], r["fn_va"]))
top20 = probe_fns[:20]
print(f"    probe fns: {len(probe_fns)}, top-20 selected")

# ---- Category counts across all probe fns -----------------------------------

cat_to_fns: dict[str, set[int]] = defaultdict(set)
for r in probe_fns:
    for c in r["categories"]:
        cat_to_fns[c].add(r["fn_va"])

cnt_mutex   = len(cat_to_fns.get("mutex", set()))
cnt_timing  = len(cat_to_fns.get("timing", set()))
cnt_cpuid   = len(cat_to_fns.get("vm_detect", set()))
cnt_vm      = cnt_cpuid  # alias
cnt_module  = len(cat_to_fns.get("module", set()))

# ---- Most suspicious: antidebug > vm_detect > mutex > module ---------------

def pick_suspicious():
    for cat in ("antidebug", "vm_detect", "mutex", "module", "timing", "cpu_feature"):
        if cat_to_fns.get(cat):
            fn = sorted(cat_to_fns[cat], key=lambda f: -scanned[f]["density"])[0]
            return scanned[fn], cat
    if probe_fns:
        return probe_fns[0], next(iter(probe_fns[0]["categories"]), "other")
    return None, None

sus, sus_cat = pick_suspicious()

# ---- Emit markdown ----------------------------------------------------------

print(f"[+] Writing {OUT_MD.name}")
L = []
L.append("# a.dll Preflight - 20 Key Probes (Stage 95)")
L.append("")
L.append(f"2-depth E8 call-graph from orchestrator `{ORCH:#x}`.")
L.append("")
L.append("## 0. Graph shape")
L.append("")
L.append("| metric | value |")
L.append("|---|---:|")
L.append(f"| depth-0 (orchestrator) | 1 |")
L.append(f"| depth-1 direct callees | {len(depth1)} |")
L.append(f"| depth-2 indirect callees | {len(depth2)} |")
L.append(f"| total graph nodes | {len(graph)} |")
L.append(f"| functions scanned | {len(scanned)} |")
L.append(f"| probe-like functions (density>0) | {len(probe_fns)} |")
L.append("")

L.append("## 1. Top 20 probe functions ranked by probe-density")
L.append("")
L.append("| rank | fn_va | depth | size | iat_calls | strings | cpuid/rdtsc/etc | density |")
L.append("|---:|---|---:|---:|---:|---:|---:|---:|")
for i, r in enumerate(top20, 1):
    sp = ",".join(sorted({m for _,m in r["specials"]})) or "-"
    L.append(
        f"| {i} | `{r['fn_va']:#x}` | {r['depth']} | "
        f"{r['size']:#x} | {len(r['iat_calls'])} | "
        f"{len(r['strings'])} | {sp} | {r['density']} |"
    )
L.append("")

L.append("## 2. Per-function detail (top 20)")
L.append("")
for i, r in enumerate(top20, 1):
    L.append(f"### {i}. `{r['fn_va']:#x}`  (depth={r['depth']}, size={r['size']:#x}, density={r['density']})")
    L.append("")
    cats = ", ".join(sorted(r["categories"])) or "-"
    L.append(f"- categories: {cats}")
    L.append(f"- IAT calls: {len(r['iat_calls'])}")
    L.append(f"- string refs: {len(r['strings'])}")
    L.append(f"- special insns: {len(r['specials'])}")
    L.append(f"- probe patterns (IAT -> test/cmp -> cond-branch): {len(r['probe_patterns'])}")
    L.append("")
    if r["iat_calls"]:
        L.append("  IAT calls:")
        L.append("")
        L.append("  | site | api |")
        L.append("  |---|---|")
        seen_apis = set()
        for va, api in r["iat_calls"]:
            key = api
            if key in seen_apis:
                continue
            seen_apis.add(key)
            L.append(f"  | `{va:#x}` | `{api}` |")
        L.append("")
    if r["specials"]:
        L.append("  Special instructions:")
        L.append("")
        for va, m in r["specials"][:12]:
            L.append(f"  - `{va:#x}` `{m}`")
        L.append("")
    if r["strings"]:
        L.append("  String refs (first 10):")
        L.append("")
        shown = 0
        seen_strs = set()
        for va, tgt, s in r["strings"]:
            if s in seen_strs:
                continue
            seen_strs.add(s)
            L.append(f"  - `{va:#x}` -> `{tgt:#x}` : `\"{s}\"`")
            shown += 1
            if shown >= 10:
                break
        L.append("")
    if r["probe_patterns"]:
        L.append("  Probe patterns (first 8):")
        L.append("")
        for p in r["probe_patterns"][:8]:
            L.append(
                f"  - `{p['va']:#x}` `{p['api']}` -> "
                f"`{p['comp']}`@`{p['comp_va']:#x}` -> "
                f"`{p['act']}`@`{p['act_va']:#x}`"
            )
        L.append("")

L.append("## 3. Full capability map")
L.append("")
L.append("API-call surface across the 2-depth graph (unique base API -> callers).")
L.append("")
api_to_callers: dict[str, set[int]] = defaultdict(set)
for r in scanned.values():
    for _, api in r["iat_calls"]:
        api_to_callers[api].add(r["fn_va"])

L.append("| api | # callers |")
L.append("|---|---:|")
for api in sorted(api_to_callers, key=lambda a: (-len(api_to_callers[a]), a)):
    L.append(f"| `{api}` | {len(api_to_callers[api])} |")
L.append("")

L.append("## 4. Category counts (probe-like fns)")
L.append("")
L.append("| category | fn count |")
L.append("|---|---:|")
for cat in ("antidebug","vm_detect","mutex","timing","module","cpu_feature","other"):
    L.append(f"| {cat} | {len(cat_to_fns.get(cat,set()))} |")
L.append("")

L.append("## 5. Notes")
L.append("")
if sus:
    apis_in_sus = ", ".join(sorted({a for _,a in sus["iat_calls"]}))[:400]
    L.append(
        f"- Most suspicious probe fn: `{sus['fn_va']:#x}` "
        f"(depth={sus['depth']}, density={sus['density']}, category={sus_cat}).  "
        f"APIs touched: {apis_in_sus or '-'}"
    )
L.append(
    "- Call-graph is strict 2-depth: depth-1 are the direct `E8` callees of the "
    f"orchestrator at `{ORCH:#x}`; depth-2 are their direct `E8` callees.  "
    "Indirect / register-target calls are not followed."
)
L.append(
    "- Probe-like = at least one `IAT_CALL -> TEST/CMP -> cond-branch` pattern "
    "in a 16-insn window, or any VM-detect primitive (CPUID/RDTSC/RDTSCP/RDMSR/"
    "SIDT/SGDT/SLDT/STR/SMSW/IN)."
)
L.append(
    "- Function bodies are bounded by RUNTIME_FUNCTION entries from "
    "`RUNTIME_FUNCTIONS_adll.txt`.  The orchestrator itself is one "
    "0x77fe-byte RUNTIME_FUNCTION."
)
L.append("")

OUT_MD.write_text("\n".join(L), encoding="utf-8")
print(f"[+] wrote {OUT_MD}")

# ---- Summary print ----------------------------------------------------------

print()
print("COUNTS:")
print(f"  graph_nodes      = {len(graph)}")
print(f"  depth1_fns       = {len(depth1)}")
print(f"  depth2_fns       = {len(depth2)}")
print(f"  probe_fns        = {len(probe_fns)}")
print(f"  mutex_probes     = {cnt_mutex}")
print(f"  timing_probes    = {cnt_timing}")
print(f"  cpuid_probes     = {cnt_cpuid}")
print(f"  vm_detect_probes = {cnt_vm}")
print(f"  module_probes    = {cnt_module}")
if sus:
    print(f"MOST_SUSPICIOUS_PROBE: fn={sus['fn_va']:#x} depth={sus['depth']} "
          f"density={sus['density']} cat={sus_cat}")
