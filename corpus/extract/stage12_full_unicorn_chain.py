#!/usr/bin/env python3
"""
Stage 12 — full Unicorn chain walker.
For each of the 12 VM entries, execute via Unicorn:
 1. Start at entry VA
 2. Trace instructions
 3. At every `jmp reg` or `jmp [reg]`, capture the target
 4. Continue tracing through the jump
 5. Stop when control leaves monster section OR hits an un-mappable access

Produces: chain of (handler_VA, dispatch_target) pairs = virtual program trace.
"""
import struct, pefile, json, re
from pathlib import Path
from collections import Counter

import capstone
from unicorn import *
from unicorn.x86_const import *

BIN = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
OUT = Path(r'C:\Users\user\Downloads\eac\extract\driver\stage12')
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
    0x140421634, 0x14043d1b8, 0x1403feec1, 0x1403f96c4,
    0x14040320f, 0x1403c58b7, 0x14048d793, 0x140420445,
    0x14049504d, 0x140499df5, 0x14044c66e, 0x14041aa62,
]

def run_entry(entry_va, max_ins=200_000):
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
    # Fill stack with pointer chains (so random reads hit valid-looking pointers)
    for i in range(0, 0x400_0000, 8):
        mu.mem_write(STACK + i, struct.pack('<Q', STACK + ((i + 0x1000) % 0x400_0000)))
    mu.reg_write(UC_X86_REG_RSP, STACK + 0x200_0000)

    # Heap of pointer chains
    HEAP = 0x6000_0000_0000
    mu.mem_map(HEAP, 0x100_0000)
    for i in range(0, 0x100_0000, 8):
        mu.mem_write(HEAP + i, struct.pack('<Q', HEAP + ((i + 0x1000) % 0x100_0000)))

    # ntoskrnl region
    NT = 0xFFFFF8_0000_0000
    try:
        mu.mem_map(NT, 0x4000_0000)
        for i in range(0, 0x100_0000, 8):
            mu.mem_write(NT + i, struct.pack('<Q', NT + i + 8))
    except UcError:
        pass

    # Pre-seed GPRs with heap pointers
    for r, off in [
        (UC_X86_REG_RAX, 0x0), (UC_X86_REG_RBX, 0x1000), (UC_X86_REG_RCX, HEAP), (UC_X86_REG_RDX, HEAP + 0x100),
        (UC_X86_REG_RSI, 0x4000), (UC_X86_REG_RDI, 0x5000), (UC_X86_REG_RBP, STACK + 0x100_0000),
        (UC_X86_REG_R8, HEAP + 0x200), (UC_X86_REG_R9, HEAP + 0x300),
        (UC_X86_REG_R10, HEAP + 0x400), (UC_X86_REG_R11, HEAP + 0x500),
        (UC_X86_REG_R12, HEAP + 0x600), (UC_X86_REG_R13, HEAP + 0x700),
        (UC_X86_REG_R14, HEAP + 0x800), (UC_X86_REG_R15, HEAP + 0x900),
    ]:
        if r in (UC_X86_REG_RCX, UC_X86_REG_RDX, UC_X86_REG_R8, UC_X86_REG_R9, UC_X86_REG_R10,
                UC_X86_REG_R11, UC_X86_REG_R12, UC_X86_REG_R13, UC_X86_REG_R14, UC_X86_REG_R15, UC_X86_REG_RBP):
            mu.reg_write(r, off if off > 0x10000 else HEAP + off)
        else:
            mu.reg_write(r, off)

    state = {'ins': [], 'ind_jmps': [], 'last_pc': 0, 'count': 0, 'err': None}
    monster_rva_lo, monster_rva_hi = 0x38d000, 0x38d000 + 0x28b9000

    def code_hook(uc, address, size, user_data):
        state['count'] += 1
        state['last_pc'] = address
        if state['count'] <= 3000 or state['count'] % 500 == 0:
            try:
                code = uc.mem_read(address, min(size, 15))
                for ins in md.disasm(bytes(code), address):
                    if state['count'] <= 500 or ins.mnemonic in ('jmp', 'call', 'ret'):
                        state['ins'].append((address, ins.mnemonic, ins.op_str))
                    if ins.mnemonic == 'jmp' and ins.operands and ins.operands[0].type == capstone.x86.X86_OP_REG:
                        # register-indirect jmp — capture target
                        reg = ins.operands[0].reg
                        reg_val = uc.reg_read(reg)
                        state['ind_jmps'].append({'src': address, 'reg': ins.op_str, 'target': reg_val})
                    break
            except Exception:
                pass
        if state['count'] >= max_ins:
            uc.emu_stop()

    def unmapped(uc, access, addr, size, value, data):
        try:
            page = addr & ~0xFFF
            if 0 < page < 0x1_0000_0000_0000_0000:
                try:
                    uc.mem_map(page, 0x1000)
                    # Fill with pointer chain
                    chain = b''.join(struct.pack('<Q', page + i + 8) for i in range(0, 0x1000, 8))
                    uc.mem_write(page, chain)
                    return True
                except UcError:
                    return False
        except Exception:
            pass
        return False

    mu.hook_add(UC_HOOK_CODE, code_hook)
    mu.hook_add(UC_HOOK_MEM_UNMAPPED, unmapped)

    try:
        mu.emu_start(entry_va, entry_va + 0x100000000, timeout=60_000_000, count=max_ins)
    except UcError as e:
        state['err'] = str(e)

    return state

summary = []
for entry in entries:
    print(f'[+] running entry {entry:#x} ...', flush=True)
    state = run_entry(entry)
    ind_jmps = state['ind_jmps']
    print(f'    insns={state["count"]}  ind_jmps={len(ind_jmps)}  err={state["err"]}  last_pc={state["last_pc"]:#x}')
    if ind_jmps:
        # Show first 10 and last 5
        for j in ind_jmps[:10]:
            sec_tgt = section_of(j['target'])
            print(f'      {j["src"]:#x}  jmp {j["reg"]}  target={j["target"]:#x}  sec={sec_tgt}')
        if len(ind_jmps) > 10:
            print(f'      ... ({len(ind_jmps) - 10} more)')
    summary.append({
        'entry': hex(entry),
        'ins_count': state['count'],
        'ind_jmp_count': len(ind_jmps),
        'first10_ind_jmps': [{'src': hex(j['src']), 'reg': j['reg'], 'target': hex(j['target']), 'sec': section_of(j['target'])} for j in ind_jmps[:10]],
        'last_pc': hex(state['last_pc']),
        'last_pc_section': section_of(state['last_pc']),
        'err': state['err'],
    })

(OUT / 'unicorn_chain_summary.json').write_text(json.dumps(summary, indent=2))
print(f'\n[+] saved to {OUT}')
