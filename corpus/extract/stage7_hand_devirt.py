#!/usr/bin/env python3
"""
Stage 7 — hand-crafted VMProtect dispatcher discovery.

Approach:
 1. For each of the 12 driver VM entries, use Unicorn to step 1 insn at a time
 2. Track every reached address + the disassembled instruction
 3. Identify the DISPATCHER by its signature: indirect jmp (jmp reg) that we return to many times
 4. Track VIP (which register advances through bytecode), VSP (stack pointer substitute), VRK (rolling key)
 5. For each VM state register: track its first-defined site and how it's used

Output:
  per_entry_detail.txt - full trace per entry with register snapshots
  dispatcher_candidates.json - BBs ending in indirect jmp that reach >= 5 unique targets
  register_roles.json - inferred VIP/VSP/VRK register assignments per entry
"""
import sys, struct, json
from pathlib import Path
from collections import Counter, defaultdict

import pefile
import capstone
from unicorn import *
from unicorn.x86_const import *

if len(sys.argv) < 3:
    print("Usage: python stage7_hand_devirt.py <binary> <outdir>", file=sys.stderr)
    sys.exit(1)

BIN = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
MAX_INSNS = 500_000

raw = BIN.read_bytes()
pe = pefile.PE(data=raw, fast_load=False)
pe.parse_data_directories()

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

IMAGE_BASE = pe.OPTIONAL_HEADER.ImageBase
IMAGE_SIZE = pe.OPTIONAL_HEADER.SizeOfImage

print(f"[+] {BIN.name}  IB={IMAGE_BASE:#x}  insns_per_entry={MAX_INSNS}", flush=True)

# Re-use the VM entry finder
text_section = None
monster_sections = []
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    is_exec = bool(s.Characteristics & 0x20000000)
    if nm == ".text":
        text_section = s
    elif is_exec and s.Misc_VirtualSize > 50_000:
        monster_sections.append(s)

vm_entries = []
text_data = text_section.get_data()
text_base_va = IMAGE_BASE + text_section.VirtualAddress
for ins in md.disasm(text_data, text_base_va):
    if ins.mnemonic in ("jmp", "call") and len(ins.bytes) in (5, 6) and ins.bytes[0] in (0xE8, 0xE9):
        rel = struct.unpack("<i", ins.bytes[1:5])[0]
        tgt = ins.address + ins.size + rel
        for s in monster_sections:
            if IMAGE_BASE + s.VirtualAddress <= tgt < IMAGE_BASE + s.VirtualAddress + s.Misc_VirtualSize:
                vm_entries.append({"src": ins.address, "mnem": ins.mnemonic, "tgt": tgt})
                break

print(f"[+] {len(vm_entries)} VM entry sites", flush=True)

# Map image, aggressive page auto-mapping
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
HEAP_BASE = 0x6000_0000_0000
HEAP_SIZE = 0x100_0000
mu.mem_map(HEAP_BASE, HEAP_SIZE)

# Seed the heap with pointer-chains to keep traces going when VM reads context structures
# Each 8-byte slot points to the next heap offset
for i in range(0, HEAP_SIZE - 8, 8):
    mu.mem_write(HEAP_BASE + i, struct.pack("<Q", HEAP_BASE + ((i + 8) % HEAP_SIZE)))

# Also seed common kernel-mode addresses the driver might read
# ntoskrnl region at 0xFFFFF80000000000+ (Win10 x64 layout)
NT_BASE = 0xFFFFF8_0000_0000
try:
    mu.mem_map(NT_BASE, 0x1000_0000)  # 256 MB of fake ntoskrnl
    # Fill with pointer chains too
    for i in range(0, 0x100_0000, 8):
        mu.mem_write(NT_BASE + i, struct.pack("<Q", NT_BASE + 0x1000))
except UcError:
    pass

register_usage_summary = []
dispatcher_candidates = []
indirect_jmp_targets = defaultdict(set)  # src_va -> set of target_vas

