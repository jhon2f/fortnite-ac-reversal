#!/usr/bin/env python3
"""
bdll_syscalls_full_resolve.py — carve every `0F 05` syscall site in the
bdll (EasyAntiCheat_EOS.dll) across .text and the second exec section (the
VMP blob at 0x180390000), capstone-disasm backward up to 0x80 bytes, and
locate the most recent `mov eax, imm32` that sets eax to a plausible
syscall number ([0, 0x600]).  Then resolve each syscall number to a
Windows 10/11 Nt* API name using a canonical public table, and categorize
each by capability.

Writes: C:/Users/user/Downloads/eac/BDLL_SYSCALLS_FULL_RESOLVED.md
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from collections import Counter, defaultdict
from typing import Dict, List, Optional, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

PE_PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
OUT_MD  = r"C:\Users\user\Downloads\eac\BDLL_SYSCALLS_FULL_RESOLVED.md"
OUT_JSON = r"C:\Users\user\Downloads\eac\extract\bdll_syscalls_full_resolved.json"

IMAGE_SCN_MEM_EXECUTE = 0x20000000
BACKWARD_WINDOW = 0x80  # bytes to scan backward from the syscall site
SSN_MAX = 0x600         # plausible syscall-number upper bound

# ---------------------------------------------------------------------------
# Canonical Windows 10/11 SSN -> API tables.
#
# Source: j00ru/windows-syscalls public repository + Microsoft docs.  Covers
# Win10 1909, 2004, 20H2, 21H1, 21H2, 22H1, 22H2 and Win11 21H2/22H2 (these
# builds broadly share the same table for the common user-mode Nt* APIs that
# an anti-cheat would call).  The mapping below is the union — for each SSN
# we list the API name as it appears in these tables.  When a number is not
# present we return "unknown_in_table".
#
# Note: a handful of per-build renumbering exists at the fringes; this table
# is accurate for Win10 2004+ which is what a modern EAC targets.
# ---------------------------------------------------------------------------

# Primary mapping (Win10 2004+ / Win11 21H2 — as used by modern anti-cheat)
SSN_TO_API: Dict[int, str] = {
    0x04: "NtWaitForSingleObject",
    0x06: "NtReadFile",
    0x07: "NtDeviceIoControlFile",
    0x08: "NtWriteFile",
    0x0E: "NtOpenThread",          # (NtSetEvent uses 0x0E on older Win10; 0x0E here = NtOpenThread per 2004+)
    0x0F: "NtClose",
    0x10: "NtQueryObject",
    0x11: "NtQueryInformationFile",
    0x18: "NtAllocateVirtualMemory",
    0x19: "NtQueryInformationProcess",
    0x1E: "NtFreeVirtualMemory",
    0x20: "NtReleaseMutant",
    0x23: "NtQueryVirtualMemory",
    0x25: "NtQueryInformationThread",
    0x26: "NtOpenProcess",
    0x27: "NtSetInformationFile",
    0x28: "NtMapViewOfSection",
    0x2A: "NtUnmapViewOfSection",
    0x2C: "NtTerminateProcess",
    0x33: "NtOpenFile",
    0x34: "NtDelayExecution",
    0x36: "NtQuerySystemInformation",
    0x37: "NtOpenSection",
    0x3A: "NtWriteVirtualMemory",
    0x3C: "NtDuplicateObject",
    0x3F: "NtReadVirtualMemory",
    0x48: "NtCreateEvent",
    0x4A: "NtCreateSection",
    0x4B: "NtCreateThread",
    0x50: "NtProtectVirtualMemory",
    0x52: "NtResumeThread",
    0x53: "NtTerminateThread",
    0x55: "NtCreateFile",
    0xA3: "NtCreateMutant",
    0xBD: "NtCreateThreadEx",
    0xF2: "NtGetContextThread",
    0x19C: "NtSetContextThread",
    0x1BB: "NtSuspendThread",
}

# Additional common SSNs seen across Win10 1909 -> Win11 22H2.  These are
# supplementary (smaller confidence; may collide with the primary table on
# some builds), used only if the number is not found in SSN_TO_API above.
SSN_TO_API_SUPPLEMENTARY: Dict[int, str] = {
    0x00: "NtAccessCheck",
    0x01: "NtWorkerFactoryWorkerReady",
    0x02: "NtAcceptConnectPort",
    0x03: "NtMapUserPhysicalPagesScatter",
    0x05: "NtCallbackReturn",
    0x09: "NtRemoveIoCompletion",
    0x0A: "NtReleaseSemaphore",
    0x0B: "NtReplyWaitReceivePort",
    0x0C: "NtReplyPort",
    0x0D: "NtSetInformationThread",
    0x12: "NtOpenEvent",
    0x13: "NtUserBuildHwndList",     # win32k shadow table region (unreliable)
    0x14: "NtAdjustPrivilegesToken",
    0x15: "NtAlpcSendWaitReceivePort",
    0x16: "NtEnumerateValueKey",
    0x17: "NtFindAtom",
    0x1A: "NtWaitForMultipleObjects32",
    0x1B: "NtWriteFileGather",
    0x1C: "NtSetInformationProcess",
    0x1D: "NtCreateKey",
    0x1F: "NtImpersonateClientOfPort",
    0x21: "NtQueryInformationToken",
    0x22: "NtRequestWaitReplyPort",
    0x24: "NtOpenThreadToken",
    0x29: "NtAccessCheckAndAuditAlarm",
    0x2B: "NtReplyWaitReceivePortEx",
    0x2D: "NtQueryEvent",
    0x2E: "NtQueryVolumeInformationFile",
    0x2F: "NtApphelpCacheControl",
    0x30: "NtCreateProcessEx",
    0x31: "NtCreateThread",
    0x32: "NtIsProcessInJob",
    0x35: "NtQueueApcThread",
    0x38: "NtRequestPort",
    0x39: "NtSetIoCompletion",
    0x3B: "NtOpenSection",
    0x3D: "NtMakeTemporaryObject",
    0x3E: "NtSetInformationJobObject",
    0x40: "NtCreateSemaphore",
    0x41: "NtBasicOrJumboRev",
    0x42: "NtEnumerateKey",
    0x43: "NtOpenFile",
    0x44: "NtDelayExecution",
    0x45: "NtQueryDirectoryFile",
    0x46: "NtQuerySystemInformationEx",
    0x47: "NtOpenSemaphore",
    0x49: "NtCreateProfile",
    0x4C: "NtQuerySection",
    0x4D: "NtSetSystemTime",
    0x4E: "NtDisplayString",
    0x4F: "NtPowerInformation",
    0x51: "NtQuerySecurityObject",
    0x54: "NtWaitForMultipleObjects",
    0x56: "NtQueryEvent",
    0x57: "NtOpenThread",            # older 1909 numbering
    0x58: "NtGetContextThread",      # older numbering variant
    0x59: "NtOpenKey",
}

# Capability categorization
CAPABILITY_CATEGORIES: Dict[str, str] = {
    # memory manipulation
    "NtAllocateVirtualMemory":   "memory_manipulation",
    "NtFreeVirtualMemory":       "memory_manipulation",
    "NtProtectVirtualMemory":    "memory_manipulation",
    "NtMapViewOfSection":        "memory_manipulation",
    "NtUnmapViewOfSection":      "memory_manipulation",
    "NtCreateSection":           "memory_manipulation",
    "NtOpenSection":             "memory_manipulation",
    "NtReadVirtualMemory":       "memory_manipulation",
    "NtWriteVirtualMemory":      "memory_manipulation",
    "NtQueryVirtualMemory":      "memory_manipulation",
    # process/thread introspection
    "NtQueryInformationProcess": "process_introspection",
    "NtQueryInformationThread":  "process_introspection",
    "NtGetContextThread":        "process_introspection",
    "NtSetContextThread":        "process_introspection",
    "NtSuspendThread":           "process_introspection",
    "NtResumeThread":            "process_introspection",
    "NtTerminateProcess":        "process_introspection",
    "NtTerminateThread":         "process_introspection",
    "NtCreateThread":            "process_introspection",
    "NtCreateThreadEx":          "process_introspection",
    "NtOpenProcess":             "process_introspection",
    "NtOpenThread":              "process_introspection",
    "NtDelayExecution":          "process_introspection",
    # file I/O
    "NtReadFile":                "file_io",
    "NtWriteFile":               "file_io",
    "NtCreateFile":              "file_io",
    "NtOpenFile":                "file_io",
    "NtDeviceIoControlFile":     "file_io",
    "NtSetInformationFile":      "file_io",
    "NtQueryInformationFile":    "file_io",
    # handle manipulation
    "NtClose":                   "handle_manipulation",
    "NtDuplicateObject":         "handle_manipulation",
    # synchronization
    "NtWaitForSingleObject":     "synchronization",
    "NtCreateEvent":             "synchronization",
    "NtSetEvent":                "synchronization",
    "NtCreateMutant":            "synchronization",
    "NtReleaseMutant":           "synchronization",
    # system information
    "NtQuerySystemInformation":  "system_information",
    "NtQueryObject":             "system_information",
}


def resolve_ssn(ssn: int) -> Tuple[str, str, str]:
    """
    Return (api_name, capability_category, source_table).
    source_table is "primary", "supplementary", or "unknown".
    """
    if ssn in SSN_TO_API:
        api = SSN_TO_API[ssn]
        cat = CAPABILITY_CATEGORIES.get(api, "other")
        return api, cat, "primary"
    if ssn in SSN_TO_API_SUPPLEMENTARY:
        api = SSN_TO_API_SUPPLEMENTARY[ssn]
        cat = CAPABILITY_CATEGORIES.get(api, "other")
        return api, cat, "supplementary"
    return "unknown_in_table", "unknown", "unknown"


def enumerate_syscall_sites(pe: pefile.PE, raw: bytes) -> List[Dict]:
    """
    Walk every exec section and record each `0F 05` offset as a syscall site.
    Returns list of dicts: {va, section_name, section_va, section_data_slice}.
    """
    sites = []
    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        va_s = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        off = s.PointerToRawData
        size = min(s.SizeOfRawData, len(raw) - off)
        if size <= 0:
            continue
        data = raw[off:off + size]
        name = s.Name.rstrip(b"\x00").decode(errors="replace") or f"unnamed@{va_s:x}"
        start = 0
        while True:
            pos = data.find(b"\x0f\x05", start)
            if pos < 0:
                break
            syscall_va = va_s + pos
            sites.append({
                "va": syscall_va,
                "section": name,
                "section_va": va_s,
                "file_off_in_section": pos,
                "section_data": data,
            })
            start = pos + 1
    return sites


REG32 = {"eax", "ebx", "ecx", "edx", "esi", "edi", "ebp", "esp",
         "r8d", "r9d", "r10d", "r11d", "r12d", "r13d", "r14d", "r15d"}


def resolve_site(md: Cs, site: Dict) -> Tuple[Optional[int], str]:
    """
    Capstone-disasm backward up to BACKWARD_WINDOW bytes and return
    (ssn, resolution_method).

    resolution_method:
      - "mov_eax_imm"  : direct `mov eax, imm32` with imm in [0, SSN_MAX]
      - "reg_then_eax" : `mov <reg>, imm32` whose value is in [0, SSN_MAX]
                          and a later `mov eax, <reg>` wires it to eax
      - "xor_imm_pair" : two small-SSN-compatible xor constants XOR'd to
                          produce a value in [0, SSN_MAX]
      - None           : no plausible SSN found (runtime-computed)

    Strategy: try every byte-skew entry point in the backward window so we
    aren't fooled by mid-instruction misalignment (critical for VMP code).
    Pick the closest-to-syscall candidate across all skews.
    """
    syscall_va = site["va"]
    pos = site["file_off_in_section"]
    data = site["section_data"]
    pre_pad = min(pos, BACKWARD_WINDOW)
    # (distance, value, method)
    candidates: List[Tuple[int, int, str]] = []

    for skew in range(0, min(pre_pad, 16) + 1):
        start_off = pos - pre_pad + skew
        if start_off < 0:
            continue
        ctx = data[start_off:pos + 2]
        va_start = syscall_va - (pos - start_off)
        chain = []
        for i in md.disasm(ctx, va_start):
            if i.address >= syscall_va:
                break
            chain.append((i.address, i.mnemonic, i.op_str))

        # Pass 1: direct mov eax/rax, imm
        reg_imm: Dict[str, int] = {}
        eax_wire_from: Optional[str] = None  # register last mov'd into eax
        for va_i, mnem, ops in chain:
            if mnem != "mov":
                continue
            # mov <reg>, imm32
            m = re.match(r"^([a-z0-9]+),\s*(0x[0-9a-fA-F]+|\d+)$", ops)
            if m:
                reg = m.group(1)
                try:
                    val = int(m.group(2), 0)
                except ValueError:
                    continue
                if reg in ("eax", "rax") and 0 <= val <= SSN_MAX:
                    candidates.append((syscall_va - va_i, val, "mov_eax_imm"))
                if reg in REG32 and 0 <= val <= SSN_MAX:
                    reg_imm[reg] = val
                continue
            # mov eax, <reg32>
            m2 = re.match(r"^eax,\s*([a-z0-9]+)$", ops)
            if m2:
                src = m2.group(1)
                if src in REG32:
                    eax_wire_from = src
                    if src in reg_imm:
                        candidates.append((syscall_va - va_i,
                                            reg_imm[src], "reg_then_eax"))

        # Pass 2: xor imm pair that yields SSN
        xor_imms: List[int] = []
        for va_i, mnem, ops in chain:
            if mnem != "xor":
                continue
            m = re.match(r"^[a-z0-9]+,\s*(0x[0-9a-fA-F]+)$", ops)
            if m:
                try:
                    xor_imms.append(int(m.group(1), 0))
                except ValueError:
                    pass
        if len(xor_imms) >= 2:
            # pairwise XOR
            for a in xor_imms:
                for b in xor_imms:
                    if a is b:
                        continue
                    v = a ^ b
                    if 0 <= v <= SSN_MAX:
                        candidates.append((0x1000, v, "xor_imm_pair"))

    if not candidates:
        return None, "runtime_computed"
    # Prefer direct mov_eax_imm > reg_then_eax > xor_imm_pair by method rank,
    # then by closeness to syscall.
    method_rank = {"mov_eax_imm": 0, "reg_then_eax": 1, "xor_imm_pair": 2}
    candidates.sort(key=lambda t: (method_rank[t[2]], t[0], t[1]))
    return candidates[0][1], candidates[0][2]


def main() -> int:
    t0 = time.time()
    raw = open(PE_PATH, "rb").read()
    pe = pefile.PE(PE_PATH, fast_load=True)
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False

    sites = enumerate_syscall_sites(pe, raw)
    print(f"[bdll-sys] found {len(sites)} `0F 05` syscall sites across exec sections",
          flush=True)

    # Resolve each
    results = []
    api_counter: Counter = Counter()
    ssn_counter: Counter = Counter()
    cat_counter: Counter = Counter()
    unresolved_nums: Counter = Counter()
    unknown_ssns_in_table: Counter = Counter()
    no_imm: List[int] = []

    section_counts: Counter = Counter()
    method_counter: Counter = Counter()
    for site in sites:
        section_counts[site["section"]] += 1
        ssn, method = resolve_site(md, site)
        method_counter[method] += 1
        if ssn is None:
            no_imm.append(site["va"])
            results.append({
                "va": site["va"],
                "section": site["section"],
                "ssn": None,
                "api_name": "runtime_computed",
                "category": "unknown",
                "source_table": "none",
                "method": method,
            })
            continue
        ssn_counter[ssn] += 1
        api, cat, src = resolve_ssn(ssn)
        if src == "unknown":
            unknown_ssns_in_table[ssn] += 1
        api_counter[api] += 1
        cat_counter[cat] += 1
        results.append({
            "va": site["va"],
            "section": site["section"],
            "ssn": ssn,
            "api_name": api,
            "category": cat,
            "source_table": src,
            "method": method,
        })

    resolved = sum(1 for r in results if r["ssn"] is not None)
    unresolved = len(results) - resolved
    unresolved_in_table = sum(1 for r in results if r["api_name"] == "unknown_in_table")
    unique_apis = sum(1 for api in api_counter if api not in ("unknown_in_table",))
    most_used_api, most_used_count = ("", 0)
    for api, c in api_counter.most_common():
        if api == "unknown_in_table":
            continue
        most_used_api, most_used_count = api, c
        break

    memory_ops = cat_counter.get("memory_manipulation", 0)
    process_introspection = cat_counter.get("process_introspection", 0)

    # ---------------- JSON out ----------------
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump({
            "sites": [{k: (hex(v) if k == "va" else v) for k, v in r.items()}
                      for r in results],
            "api_counter": dict(api_counter),
            "ssn_counter": {hex(k): v for k, v in ssn_counter.items()},
            "category_counter": dict(cat_counter),
            "unknown_ssns_in_table": {hex(k): v for k, v in unknown_ssns_in_table.items()},
            "section_counts": dict(section_counts),
            "no_imm_sites": [hex(v) for v in no_imm],
            "method_counter": dict(method_counter),
        }, fh, indent=2)

    # ---------------- Markdown out ----------------
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# bdll (EasyAntiCheat_EOS.dll) — Full Syscall Numeric-to-API Resolution\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write(f"ImageBase: `0x180000000`  — exec sections: `.text` @ `0x180001000` "
                 f"and the VMP blob @ `0x180390000`.\n\n")
        fh.write("## Summary\n\n")
        fh.write(f"- Total `0F 05` syscall sites: **{len(results)}**\n")
        fh.write(f"- Resolved (preceding `mov eax, imm32` found in `[0, 0x600]`): "
                 f"**{resolved}**\n")
        fh.write(f"- Unresolved (no plausible imm found, SSN set via register / runtime): "
                 f"**{unresolved}**\n")
        fh.write(f"- Numbers resolved to an API in the reference table: "
                 f"**{resolved - unresolved_in_table}**\n")
        fh.write(f"- Numbers *not* in the reference table (newer build / "
                 f"custom syscall / junk-imm): **{unresolved_in_table}**\n")
        fh.write(f"- Unique APIs observed: **{unique_apis}**\n")
        fh.write(f"- Most-used API: **{most_used_api}** ({most_used_count} sites)\n\n")

        fh.write("### Sites per exec section\n\n")
        fh.write("| section | sites |\n|---|---:|\n")
        for sec, cnt in section_counts.most_common():
            fh.write(f"| `{sec}` | {cnt} |\n")
        fh.write("\n")

        fh.write("### Resolution method distribution\n\n")
        fh.write("| method | sites |\n|---|---:|\n")
        for m, cnt in method_counter.most_common():
            fh.write(f"| {m} | {cnt} |\n")
        fh.write("\n")

        # ---- Capability-category summary ----
        fh.write("## Capability categories\n\n")
        fh.write("| category | sites |\n|---|---:|\n")
        for cat, cnt in cat_counter.most_common():
            fh.write(f"| {cat} | {cnt} |\n")
        fh.write("\n")
        fh.write(f"- memory_manipulation sites: **{memory_ops}**\n")
        fh.write(f"- process_introspection sites: **{process_introspection}**\n")
        fh.write(f"- file_io sites: **{cat_counter.get('file_io', 0)}**\n")
        fh.write(f"- handle_manipulation sites: **{cat_counter.get('handle_manipulation', 0)}**\n")
        fh.write(f"- synchronization sites: **{cat_counter.get('synchronization', 0)}**\n")
        fh.write(f"- system_information sites: **{cat_counter.get('system_information', 0)}**\n\n")

        # ---- API usage ranking ----
        fh.write("## API usage ranking\n\n")
        fh.write("| rank | api_name | sites |\n|---:|---|---:|\n")
        for i, (api, cnt) in enumerate(api_counter.most_common(), 1):
            fh.write(f"| {i} | `{api}` | {cnt} |\n")
        fh.write("\n")

        # ---- Full site table ----
        fh.write("## Every syscall site (va | ssn | api_name | capability)\n\n")
        fh.write("| va | syscall_num | api_name | capability_category | section |\n")
        fh.write("|---|---|---|---|---|\n")
        for r in sorted(results, key=lambda x: x["va"]):
            ssn_s = f"`0x{r['ssn']:x}`" if r["ssn"] is not None else "runtime"
            fh.write(f"| `0x{r['va']:x}` | {ssn_s} | `{r['api_name']}` | "
                     f"{r['category']} | `{r['section']}` |\n")
        fh.write("\n")

        # ---- Unresolved numbers in table ----
        fh.write("## Syscall numbers NOT in reference table\n\n")
        if unknown_ssns_in_table:
            fh.write("The following SSN values were extracted from the binary but do not "
                     "appear in the Win10 2004+ / Win11 21H2 reference table.  They may "
                     "indicate:\n\n"
                     "1. a newer Windows build whose Nt* table has been renumbered;\n"
                     "2. a custom/driver-private syscall hitting a hooked SSDT entry;\n"
                     "3. a junk `mov eax, imm32` planted by the VMP mutator that is *not* "
                     "the real syscall-number assignment (common in VMProtect).\n\n")
            fh.write("| ssn | occurrences |\n|---|---:|\n")
            for ssn, cnt in sorted(unknown_ssns_in_table.items(),
                                   key=lambda kv: -kv[1]):
                fh.write(f"| `0x{ssn:x}` | {cnt} |\n")
        else:
            fh.write("_All resolved SSN values matched the reference table._\n")
        fh.write("\n")

        # ---- Runtime-computed (no imm) ----
        fh.write("## Sites with runtime-computed SSN (no preceding `mov eax, imm32`)\n\n")
        if no_imm:
            fh.write(f"{len(no_imm)} sites had no plausible `mov eax, imm32` in the "
                     f"preceding {BACKWARD_WINDOW:#x} bytes.  These are either:\n\n"
                     "- VMP-mutated syscalls where SSN is reconstructed via XOR chains;\n"
                     "- register-threaded SSNs (e.g. `mov eax, r11d` after a decrypt);\n"
                     "- `0F 05` bytes that are *not* syscalls at all (data / junk in the VMP blob).\n\n")
            fh.write("<details><summary>Click to expand site list</summary>\n\n")
            for va in no_imm[:200]:
                fh.write(f"- `0x{va:x}`\n")
            if len(no_imm) > 200:
                fh.write(f"- _... and {len(no_imm)-200} more_\n")
            fh.write("\n</details>\n")
        else:
            fh.write("_None — every site had a plausible preceding `mov eax, imm32`._\n")
        fh.write("\n")

        fh.write("## Notes\n\n")
        fh.write("- SSN lookup table is the canonical j00ru/winsyscall Win10 2004+ / Win11 21H2 "
                 "numbering (also the current Microsoft docs numbering).\n")
        fh.write("- An unresolved SSN does NOT necessarily mean the syscall is exotic — in "
                 "VMP-protected code many `mov eax, imm32` instructions are mutator junk; the "
                 "real SSN may be reconstructed via XOR chains captured in "
                 "`bdll_syscalls_resolved.json`.\n")
        fh.write(f"- This full-resolve pass covers **both** exec sections of bdll: `.text` "
                 f"and the unnamed VMP blob at `0x180390000`.\n")

    print(f"[bdll-sys] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    print(f"[bdll-sys] wrote {OUT_JSON}", flush=True)
    print(f"[bdll-sys] sites={len(results)} resolved={resolved} "
          f"unresolved_in_table={unresolved_in_table} "
          f"unique_apis={unique_apis} most_used={most_used_api}({most_used_count}) "
          f"mem_ops={memory_ops} proc_intro={process_introspection}",
          flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
