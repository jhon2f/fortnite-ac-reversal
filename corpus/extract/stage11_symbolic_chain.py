#!/usr/bin/env python3
"""
Stage 11 — symbolic chain walker.

Each VM handler body is a short sequence of GPR ops:
  mov rax, [r12]            ; load VIP
  movabs rN, const_K
  add/sub/xor rM, rN
  mov [r12 + off], rX
  add rX, [r12 + 0xc0]      ; add handler_table_base
  movabs rY, const_offset
  add rX, rY
  jmp rX                    ; dispatch

We track GPRs symbolically as concrete values, modeling only arithmetic ops.
The context[0xc0] is the handler table base — we treat it as an unknown but
the VM entries' table is STORED in context before dispatch. Actually, Ghidra
decompile showed the dispatch computes:
  next_handler = *(code*)(VIP + table_base + key)
where table_base is loaded from context[0xc0].

The dereference (`*(code*)(...)`) is a memory read that we can resolve if
we know the table_base and can read the file bytes at that offset.

Actually a SIMPLER observation: looking at 0x1418d5148, the final `jmp rax`
jumps to a VA computed from arithmetic on constants + r12 context reads.
If we can track the symbolic value of rax, we get the target.

For a first pass: ignore the table_base indirection and just compute what
the arithmetic resolves to. If the result is a VA pointing to another monster
section handler, we walk there. If not, we stop.
"""
import re, struct, pefile, json
from pathlib import Path
from collections import Counter
import capstone

BIN = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
OUT = Path(r'C:\Users\user\Downloads\eac\extract\driver\stage11')
OUT.mkdir(parents=True, exist_ok=True)

raw = open(BIN,'rb').read()
pe = pefile.PE(BIN, fast_load=True)

IMG_BASE = pe.OPTIONAL_HEADER.ImageBase

def off_of(va):
    rva = va - IMG_BASE
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

def section_of(va):
    rva = va - IMG_BASE
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.Name.rstrip(b'\x00').decode('latin-1', errors='replace') or '<unnamed>'
    return '?'

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

MASK = (1 << 64) - 1

GPR_NAMES = ['rax','rcx','rdx','rbx','rsp','rbp','rsi','rdi',
             'r8','r9','r10','r11','r12','r13','r14','r15']

def reg_name(reg_id):
    # Map capstone register ID to our name (approximate)
    import capstone.x86 as x86
    mapping = {
        x86.X86_REG_RAX: 'rax', x86.X86_REG_RBX: 'rbx',
        x86.X86_REG_RCX: 'rcx', x86.X86_REG_RDX: 'rdx',
        x86.X86_REG_RSI: 'rsi', x86.X86_REG_RDI: 'rdi',
        x86.X86_REG_RBP: 'rbp', x86.X86_REG_RSP: 'rsp',
        x86.X86_REG_R8: 'r8',   x86.X86_REG_R9: 'r9',
        x86.X86_REG_R10: 'r10', x86.X86_REG_R11: 'r11',
        x86.X86_REG_R12: 'r12', x86.X86_REG_R13: 'r13',
        x86.X86_REG_R14: 'r14', x86.X86_REG_R15: 'r15',
    }
    return mapping.get(reg_id)