for entry_idx, entry in enumerate(vm_entries):
    tgt = entry["tgt"]
    print(f"[+] entry {entry_idx+1}/{len(vm_entries)} src={entry['src']:#x} -> tgt={tgt:#x}", flush=True)

    mu.reg_write(UC_X86_REG_RSP, STACK_BASE + STACK_SIZE - 0x10000)
    # Seed with heap pointers (so dereferences hit mapped memory)
    for r, off in [
        (UC_X86_REG_RAX, 0x0),      (UC_X86_REG_RBX, 0x1000),
        (UC_X86_REG_RCX, 0x2000),   (UC_X86_REG_RDX, 0x3000),
        (UC_X86_REG_RSI, 0x4000),   (UC_X86_REG_RDI, 0x5000),
        (UC_X86_REG_RBP, STACK_BASE + STACK_SIZE - 0x20000 - IMAGE_BASE),  # offset-ish
        (UC_X86_REG_R8, 0x6000),    (UC_X86_REG_R9, 0x7000),
        (UC_X86_REG_R10, 0x8000),   (UC_X86_REG_R11, 0x9000),
        (UC_X86_REG_R12, 0xa000),   (UC_X86_REG_R13, 0xb000),
        (UC_X86_REG_R14, 0xc000),   (UC_X86_REG_R15, 0xd000),
    ]:
        mu.reg_write(r, HEAP_BASE + off)

    state = {
        "ins_count": 0,
        "err": None,
        "insns": [],  # list of (va, mnemonic, op_str)
        "indirect_jmps": [],  # list of (src_va, target_va)
        "reg_snapshots": {},  # va -> {reg_name: value}
        "last_pc": 0,
    }

    def code_hook(uc, address, size, user_data):
        state["ins_count"] += 1
        state["last_pc"] = address
        if state["ins_count"] >= MAX_INSNS:
            uc.emu_stop()
            return
        # Capture only interesting insns to save memory
        if state["ins_count"] <= 10_000 or state["ins_count"] % 100 == 0:
            try:
                code = uc.mem_read(address, min(size, 15))
                for ins in md.disasm(bytes(code), address):
                    state["insns"].append((address, ins.mnemonic, ins.op_str))
                    # Flag indirect jumps
                    if ins.mnemonic == "jmp" and ins.operands and ins.operands[0].type != capstone.x86.X86_OP_IMM:
                        state["indirect_jmps"].append((address, "indirect"))
                    break
            except Exception:
                pass

    def invalid_hook(uc, access, address, size, value, user_data):
        try:
            page = address & ~0xFFF
            if 0 < page < 0x1_0000_0000_0000_0000:
                try:
                    uc.mem_map(page, 0x1000)
                    # Fill with pointer chain to self (safer than zeros for VM state)
                    chain = b"".join(struct.pack("<Q", page + i + 8) for i in range(0, 0x1000, 8))
                    uc.mem_write(page, chain)
                    return True
                except UcError:
                    return False
        except Exception:
            pass
        return False

    hc = mu.hook_add(UC_HOOK_CODE, code_hook)
    hi = mu.hook_add(UC_HOOK_MEM_UNMAPPED, invalid_hook)

    try:
        mu.emu_start(tgt, tgt + 0x10000000, timeout=60_000_000, count=MAX_INSNS)
    except UcError as e:
        state["err"] = str(e)

    mu.hook_del(hc)
    mu.hook_del(hi)

    # Identify indirect jmp targets: look at the trace for `jmp reg` or `jmp [reg]` sites
    # Walk sequentially; after an indirect jmp, the NEXT insn's address is the target
    for i, (va, mnem, op) in enumerate(state["insns"][:-1]):
        if mnem == "jmp" and "rip" not in op and "0x" not in op[:4]:
            next_va = state["insns"][i+1][0]
            indirect_jmp_targets[va].add(next_va)

    print(f"  executed {state['ins_count']}  insns captured {len(state['insns'])}  err={state['err']}", flush=True)

    # Save first 200 and last 200 insns for inspection
    detail_file = OUT / f"entry_{entry_idx:02d}_trace.txt"
    with detail_file.open("w") as f:
        f.write(f"VM entry {entry_idx}: src={entry['src']:#x}  tgt={entry['tgt']:#x}\n")
        f.write(f"Executed {state['ins_count']} insns, {len(state['insns'])} captured\n")
        f.write(f"Error: {state['err']}\n\n")
        f.write(f"=== First 200 insns ===\n")
        for va, m, o in state["insns"][:200]:
            f.write(f"  {va:#x}  {m:<10s}  {o}\n")
        f.write(f"\n=== Last 50 insns ===\n")
        for va, m, o in state["insns"][-50:]:
            f.write(f"  {va:#x}  {m:<10s}  {o}\n")
        f.write(f"\n=== Indirect jumps seen ===\n")
        indirect_counts = Counter()
        for va, m, o in state["insns"]:
            if m == "jmp" and not (o.startswith("0x") or "rip" in o):
                indirect_counts[(va, o)] += 1
        for (va, o), cnt in indirect_counts.most_common(50):
            f.write(f"  {va:#x}  jmp {o}  hit {cnt} times\n")

    register_usage_summary.append({
        "entry_idx": entry_idx,
        "src": hex(entry["src"]),
        "tgt": hex(entry["tgt"]),
        "ins_count": state["ins_count"],
        "error": state["err"],
        "last_pc": hex(state["last_pc"]),
    })

# Find dispatchers: indirect jmp sites with multiple target destinations
dispatcher_candidates = []
for src_va, targets in indirect_jmp_targets.items():
    if len(targets) >= 3:
        dispatcher_candidates.append({
            "src_va": hex(src_va),
            "target_count": len(targets),
            "targets_sample": [hex(t) for t in list(targets)[:10]],
        })
dispatcher_candidates.sort(key=lambda x: x["target_count"], reverse=True)

with (OUT / "dispatcher_candidates.json").open("w") as f:
    json.dump({
        "count": len(dispatcher_candidates),
        "top": dispatcher_candidates[:30],
    }, f, indent=2)

with (OUT / "register_usage_summary.json").open("w") as f:
    json.dump(register_usage_summary, f, indent=2)

print(f"\n[+] found {len(dispatcher_candidates)} indirect-jmp sites with >=3 distinct targets")
print(f"[+] top 10 by target count:")
for d in dispatcher_candidates[:10]:
    print(f"    {d['src_va']}  -> {d['target_count']} distinct targets")

print(f"[+] done. results in {OUT}", flush=True)
