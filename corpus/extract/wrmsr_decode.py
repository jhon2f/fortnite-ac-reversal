#!/usr/bin/env python3
"""
wrmsr_decode.py — for each WRMSR site in the driver, read the raw PE
bytes at the VA and capstone-decode 24 insns before+after to see:
  - which MSR is being written (set in ECX)
  - which value is loaded into EDX:EAX
"""

from __future__ import annotations

import os
import struct
import sys
import time
from typing import Any, Dict, List

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
DRIVER = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
OUT_MD = os.path.join(EACDIR, "WRMSR_DECODE.md")

# WRMSR VA sites from cpu_fault_catalog.py:
WRMSR_VAS = [0x1403ae173, 0x1403b28b4, 0x1403ba756]
RDMSR_VAS = [0x1400809a1, 0x1403af7da, 0x14041e362]

MSR_NAMES = {
    0x10:  "TSC",
    0x1B:  "APIC_BASE",
    0x79:  "BIOS_UPDT_TRIG",
    0x1D9: "IA32_DEBUGCTL",
    0x1DB: "LASTBRANCH_TOS",
    0x277: "IA32_PAT",
    0x400: "MC0_CTL",
    0x6E0: "IA32_TSC_DEADLINE",
    0x802: "X2APIC_APICID",
    0x803: "X2APIC_VERSION",
    0x808: "X2APIC_TPR",
    0xC0000080: "IA32_EFER (EFER.SCE enables SYSCALL)",
    0xC0000081: "IA32_STAR",
    0xC0000082: "IA32_LSTAR (long-mode SYSCALL target)",
    0xC0000083: "IA32_CSTAR (compat-mode SYSCALL target)",
    0xC0000084: "IA32_FMASK",
    0xC0000100: "IA32_FS_BASE",
    0xC0000101: "IA32_GS_BASE",
    0xC0000102: "IA32_KERNEL_GS_BASE",
    0xC0000103: "IA32_TSC_AUX",
    0x174: "IA32_SYSENTER_CS",
    0x175: "IA32_SYSENTER_ESP",
    0x176: "IA32_SYSENTER_EIP",
}


def resolve(va: int, secs):
    for va_s, va_e, off in secs:
        if va_s <= va < va_e:
            return off + (va - va_s)
    return None


def decode(raw: bytes, base: int, secs, va: int) -> Dict[str, Any]:
    off = resolve(va, secs)
    if off is None:
        return {"error": "outside sections"}
    pre = 64
    start = max(0, off - pre)
    data = raw[start:off + 8]
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    insns = list(md.disasm(data, va - pre))
    # Find the WRMSR/RDMSR and walk back for ECX load (MSR#) + EAX/EDX loads (value)
    import re
    msr_num = None
    eax_val = None
    edx_val = None
    for i in reversed(insns):
        if i.address >= va + 2:
            continue  # skip anything past the msr insn
        ops = i.op_str.strip()
        mn = i.mnemonic.lower()
        if mn == "mov" and ops.startswith("ecx, 0x") and msr_num is None:
            m = re.match(r"ecx, 0x([0-9a-f]+)", ops)
            if m:
                msr_num = int(m.group(1), 16)
        if mn == "mov" and ops.startswith("eax, 0x") and eax_val is None:
            m = re.match(r"eax, 0x([0-9a-f]+)", ops)
            if m:
                eax_val = int(m.group(1), 16)
        if mn == "mov" and ops.startswith("edx, 0x") and edx_val is None:
            m = re.match(r"edx, 0x([0-9a-f]+)", ops)
            if m:
                edx_val = int(m.group(1), 16)
        if msr_num is not None and eax_val is not None and edx_val is not None:
            break
    return {
        "va": va,
        "msr_num": msr_num,
        "msr_name": MSR_NAMES.get(msr_num, f"UNKNOWN 0x{msr_num:x}" if msr_num is not None else "runtime-set"),
        "eax_val": eax_val,
        "edx_val": edx_val,
        "combined_u64": ((edx_val << 32) | eax_val) if (eax_val is not None and edx_val is not None) else None,
        "insns": [(i.address, i.mnemonic, i.op_str) for i in insns[-12:]],
    }


def main() -> int:
    raw = open(DRIVER, "rb").read()
    pe = pefile.PE(DRIVER, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    secs = []
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
        secs.append((va_s, va_e, s.PointerToRawData))

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Driver WRMSR / RDMSR Deep Decode\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("For every WRMSR and RDMSR instruction site identified in "
                 "the cpu_fault catalog (§5aj), byte-decode the preceding "
                 "instructions and extract the MSR number (ECX) + value "
                 "(EDX:EAX).\n\n")

        fh.write("## WRMSR sites — which MSR is being written, with what value\n\n")
        fh.write("| site VA | MSR # | MSR name | EDX:EAX value | Combined u64 |\n")
        fh.write("|---|---|---|---|---|\n")
        for va in WRMSR_VAS:
            r = decode(raw, base, secs, va)
            msr_num_s = f"0x{r['msr_num']:x}" if r.get('msr_num') is not None else "runtime"
            val_s = (f"edx=0x{r['edx_val']:x}:eax=0x{r['eax_val']:x}"
                     if r.get('eax_val') is not None and r.get('edx_val') is not None else "runtime")
            combined = f"0x{r['combined_u64']:x}" if r.get('combined_u64') is not None else "runtime"
            fh.write(f"| `0x{va:x}` | `{msr_num_s}` | **{r['msr_name']}** | {val_s} | {combined} |\n")
        fh.write("\n")

        fh.write("## RDMSR sites — which MSR is being read\n\n")
        fh.write("| site VA | MSR # | MSR name |\n|---|---|---|\n")
        for va in RDMSR_VAS:
            r = decode(raw, base, secs, va)
            msr_num_s = f"0x{r['msr_num']:x}" if r.get('msr_num') is not None else "runtime"
            fh.write(f"| `0x{va:x}` | `{msr_num_s}` | **{r['msr_name']}** |\n")
        fh.write("\n")

        fh.write("## Byte-level evidence — per-site disasm\n\n")
        for va in WRMSR_VAS + RDMSR_VAS:
            kind = "WRMSR" if va in WRMSR_VAS else "RDMSR"
            r = decode(raw, base, secs, va)
            fh.write(f"### {kind} @ `0x{va:x}`\n\n")
            fh.write(f"MSR decode: `{r.get('msr_name','?')}`\n\n")
            fh.write("Preceding instructions (byte-decoded):\n\n```asm\n")
            for va_i, mn, ops in r.get('insns', []):
                fh.write(f"  {va_i:#x}: {mn} {ops}\n")
            fh.write("```\n\n")

    print(f"[wrmsr] wrote {OUT_MD}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
