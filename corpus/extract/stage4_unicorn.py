#!/usr/bin/env python3
"""
Stage 4 — Unicorn emulation of VM entry stubs.
For each VM entry target in the driver and b.dll, emulate the first N instructions,
capture memory reads/writes, identify the dispatcher fetch-decode-execute pattern.
"""
import sys, struct, json
from pathlib import Path
from collections import Counter, defaultdict

import pefile
import capstone
from unicorn import *
from unicorn.x86_const import *

if len(sys.argv) < 3:
    print("Usage: python stage4_unicorn.py <binary> <outdir>", file=sys.stderr)
    sys.exit(1)

BIN = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

raw = BIN.read_bytes()
pe = pefile.PE(data=raw, fast_load=False)
pe.parse_data_directories()

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

# Load image at its preferred base
IMAGE_BASE = pe.OPTIONAL_HEADER.ImageBase
IMAGE_SIZE = pe.OPTIONAL_HEADER.SizeOfImage

# Determine VM entry targets by scanning .text for JMP into large exec sections
text_section = None
large_exec_sections = []
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    is_exec = bool(s.Characteristics & 0x20000000)
    if nm == ".text":
        text_section = s
    elif is_exec and s.Misc_VirtualSize > 50_000:
        large_exec_sections.append(s)

print(f"[+] loaded {BIN.name}: IB={IMAGE_BASE:#x} size={IMAGE_SIZE:#x}", flush=True)
print(f"[+] text section: VA={text_section.VirtualAddress:#x} size={text_section.Misc_VirtualSize:#x}", flush=True)
for s in large_exec_sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace") or "<unnamed>"
    print(f"[+] large exec section: {nm}  VA={s.VirtualAddress:#x} size={s.Misc_VirtualSize:#x}", flush=True)

# Enumerate VM entries
vm_entries = []
text_data = text_section.get_data()
text_base_va = IMAGE_BASE + text_section.VirtualAddress
for ins in md.disasm(text_data, text_base_va):
    if ins.mnemonic in ("jmp", "call") and len(ins.operands) == 1:
        op = ins.operands[0]
        if op.type == capstone.x86.X86_OP_IMM:
            tgt = op.imm
            for s in large_exec_sections:
                if IMAGE_BASE + s.VirtualAddress <= tgt < IMAGE_BASE + s.VirtualAddress + s.Misc_VirtualSize:
                    vm_entries.append({"src": ins.address, "mnem": ins.mnemonic, "tgt": tgt})
                    break

print(f"[+] found {len(vm_entries)} VM entry sites", flush=True)

# Allocate memory in Unicorn: map the entire image at its base
mu = Uc(UC_ARCH_X86, UC_MODE_64)

# Round image size up to page boundary
def pad4k(x):
    return (x + 0xFFF) & ~0xFFF

mapped_size = pad4k(IMAGE_SIZE)
try:
    mu.mem_map(IMAGE_BASE, mapped_size)
except UcError as e:
    print(f"[!] mem_map failed: {e}, trying smaller", flush=True)
    sys.exit(1)

# Copy headers (first PE headers block)
mu.mem_write(IMAGE_BASE, raw[:pe.OPTIONAL_HEADER.SizeOfHeaders])

# Copy each section to its virtual address
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace") or "<unnamed>"
    va = IMAGE_BASE + s.VirtualAddress
    data = s.get_data()
    if len(data) > 0:
        # cap write to mapped region
        maxlen = min(len(data), mapped_size - (va - IMAGE_BASE))
        if maxlen > 0:
            mu.mem_write(va, data[:maxlen])

# Set up a stack
STACK_BASE = 0x7FFE_0000_0000
STACK_SIZE = 0x100_0000  # 16 MB
mu.mem_map(STACK_BASE, STACK_SIZE)
mu.reg_write(UC_X86_REG_RSP, STACK_BASE + STACK_SIZE - 0x1000)