def simulate_handler(start_va, context, max_ins=200):
    """Simulate a VM handler body symbolically.
    context is a dict of known values (including r12 context contents).
    Returns: (next_handler_va, updated_context) or (None, context) if unresolved.
    """
    off = off_of(start_va)
    if off is None:
        return None, context
    code = raw[off:off+2000]
    regs = dict(context.get('regs', {}))

    for ins in md.disasm(code, start_va):
        if ins.mnemonic == 'jmp':
            # Check if target is a register
            if ins.operands[0].type == capstone.x86.X86_OP_REG:
                reg = reg_name(ins.operands[0].reg)
                if reg in regs:
                    return regs[reg] & MASK, {'regs': regs, 'last_ins': ins.address}
                return None, {'regs': regs, 'last_ins': ins.address, 'err': f'jmp {reg} unknown'}
            elif ins.operands[0].type == capstone.x86.X86_OP_IMM:
                return ins.operands[0].imm & MASK, {'regs': regs, 'last_ins': ins.address}
            else:
                return None, {'regs': regs, 'last_ins': ins.address, 'err': f'jmp indirect mem'}
        elif ins.mnemonic in ('ret', 'retq'):
            return None, {'regs': regs, 'last_ins': ins.address, 'err': 'ret'}
        elif ins.mnemonic == 'movabs' or ins.mnemonic == 'mov':
            if len(ins.operands) >= 2:
                dst = ins.operands[0]
                src = ins.operands[1]
                if dst.type == capstone.x86.X86_OP_REG and src.type == capstone.x86.X86_OP_IMM:
                    dn = reg_name(dst.reg)
                    if dn:
                        regs[dn] = src.imm & MASK
                elif dst.type == capstone.x86.X86_OP_REG and src.type == capstone.x86.X86_OP_REG:
                    dn = reg_name(dst.reg)
                    sn = reg_name(src.reg)
                    if dn and sn and sn in regs:
                        regs[dn] = regs[sn]
                    elif dn:
                        regs.pop(dn, None)
                elif dst.type == capstone.x86.X86_OP_REG and src.type == capstone.x86.X86_OP_MEM:
                    # mov reg, [base+disp]
                    dn = reg_name(dst.reg)
                    if dn:
                        base_name = reg_name(src.mem.base)
                        disp = src.mem.disp
                        if base_name == 'r12':
                            # Reading from VM context
                            # context slots: look them up
                            ctx_slot = 'ctx[' + hex(disp) + ']'
                            if ctx_slot in regs:
                                regs[dn] = regs[ctx_slot]
                            else:
                                regs.pop(dn, None)
                        else:
                            regs.pop(dn, None)
                elif dst.type == capstone.x86.X86_OP_MEM and src.type == capstone.x86.X86_OP_REG:
                    # mov [base+disp], reg
                    base_name = reg_name(dst.mem.base)
                    disp = dst.mem.disp
                    sn = reg_name(src.reg)
                    if base_name == 'r12' and sn in regs:
                        regs['ctx[' + hex(disp) + ']'] = regs[sn]
        elif ins.mnemonic in ('add', 'sub', 'xor', 'imul', 'or', 'and'):
            if len(ins.operands) >= 2:
                dst = ins.operands[0]
                src = ins.operands[1]
                if dst.type == capstone.x86.X86_OP_REG and src.type == capstone.x86.X86_OP_REG:
                    dn = reg_name(dst.reg)
                    sn = reg_name(src.reg)
                    if dn in regs and sn in regs:
                        a, b = regs[dn], regs[sn]
                        if ins.mnemonic == 'add': regs[dn] = (a + b) & MASK
                        elif ins.mnemonic == 'sub': regs[dn] = (a - b) & MASK
                        elif ins.mnemonic == 'xor': regs[dn] = a ^ b
                        elif ins.mnemonic == 'imul': regs[dn] = (a * b) & MASK
                        elif ins.mnemonic == 'or': regs[dn] = a | b
                        elif ins.mnemonic == 'and': regs[dn] = a & b
                    else:
                        if dn: regs.pop(dn, None)
                elif dst.type == capstone.x86.X86_OP_REG and src.type == capstone.x86.X86_OP_IMM:
                    dn = reg_name(dst.reg)
                    if dn in regs:
                        a = regs[dn]
                        b = src.imm & MASK
                        if ins.mnemonic == 'add': regs[dn] = (a + b) & MASK
                        elif ins.mnemonic == 'sub': regs[dn] = (a - b) & MASK
                        elif ins.mnemonic == 'xor': regs[dn] = a ^ b
                        elif ins.mnemonic == 'imul': regs[dn] = (a * b) & MASK
                        elif ins.mnemonic == 'or': regs[dn] = a | b
                        elif ins.mnemonic == 'and': regs[dn] = a & b
                    else:
                        if dn: regs.pop(dn, None)
                elif dst.type == capstone.x86.X86_OP_REG and src.type == capstone.x86.X86_OP_MEM:
                    # add reg, [base+disp]
                    dn = reg_name(dst.reg)
                    base_name = reg_name(src.mem.base)
                    disp = src.mem.disp
                    if base_name == 'r12' and dn in regs:
                        ctx_slot = 'ctx[' + hex(disp) + ']'
                        if ctx_slot in regs:
                            a = regs[dn]
                            b = regs[ctx_slot]
                            if ins.mnemonic == 'add': regs[dn] = (a + b) & MASK
                            elif ins.mnemonic == 'sub': regs[dn] = (a - b) & MASK
                            elif ins.mnemonic == 'xor': regs[dn] = a ^ b
                            elif ins.mnemonic == 'imul': regs[dn] = (a * b) & MASK
                        else:
                            regs.pop(dn, None)
                    elif dn:
                        regs.pop(dn, None)
        # else: ignore

    return None, {'regs': regs, 'last_ins': 'no_jmp_found'}

