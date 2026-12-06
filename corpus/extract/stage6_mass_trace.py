#!/usr/bin/env python3
"""
Stage 6 — massive Unicorn tracing for VMP dispatcher identification.

For each VM entry: trace up to 1M instructions, record only BB-start addresses + frequency.
Output:
  bb_frequency.json - every unique BB with its execution count (across all entries)
  bb_top100.txt     - top 100 most-frequent BBs (candidate dispatcher + hot handlers)
  handler_candidates.json - unique BBs reached, grouped by file-offset proximity
  per_entry_summary.json - per-entry stats (BBs executed, errors, ins count)
"""
import sys, struct, json
from pathlib import Path
from collections import Counter, defaultdict

import pefile
import capstone
from unicorn import *
from unicorn.x86_const import *

if len(sys.argv) < 3:
    print("Usage: python stage6_mass_trace.py <binary> <outdir> [max_insns_per_entry]", file=sys.stderr)
    sys.exit(1)

BIN = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
MAX_INSNS = int(sys.argv[3]) if len(sys.argv) > 3 else 100_000

raw = BIN.read_bytes()
pe = pefile.PE(data=raw, fast_load=False)
pe.parse_data_directories()

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = False  # faster

IMAGE_BASE = pe.OPTIONAL_HEADER.ImageBase
IMAGE_SIZE = pe.OPTIONAL_HEADER.SizeOfImage

print(f"[+] {BIN.name}  IB={IMAGE_BASE:#x} size={IMAGE_SIZE:#x}  max_insns/entry={MAX_INSNS}", flush=True)

# Identify VM entry targets (same logic as stage4)
text_section = None
monster_sections = []
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    is_exec = bool(s.Characteristics & 0x20000000)
    if nm == ".text":
        text_section = s
    elif is_exec and s.Misc_VirtualSize > 50_000:
        monster_sections.append(s)

if not text_section or not monster_sections:
    print("[!] No .text or monster section found", file=sys.stderr)
    sys.exit(1)

vm_entries = []
text_data = text_section.get_data()
text_base_va = IMAGE_BASE + text_section.VirtualAddress
for ins in md.disasm(text_data, text_base_va):
    if ins.mnemonic in ("jmp", "call"):
        # read the immediate operand (rel32 variants)
        if len(ins.bytes) in (5, 6) and ins.bytes[0] in (0xE8, 0xE9):
            rel = struct.unpack("<i", ins.bytes[1:5])[0]
            tgt = ins.address + ins.size + rel
            for s in monster_sections:
                if IMAGE_BASE + s.VirtualAddress <= tgt < IMAGE_BASE + s.VirtualAddress + s.Misc_VirtualSize:
                    vm_entries.append({"src": ins.address, "mnem": ins.mnemonic, "tgt": tgt})
                    break

print(f"[+] found {len(vm_entries)} VM entry sites", flush=True)
if not vm_entries:
    print("[!] No VM entries found", file=sys.stderr)
    sys.exit(0)

# Map image into Unicorn
mu = Uc(UC_ARCH_X86, UC_MODE_64)
def pad4k(x): return (x + 0xFFF) & ~0xFFF

mapped_size = pad4k(IMAGE_SIZE)
mu.mem_map(IMAGE_BASE, mapped_size)
mu.mem_write(IMAGE_BASE, raw[:pe.OPTIONAL_HEADER.SizeOfHeaders])
for s in pe.sections:
    va = IMAGE_BASE + s.VirtualAddress
    data = s.get_data()
    if len(data) > 0:
        maxlen = min(len(data), mapped_size - (va - IMAGE_BASE))
        if maxlen > 0:
            mu.mem_write(va, data[:maxlen])

STACK_BASE = 0x7FFE_0000_0000
STACK_SIZE = 0x200_0000
mu.mem_map(STACK_BASE, STACK_SIZE)

# Scratch heap for IRP-like buffers that the VM might read
HEAP_BASE = 0x6000_0000_0000
HEAP_SIZE = 0x100_0000
mu.mem_map(HEAP_BASE, HEAP_SIZE)

# Aggregate frequency across all entries
all_bb_freq = Counter()  # key: VA of basic-block-start
all_insn_freq = Counter()  # key: VA of every executed instruction
per_entry_stats = []

