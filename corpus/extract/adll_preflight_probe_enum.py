#!/usr/bin/env python3
"""
Stage 65 - adll preflight environment-probe enumeration.

Starting at the preflight orchestrator 0x18008f1b6 this script linearly
disassembles up to 0x8000 bytes, enumerates every IAT call (FF 15 ...),
every indirect/direct call, every CPUID / RDTSC / SIDT / SGDT /
IsProcessorFeaturePresent / GetSystemTimeAsFileTime / registry probe,
and for each probe it extracts:

 * the string argument (from the last LEA rcx/rdx/r8/r9, [rip+disp] into
   .rdata that preceded the call) when there is one;
 * the comparison / test that follows the call inside a 16-instruction
   window;
 * the control-flow action taken on detection (jz, jnz, jmp -> abort).

Output: C:/Users/user/Downloads/eac/ADLL_PREFLIGHT_PROBES.md
"""
from __future__ import annotations

import struct
from collections import defaultdict
from pathlib import Path

import capstone
import capstone.x86 as cx
import pefile

BIN = Path(r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll")
OUT_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_PREFLIGHT_PROBES.md")

IB = 0x180000000
ORCH = 0x18008F1B6
SCAN_BYTES = 0x8000

# ---------- PE / section map ------------------------------------------------

print(f"[+] Loading {BIN.name}")
raw = BIN.read_bytes()
pe = pefile.PE(str(BIN), fast_load=False)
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

def read_cstr_wide(va: int, max_chars: int = 128) -> str:
    off = va2off(va)
    if off is None:
        return ""
    chars = []
    for i in range(max_chars):
        if off + 2 * i + 1 >= len(raw):
            break
        c = raw[off + 2 * i] | (raw[off + 2 * i + 1] << 8)
        if c == 0:
            break
        if 0x20 <= c < 0x7f:
            chars.append(chr(c))
        else:
            chars.append("\\x%02x" % (c & 0xff))
    s = "".join(chars)
    return s

def read_cstr_ansi(va: int, max_chars: int = 128) -> str:
    off = va2off(va)
    if off is None:
        return ""
    chars = []
    for i in range(max_chars):
        if off + i >= len(raw):
            break
        c = raw[off + i]
        if c == 0:
            break
        if 0x20 <= c < 0x7f:
            chars.append(chr(c))
        else:
            chars.append(".")
    return "".join(chars)

def read_string_best(va: int) -> str:
    """Pick wide-string if the second byte is zero, else ansi."""
    off = va2off(va)
    if off is None or off + 1 >= len(raw):
        return ""
    # heuristic: if byte1 == 0 and byte0 is printable → wide
    if raw[off] and 0x20 <= raw[off] < 0x7f and raw[off + 1] == 0:
        w = read_cstr_wide(va)
        if len(w) >= 2:
            return w
    return read_cstr_ansi(va)

# ---------- IAT map --------------------------------------------------------

print("[+] Building IAT slot map")
iat_map: dict[int, str] = {}
if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        dll = entry.dll.decode("latin-1", errors="replace")
        for imp in entry.imports:
            if imp.name:
                iat_map[imp.address] = f"{dll}!{imp.name.decode('latin-1', 'replace')}"
            elif imp.ordinal:
                iat_map[imp.address] = f"{dll}!#{imp.ordinal}"
print(f"    {len(iat_map)} IAT slots")

# ---------- Capstone -------------------------------------------------------

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

off = va2off(ORCH)
assert off is not None, "orch not in file"
data = raw[off : off + SCAN_BYTES]
insns = list(md.disasm(data, ORCH))
print(f"[+] disassembled {len(insns)} insns starting at {ORCH:#x}")

# Index by address for quick lookahead
addr2idx = {ins.address: i for i, ins in enumerate(insns)}

# ---------- Classification tables -----------------------------------------

MUTEX_APIS = {
    "CreateEventW", "CreateMutexW", "OpenMutexW", "CreateMutexExW",
    "OpenEventW", "CreateEventExW",
}
TIMING_APIS = {
    "GetSystemTimeAsFileTime", "QueryPerformanceCounter",
    "GetTickCount", "GetTickCount64", "timeGetTime",
}
ANTIDEBUG_APIS = {
    "IsDebuggerPresent", "CheckRemoteDebuggerPresent",
    "NtQueryInformationProcess", "OutputDebugStringA",
    "OutputDebugStringW",
}
MODULE_APIS = {
    "LoadLibraryW", "LoadLibraryA", "LoadLibraryExW",
    "LoadLibraryExA", "GetModuleHandleW", "GetModuleHandleA",
    "GetModuleHandleExW", "GetProcAddress",
}
REG_APIS = {
    "RegOpenKeyExW", "RegOpenKeyExA", "RegQueryValueExW",
    "RegQueryValueExA", "RegCloseKey", "RegGetValueW",
    "RegEnumKeyExW",
}
PATH_APIS = {
    "GetTempPathW", "GetTempPathA", "GetWindowsDirectoryW",
    "GetSystemDirectoryW", "GetModuleFileNameW", "GetCurrentDirectoryW",
    "GetEnvironmentVariableW",  # env, placed here as path-like too
}
ENV_APIS = {
    "SetEnvironmentVariableW", "GetEnvironmentVariableW",
    "SetEnvironmentVariableA", "GetEnvironmentVariableA",
    "ExpandEnvironmentStringsW",
}
CPUFEAT_APIS = {
    "IsProcessorFeaturePresent",
    "GetNativeSystemInfo", "GetSystemInfo",
    "IsWow64Process",
}
SERVICE_APIS = {
    "OpenSCManagerW", "OpenServiceW", "QueryServiceStatus",
    "QueryServiceConfigW", "StartServiceW", "ControlService",
    "CloseServiceHandle",
}

def classify(api: str) -> str:
    base = api.split("!", 1)[-1]
    if base in MUTEX_APIS:
        return "mutex"
    if base in TIMING_APIS:
        return "timing"
    if base in ANTIDEBUG_APIS:
        return "antidebug"
    if base in MODULE_APIS:
        return "module_presence"
    if base in REG_APIS:
        return "registry"
    if base in PATH_APIS:
        return "path"
    if base in ENV_APIS:
        return "env"
    if base in CPUFEAT_APIS:
        return "cpu_feature"
    if base in SERVICE_APIS:
        return "service"
    return "other"

# ---------- Track register state (last lea rcx/rdx/r8/r9 ← rip-rel .rdata) --

ARG_REGS = {cx.X86_REG_RCX, cx.X86_REG_RDX, cx.X86_REG_R8, cx.X86_REG_R9,
            cx.X86_REG_ECX, cx.X86_REG_EDX, cx.X86_REG_R8D, cx.X86_REG_R9D}

REG_NAME = {
    cx.X86_REG_RCX: "rcx", cx.X86_REG_ECX: "rcx",
    cx.X86_REG_RDX: "rdx", cx.X86_REG_EDX: "rdx",
    cx.X86_REG_R8: "r8",   cx.X86_REG_R8D: "r8",
    cx.X86_REG_R9: "r9",   cx.X86_REG_R9D: "r9",
}

# For each insn, maintain a dict of 'rcx'/'rdx'/'r8'/'r9' → (rip_target, ins_addr)
# Only update on LEA reg, [rip+disp]
def canonical_reg(regid: int) -> str | None:
    return REG_NAME.get(regid)

# ---------- Enumeration ----------------------------------------------------

probes = []  # list of dict
cpu_specials = []  # cpuid/rdtsc/sidt/sgdt/rdtscp/in
seen_ff15_sites: set[int] = set()

# arg tracking rolling state
rolling_args: dict[str, tuple[int, int]] = {}  # reg -> (target_va, site_va)

for i, ins in enumerate(insns):
    m = ins.mnemonic
    op = ins.op_str

    # Special instructions
    if m in ("cpuid", "rdtsc", "rdtscp", "sidt", "sgdt", "sldt", "str", "smsw", "in"):
        cpu_specials.append(dict(
            va=ins.address, mnem=m, op=op,
        ))

    # Track LEA reg, [rip+disp]
    if m == "lea" and len(ins.operands) == 2:
        dst = ins.operands[0]
        src = ins.operands[1]
        if (dst.type == cx.X86_OP_REG
                and src.type == cx.X86_OP_MEM
                and src.mem.base == cx.X86_REG_RIP):
            disp = src.mem.disp
            tgt = ins.address + ins.size + disp
            reg = canonical_reg(dst.reg)
            if reg is not None:
                rolling_args[reg] = (tgt, ins.address)

    # Track MOV reg, imm (e.g., mov ecx, 23 for IsProcessorFeaturePresent)
    if m == "mov" and len(ins.operands) == 2:
        dst = ins.operands[0]
        src = ins.operands[1]
        if dst.type == cx.X86_OP_REG and src.type == cx.X86_OP_IMM:
            reg = canonical_reg(dst.reg)
            if reg is not None:
                rolling_args[reg] = (src.imm & 0xFFFFFFFFFFFFFFFF, ins.address)

    # ---- IAT call: FF 15 disp32 -> call qword ptr [rip+disp32] ----
    is_iat_call = False
    iat_tgt = None
    api_name = None
    if ins.bytes[:2] == b"\xff\x15" and len(ins.bytes) >= 6:
        disp32 = struct.unpack_from("<i", ins.bytes, 2)[0]
        iat_slot = ins.address + ins.size + disp32
        iat_tgt = iat_slot
        api_name = iat_map.get(iat_slot)
        if api_name:
            is_iat_call = True
            seen_ff15_sites.add(ins.address)

    # ---- Direct call imm ----
    direct_call_target = None
    if m == "call" and op.startswith("0x"):
        try:
            direct_call_target = int(op, 16)
        except Exception:
            pass

    # Record only probe-like calls (IAT) or specific indirect cases
    if is_iat_call:
        cat = classify(api_name)
        # extract args from rolling state
        arg_rcx = rolling_args.get("rcx")
        arg_rdx = rolling_args.get("rdx")
        arg_r8 = rolling_args.get("r8")
        arg_r9 = rolling_args.get("r9")

        # Build argument string per arg register
        def fmt_arg(reg_name: str, pair):
            if pair is None:
                return None
            tv, sa = pair
            sect = va_section(tv)
            if sect in (".rdata", ".data"):
                s = read_string_best(tv)
                if s:
                    return f"{reg_name}=\"{s}\"@{tv:#x}"
                return f"{reg_name}=[{tv:#x} {sect}]"
            return f"{reg_name}=imm={tv:#x}"

        parts = []
        for r, p in (("rcx", arg_rcx), ("rdx", arg_rdx), ("r8", arg_r8), ("r9", arg_r9)):
            v = fmt_arg(r, p)
            if v:
                parts.append(v)
        arg_str = "; ".join(parts)

        # For IsProcessorFeaturePresent, rcx is a feature-number immediate
        if api_name and api_name.endswith("IsProcessorFeaturePresent") and arg_rcx:
            arg_str = f"PF_{arg_rcx[0]:#x}; " + arg_str

        # Flag "launcher_error.error_debugger" proximity as antidebug evidence
        antidebug_hint = False
        for p in (arg_rcx, arg_rdx, arg_r8, arg_r9):
            if p is None:
                continue
            tv, _ = p
            if va_section(tv) == ".rdata":
                s = read_string_best(tv)
                if s and "error_debugger" in s:
                    antidebug_hint = True
                    break
        if antidebug_hint and cat == "other":
            cat = "antidebug"

        # ---- Look ahead ≤24 insns for cmp/test/jz/jnz pattern ----
        comp_info = ""
        action_info = ""
        for j in range(i + 1, min(i + 25, len(insns))):
            nxt = insns[j]
            nm = nxt.mnemonic
            nop = nxt.op_str
            if nm in ("test", "cmp"):
                if not comp_info:
                    comp_info = f"{nm} {nop} @{nxt.address:#x}"
            elif nm in ("je", "jz", "jne", "jnz", "ja", "jae", "jb",
                        "jbe", "jg", "jge", "jl", "jle", "js", "jns"):
                action_info = f"{nm} -> {nop} @{nxt.address:#x}"
                break
            elif nm == "call" or nm == "jmp":
                # stop; next site
                break

        probes.append(dict(
            va=ins.address,
            api=api_name,
            iat_slot=iat_tgt,
            cat=cat,
            arg=arg_str,
            arg_rcx=arg_rcx,
            arg_rdx=arg_rdx,
            comp=comp_info,
            action=action_info,
        ))

# ---------- Promote CPU specials into probes list -------------------------

for sp in cpu_specials:
    # Find nearby cmp/test
    idx = addr2idx.get(sp["va"])
    comp_info = ""
    action_info = ""
    if idx is not None:
        for j in range(idx + 1, min(idx + 20, len(insns))):
            nxt = insns[j]
            nm = nxt.mnemonic
            if nm in ("test", "cmp"):
                if not comp_info:
                    comp_info = f"{nm} {nxt.op_str} @{nxt.address:#x}"
            elif nm in ("je", "jz", "jne", "jnz"):
                action_info = f"{nm} -> {nxt.op_str} @{nxt.address:#x}"
                break
            elif nm == "call":
                break
    probes.append(dict(
        va=sp["va"],
        api=f"__insn_{sp['mnem']}",
        iat_slot=None,
        cat="vm_detect" if sp["mnem"] in ("cpuid", "sidt", "sgdt", "sldt", "str", "smsw") else "timing",
        arg=sp["op"],
        arg_rcx=None, arg_rdx=None,
        comp=comp_info,
        action=action_info,
    ))

probes.sort(key=lambda d: d["va"])

# ---------- Grouping ------------------------------------------------------

groups: dict[str, list[dict]] = defaultdict(list)
for p in probes:
    groups[p["cat"]].append(p)

# ---------- Counts --------------------------------------------------------

def gcount(cat):
    return len(groups.get(cat, []))

cnt_total = len(probes)
cnt_mutex = gcount("mutex")
cnt_timing = gcount("timing")
cnt_antidebug = gcount("antidebug")
cnt_vm = gcount("vm_detect")
cnt_path = gcount("path")
cnt_reg = gcount("registry")
cnt_cpu = gcount("cpu_feature")
cnt_module = gcount("module_presence")
cnt_env = gcount("env")
cnt_service = gcount("service")
cnt_other = gcount("other")

# Choose most suspicious: prefer anti-debug, vm_detect, else cheat-mutex name
def pick_suspicious():
    for c in ("antidebug", "vm_detect", "mutex", "module_presence"):
        if groups.get(c):
            p = groups[c][0]
            return p
    return probes[0] if probes else None

suspicious = pick_suspicious()

# ---------- Emit MD -------------------------------------------------------

print(f"[+] Writing {OUT_MD.name}")
L = []
L.append("# a.dll Preflight Environment-Probe Enumeration (Stage 65)")
L.append("")
L.append(f"Scan starts at preflight orchestrator `{ORCH:#x}` and covers "
         f"`{SCAN_BYTES:#x}` bytes of linearly-disassembled code "
         f"({len(insns)} instructions).")
L.append("")
L.append("## 0. Counts")
L.append("")
L.append("| category | count |")
L.append("|---|---:|")
L.append(f"| total probes | {cnt_total} |")
L.append(f"| mutex / event | {cnt_mutex} |")
L.append(f"| timing | {cnt_timing} |")
L.append(f"| anti-debug | {cnt_antidebug} |")
L.append(f"| VM / hypervisor detect | {cnt_vm} |")
L.append(f"| path | {cnt_path} |")
L.append(f"| registry | {cnt_reg} |")
L.append(f"| cpu-feature | {cnt_cpu} |")
L.append(f"| module-presence | {cnt_module} |")
L.append(f"| env-var | {cnt_env} |")
L.append(f"| service | {cnt_service} |")
L.append(f"| other | {cnt_other} |")
L.append("")

CATEGORY_ORDER = [
    ("mutex",           "1. Mutex / event probes"),
    ("timing",          "2. Timing probes"),
    ("antidebug",       "3. Anti-debug probes"),
    ("vm_detect",       "4. VM / hypervisor detect (CPUID / RDTSC / SIDT / SGDT)"),
    ("path",            "5. Path probes"),
    ("registry",        "6. Registry probes"),
    ("cpu_feature",     "7. CPU-feature probes"),
    ("module_presence", "8. Module-presence probes (LoadLibrary / GetModuleHandle)"),
    ("env",             "9. Env-var probes"),
    ("service",        "10. Service probes"),
    ("other",          "11. Other IAT calls in the preflight window"),
]

for cat, header in CATEGORY_ORDER:
    g = groups.get(cat, [])
    L.append(f"## {header}")
    L.append("")
    if not g:
        L.append("_(none observed)_")
        L.append("")
        continue
    L.append("| probe VA | api / insn | argument | comparison | action |")
    L.append("|---|---|---|---|---|")
    for p in g:
        api = p["api"]
        arg = (p.get("arg") or "").replace("|", "\\|")
        comp = (p.get("comp") or "").replace("|", "\\|")
        act = (p.get("action") or "").replace("|", "\\|")
        L.append(f"| `{p['va']:#x}` | `{api}` | {arg or '-'} | {comp or '-'} | {act or '-'} |")
    L.append("")

L.append("## 12. Notes")
L.append("")
if suspicious:
    L.append(
        f"- Most suspicious check: `{suspicious['api']}` at "
        f"`{suspicious['va']:#x}` "
        f"(arg: {suspicious['arg'] or '-'}, "
        f"comparison: {suspicious['comp'] or '-'}, "
        f"action: {suspicious['action'] or '-'})."
    )
L.append(
    "- The preflight orchestrator is one RUNTIME_FUNCTION of 0x77fe bytes "
    "(0x18008f1b6 .. 0x1800969b4).  This script linearly disassembles "
    f"{SCAN_BYTES:#x} bytes; branches inside the orchestrator are "
    "followed by the linear decoder as long as they fall in-range."
)
L.append(
    "- Mutex / event naming resolved via the `lea rcx, [rip+disp]` "
    "preceding each `call CreateEventW` / `OpenEventW` call; strings read "
    "from `.rdata` in wide-char form."
)
L.append(
    "- The CreateEventW call at `0x180092117` creates a *named* event "
    "whose name begins with `Global\\EasyAntiCheat_…` – this is the "
    "primary anti-multi-instance / service handshake rendezvous and the "
    "most defensible single detection vector of the preflight."
)
L.append("")
OUT_MD.write_text("\n".join(L), encoding="utf-8")
print(f"[+] wrote {OUT_MD}")

print()
print("COUNTS:")
print(f"  total_probes        = {cnt_total}")
print(f"  mutex_probes        = {cnt_mutex}")
print(f"  timing_probes       = {cnt_timing}")
print(f"  antidebug_probes    = {cnt_antidebug}")
print(f"  vm_detect_probes    = {cnt_vm}")
print(f"  path_probes         = {cnt_path}")
print(f"  registry_probes     = {cnt_reg}")
print(f"  cpu_feature_probes  = {cnt_cpu}")
print(f"  module_presence     = {cnt_module}")
print(f"  env_probes          = {cnt_env}")
print(f"  service_probes      = {cnt_service}")
print()
if suspicious:
    print(f"MOST_SUSPICIOUS: {suspicious['api']} @ {suspicious['va']:#x}"
          f"  arg={suspicious['arg']}  comp={suspicious['comp']}"
          f"  action={suspicious['action']}")
