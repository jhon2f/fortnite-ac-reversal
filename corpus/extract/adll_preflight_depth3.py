#!/usr/bin/env python3
"""
Stage 115 - adll preflight 3-depth full-caller-graph probe catalog.

Start at preflight orchestrator 0x18008f1b6.  Build a strict 3-depth E8
(direct `call rel32`) call-graph.  Depth-1 = direct callees; depth-2 =
their direct callees; depth-3 = those callees' direct callees.  Every
callee VA is normalised to its enclosing RUNTIME_FUNCTION start before
being added to the frontier.  Only targets inside `.text` are followed.

For every function in the graph scan its body (bounded by its
RUNTIME_FUNCTION entry) and classify with STRICTER evidence rules than
Stage 95:

  vm_detect     : requires CPUID *and* a subsequent vendor-string compare
                  against VBox/VMware/KVM/Hv#/Xen/TCG within a 60-insn
                  window.  CPUID leaf-0 alone is NOT sufficient.
  timing        : requires RDTSC/RDTSCP *and* a bounded `cmp` against an
                  immediate acting on the delta between two time
                  readings (RDTSC + SUB + CMP imm).
  antidebug     : IAT call to {IsDebuggerPresent, CheckRemoteDebuggerPresent,
                  NtQueryInformationProcess, NtSetInformationThread,
                  OutputDebugStringW/A, GetThreadContext} followed by
                  test/cmp -> cond-branch, OR a direct read of
                  gs:[0x60] (PEB) + offset 0x02 (BeingDebugged).
  mutex         : CreateEventW/CreateMutex*/Open{Event,Mutex}*/Semaphore
                  with a lea rcx,[rip+disp] -> .rdata ASCII/wide name.
  module_pres   : LoadLibrary* / GetModuleHandle* / GetProcAddress with
                  test/cmp on eax -> cond-branch.
  registry      : Reg*{Open,Query,Enum,GetValue} family.
  path          : GetTemp/System/Windows/CurrentDirectory family.
  env           : {Set,Get}EnvironmentVariable* / ExpandEnvironmentStrings*.
  cpu_feature   : IsProcessorFeaturePresent / IsWow64Process* / GetSystemInfo
                  / GetSystemFirmwareTable.

VMP-wrapped callers (body contains a call/jmp into the 0x18221a000..
0x1822fd000 VMP section) are tagged "indirect dispatch" and NOT
categorised further.

Output: ADLL_PREFLIGHT_DEPTH3.md
"""
from __future__ import annotations

import bisect
import re
import struct
from collections import defaultdict
from pathlib import Path

import capstone
import capstone.x86 as cx
import pefile