for entry_idx, entry in enumerate(vm_entries):
    tgt = entry["tgt"]
    print(f"[+] entry {entry_idx+1}/{len(vm_entries)} src={entry['src']:#x} -> tgt={tgt:#x}", flush=True)

    # Reset registers
    mu.reg_write(UC_X86_REG_RSP, STACK_BASE + STACK_SIZE - 0x10000)
    for r in (UC_X86_REG_RAX, UC_X86_REG_RBX, UC_X86_REG_RCX, UC_X86_REG_RDX,
              UC_X86_REG_RSI, UC_X86_REG_RDI, UC_X86_REG_RBP,
              UC_X86_REG_R8, UC_X86_REG_R9, UC_X86_REG_R10, UC_X86_REG_R11,
              UC_X86_REG_R12, UC_X86_REG_R13, UC_X86_REG_R14, UC_X86_REG_R15):
        mu.reg_write(r, 0)
    # Seed RCX with a plausible IRP-like pointer for driver dispatchers
    mu.reg_write(UC_X86_REG_RCX, HEAP_BASE)
    mu.reg_write(UC_X86_REG_RDX, HEAP_BASE + 0x100)

    state = {"ins_count": 0, "bbs": Counter(), "error": None, "last_pc": 0, "pcs": []}

    def code_hook(uc, address, size, user_data):
        state["ins_count"] += 1
        state["last_pc"] = address
        # Record every instruction but only count BB-starts (change-of-flow dests)
        all_insn_freq[address] += 1
        state["bbs"][address] += 1
        if state["ins_count"] >= MAX_INSNS:
            uc.emu_stop()

    def invalid_hook(uc, access, address, size, value, user_data):
        # auto-map pages for anything within reasonable range
        try:
            page = address & ~0xFFF
            if 0 < page < 0x1_0000_0000_0000:
                uc.mem_map(page, 0x1000)
                uc.mem_write(page, b"\x00" * 0x1000)
                return True
        except Exception:
            pass
        return False

    hc = mu.hook_add(UC_HOOK_CODE, code_hook)
    hi = mu.hook_add(UC_HOOK_MEM_UNMAPPED, invalid_hook)

    try:
        mu.emu_start(tgt, tgt + 0x10000000, timeout=30_000_000, count=MAX_INSNS)
    except UcError as e:
        state["error"] = str(e)

    mu.hook_del(hc)
    mu.hook_del(hi)

    # per-entry aggregation
    unique_bbs = len(state["bbs"])
    top5 = state["bbs"].most_common(5)
    print(f"  executed {state['ins_count']:>8}  unique BB {unique_bbs:>6}  top5 {[(hex(a),c) for a,c in top5]}  err={state['error']}", flush=True)

    per_entry_stats.append({
        "idx": entry_idx,
        "src_va": hex(entry["src"]),
        "tgt_va": hex(entry["tgt"]),
        "ins_executed": state["ins_count"],
        "unique_bbs": unique_bbs,
        "top5_hot_bbs": [(hex(a), c) for a, c in top5],
        "error": state["error"],
        "last_pc": hex(state["last_pc"]),
    })
    for bb, cnt in state["bbs"].items():
        all_bb_freq[bb] += cnt

# Stats
print(f"\n[+] Aggregated stats:")
print(f"    total unique BBs across all entries: {len(all_bb_freq)}")
print(f"    total unique insn addresses:         {len(all_insn_freq)}")
print(f"    total insns executed:                {sum(c for c in all_insn_freq.values())}")

# Top 100 hottest BBs
top100 = all_bb_freq.most_common(100)

with (OUT / "bb_top100.txt").open("w") as f:
    f.write(f"# Top 100 hottest basic blocks across {len(vm_entries)} VM entries\n")
    f.write(f"# Total unique BBs: {len(all_bb_freq)}\n")
    f.write(f"# Total insn addresses visited: {len(all_insn_freq)}\n\n")
    f.write(f"# rank  freq        va          rva        section\n")
    for i, (va, cnt) in enumerate(top100):
        rva = va - IMAGE_BASE
        secname = "?"
        for s in pe.sections:
            if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                secname = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace") or "<unnamed>"
                break
        f.write(f"  {i:4d}  {cnt:>10}  {va:#010x}  {rva:#010x}  {secname}\n")

# Build frequency distribution
with (OUT / "bb_frequency.json").open("w") as f:
    json.dump({
        "total_unique_bbs": len(all_bb_freq),
        "total_insn_addrs": len(all_insn_freq),
        "total_insns": sum(all_insn_freq.values()),
        "top_1000": [(hex(va), cnt) for va, cnt in all_bb_freq.most_common(1000)],
    }, f, indent=2)

with (OUT / "per_entry_summary.json").open("w") as f:
    json.dump(per_entry_stats, f, indent=2)

# Dump FULL disassembly of the top-5 hottest addresses so we can see what they are
print("\n[+] disassembling top-5 hottest addresses")
md.detail = True
with (OUT / "top5_disasm.txt").open("w") as f:
    for va, cnt in top100[:5]:
        rva = va - IMAGE_BASE
        f.write(f"\n=== BB @ VA {va:#x} RVA {rva:#x}  hit {cnt} times ===\n")
        # find file offset
        off = None
        for s in pe.sections:
            if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
                off = rva - s.VirtualAddress + s.PointerToRawData
                break
        if off is None:
            f.write("  [unmappable to file offset]\n")
            continue
        code = raw[off:off+256]
        try:
            for ins in md.disasm(code, va):
                f.write(f"  {ins.address:#x}  {ins.bytes.hex():<20}  {ins.mnemonic} {ins.op_str}\n")
                if ins.mnemonic in ("jmp", "ret") or (ins.mnemonic.startswith("j") and ins.mnemonic != "jmp"):
                    f.write(f"  # end of BB (branch/return)\n")
                    break
        except Exception as e:
            f.write(f"  [disasm err: {e}]\n")

print(f"[+] done. results in {OUT}", flush=True)