# For each of the 12 VM entries, simulate the chain
# VM entry structure:
#   LEA rsp, [rsp-0x1c0]
#   CALL 0x14038d063            (sets up context fields)
#   MOVABS rax, SEED             (load VIP seed)
#   MOV [r12], rax               (VIP = seed)
#   AND rsp, -16
#   SUB rsp, 8
#   JMP target                   (first handler)

# For symbolic sim of the entry, we init:
#   ctx[0] = VIP_SEED (from movabs)
#   ctx[0xc0] = unknown (handler_table_base — treat as symbolic UNKNOWN but equal across the function)

# For the FIRST HANDLER after entry, we need to know ctx[0xc0] value.
# BUT: we can skip ctx[0xc0] for now and just extract VIP arithmetic.
# The 'jmp rax' target will involve ctx[0xc0] + VIP + offset — can't resolve without ctx[0xc0].
#
# ALTERNATIVE: treat the handler table as: ctx[0xc0] = BASE_UNKNOWN
# Then `rax = VIP + BASE_UNKNOWN + offset_K` is `BASE_UNKNOWN + (VIP + K)`
# Then `jmp rax` jumps to that memory address — unresolvable statically.
#
# So: we can only walk ONE handler without ctx[0xc0]. To walk further, we'd need
# to resolve what ctx[0xc0] actually holds. This likely comes from FUN_14038d063
# (the context prologue) which we haven't analyzed yet.

# For now, walk ONE handler per entry and extract the dispatch formula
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

# Simulate entry — it ends with jmp rel32 (direct)
# The first handler then does the dispatch computation
results = []
for entry_va, name in entries:
    # Entry has a direct jmp at its end
    first_tgt, _ = simulate_handler(entry_va, {'regs': {}})
    results.append({'name': name, 'entry_va': hex(entry_va), 'first_handler': hex(first_tgt) if first_tgt else None})
    print(f'{name}: entry {entry_va:#x} -> first handler {hex(first_tgt) if first_tgt else "?"}')

# Now analyze each first_handler: extract its dispatch formula
print('\n=== First-handler dispatch analysis ===')
for r in results:
    fh_str = r['first_handler']
    if not fh_str: continue
    fh = int(fh_str, 16)
    # Disasm first handler
    off = off_of(fh)
    if off is None: continue
    code = raw[off:off+200]
    print(f'\n{r["name"]} first handler {fh:#x}:')
    ins_count = 0
    for ins in md.disasm(code, fh):
        print(f'  {ins.address:#x}  {ins.mnemonic} {ins.op_str}')
        ins_count += 1
        if ins_count > 15 or ins.mnemonic in ('ret',):
            break
        if ins.mnemonic == 'jmp' and 'r' in ins.op_str[:4]:
            break

(OUT / 'first_handlers.json').write_text(json.dumps(results, indent=2))
print(f'\n[+] saved to {OUT}')
