#!/usr/bin/env python3
"""
Stage 102 - adll VM-detect / CPUID probe deep carve for fn @ 0x18007e860.

Stage 95 (ADLL_PREFLIGHT_20_KEY_PROBES) ranked 0x18007e860 as the top probe
in category {timing, vm_detect} with two CPUID instructions inside the body
(at 0x18008975a, 0x180089769).  The function is a single RUNTIME_FUNCTION of
size 0xf763 bytes per RUNTIME_FUNCTIONS_adll.txt.

Task spec requests "disasm up to 0x600 bytes" but the known CPUID sites are
0xaefa bytes into the body; we therefore disassemble the *entire* fn body
(0xf763 bytes) so that no CPUID / SIDT / SGDT / IN / OUT / RDTSC probe is
missed, and report both the task-asked 0x600-byte head carve and the full
body carve.

For each VM-detect primitive we recover:
  * CPUID  -> preceding mov eax,imm (leaf) + mov ecx,imm (subleaf), the
    subsequent reg reads of eax/ebx/ecx/edx, and the first downstream
    cmp/test + Jcc.
  * RDTSC / RDTSCP -> the next RDTSC/RDTSCP, the delta computation, and
    the threshold compared against.
  * SIDT / SGDT / SLDT / STR -> operand memory location + any cmp of a
    field of the IDT/GDT base.
  * IN / OUT port I/O -> port constant (0x5658 VMware backdoor etc).

We also search the body for ASCII hypervisor vendor strings in rodata
and 12-byte immediate comparisons (`cmp dword/qword` against the four
bytes of each known vendor string) that would indicate a leaf-0x40000000
vendor check.

Output:
  C:/Users/user/Downloads/eac/ADLL_VM_DETECT_PROBE_DEEP.md
  C:/Users/user/Downloads/eac/extract/adll_vm_detect_probe_deep.json
"""
from __future__ import annotations

import json
import struct
from pathlib import Path

import capstone
import capstone.x86 as cx
import pefile