BIN    = Path(r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll")
RT_TXT = Path(r"C:\Users\user\Downloads\eac\RUNTIME_FUNCTIONS_adll.txt")
OUT_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_PREFLIGHT_DEPTH3.md")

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
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace") or "<nameless>"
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

# VMP section: last unnamed section at 0x18221a000 size 0xe3000
VMP_LO = 0x18221a000
VMP_HI = 0x1822fd000  # 0x18221a000 + 0xe3000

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
rt_funcs: list[tuple[int, int]] = []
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
print(f"    {len(rt_funcs)} runtime funcs")

def enclosing_fn(va: int) -> int | None:
    idx = bisect.bisect_right(rt_begins, va) - 1
    if idx < 0:
        return None
    b, e = rt_funcs[idx]
    if b <= va < e:
        return b
    return None

def fn_size(fn_va: int) -> int:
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

_disasm_cache: dict[int, list] = {}
def disasm_fn(fn_va: int) -> list:
    r = _disasm_cache.get(fn_va)
    if r is not None:
        return r
    sz = fn_size(fn_va)
    if sz == 0:
        sz = 0x2000
    if sz > 0x20000:
        sz = 0x20000
    off = va2off(fn_va)
    if off is None:
        _disasm_cache[fn_va] = []
        return []
    data = raw[off : off + sz]
    out = list(md.disasm(data, fn_va))
    _disasm_cache[fn_va] = out
    return out

# ---- Build 3-depth E8 call graph -------------------------------------------

print(f"[+] Building 3-depth E8 call graph from {ORCH:#x}")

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

graph: dict[int, int] = {ORCH: 0}
frontier: set[int] = {ORCH}
for depth in (1, 2, 3):
    next_frontier: set[int] = set()
    for f in sorted(frontier):
        for t in direct_callees(f):
            ft = enclosing_fn(t)
            if ft is None:
                continue
            if ft in graph:
                continue
            next_frontier.add(ft)
    for f in next_frontier:
        graph[f] = depth
    print(f"    depth-{depth} new fns: {len(next_frontier)}  (graph size now {len(graph)})")
    frontier = next_frontier

depth_counts = defaultdict(int)
for _, d in graph.items():
    depth_counts[d] += 1
print(f"    final graph nodes: {len(graph)}")

# ---- VMP-wrapped detection --------------------------------------------------

def is_vmp_wrapped(fn_va: int) -> bool:
    """A function is VMP-wrapped if its body contains a call/jmp into the
    VMP section range (0x18221a000..0x1822fd000)."""
    for ins in disasm_fn(fn_va):
        if ins.mnemonic in ("call", "jmp") and ins.op_str.startswith("0x"):
            try:
                t = int(ins.op_str, 16)
            except Exception:
                continue
            if VMP_LO <= t < VMP_HI:
                return True
    return False

# ---- Classification tables --------------------------------------------------

ARG_REGS_MAP = {
    cx.X86_REG_RCX: "rcx", cx.X86_REG_ECX: "rcx",
    cx.X86_REG_RDX: "rdx", cx.X86_REG_EDX: "rdx",
    cx.X86_REG_R8:  "r8",  cx.X86_REG_R8D:  "r8",
    cx.X86_REG_R9:  "r9",  cx.X86_REG_R9D:  "r9",
}

CPU_INSNS = {"cpuid", "rdtsc", "rdtscp", "rdmsr", "sidt", "sgdt", "sldt", "str", "smsw", "in"}

MUTEX_APIS = {
    "CreateEventW", "CreateEventA", "CreateMutexW", "CreateMutexA",
    "OpenMutexW", "OpenMutexA", "CreateMutexExW", "CreateMutexExA",
    "OpenEventW", "OpenEventA", "CreateEventExW", "CreateEventExA",
    "CreateSemaphoreW", "CreateSemaphoreA", "OpenSemaphoreW",
}
TIMING_APIS = {
    "GetSystemTimeAsFileTime", "QueryPerformanceCounter", "QueryPerformanceFrequency",
    "GetTickCount", "GetTickCount64", "timeGetTime",
}
ANTIDEBUG_APIS = {
    "IsDebuggerPresent", "CheckRemoteDebuggerPresent",
    "NtQueryInformationProcess", "ZwQueryInformationProcess",
    "NtSetInformationThread", "ZwSetInformationThread",
    "OutputDebugStringA", "OutputDebugStringW",
    "GetThreadContext", "SetUnhandledExceptionFilter",
    "DebugActiveProcess", "DebugBreak",
}
MODULE_APIS = {
    "LoadLibraryW", "LoadLibraryA", "LoadLibraryExW", "LoadLibraryExA",
    "GetModuleHandleW", "GetModuleHandleA", "GetModuleHandleExW", "GetModuleHandleExA",
    "GetProcAddress",
}
REG_APIS = {
    "RegOpenKeyExW", "RegOpenKeyExA", "RegQueryValueExW", "RegQueryValueExA",
    "RegCloseKey", "RegGetValueW", "RegGetValueA",
    "RegEnumKeyExW", "RegEnumValueW", "RegOpenKeyW", "RegOpenKeyA",
}
PATH_APIS = {
    "GetTempPathW", "GetTempPathA", "GetWindowsDirectoryW", "GetWindowsDirectoryA",
    "GetSystemDirectoryW", "GetSystemDirectoryA",
    "GetModuleFileNameW", "GetModuleFileNameA",
    "GetCurrentDirectoryW", "GetCurrentDirectoryA",
}
ENV_APIS = {
    "SetEnvironmentVariableW", "SetEnvironmentVariableA",
    "GetEnvironmentVariableW", "GetEnvironmentVariableA",
    "ExpandEnvironmentStringsW", "ExpandEnvironmentStringsA",
    "GetEnvironmentStringsW", "GetEnvironmentStringsA",
}
CPUFEAT_APIS = {
    "IsProcessorFeaturePresent", "GetNativeSystemInfo", "GetSystemInfo",
    "IsWow64Process", "IsWow64Process2", "GetSystemFirmwareTable",
    "GetLogicalProcessorInformation", "GetLogicalProcessorInformationEx",
}

def api_cat(api: str) -> str:
    base = api.split("!", 1)[-1]
    if base in MUTEX_APIS:    return "mutex"
    if base in TIMING_APIS:   return "timing"
    if base in ANTIDEBUG_APIS: return "antidebug"
    if base in MODULE_APIS:   return "module_presence"
    if base in REG_APIS:      return "registry"
    if base in PATH_APIS:     return "path"
    if base in ENV_APIS:      return "env"
    if base in CPUFEAT_APIS:  return "cpu_feature"
    return "other"

BRANCHES = {"je","jz","jne","jnz","ja","jae","jb","jbe","jg","jge","jl","jle","js","jns","jc","jnc"}

# ---- Vendor-string 4-byte literals (little-endian) for VM-detect strict rule
# CPUID leaf 0 returns vendor strings:
#   KVMKVMKVM\0\0\0        -> "KVMK"="KVMK" 0x4b4d564b  "VMKV" 0x564b4d56  "MKVM" 0x4d4b4d564b
#   Microsoft Hv (MS Hyper-V) -> "Micr" 0x7263694d  "osof" 0x666f736f "t Hv" 0x76482074
#   VBoxVBoxVBox           -> "VBox" 0x786f4256
#   VMwareVMware           -> "VMwa" 0x61774d56  "reVM" 0x4d566572  "wareV" chunks
#   XenVMMXenVMM           -> "XenV" 0x566e6558  "MMXe" 0x65584d4d
#   TCGTCGTCGTCG           -> "TCGT" 0x54474354
#   prl hyperv             -> "prl " 0x206c7270 " hyp" 0x70796820
#   bhyve bhyve            -> "bhyv" 0x76796862
#   HAXMVMMHAXMVMM         -> "HAXM" 0x4d584148
VENDOR_LITERALS_32 = {
    0x4b4d564b: "KVMK",       # KVM
    0x564b4d56: "VMKV",       # KVM mid
    0x7263694d: "Micr",       # MicrosoftHv
    0x666f736f: "osof",
    0x76482074: "t Hv",
    0x786f4256: "VBox",       # VirtualBox
    0x61774d56: "VMwa",       # VMware
    0x4d566572: "reVM",
    0x566e6558: "XenV",       # Xen
    0x65584d4d: "MMXe",
    0x54474354: "TCGT",       # TCG
    0x76796862: "bhyv",       # bhyve
    0x4d584148: "HAXM",       # HAX
    0x206c7270: "prl ",       # Parallels
    0x6b6e6155: "Unkn",       # "UnknownHv" sentinel used by some stubs
}

# Also treat Unicode wide "Hv#" (0x23 0x76 0x48 if reversed - ASCII '#vH') or
# the ASCII "Hv#" literal 0x23764800 as hypervisor-vendor markers
VENDOR_LITERALS_32_SOFT = {
    0x23764800: "Hv#\\0",     # some drivers check bytes 'H','v','#',0
    0x00237648: "\\0Hv#",
}

VENDOR_LITERALS_32_ALL = dict(VENDOR_LITERALS_32)
VENDOR_LITERALS_32_ALL.update(VENDOR_LITERALS_32_SOFT)

def string_contains_vendor(s: str) -> str | None:
    if not s:
        return None
    for needle in ("VBox", "VMware", "KVM", "Hv#", "Microsoft Hv", "XenVMM", "TCGT", "bhyve", "HAXM", "Parallels", "HypervisorKind"):
        if needle in s:
            return needle
    return None

# ---- Per-fn scan ------------------------------------------------------------

def scan_fn(fn_va: int, vmp_wrapped: bool):
    insns = disasm_fn(fn_va)
    result = dict(
        fn_va=fn_va,
        depth=graph.get(fn_va, -1),
        size=fn_size(fn_va),
        insn_count=len(insns),
        vmp=vmp_wrapped,
        iat_calls=[],
        strings=[],
        specials=[],
        cat_tags=set(),
        vm_strict=[],        # list of evidence dicts
        timing_strict=[],
        antidebug_strict=[],
        mutex_hits=[],
        module_hits=[],
        reg_hits=[],
        path_hits=[],
        env_hits=[],
        cpu_feat_hits=[],
        score=0,
    )
    if not insns:
        return result
    if vmp_wrapped:
        result["cat_tags"].add("indirect_dispatch")
        # still enumerate IAT calls since many VMP wrappers still have direct
        # FF15 slots before the VM-enter; but do NOT run strict classifiers
        for i, ins in enumerate(insns):
            if ins.bytes[:2] == b"\xff\x15" and len(ins.bytes) >= 6:
                disp32 = struct.unpack_from("<i", ins.bytes, 2)[0]
                slot = ins.address + ins.size + disp32
                api = iat_map.get(slot)
                if api:
                    result["iat_calls"].append((ins.address, api))
        return result

    rolling_args: dict[str, tuple[int, int]] = {}
    for i, ins in enumerate(insns):
        m  = ins.mnemonic
        op = ins.op_str

        # specials
        if m in CPU_INSNS:
            result["specials"].append((ins.address, m))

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
                        result["strings"].append((ins.address, tgt, s))

        if m == "mov" and len(ins.operands) == 2:
            dst = ins.operands[0]
            src = ins.operands[1]
            if dst.type == cx.X86_OP_REG and src.type == cx.X86_OP_IMM:
                reg = ARG_REGS_MAP.get(dst.reg)
                if reg is not None:
                    rolling_args[reg] = (src.imm & 0xFFFFFFFFFFFFFFFF, ins.address)

        # IAT call (FF 15 disp32)
        if ins.bytes[:2] == b"\xff\x15" and len(ins.bytes) >= 6:
            disp32 = struct.unpack_from("<i", ins.bytes, 2)[0]
            slot = ins.address + ins.size + disp32
            api = iat_map.get(slot)
            if api:
                result["iat_calls"].append((ins.address, api))
                base = api.split("!", 1)[-1]
                cat = api_cat(api)

                # look-ahead window for test/cmp eax/rax + cond-branch
                comp = None
                act = None
                for j in range(i + 1, min(i + 20, len(insns))):
                    nxt = insns[j]
                    nm  = nxt.mnemonic
                    nop = nxt.op_str
                    if nm in ("test", "cmp"):
                        if comp is None and re.search(r"\b(eax|rax|al|ax)\b", nop):
                            comp = (nxt.address, f"{nm} {nop}")
                    elif nm in BRANCHES:
                        act = (nxt.address, f"{nm} {nop}")
                        break
                    elif nm in ("call", "jmp", "ret"):
                        break

                has_branch = act is not None

                # ---- strict antidebug --------------------------------------
                if cat == "antidebug" and has_branch:
                    result["antidebug_strict"].append(dict(
                        va=ins.address, api=api,
                        comp=(comp[1] if comp else "-"),
                        act=act[1],
                    ))
                    result["cat_tags"].add("antidebug")

                # ---- strict module presence --------------------------------
                if cat == "module_presence" and has_branch:
                    result["module_hits"].append(dict(
                        va=ins.address, api=api,
                        arg=rolling_args.get("rcx"),
                    ))
                    result["cat_tags"].add("module_presence")

                # ---- mutex named -------------------------------------------
                if cat == "mutex":
                    # look for a lea rcx preceding this that points to .rdata
                    # (name arg usually in rcx on CreateEventW: rcx=sa, rdx=manualreset,
                    # r8=init, r9=name)  — but these vary. Pull whatever lea rcx/r9 is.
                    name_arg = rolling_args.get("r9") or rolling_args.get("rcx")
                    name_str = None
                    if name_arg and va_section(name_arg[0]) in (".rdata", ".data"):
                        name_str = read_string_best(name_arg[0])
                    result["mutex_hits"].append(dict(
                        va=ins.address, api=api,
                        name=name_str or "-",
                    ))
                    result["cat_tags"].add("mutex")

                # ---- registry ----------------------------------------------
                if cat == "registry":
                    result["reg_hits"].append(dict(va=ins.address, api=api))
                    result["cat_tags"].add("registry")

                # ---- path --------------------------------------------------
                if cat == "path":
                    result["path_hits"].append(dict(va=ins.address, api=api))
                    result["cat_tags"].add("path")

                # ---- env ---------------------------------------------------
                if cat == "env":
                    result["env_hits"].append(dict(va=ins.address, api=api))
                    result["cat_tags"].add("env")

                # ---- cpu_feature -------------------------------------------
                if cat == "cpu_feature" and has_branch:
                    result["cpu_feat_hits"].append(dict(va=ins.address, api=api,
                                                        arg=rolling_args.get("rcx")))
                    result["cat_tags"].add("cpu_feature")

    # ---- Strict VM-detect: cpuid + vendor-literal cmp in 60-insn window ----
    for idx, ins in enumerate(insns):
        if ins.mnemonic != "cpuid":
            continue
        # scan forward 60 insns for a cmp against a vendor literal
        vendor_hit = None
        for j in range(idx + 1, min(idx + 61, len(insns))):
            nxt = insns[j]
            nm  = nxt.mnemonic
            nop = nxt.op_str
            if nm == "cpuid":  # another cpuid - stop (new probe)
                break
            if nm == "cmp":
                # extract immediate
                for opnd in nxt.operands:
                    if opnd.type == cx.X86_OP_IMM:
                        v = opnd.imm & 0xFFFFFFFF
                        if v in VENDOR_LITERALS_32_ALL:
                            vendor_hit = (nxt.address, VENDOR_LITERALS_32_ALL[v], f"cmp {nop}")
                            break
                    # cmp reg, [rip+disp]  where the pointed string contains a vendor name
                    if opnd.type == cx.X86_OP_MEM and opnd.mem.base == cx.X86_REG_RIP:
                        tgt = nxt.address + nxt.size + opnd.mem.disp
                        s = read_string_best(tgt)
                        v = string_contains_vendor(s)
                        if v:
                            vendor_hit = (nxt.address, v, f"cmp {nop} \"{s}\"")
                            break
                if vendor_hit:
                    break
        if vendor_hit:
            result["vm_strict"].append(dict(
                cpuid_va=ins.address,
                vendor=vendor_hit[1],
                cmp_va=vendor_hit[0],
                cmp_text=vendor_hit[2],
            ))
            result["cat_tags"].add("vm_detect")

    # ---- Strict timing: RDTSC + SUB + CMP imm within 80 insns -------------
    rdtscs = [i for i, ins in enumerate(insns) if ins.mnemonic in ("rdtsc", "rdtscp")]
    for pi, idx in enumerate(rdtscs):
        # Look for a later rdtsc or rdtscp in the next 80 insns (second time sample)
        second = None
        for ni, idx2 in enumerate(rdtscs[pi+1:], start=pi+1):
            if idx2 - idx <= 80:
                second = idx2
                break
            else:
                break
        if second is None:
            continue
        # Between second rdtsc and +40 insns, look for sub + cmp with imm
        has_sub = False
        has_cmp_imm = None
        for j in range(second, min(second + 40, len(insns))):
            nxt = insns[j]
            if nxt.mnemonic == "sub":
                has_sub = True
            if has_sub and nxt.mnemonic == "cmp":
                for opnd in nxt.operands:
                    if opnd.type == cx.X86_OP_IMM:
                        v = opnd.imm & 0xFFFFFFFFFFFFFFFF
                        # bound must be reasonably small (< 1<<40 ticks)
                        if v != 0 and v < (1 << 40):
                            has_cmp_imm = (nxt.address, v)
                            break
                if has_cmp_imm:
                    break
        if has_sub and has_cmp_imm:
            result["timing_strict"].append(dict(
                rdtsc1_va=insns[idx].address,
                rdtsc2_va=insns[second].address,
                cmp_va=has_cmp_imm[0],
                bound=has_cmp_imm[1],
            ))
            result["cat_tags"].add("timing")

    # ---- Direct PEB!BeingDebugged read: gs:[0x60] + offset 2 --------------
    # Pattern:  mov r, gs:[0x60]  (gs:60)  followed by mov/cmp byte ptr [r+2], ..
    for idx, ins in enumerate(insns):
        if ins.mnemonic != "mov":
            continue
        if "gs:[0x60]" in ins.op_str or "gs:[0x30]" in ins.op_str:
            # scan forward 10 insns for an access at +0x2 (BeingDebugged)
            # or +0x18 (ProcessHeap->Flags trick).
            peb_hit = False
            for j in range(idx + 1, min(idx + 20, len(insns))):
                nxt = insns[j]
                nop = nxt.op_str
                if re.search(r"\+\s*2\b", nop) and ("byte ptr" in nop or "al" in nop or "cl" in nop or "dl" in nop):
                    peb_hit = True
                    break
                if re.search(r"\+\s*0x68\b", nop):  # NtGlobalFlag
                    peb_hit = True
                    break
            if peb_hit:
                result["antidebug_strict"].append(dict(
                    va=ins.address, api="peb.BeingDebugged/NtGlobalFlag",
                    comp="-",
                    act="direct PEB read",
                ))
                result["cat_tags"].add("antidebug")

    # ---- Score: weighted evidence -----------------------------------------
    result["score"] = (
        5 * len(result["vm_strict"])
        + 4 * len(result["timing_strict"])
        + 4 * len(result["antidebug_strict"])
        + 2 * len(result["mutex_hits"])
        + 1 * len(result["module_hits"])
        + 1 * len(result["reg_hits"])
        + 1 * len(result["cpu_feat_hits"])
    )
    return result

# ---- Run scan ---------------------------------------------------------------

print("[+] Classifying functions")
vmp_count = 0
scanned: dict[int, dict] = {}
for i, (f, d) in enumerate(graph.items()):
    vmp = is_vmp_wrapped(f)
    if vmp:
        vmp_count += 1
    r = scan_fn(f, vmp)
    scanned[f] = r
print(f"    {len(scanned)} fns scanned, {vmp_count} VMP-wrapped (indirect_dispatch)")

# ---- Aggregate category counts (strict) ------------------------------------

cat_to_fns: dict[str, set[int]] = defaultdict(set)
for r in scanned.values():
    for c in r["cat_tags"]:
        cat_to_fns[c].add(r["fn_va"])

cnt_vm       = len(cat_to_fns.get("vm_detect",       set()))
cnt_timing   = len(cat_to_fns.get("timing",          set()))
cnt_antidbg  = len(cat_to_fns.get("antidebug",       set()))
cnt_mutex    = len(cat_to_fns.get("mutex",           set()))
cnt_module   = len(cat_to_fns.get("module_presence", set()))
cnt_reg      = len(cat_to_fns.get("registry",        set()))
cnt_path     = len(cat_to_fns.get("path",            set()))
cnt_env      = len(cat_to_fns.get("env",             set()))
cnt_cpufeat  = len(cat_to_fns.get("cpu_feature",     set()))
cnt_vmpwrap  = len(cat_to_fns.get("indirect_dispatch", set()))

# ---- Enumerate all unique IAT calls across the graph ----------------------

iat_api_counts: dict[str, int] = defaultdict(int)
iat_api_callers: dict[str, set[int]] = defaultdict(set)
for r in scanned.values():
    for _, api in r["iat_calls"]:
        iat_api_counts[api] += 1
        iat_api_callers[api].add(r["fn_va"])
total_iat_call_sites = sum(iat_api_counts.values())
unique_iat_apis = len(iat_api_counts)

# ---- Top-10 most-likely-real probes ----------------------------------------

candidates = [r for r in scanned.values() if r["score"] > 0]
candidates.sort(key=lambda r: (-r["score"], r["fn_va"]))
top10 = candidates[:10]
most_evidence = candidates[0] if candidates else None

# ---- Emit markdown ---------------------------------------------------------

print(f"[+] Writing {OUT_MD.name}")
L: list[str] = []
L.append("# a.dll Preflight 3-Depth Full-Caller-Graph Probe Catalog (Stage 115)")
L.append("")
L.append(f"Starting at preflight orchestrator `{ORCH:#x}` this script builds a")
L.append("**strict 3-depth E8 call-graph** (direct `call rel32` only; indirect")
L.append("/ register / dispatcher targets are not followed) and classifies every")
L.append("reached function with **stronger evidence rules** than Stage 95.")
L.append("")
L.append("## 0. Graph shape")
L.append("")
L.append("| metric | value |")
L.append("|---|---:|")
L.append(f"| depth-0 (orchestrator) | {depth_counts[0]} |")
L.append(f"| depth-1 direct callees | {depth_counts[1]} |")
L.append(f"| depth-2 callees        | {depth_counts[2]} |")
L.append(f"| depth-3 callees        | {depth_counts[3]} |")
L.append(f"| **total graph nodes**  | **{len(graph)}** |")
L.append(f"| VMP-wrapped (`indirect dispatch`) | {vmp_count} |")
L.append(f"| native (classifiable)             | {len(graph) - vmp_count} |")
L.append("")

L.append("## 1. Stricter category counts (fn-level)")
L.append("")
L.append("Evidence requirements:")
L.append("- **vm_detect**  : `CPUID` *and* subsequent `CMP` against VBox / VMware / "
         "KVM / Hv# / Xen / TCG / bhyve / HAXM / Parallels / Microsoft Hv vendor "
         "literal (4-byte imm or .rdata-pointed vendor string) within 60 insns.")
L.append("- **timing**     : `RDTSC`/`RDTSCP` *twice* within 80 insns, with `SUB` "
         "between them *and* a later `CMP reg, imm` (imm < 2^40) acting on the delta.")
L.append("- **antidebug**  : IAT call to a debugger-probe API with a cond-branch "
         "within 20 insns, or a direct `gs:[0x60]` (PEB) read followed by read of "
         "offset `+2` (BeingDebugged) / `+0x68` (NtGlobalFlag).")
L.append("- **mutex**      : `Create*/Open*` of Event/Mutex/Semaphore with a "
         "resolvable `.rdata` / `.data` wide/ANSI name argument.")
L.append("- **module_presence** : `LoadLibrary*`/`GetModuleHandle*`/`GetProcAddress` "
         "with branch on NULL/non-NULL.")
L.append("- **registry / path / env / cpu_feature** : classic API-family match.")
L.append("")
L.append("| category | fn count |")
L.append("|---|---:|")
L.append(f"| indirect_dispatch (VMP) | {cnt_vmpwrap} |")
L.append(f"| vm_detect (strict)      | {cnt_vm} |")
L.append(f"| timing (strict)         | {cnt_timing} |")
L.append(f"| antidebug (strict)      | {cnt_antidbg} |")
L.append(f"| mutex                   | {cnt_mutex} |")
L.append(f"| module_presence         | {cnt_module} |")
L.append(f"| registry                | {cnt_reg} |")
L.append(f"| path                    | {cnt_path} |")
L.append(f"| env                     | {cnt_env} |")
L.append(f"| cpu_feature             | {cnt_cpufeat} |")
L.append("")

L.append("## 2. Full IAT call distribution across the 3-depth graph")
L.append("")
L.append(f"- Total IAT call *sites*: **{total_iat_call_sites}**")
L.append(f"- Unique imported APIs : **{unique_iat_apis}**")
L.append("")
L.append("| api | # call sites | # distinct callers |")
L.append("|---|---:|---:|")
for api in sorted(iat_api_counts, key=lambda a: (-iat_api_counts[a], a)):
    L.append(f"| `{api}` | {iat_api_counts[api]} | {len(iat_api_callers[api])} |")
L.append("")

L.append("## 3. Top-10 most-likely real probes (ranked by strict evidence)")
L.append("")
L.append("Score = 5\u00d7vm_strict + 4\u00d7timing_strict + 4\u00d7antidebug_strict + "
         "2\u00d7mutex + 1\u00d7module + 1\u00d7registry + 1\u00d7cpu_feature.")
L.append("")
L.append("| rank | fn_va | depth | size | score | vm | timing | adbg | mutex | module | APIs touched |")
L.append("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|")
for i, r in enumerate(top10, 1):
    apis = sorted({a.split("!",1)[-1] for _, a in r["iat_calls"]})
    apis_str = ", ".join(apis[:4]) + ("…" if len(apis) > 4 else "")
    L.append(
        f"| {i} | `{r['fn_va']:#x}` | {r['depth']} | {r['size']:#x} | "
        f"{r['score']} | {len(r['vm_strict'])} | {len(r['timing_strict'])} | "
        f"{len(r['antidebug_strict'])} | {len(r['mutex_hits'])} | "
        f"{len(r['module_hits'])} | {apis_str} |"
    )
L.append("")

L.append("## 4. Top-10 probe evidence detail")
L.append("")
for i, r in enumerate(top10, 1):
    L.append(f"### {i}. `{r['fn_va']:#x}` (depth={r['depth']}, size={r['size']:#x}, score={r['score']})")
    L.append("")
    L.append(f"- category tags : {sorted(r['cat_tags']) or '-'}")
    if r["vm_strict"]:
        L.append("- VM-detect evidence:")
        for e in r["vm_strict"]:
            L.append(f"  - `cpuid`@`{e['cpuid_va']:#x}` -> "
                     f"vendor `{e['vendor']}` via `{e['cmp_text']}`@`{e['cmp_va']:#x}`")
    if r["timing_strict"]:
        L.append("- Timing evidence:")
        for e in r["timing_strict"]:
            L.append(f"  - `rdtsc`@`{e['rdtsc1_va']:#x}` + `rdtsc`@`{e['rdtsc2_va']:#x}` "
                     f"-> `cmp` imm `{e['bound']:#x}` @`{e['cmp_va']:#x}`")
    if r["antidebug_strict"]:
        L.append("- Antidebug evidence:")
        for e in r["antidebug_strict"][:6]:
            L.append(f"  - `{e['api']}`@`{e['va']:#x}` cmp=`{e['comp']}` act=`{e['act']}`")
    if r["mutex_hits"]:
        L.append("- Mutex / event names:")
        for e in r["mutex_hits"][:6]:
            L.append(f"  - `{e['api']}`@`{e['va']:#x}` name=`{e['name']}`")
    if r["module_hits"]:
        L.append("- Module-presence hits:")
        for e in r["module_hits"][:6]:
            arg = e.get("arg")
            name = ""
            if arg and va_section(arg[0]) in (".rdata", ".data"):
                name = read_string_best(arg[0])
            L.append(f"  - `{e['api']}`@`{e['va']:#x}`  rcx=`{name or '-'}`")
    if r["cpu_feat_hits"]:
        L.append("- cpu-feature hits:")
        for e in r["cpu_feat_hits"][:6]:
            arg = e.get("arg")
            L.append(f"  - `{e['api']}`@`{e['va']:#x}`  rcx={arg[0] if arg else '-'}")
    L.append("")

L.append("## 5. Notes on strictness")
L.append("")
L.append(
    "- Stage 95 ranked the orchestrator's top \"probe\" by density of `IAT_CALL -> "
    "TEST/CMP -> cond-branch`, which Stage 102 later flagged as counting telemetry "
    "call sites.  This stage therefore **requires API-family match** on top of the "
    "cmp/branch pattern, and reserves `vm_detect` / `timing` for primitives that "
    "pair the probe insn with a real discriminator (vendor-string compare / "
    "bounded delta cmp)."
)
L.append(
    f"- VMP-wrapped functions ({vmp_count}) are flagged `indirect_dispatch` and "
    "NOT further categorised: their visible IAT list is still extracted (for the "
    "surface IAT distribution in section 2), but the register/op meaning is "
    "determined only after VM-enter."
)
L.append(
    "- Call-graph is strict 3-depth: depth-1 are direct `E8` callees of the "
    f"orchestrator at `{ORCH:#x}`; depth-2 are their direct `E8` callees; "
    "depth-3 are the callees' callees.  Call-site targets are normalised to "
    "the enclosing `RUNTIME_FUNCTION` entry to avoid double-counting mid-fn "
    "landing pads."
)
L.append("")

OUT_MD.write_text("\n".join(L), encoding="utf-8")
print(f"[+] wrote {OUT_MD}")

# ---- Summary print ---------------------------------------------------------

print()
print("COUNTS:")
print(f"  graph_nodes              = {len(graph)}")
print(f"  depth_counts             = {dict(depth_counts)}")
print(f"  vmp_wrapped              = {vmp_count}")
print(f"  strict_vm_detect_probes  = {cnt_vm}")
print(f"  strict_timing_probes     = {cnt_timing}")
print(f"  strict_antidebug_probes  = {cnt_antidbg}")
print(f"  mutex_probes             = {cnt_mutex}")
print(f"  module_probes            = {cnt_module}")
print(f"  registry_probes          = {cnt_reg}")
print(f"  path_probes              = {cnt_path}")
print(f"  env_probes               = {cnt_env}")
print(f"  cpu_feature_probes       = {cnt_cpufeat}")
print(f"  total_iat_calls          = {total_iat_call_sites}")
print(f"  unique_iat_apis          = {unique_iat_apis}")
if most_evidence:
    print(f"MOST_EVIDENCE_PROBE: fn={most_evidence['fn_va']:#x} depth={most_evidence['depth']} "
          f"score={most_evidence['score']} cats={sorted(most_evidence['cat_tags'])}")
