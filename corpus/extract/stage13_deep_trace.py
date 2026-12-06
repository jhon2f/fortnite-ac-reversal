#!/usr/bin/env python3
"""
Stage 13 — deep Unicorn chain trace. For each of the 12 VM entries,
run up to 2M insns, capture EVERY direct + indirect jmp target, build
the full virtual trace graph.
"""
import struct, pefile, json
from pathlib import Path
from collections import Counter, defaultdict
import capstone
from unicorn import *
from unicorn.x86_const import *

BIN = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
OUT = Path(r'C:\Users\user\Downloads\eac\extract\driver\stage13')
OUT.mkdir(parents=True, exist_ok=True)
raw = open(BIN,'rb').read()
pe = pefile.PE(BIN, fast_load=True)
IB = pe.OPTIONAL_HEADER.ImageBase
IMG_SIZE = pe.OPTIONAL_HEADER.SizeOfImage

def pad4k(x): return (x + 0xFFF) & ~0xFFF
def section_of(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.Name.rstrip(b'\x00').decode('latin-1', errors='replace') or '<unnamed>'
    return '?'

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

entries = [
    (0x140421634, "entry1"),
    (0x14043d1b8, "entry2"),
    (0x1403feec1, "entry3"),
    (0x1403f96c4, "entry4"),
    (0x14040320f, "entry5"),
    (0x1403c58b7, "entry6"),
    (0x14048d793, "entry7"),
    (0x140420445, "entry8"),
    (0x14049504d, "entry9"),
    (0x140499df5, "entry10"),
    (0x14044c66e, "entry11"),
    (0x14041aa62, "entry12"),
]

def trace_entry(entry_va, name, max_ins=500_000):
    mu = Uc(UC_ARCH_X86, UC_MODE_64)
    mapped = pad4k(IMG_SIZE)
    mu.mem_map(IB, mapped)
    mu.mem_write(IB, raw[:pe.OPTIONAL_HEADER.SizeOfHeaders])
    for s in pe.sections:
        va = IB + s.VirtualAddress
        data = s.get_data()
        if data:
            maxlen = min(len(data), mapped - (va - IB))
            if maxlen > 0: mu.mem_write(va, data[:maxlen])

    STACK = 0x7FFE_0000_0000
    mu.mem_map(STACK, 0x400_0000)
    for i in range(0, 0x400_0000, 8):
        mu.mem_write(STACK + i, struct.pack('<Q', STACK + ((i + 0x1000) % 0x400_0000)))
    mu.reg_write(UC_X86_REG_RSP, STACK + 0x200_0000)

    HEAP = 0x6000_0000_0000
    mu.mem_map(HEAP, 0x100_0000)
    for i in range(0, 0x100_0000, 8):
        mu.mem_write(HEAP + i, struct.pack('<Q', HEAP + ((i + 0x1000) % 0x100_0000)))

    NT = 0xFFFFF8_0000_0000
    try:
        mu.mem_map(NT, 0x4000_0000)
    except UcError: pass

    for r, off in [
        (UC_X86_REG_RCX, HEAP), (UC_X86_REG_RDX, HEAP + 0x100),
        (UC_X86_REG_R8, HEAP + 0x200), (UC_X86_REG_R9, HEAP + 0x300),
        (UC_X86_REG_R10, HEAP + 0x400), (UC_X86_REG_R11, HEAP + 0x500),
        (UC_X86_REG_R12, HEAP + 0x600), (UC_X86_REG_R13, HEAP + 0x700),
        (UC_X86_REG_R14, HEAP + 0x800), (UC_X86_REG_R15, HEAP + 0x900),
        (UC_X86_REG_RBP, STACK + 0x100_0000),
    ]:
        mu.reg_write(r, off)

    state = {
        'count': 0, 'err': None, 'last_pc': 0,
        'indirect_jmps': [],    # (src, mnem, target)
        'bb_starts': Counter(),  # BB entry addresses
        'section_exits': [],    # points where we left monster
        'first_200_ins': [],
    }

    def code_hook(uc, address, size, user_data):
        state['count'] += 1
        state['last_pc'] = address
        state['bb_starts'][address] += 1

        if state['count'] <= 200:
            try:
                code = uc.mem_read(address, min(size, 15))
                for ins in md.disasm(bytes(code), address):
                    state['first_200_ins'].append((hex(address), ins.mnemonic, ins.op_str))
                    break
            except: pass

        # Periodically check for indirect jmps
        if state['count'] % 50 == 0 or state['count'] <= 10000:
            try:
                code = uc.mem_read(address, min(size, 15))
                for ins in md.disasm(bytes(code), address):
                    if ins.mnemonic == 'jmp' and ins.operands:
                        if ins.operands[0].type == capstone.x86.X86_OP_REG:
                            reg_id = ins.operands[0].reg
                            reg_val = uc.reg_read(reg_id)
                            state['indirect_jmps'].append({
                                'src': address, 'reg': ins.op_str, 'target': reg_val,
                            })
                        elif ins.operands[0].type == capstone.x86.X86_OP_MEM:
                            # mem jmp — target is less easily obtained here
                            pass
                    break
            except: pass

        if state['count'] >= max_ins:
            uc.emu_stop()

    def unmapped(uc, access, addr, size, value, data):
        try:
            page = addr & ~0xFFF
            if 0 < page < 0x1_0000_0000_0000_0000:
                try:
                    uc.mem_map(page, 0x1000)
                    chain = b''.join(struct.pack('<Q', page + i + 8) for i in range(0, 0x1000, 8))
                    uc.mem_write(page, chain)
                    return True
                except: return False
        except: return False

    mu.hook_add(UC_HOOK_CODE, code_hook)
    mu.hook_add(UC_HOOK_MEM_UNMAPPED, unmapped)
    try:
        mu.emu_start(entry_va, entry_va + 0x100000000, timeout=120_000_000, count=max_ins)
    except UcError as e:
        state['err'] = str(e)
    return state

summary = []
for entry_va, name in entries:
    print(f'[+] {name} entry {entry_va:#x}', flush=True)
    s = trace_entry(entry_va, name)
    print(f'    ins={s["count"]}  unique_pcs={len(s["bb_starts"])}  ind_jmps={len(s["indirect_jmps"])}  err={s["err"]}  last_pc={s["last_pc"]:#x} (sec={section_of(s["last_pc"])})')

    # Count unique indirect jmp SOURCES (dispatcher sites) and TARGETS (handler VAs)
    src_set = set(j['src'] for j in s['indirect_jmps'])
    tgt_set = set(j['target'] for j in s['indirect_jmps'])
    print(f'    unique ind_jmp sources: {len(src_set)}, unique targets: {len(tgt_set)}')

    summary.append({
        'entry': hex(entry_va),
        'name': name,
        'ins_count': s['count'],
        'unique_pcs': len(s['bb_starts']),
        'indirect_jmp_count': len(s['indirect_jmps']),
        'unique_ind_jmp_srcs': len(src_set),
        'unique_ind_jmp_tgts': len(tgt_set),
        'ind_jmp_sources': [hex(a) for a in sorted(src_set)],
        'ind_jmp_targets': [hex(a) for a in sorted(tgt_set)],
        'last_pc': hex(s['last_pc']),
        'last_pc_section': section_of(s['last_pc']),
        'err': s['err'],
    })

    # Save full trace for this entry
    with (OUT / f'{name}_trace.json').open('w') as f:
        json.dump({
            'entry': hex(entry_va),
            'ins_count': s['count'],
            'first_200_ins': s['first_200_ins'],
            'ind_jmps_sample': s['indirect_jmps'][:200],
            'ind_jmp_total': len(s['indirect_jmps']),
            'bb_top_50': [(hex(a), c) for a, c in s['bb_starts'].most_common(50)],
            'err': s['err'],
            'last_pc': hex(s['last_pc']),
        }, f, indent=2)

(OUT / 'summary.json').write_text(json.dumps(summary, indent=2))
print(f'\n[+] saved to {OUT}')