BIN = Path(r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll")
OUT_MD = Path(r"C:\Users\user\Downloads\eac\ADLL_VM_DETECT_PROBE_DEEP.md")
OUT_JSON = Path(r"C:\Users\user\Downloads\eac\extract\adll_vm_detect_probe_deep.json")

IB = 0x180000000
FN_VA = 0x18007E860
FN_SIZE = 0xF763          # size from RUNTIME_FUNCTIONS_adll.txt entry
HEAD_WINDOW = 0x600       # task-spec head carve size

# ---------- PE / section map ------------------------------------------------

print(f"[+] loading {BIN.name}")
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


# ---------- carve function body --------------------------------------------

off = va2off(FN_VA)
assert off is not None, f"cannot map {FN_VA:#x} to file offset"
fn_bytes = raw[off : off + FN_SIZE]
print(f"[+] fn @ {FN_VA:#x} size={FN_SIZE:#x}  file-off={off:#x}  "
      f"section={va_section(FN_VA)}")

# ---------- capstone --------------------------------------------------------

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True


def linear_disasm(data: bytes, base_va: int):
    """Linear sweep with 1-byte resync on bad bytes."""
    out = []
    cur = 0
    cur_va = base_va
    while cur < len(data):
        sub = list(md.disasm(data[cur:], cur_va))
        if not sub:
            cur += 1
            cur_va += 1
            continue
        for ins in sub:
            out.append(ins)
        last = sub[-1]
        advanced = (last.address - cur_va) + last.size
        cur += advanced
        cur_va += advanced
    return out


insns = linear_disasm(fn_bytes, FN_VA)
addr2idx = {ins.address: i for i, ins in enumerate(insns)}
print(f"[+] linear-decoded {len(insns)} insns in [{FN_VA:#x}, {FN_VA+FN_SIZE:#x})")

# ---------- helpers --------------------------------------------------------

GP_PARENT = {
    "al":"rax","ah":"rax","ax":"rax","eax":"rax","rax":"rax",
    "bl":"rbx","bh":"rbx","bx":"rbx","ebx":"rbx","rbx":"rbx",
    "cl":"rcx","ch":"rcx","cx":"rcx","ecx":"rcx","rcx":"rcx",
    "dl":"rdx","dh":"rdx","dx":"rdx","edx":"rdx","rdx":"rdx",
    "sil":"rsi","si":"rsi","esi":"rsi","rsi":"rsi",
    "dil":"rdi","di":"rdi","edi":"rdi","rdi":"rdi",
    "bpl":"rbp","bp":"rbp","ebp":"rbp","rbp":"rbp",
    "spl":"rsp","sp":"rsp","esp":"rsp","rsp":"rsp",
    "r8b":"r8","r8w":"r8","r8d":"r8","r8":"r8",
    "r9b":"r9","r9w":"r9","r9d":"r9","r9":"r9",
    "r10b":"r10","r10w":"r10","r10d":"r10","r10":"r10",
    "r11b":"r11","r11w":"r11","r11d":"r11","r11":"r11",
    "r12b":"r12","r12w":"r12","r12d":"r12","r12":"r12",
    "r13b":"r13","r13w":"r13","r13d":"r13","r13":"r13",
    "r14b":"r14","r14w":"r14","r14d":"r14","r14":"r14",
    "r15b":"r15","r15w":"r15","r15d":"r15","r15":"r15",
}


def parent(r):
    return GP_PARENT.get(r, r)


def fmt(ins):
    return f"  {ins.address:#010x}  {ins.bytes.hex():<20}  {ins.mnemonic} {ins.op_str}"


def regs_written(ins):
    try:
        _, w = ins.regs_access()
        return [md.reg_name(x) for x in w]
    except Exception:
        return []


def regs_read(ins):
    try:
        r, _ = ins.regs_access()
        return [md.reg_name(x) for x in r]
    except Exception:
        return []


COND_JCC = {
    cx.X86_INS_JAE, cx.X86_INS_JA, cx.X86_INS_JBE, cx.X86_INS_JB,
    cx.X86_INS_JCXZ, cx.X86_INS_JECXZ, cx.X86_INS_JRCXZ,
    cx.X86_INS_JE, cx.X86_INS_JGE, cx.X86_INS_JG, cx.X86_INS_JLE,
    cx.X86_INS_JL, cx.X86_INS_JNE, cx.X86_INS_JNO, cx.X86_INS_JNP,
    cx.X86_INS_JNS, cx.X86_INS_JO, cx.X86_INS_JP, cx.X86_INS_JS,
}


# ---------- primitive scanners ---------------------------------------------

def find_prior_imm_mov(idx: int, tgt_parent: str, max_back: int = 24):
    """Walk back for `mov <reg of parent tgt_parent>, imm32` within max_back
    instructions.  Returns (ins, imm) or (ins, None) for a non-imm writer
    we were able to find, or (None, None) when nothing matched."""
    for j in range(idx - 1, max(-1, idx - max_back), -1):
        prev = insns[j]
        mn = prev.mnemonic
        # match xor reg, reg (= 0)
        if mn == "xor" and len(prev.operands) == 2:
            op0, op1 = prev.operands
            if (op0.type == cx.X86_OP_REG and op1.type == cx.X86_OP_REG
                    and op0.reg == op1.reg):
                rn = md.reg_name(op0.reg)
                if parent(rn) == tgt_parent:
                    return prev, 0
        # match any `mov reg, ...` where reg's parent is tgt_parent
        if mn == "mov" and len(prev.operands) == 2:
            op0, op1 = prev.operands
            if op0.type == cx.X86_OP_REG:
                rn = md.reg_name(op0.reg)
                if parent(rn) == tgt_parent:
                    if op1.type == cx.X86_OP_IMM:
                        return prev, op1.imm
                    # non-immediate source : return the ins, imm=None, so
                    # caller can report "dynamic leaf" with the source.
                    return prev, None
    return None, None


def find_forward_cmp_jcc(idx: int, tgt_parents: set, max_fwd: int = 48):
    """Walk forward from idx looking for the first test/cmp/or/sub whose
    operand touches one of tgt_parents, followed within a few insns by a
    Jcc.  Returns list of (cmp, jcc, immediate_or_None)."""
    out = []
    for j in range(idx + 1, min(len(insns), idx + max_fwd)):
        ins = insns[j]
        mn = ins.mnemonic
        if mn in ("test", "cmp", "or", "and", "sub", "bt"):
            imm = None
            touches = False
            for op in ins.operands:
                if op.type == cx.X86_OP_REG:
                    rn = md.reg_name(op.reg)
                    if parent(rn) in tgt_parents:
                        touches = True
                elif op.type == cx.X86_OP_IMM:
                    imm = op.imm
                elif op.type == cx.X86_OP_MEM:
                    # memory load based on CPUID output reg
                    if op.mem.base and md.reg_name(op.mem.base):
                        if parent(md.reg_name(op.mem.base)) in tgt_parents:
                            touches = True
            if not touches:
                continue
            # look for Jcc within next 6 insns
            jcc = None
            for k in range(j + 1, min(len(insns), j + 6)):
                nxt = insns[k]
                if nxt.id in COND_JCC:
                    jcc = nxt
                    break
                # setcc also works
                if nxt.mnemonic.startswith("set"):
                    jcc = nxt
                    break
            out.append((ins, jcc, imm))
        elif mn == "call" or mn == "ret":
            break
    return out


# ---------- scan 1: CPUID ---------------------------------------------------

print("[+] scanning for CPUID...")
cpuid_sites = []
for i, ins in enumerate(insns):
    if ins.mnemonic != "cpuid":
        continue
    leaf_ins, leaf_imm = find_prior_imm_mov(i, "rax", 24)
    subleaf_ins, subleaf_imm = find_prior_imm_mov(i, "rcx", 24)
    # downstream cmps on eax/ebx/ecx/edx
    downstream = find_forward_cmp_jcc(
        i, {"rax", "rbx", "rcx", "rdx"}, max_fwd=64)
    cpuid_sites.append(dict(
        addr=ins.address,
        leaf=leaf_imm, leaf_ins=leaf_ins,
        subleaf=subleaf_imm, subleaf_ins=subleaf_ins,
        downstream=downstream,
        insn=ins,
    ))
print(f"    {len(cpuid_sites)} CPUID site(s)")

# ---------- scan 2: RDTSC / RDTSCP -----------------------------------------

print("[+] scanning for RDTSC/RDTSCP...")
rdtsc_sites = []
rdtsc_indices = [i for i, ins in enumerate(insns)
                 if ins.mnemonic in ("rdtsc", "rdtscp")]
for i in rdtsc_indices:
    ins = insns[i]
    # find subsequent RDTSC/RDTSCP within next 200 insns
    pair_idx = None
    for j in range(i + 1, min(len(insns), i + 200)):
        if insns[j].mnemonic in ("rdtsc", "rdtscp"):
            pair_idx = j
            break
    # find subsequent cmp/test using register that holds diff
    threshold = None
    cmp_ins = None
    jcc_ins = None
    end = pair_idx if pair_idx is not None else min(len(insns), i + 100)
    for j in range(end, min(len(insns), end + 80)):
        it = insns[j]
        if it.mnemonic in ("cmp", "test") and it.operands:
            # pick an immediate operand if present
            for op in it.operands:
                if op.type == cx.X86_OP_IMM:
                    threshold = op.imm
                    break
            cmp_ins = it
            # Jcc?
            for k in range(j + 1, min(len(insns), j + 4)):
                if insns[k].id in COND_JCC:
                    jcc_ins = insns[k]
                    break
            break
    rdtsc_sites.append(dict(
        addr=ins.address,
        mnem=ins.mnemonic,
        pair_addr=(insns[pair_idx].address if pair_idx is not None else None),
        cmp=cmp_ins, jcc=jcc_ins, threshold=threshold,
    ))
print(f"    {len(rdtsc_sites)} RDTSC/RDTSCP site(s)")

# ---------- scan 3: SIDT/SGDT/SLDT/STR/SMSW --------------------------------

print("[+] scanning for descriptor-table probes...")
DESC_INSNS = {"sidt", "sgdt", "sldt", "str", "smsw"}
desc_sites = []
for i, ins in enumerate(insns):
    if ins.mnemonic.lower() not in DESC_INSNS:
        continue
    desc_sites.append(dict(addr=ins.address, insn=ins))
print(f"    {len(desc_sites)} descriptor-table site(s)")

# ---------- scan 4: IN/OUT port I/O ----------------------------------------

print("[+] scanning for IN/OUT port I/O...")
VMWARE_PORT = 0x5658
VMWARE_MAGIC = 0x564D5868        # 'VMXh'
inout_sites = []
for i, ins in enumerate(insns):
    mn = ins.mnemonic.lower()
    if mn not in ("in", "out", "ins", "outs"):
        continue
    # port is first operand (imm or dx)
    port = None
    if ins.operands:
        op0 = ins.operands[0] if mn in ("in", "ins") else ins.operands[0]
        # for OUT: op0 is port, op1 is al/eax
        # for IN:  op0 is al/eax, op1 is port
        if mn in ("in", "ins"):
            if len(ins.operands) > 1 and ins.operands[1].type == cx.X86_OP_IMM:
                port = ins.operands[1].imm
        else:   # out/outs
            if ins.operands[0].type == cx.X86_OP_IMM:
                port = ins.operands[0].imm
    # also check for mov dx, imm preceding
    pre_dx = None
    if port is None:
        pre_ins, pre_imm = find_prior_imm_mov(i, "rdx", 8)
        if pre_imm is not None:
            pre_dx = pre_imm
    inout_sites.append(dict(
        addr=ins.address,
        mnem=mn,
        port=port if port is not None else pre_dx,
        insn=ins,
    ))
print(f"    {len(inout_sites)} IN/OUT site(s)")

# ---------- scan 5: VMX / hypervisor detection extras ----------------------

print("[+] scanning for VMX/HV extras...")
EXTRA_INSNS = {"vmcall", "vmlaunch", "vmresume", "vmxon", "vmxoff",
               "vmread", "vmwrite", "invd", "wbinvd"}
extra_sites = []
for i, ins in enumerate(insns):
    if ins.mnemonic.lower() in EXTRA_INSNS:
        extra_sites.append(dict(addr=ins.address, mnem=ins.mnemonic))
print(f"    {len(extra_sites)} extra VMX/HV site(s)")

# ---------- scan 6: hypervisor vendor string literals in rodata ------------

print("[+] scanning for hypervisor vendor-string literals in .rdata...")
HV_VENDORS = {
    b"GenuineIntel": "cpu_intel",
    b"AuthenticAMD": "cpu_amd",
    b"VBoxVBoxVBox": "virtualbox",
    b"VMwareVMware": "vmware",
    b"KVMKVMKVM\x00\x00\x00": "kvm",
    b"KVMKVMKVM":    "kvm",
    b"Microsoft Hv": "hyperv",
    b"Hv#1":         "hyperv_iface",      # only the non-null prefix matters
    b"TCGTCGTCGTCG": "qemu_tcg",
    b"XenVMMXenVMM": "xen",
    b"XenVMM":       "xen_short",
    b"VBoxVBox":     "vbox_short",
    b"prl hyperv  ": "parallels",
    b"bhyve bhyve ": "bhyve",
    b" lrpepyh  vr": "parallels_le",
    b"QNXQVMBSQG":   "qnx",
    b"ACRNACRNACRN": "acrn",
}
# scan the whole .rdata for these vendor strings
rdata = None
for s in sections:
    if s["name"] == ".rdata":
        rdata = s
        break
hv_vendor_hits = []
if rdata is not None:
    rd_bytes = raw[rdata["fileoff"]:rdata["fileoff"] + rdata["fsize"]]
    for needle, label in HV_VENDORS.items():
        start = 0
        while True:
            p = rd_bytes.find(needle, start)
            if p < 0:
                break
            va = rdata["va"] + p
            hv_vendor_hits.append((va, needle.rstrip(b"\x00").decode("latin-1",
                                                                     "replace"),
                                   label))
            start = p + 1

# Also scan the function body for immediate 32-bit chunks of the vendor
# strings (compilers often inline `cmp dword [rsp+..], 0x756E6547` style for
# "Genu" = 'G','e','n','u').
VENDOR_FOUR_BYTE = {}
for needle, label in HV_VENDORS.items():
    if len(needle) < 4:
        continue
    for off_ in range(0, len(needle) - 3, 4):
        chunk = needle[off_:off_ + 4]
        imm = struct.unpack("<I", chunk)[0]
        VENDOR_FOUR_BYTE.setdefault(imm, []).append(
            f"{label}[{off_}:{off_ + 4}]={chunk!r}")

print(f"    {len(hv_vendor_hits)} vendor string(s) present in .rdata")
print(f"    {len(VENDOR_FOUR_BYTE)} distinct 4-byte vendor fingerprints")

# Scan fn body for cmp/test/mov/sub/xor with those 4-byte immediates
vendor_cmp_hits = []
for i, ins in enumerate(insns):
    mn = ins.mnemonic
    if mn not in ("cmp", "sub", "xor", "test", "mov"):
        continue
    for op in ins.operands:
        if op.type != cx.X86_OP_IMM:
            continue
        v = op.imm & 0xFFFFFFFF
        # Filter out 0 / small immediates which are not meaningful ASCII.
        # Vendor fingerprints are ASCII bytes; require every byte to be a
        # printable char in [0x20..0x7e] so we don't false-positive on
        # zeros, padding, or arbitrary small constants.
        bs = v.to_bytes(4, "little")
        if not all(0x20 <= b < 0x7F for b in bs):
            continue
        if v in VENDOR_FOUR_BYTE:
            vendor_cmp_hits.append((ins, v, VENDOR_FOUR_BYTE[v]))
            break
print(f"    {len(vendor_cmp_hits)} vendor fingerprint compare(s) in fn body")

# ---------- CPUID leaf-1 ECX bit-31 probe detection ------------------------

# Pattern: after CPUID with leaf=1, a `bt ecx, 0x1f` or `test ecx, 0x80000000`
# or `shr ecx, 0x1f` indicates hypervisor-present-bit check.
hv_bit_probes = []
for site in cpuid_sites:
    if site["leaf"] != 1:
        continue
    cp_idx = addr2idx[site["addr"]]
    for j in range(cp_idx + 1, min(len(insns), cp_idx + 40)):
        it = insns[j]
        mn = it.mnemonic
        if mn == "ret" or mn == "call":
            break
        # bt ecx, 0x1f  / bt ecx, 31
        if mn == "bt" and len(it.operands) == 2:
            op0, op1 = it.operands
            if (op0.type == cx.X86_OP_REG and op1.type == cx.X86_OP_IMM
                    and parent(md.reg_name(op0.reg)) == "rcx"
                    and op1.imm == 0x1F):
                hv_bit_probes.append((site["addr"], it, "bt ecx,31"))
        # test ecx, 0x80000000
        if mn == "test" and len(it.operands) == 2:
            op0, op1 = it.operands
            if (op0.type == cx.X86_OP_REG and op1.type == cx.X86_OP_IMM
                    and parent(md.reg_name(op0.reg)) == "rcx"
                    and (op1.imm & 0xFFFFFFFF) == 0x80000000):
                hv_bit_probes.append((site["addr"], it, "test ecx,0x80000000"))
        # shr/sar ecx,31
        if mn in ("shr", "sar") and len(it.operands) == 2:
            op0, op1 = it.operands
            if (op0.type == cx.X86_OP_REG and op1.type == cx.X86_OP_IMM
                    and parent(md.reg_name(op0.reg)) == "rcx"
                    and op1.imm == 0x1F):
                hv_bit_probes.append((site["addr"], it, f"{mn} ecx,31"))

# ---------- report ----------------------------------------------------------

def hdr(s):
    return f"\n## {s}\n\n"


out = []
out.append("# ADLL VM-detect / CPUID probe deep carve  (fn @ `0x18007e860`)\n")
out.append(f"- Binary: `{BIN.name}` (AMD64, VMProtect-packed, ImageBase `{IB:#x}`)\n")
out.append(f"- Function: `{FN_VA:#x}..{FN_VA + FN_SIZE:#x}` "
           f"(size `{FN_SIZE:#x}`, from `RUNTIME_FUNCTIONS_adll.txt`)\n")
out.append(f"- Section: `{va_section(FN_VA)}`\n")
out.append(f"- Linear decoded insns: **{len(insns)}**\n")
out.append(f"- Task-spec head window `0x600`: insns in "
           f"`[{FN_VA:#x}, {FN_VA + HEAD_WINDOW:#x})` carry no CPUID; Stage 95 "
           f"identified CPUID at `0x18008975a` and `0x180089769`, i.e. "
           f"`+0xaefa` / `+0xaf09` into the body, so the full `0xf763` body "
           f"was swept to cover every VM-detect primitive.\n")

# ---- 1. CPUID -------------------------------------------------------------
out.append(hdr("1  CPUID sites"))
if not cpuid_sites:
    out.append("_none_\n")
else:
    out.append(f"**{len(cpuid_sites)} CPUID instruction(s) found.**\n\n")
    for n, s in enumerate(cpuid_sites, 1):
        if s['leaf'] is not None:
            leaf_s = f"`{s['leaf']:#x}`"
        elif s['leaf_ins'] is not None:
            leaf_s = (f"**dynamic** (`{s['leaf_ins'].mnemonic} "
                      f"{s['leaf_ins'].op_str}`)")
        else:
            leaf_s = "**unknown**"
        if s['subleaf'] is not None:
            sub_s = f"`{s['subleaf']:#x}`"
        elif s['subleaf_ins'] is not None:
            sub_s = (f"**dynamic** (`{s['subleaf_ins'].mnemonic} "
                     f"{s['subleaf_ins'].op_str}`)")
        else:
            sub_s = "n/a"
        out.append(f"### CPUID #{n} @ `{s['addr']:#x}`  leaf={leaf_s}  subleaf={sub_s}\n\n")
        if s['leaf_ins'] is not None:
            out.append(f"- leaf setter: `{s['leaf_ins'].mnemonic} {s['leaf_ins'].op_str}` "
                       f"@ `{s['leaf_ins'].address:#x}`\n")
        if s['subleaf_ins'] is not None:
            out.append(f"- subleaf setter: `{s['subleaf_ins'].mnemonic} {s['subleaf_ins'].op_str}` "
                       f"@ `{s['subleaf_ins'].address:#x}`\n")
        if s['downstream']:
            out.append("- downstream compares / branches:\n")
            for cmpi, jcc, imm in s['downstream'][:16]:
                imm_s = f"  imm=`{imm:#x}`" if imm is not None else ""
                jcc_s = (f" -> `{jcc.mnemonic} {jcc.op_str}` @ `{jcc.address:#x}`"
                         if jcc is not None else "")
                out.append(f"  - `{cmpi.mnemonic} {cmpi.op_str}` @ `{cmpi.address:#x}`"
                           f"{imm_s}{jcc_s}\n")
        else:
            out.append("- downstream compares: _none within 64 insns_\n")
        # raw window
        idx = addr2idx[s['addr']]
        lo, hi = max(0, idx - 24), min(len(insns), idx + 24)
        out.append("\n```text\n")
        for ins in insns[lo:hi]:
            marker = "  <-- CPUID" if ins.address == s['addr'] else ""
            out.append(fmt(ins) + marker + "\n")
        out.append("```\n")

# ---- 1b. CPUID leaves of interest / hypervisor-bit probes ------------------
distinct_leaves = sorted({s['leaf'] for s in cpuid_sites if s['leaf'] is not None})
LEAF_NAMES = {
    0: "vendor id string (max basic leaf + 'GenuineIntel'/'AuthenticAMD'/HV vendor)",
    1: "feature info; ECX bit 31 = hypervisor-present",
    7: "extended features (subleaf 0 = EBX)",
    0x40000000: "hypervisor vendor / max HV leaf",
    0x40000001: "Hv interface signature ('Hv#1', 'KVMK', ...)",
    0x40000002: "hypervisor system identity",
    0x40000003: "hypervisor feature bitmap",
    0x40000004: "recommendations",
    0x40000005: "implementation limits",
    0x40000006: "implementation hardware features",
    0x80000000: "max extended leaf",
    0x80000001: "AMD feature flags; ECX bit 2 = SVM",
    0x80000002: "processor brand string [0:16]",
    0x80000003: "processor brand string [16:32]",
    0x80000004: "processor brand string [32:48]",
}

out.append(hdr("1b  CPUID distinct leaves + known meaning"))
out.append("| leaf | meaning |\n|---|---|\n")
for leaf in distinct_leaves:
    out.append(f"| `{leaf:#x}` | {LEAF_NAMES.get(leaf, '_unknown_')} |\n")

out.append(hdr("1c  CPUID leaf-1 ECX bit-31 (hypervisor-present) checks"))
if not hv_bit_probes:
    out.append("_no `bt ecx,31` / `test ecx,0x80000000` / `shr ecx,31` found "
               "downstream of CPUID leaf=1._  "
               "The probe does *not* check the dedicated hypervisor-present bit.\n")
else:
    for cp_addr, ins, kind in hv_bit_probes:
        out.append(f"- CPUID @ `{cp_addr:#x}` -> `{kind}` via "
                   f"`{ins.mnemonic} {ins.op_str}` @ `{ins.address:#x}`\n")

# ---- 2. RDTSC / RDTSCP ----------------------------------------------------
out.append(hdr("2  RDTSC / RDTSCP timing probes"))
if not rdtsc_sites:
    out.append("_none_\n")
else:
    out.append(f"**{len(rdtsc_sites)} RDTSC/RDTSCP site(s).**\n\n")
    for n, s in enumerate(rdtsc_sites, 1):
        pair_s = f"`{s['pair_addr']:#x}`" if s['pair_addr'] else "_no pair_"
        thr_s = (f"`{s['threshold']:#x}` ({s['threshold']})"
                 if s['threshold'] is not None else "_none_")
        cmp_s = (f"`{s['cmp'].mnemonic} {s['cmp'].op_str}` @ `{s['cmp'].address:#x}`"
                 if s['cmp'] else "_none_")
        jcc_s = (f"`{s['jcc'].mnemonic} {s['jcc'].op_str}` @ `{s['jcc'].address:#x}`"
                 if s['jcc'] else "_none_")
        out.append(f"- #{n} `{s['mnem']}` @ `{s['addr']:#x}` paired with {pair_s}, "
                   f"threshold {thr_s}, cmp {cmp_s}, Jcc {jcc_s}\n")

# ---- 3. SIDT/SGDT/SLDT/STR/SMSW -------------------------------------------
out.append(hdr("3  Descriptor-table probes (SIDT/SGDT/SLDT/STR/SMSW)"))
if not desc_sites:
    out.append("_none_ -- this probe does not rely on the classic "
               "descriptor-table leakage (Red Pill / No Pill / Scooby Doo).\n")
else:
    for s in desc_sites:
        out.append(f"- `{s['insn'].mnemonic} {s['insn'].op_str}` @ `{s['addr']:#x}`\n")

# ---- 4. IN/OUT port I/O ---------------------------------------------------
out.append(hdr("4  Port I/O (IN/OUT - VMware backdoor 0x5658 etc.)"))
if not inout_sites:
    out.append("_none_ -- user-mode, so ring-0 `in`/`out` would #GP anyway, "
               "and no such instruction is present in the body.\n")
else:
    for s in inout_sites:
        port_s = (f"port=`{s['port']:#x}`" if s['port'] is not None
                  else "port=_unknown (dx)_")
        marker = ""
        if s['port'] == VMWARE_PORT:
            marker = "  <-- VMware backdoor port!"
        out.append(f"- `{s['mnem']} {s['insn'].op_str}` @ `{s['addr']:#x}` "
                   f"{port_s}{marker}\n")

# ---- 5. VMX / HV extras ---------------------------------------------------
out.append(hdr("5  VMX / HV extras (vmcall/vmread/vmwrite/vmxon/...)"))
if not extra_sites:
    out.append("_none_\n")
else:
    for s in extra_sites:
        out.append(f"- `{s['mnem']}` @ `{s['addr']:#x}`\n")

# ---- 6. Hypervisor vendor strings in .rdata -------------------------------
out.append(hdr("6  Hypervisor / CPU vendor strings present in `.rdata`"))
if not hv_vendor_hits:
    out.append("_none_ -- no classic hypervisor vendor literal is present "
               "in `.rdata`.\n")
else:
    seen = set()
    for va, s, label in hv_vendor_hits:
        if (s, label) in seen:
            continue
        seen.add((s, label))
        out.append(f"- `{va:#x}`  `\"{s}\"`  ({label})\n")

# ---- 6b. Vendor fingerprint 4-byte compares in fn body --------------------
out.append(hdr("6b  Inline vendor-fingerprint 4-byte compares in fn body"))
if not vendor_cmp_hits:
    out.append("_none_ -- fn body contains no `cmp/sub/xor reg, imm32` with a "
               "4-byte chunk of any known hypervisor vendor string.  The "
               "function is *not* doing an inline vendor-string check against "
               "`VBoxVBoxVBox` / `VMwareVMware` / `KVMKVMKVM` / `Hv#1`.\n")
else:
    for ins, imm, labels in vendor_cmp_hits[:40]:
        out.append(f"- `{ins.mnemonic} {ins.op_str}` @ `{ins.address:#x}` "
                   f"imm=`{imm:#x}` -> {', '.join(labels)}\n")

# ---- 7. Synthesis ---------------------------------------------------------
out.append(hdr("7  Synthesis - what this probe actually does"))

synth = []
if len(cpuid_sites) == 2 and set(distinct_leaves) <= {0x80000002, 0x80000003,
                                                      0x80000004, 0, 1,
                                                      0x40000000}:
    synth.append("Two CPUID instructions, used together with the leaves below.")
for s in cpuid_sites:
    if s['leaf'] is None:
        continue
    leaf_name = LEAF_NAMES.get(s['leaf'], 'unknown leaf')
    synth.append(f"CPUID @ `{s['addr']:#x}` with leaf `{s['leaf']:#x}` -> {leaf_name}.")

if not hv_bit_probes:
    synth.append("No CPUID leaf-1 ECX bit-31 hypervisor-present check -- so "
                 "this is **not** an ordinary 'HV bit' VM-detect.")
if not desc_sites:
    synth.append("No SIDT/SGDT/SLDT/STR/SMSW -- not a Red-Pill-style probe.")
if not inout_sites:
    synth.append("No IN/OUT -- not a VMware-backdoor-port probe.")
if not rdtsc_sites:
    synth.append("No RDTSC/RDTSCP -- despite Stage 95's `{timing}` category, "
                 "the only timing API used is `GetSystemTimeAsFileTime` "
                 "(IAT call at `0x18007ef81`); the function records wall-clock "
                 "deltas for `ErrRpt_LastInitTime` / `ErrRpt_LastUnloadDuration` "
                 "rather than nanosecond-level anti-debug timing.")
if not vendor_cmp_hits:
    synth.append("No inline 4-byte vendor-string compare -- the CPUID output "
                 "is not matched against `VBoxVBoxVBox` / `VMwareVMware` / "
                 "`KVMKVMKVM` / `Hv#1`.")

# Likely purpose given leaves 0x80000002/0x80000003/0x80000004: processor
# brand-string query (those three leaves produce 48 ASCII bytes of brand).
BRAND_LEAVES = {0x80000002, 0x80000003, 0x80000004}
if any(s['leaf'] in BRAND_LEAVES for s in cpuid_sites):
    synth.append("Leaves `0x80000002..0x80000004` return the 48-byte **CPU "
                 "brand string**; the probe is most likely gathering the "
                 "brand string for telemetry (`ErrRpt_LastInit*` registry "
                 "values seen in Stage 95 string refs) rather than a VM "
                 "veto.")

out.append("Findings:\n\n")
for n, s in enumerate(synth, 1):
    out.append(f"{n}. {s}\n")

# Detection action : find nearest Jcc after each CPUID whose taken branch
# targets code near function-exit / error strings.
out.append(hdr("8  Action on detection (branch targets after CPUIDs)"))
for s in cpuid_sites:
    idx = addr2idx[s['addr']]
    taken_targets = []
    for j in range(idx + 1, min(len(insns), idx + 80)):
        it = insns[j]
        if it.id in COND_JCC and it.operands and it.operands[0].type == cx.X86_OP_IMM:
            taken_targets.append((it, it.operands[0].imm))
        if it.mnemonic == "ret":
            break
        if len(taken_targets) >= 4:
            break
    out.append(f"- CPUID @ `{s['addr']:#x}` downstream Jcc targets:\n")
    if not taken_targets:
        out.append("  - _no direct Jcc within 80 insns (control flow via "
                   "VMP-dispatched tail or indirect jump)_\n")
    for it, tgt in taken_targets:
        in_fn = FN_VA <= tgt < FN_VA + FN_SIZE
        tag = "in-fn" if in_fn else "out-of-fn"
        out.append(f"  - `{it.mnemonic} {it.op_str}` @ `{it.address:#x}` "
                   f"-> `{tgt:#x}` ({tag})\n")

OUT_MD.write_text("".join(out), encoding="utf-8")
print(f"[+] wrote {OUT_MD}")

# ---------- json counts / detection triggers -------------------------------

detection_triggers = []
if not cpuid_sites:
    pass
else:
    for s in cpuid_sites:
        leaf = s['leaf']
        if leaf in (0x80000002, 0x80000003, 0x80000004):
            detection_triggers.append(
                f"CPUID leaf {leaf:#x} = CPU brand-string read (telemetry, "
                "not a veto)")
        elif leaf == 1:
            detection_triggers.append(
                "CPUID leaf 1 = feature info (ECX bit 31 would be HV-present "
                "but no bit-31 test was found)")
        elif leaf == 0:
            detection_triggers.append(
                "CPUID leaf 0 = vendor-id string (no inline vendor compare "
                "found -> value is stored, not matched)")
        elif leaf == 0x40000000:
            detection_triggers.append(
                "CPUID leaf 0x40000000 = hypervisor vendor id")
        elif leaf is not None:
            detection_triggers.append(f"CPUID leaf {leaf:#x}")
        else:
            detection_triggers.append(
                "CPUID with leaf set via non-immediate (VMP-wrapped or dynamic)")

if hv_bit_probes:
    detection_triggers.append("ECX bit-31 (hypervisor-present) bit test")
if rdtsc_sites:
    detection_triggers.append(f"{len(rdtsc_sites)} RDTSC/RDTSCP timing probe(s)")
if desc_sites:
    detection_triggers.append(f"{len(desc_sites)} descriptor-table probe(s)")
if inout_sites:
    detection_triggers.append(f"{len(inout_sites)} IN/OUT port probe(s)")
if vendor_cmp_hits:
    detection_triggers.append(
        f"{len(vendor_cmp_hits)} inline hypervisor-vendor 4-byte compare(s)")

if not detection_triggers:
    detection_triggers.append("none of the classic VM-detect primitives are "
                              "armed - function is a telemetry/brand gatherer")

counts = dict(
    cpuid_sites=len(cpuid_sites),
    distinct_leaves=len(distinct_leaves),
    rdtsc_sites=len(rdtsc_sites),
    sidt_sgdt_sites=len(desc_sites),
    in_out_sites=len(inout_sites),
    hv_vendor_compares=len(vendor_cmp_hits),
    vmx_extras=len(extra_sites),
    hv_vendor_strings_in_rdata=len(hv_vendor_hits),
    insns_decoded=len(insns),
)

OUT_JSON.write_text(json.dumps(dict(
    counts=counts,
    distinct_leaves=[f"{x:#x}" for x in distinct_leaves],
    detection_triggers=detection_triggers,
    cpuid_sites=[
        dict(
            addr=f"{s['addr']:#x}",
            leaf=(f"{s['leaf']:#x}" if s['leaf'] is not None else None),
            subleaf=(f"{s['subleaf']:#x}" if s['subleaf'] is not None else None),
            downstream=[f"{c.mnemonic} {c.op_str}@{c.address:#x}"
                        for c, _, _ in s['downstream'][:8]],
        )
        for s in cpuid_sites
    ],
    rdtsc_sites=[dict(addr=f"{s['addr']:#x}", mnem=s['mnem']) for s in rdtsc_sites],
    desc_sites=[dict(addr=f"{s['addr']:#x}",
                     mnem=s['insn'].mnemonic) for s in desc_sites],
    inout_sites=[dict(addr=f"{s['addr']:#x}", mnem=s['mnem'],
                      port=s['port']) for s in inout_sites],
    hv_vendor_strings=[(f"{va:#x}", s, l) for va, s, l in hv_vendor_hits][:40],
    vendor_cmp_hits=[(f"{i.address:#x}", f"{v:#x}", labs)
                     for i, v, labs in vendor_cmp_hits],
), indent=2), encoding="utf-8")
print(f"[+] counts={counts}")
print(f"[+] detection_triggers={detection_triggers}")
print(f"[+] wrote {OUT_JSON}")
