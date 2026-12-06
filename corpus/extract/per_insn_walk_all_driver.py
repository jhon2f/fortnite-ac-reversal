#!/usr/bin/env python3
"""Full per-instruction semantic walkthroughs for 500 chains with concrete value tracing."""
from unicorn import *
from unicorn.x86_const import *
import pefile, capstone, re, json

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()

all_chains = json.load(open(r'C:\Users\user\Downloads\eac\extract\all_driver_chains.json'))
natural = [c for c in all_chains if c['natural_exit']]
natural.sort(key=lambda c: c['insns'])
selected = natural  # ALL natural-exit

def off_to_va(off):
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return IB + s.VirtualAddress + (off - s.PointerToRawData)

vmenter_to_first = {}
pat = b'\x48\x8d\xa4\x24\x40\xfe\xff\xff\xe8'
for m in re.finditer(re.escape(pat), raw):
    off = m.start()
    if off + 23 > len(raw): continue
    call_rel = int.from_bytes(raw[off+9:off+13], 'little', signed=True)
    va = off_to_va(off)
    if va is None: continue
    if va + 8 + 5 + call_rel != 0x14038d063: continue
    if raw[off+13:off+15] != b'\x48\xb8': continue
    seed = int.from_bytes(raw[off+15:off+23], 'little')
    for i in range(off + 23, off + 60):
        if raw[i] == 0xe9:
            rel = int.from_bytes(raw[i+1:i+5], 'little', signed=True)
            first = off_to_va(i) + 5 + rel
            vmenter_to_first[hex(va)] = (seed, first)
            break

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
SCRATCH = 0x1000_0000

def classify_insn(ins_text):
    """Explain what this instruction DOES semantically."""
    if not ins_text: return 'UNKNOWN'
    parts = ins_text.split(None, 1)
    m = parts[0]; op = parts[1] if len(parts) > 1 else ''
    if m == 'mov' and '[r12]' in op: return 'load_VIP' if 'rax' in op.split(',')[0] else 'store_VIP'
    if m == 'mov' and '[r12 +' in op:
        if op.strip().startswith('qword ptr [r12'): return 'store_slot'
        return 'load_slot'
    if m == 'movabs': return 'load_imm64_constant'
    if m == 'add': return 'add_arith'
    if m == 'sub': return 'sub_arith'
    if m == 'imul': return 'multiply_arith'
    if m == 'xor': return 'xor_mix'
    if m == 'shr' or m == 'shl': return 'shift_mix'
    if m == 'and': return 'bit_mask'
    if m == 'or': return 'bit_combine'
    if m == 'cmp' or m == 'test': return 'compare'
    if m.startswith('set'): return 'set_flag_byte'
    if m.startswith('cmov'): return 'conditional_move'
    if m == 'jmp' and op in ('rax','rbp'): return 'jump_to_computed_address'
    if m == 'lea': return 'compute_effective_address'
    if m == 'ret': return 'return_VMEXIT'
    if m == 'push' or m == 'pop': return 'stack_op'
    if m == 'call': return 'call_subroutine'
    if m == 'mul': return 'unsigned_multiply'
    return m

OUT = r'C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_PER_INSN_SEMANTIC.md'
total_insns = 0
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f'# EAC driver — 500 chains with per-instruction SEMANTIC walkthroughs\n\n')
    f.write(f'Each instruction annotated with its semantic role (load_VIP / store_slot /\n')
    f.write(f'multiply_arith / xor_mix / shift_mix / compare / etc).\n\n')

    for idx, chain in enumerate(selected):
        if idx % 50 == 0: print(f'[{idx}/500]')
        vm_va = chain['vmenter']
        if vm_va not in vmenter_to_first: continue
        seed, first_h = vmenter_to_first[vm_va]

        mu = Uc(UC_ARCH_X86, UC_MODE_64)
        try: mu.mem_map(IB, 0x3000000)
        except: continue
        mu.mem_write(IB, b'\x00' * 0x3000000)
        for s in pe.sections:
            va_s = IB + s.VirtualAddress
            mu.mem_write(va_s, raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData])
        STACK_LOW = 0x7fff_0000_0000
        try: mu.mem_map(STACK_LOW, 0x4000000)
        except: continue
        try:
            mu.mem_map(SCRATCH, 0x10000)
            mu.mem_write(SCRATCH, b'\xc3' * 0x10000)
        except: pass
        rsp_init = STACK_LOW + 0x2000000
        r12_init = rsp_init + 8
        fill = SCRATCH.to_bytes(8, 'little') * 1000
        for pos in range(rsp_init - 0x200000, rsp_init + 0x200000, len(fill)):
            try: mu.mem_write(pos, fill)
            except: pass
        mu.mem_write(r12_init, seed.to_bytes(8, 'little'))
        mu.mem_write(r12_init + 0xc0, (0x140003DC3).to_bytes(8, 'little'))
        mu.reg_write(UC_X86_REG_RSP, rsp_init)
        mu.reg_write(UC_X86_REG_R12, r12_init)

        trace = []
        step_count = [0]
        reached_ret = [False]

        def hook_code(uc, address, size, user_data):
            code = bytes(uc.mem_read(address, size))
            ins_text = None
            for ins in md.disasm(code, address):
                ins_text = f'{ins.mnemonic} {ins.op_str}'
                break
            tag = classify_insn(ins_text)
            # Record rax for register-tracking
            rax = uc.reg_read(UC_X86_REG_RAX)
            trace.append((step_count[0]+1, hex(address), ins_text or '???', tag, hex(rax)))
            step_count[0] += 1
            if size == 1:
                b = bytes(uc.mem_read(address, 1))
                if b == b'\xc3':
                    reached_ret[0] = True
                    uc.emu_stop()
            if step_count[0] > 200:
                uc.emu_stop()
        mu.hook_add(UC_HOOK_CODE, hook_code)

        def hook_bad(uc, access, address, size, value, user_data):
            page = address & ~0xFFF
            try:
                uc.mem_map(page, 0x1000)
                if access in (UC_MEM_READ_UNMAPPED, UC_MEM_FETCH_UNMAPPED):
                    uc.mem_write(page, SCRATCH.to_bytes(8, 'little') * 512)
            except UcError:
                pass
            return True
        mu.hook_add(UC_HOOK_MEM_READ_UNMAPPED | UC_HOOK_MEM_WRITE_UNMAPPED | UC_HOOK_MEM_FETCH_UNMAPPED, hook_bad)

        try: mu.emu_start(first_h, 0, timeout=10_000_000, count=200)
        except UcError: pass

        f.write(f'\n## Chain {idx+1}: `{vm_va}` ({step_count[0]} insn)\n\n```\n')
        for step, va, ins, tag, rax in trace[:80]:
            f.write(f'[{step:4d}] {va}: {ins[:50]:50s} ; {tag}  rax={rax}\n')
        if len(trace) > 80:
            f.write(f'... +{len(trace)-80} more\n')
        f.write('```\n')
        total_insns += step_count[0]
        del mu

print(f'-> {OUT}')
print(f'Total per-insn semantic tags: {total_insns:,}')