# Emulate each VM entry
results = []
MAX_INS = 2000  # per entry
for i, entry in enumerate(vm_entries[:25]):
    tgt = entry["tgt"]
    print(f"[+] emulating VM entry {i}: src={entry['src']:#x} -> tgt={tgt:#x}", flush=True)
    trace = {"index": i, "src": hex(entry["src"]), "tgt": hex(tgt), "mnem": entry["mnem"], "ins": [], "mem_reads": [], "mem_writes": [], "regs_touched": set()}

    def code_hook(uc, address, size, user_data):
        if user_data["count"] >= MAX_INS:
            uc.emu_stop()
            return
        user_data["count"] += 1
        try:
            code = uc.mem_read(address, size)
            for ins in md.disasm(bytes(code), address):
                trace["ins"].append({"a": hex(address), "b": bytes(code).hex(), "m": ins.mnemonic, "o": ins.op_str})
                break
        except Exception as e:
            trace["ins"].append({"a": hex(address), "err": str(e)})

    def mem_read_hook(uc, access, address, size, value, user_data):
        if len(trace["mem_reads"]) < 200:
            trace["mem_reads"].append({"a": hex(address), "s": size})

    def mem_write_hook(uc, access, address, size, value, user_data):
        if len(trace["mem_writes"]) < 200:
            trace["mem_writes"].append({"a": hex(address), "s": size, "v": hex(value)})

    def invalid_hook(uc, access, address, size, value, user_data):
        trace["invalid_access"] = {"access": access, "addr": hex(address), "size": size}
        # auto-map a new page for reads to make emulation progress a little further
        try:
            page = address & ~0xFFF
            uc.mem_map(page, 0x1000)
            uc.mem_write(page, b"\x00" * 0x1000)
            return True
        except Exception:
            return False

    # Reset stack pointer for each entry
    mu.reg_write(UC_X86_REG_RSP, STACK_BASE + STACK_SIZE - 0x1000)
    # Zero general-purpose regs
    for r in (UC_X86_REG_RAX, UC_X86_REG_RBX, UC_X86_REG_RCX, UC_X86_REG_RDX,
              UC_X86_REG_RSI, UC_X86_REG_RDI, UC_X86_REG_RBP,
              UC_X86_REG_R8, UC_X86_REG_R9, UC_X86_REG_R10, UC_X86_REG_R11,
              UC_X86_REG_R12, UC_X86_REG_R13, UC_X86_REG_R14, UC_X86_REG_R15):
        mu.reg_write(r, 0)

    user = {"count": 0}
    h1 = mu.hook_add(UC_HOOK_CODE, code_hook, user_data=user)
    h2 = mu.hook_add(UC_HOOK_MEM_READ, mem_read_hook)
    h3 = mu.hook_add(UC_HOOK_MEM_WRITE, mem_write_hook)
    h4 = mu.hook_add(UC_HOOK_MEM_UNMAPPED, invalid_hook)

    try:
        mu.emu_start(tgt, tgt + 0x10000000, timeout=5_000_000, count=MAX_INS)
    except UcError as e:
        trace["ucerr"] = str(e)

    mu.hook_del(h1)
    mu.hook_del(h2)
    mu.hook_del(h3)
    mu.hook_del(h4)

    trace["ins_executed"] = len(trace["ins"])
    del trace["regs_touched"]
    results.append(trace)

# Analyze: look for dispatcher pattern (repeated indirect jmp targets)
summary = {
    "total_entries": len(vm_entries),
    "emulated": len(results),
    "per_entry": [],
}

# Also: per-entry extract the FIRST 16 INSTRUCTION MNEMONICS (fingerprint)
for r in results:
    first16 = [ins.get("m", "?") for ins in r["ins"][:16]]
    r["first16_mnem"] = first16
    r["executed"] = r["ins_executed"]
    summary["per_entry"].append({
        "src": r["src"], "tgt": r["tgt"], "mnem": r["mnem"],
        "executed": r["ins_executed"],
        "first16": first16,
        "err": r.get("ucerr", r.get("invalid_access")),
    })

# Count mnemonic prefixes across all traces
all_first16 = [tuple(r["first16_mnem"]) for r in results]
mnem_distrib = Counter(all_first16)
summary["unique_first16_patterns"] = len(mnem_distrib)
summary["pattern_distribution"] = [(list(p), c) for p, c in mnem_distrib.most_common(10)]

(OUT / "unicorn_vm_trace.json").write_text(json.dumps(results, indent=2, default=str))
(OUT / "unicorn_summary.json").write_text(json.dumps(summary, indent=2, default=str))

with (OUT / "unicorn_summary.txt").open("w") as f:
    f.write(f"VM entry emulation summary for {BIN.name}\n")
    f.write(f"Total entries found: {summary['total_entries']}\n")
    f.write(f"Emulated: {summary['emulated']}\n")
    f.write(f"Unique first-16-mnemonic patterns across entries: {summary['unique_first16_patterns']}\n\n")
    f.write(f"Top patterns:\n")
    for pat, cnt in summary["pattern_distribution"]:
        f.write(f"  x{cnt}:  {' -> '.join(pat)}\n")
    f.write(f"\nPer-entry traces:\n")
    for e in summary["per_entry"]:
        f.write(f"  entry {e['tgt']}: executed={e['executed']}, err={e.get('err')}\n")
        f.write(f"    first16: {' -> '.join(e['first16'])}\n")

print(f"[+] done. unicorn traces in {OUT}", flush=True)
