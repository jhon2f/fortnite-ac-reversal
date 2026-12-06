#!/usr/bin/env python3
"""
Stage 21 — resolve b.dll's 106 obfuscated syscall sites.

Observed pattern (common): each site has a preceding XOR chain:
   xor eax, ecx              ; mix runtime value
   xor eax, 0x<CONST>        ; final XOR with per-site constant
   mov r10, rcx or 0xffff... ; marker + arg
   mov edx, ???              ; arg
   syscall

The syscall ID is `runtime_value XOR CONST`. If we can determine the
runtime value (constant propagate), we get the ID.

Strategy: emulate each site's 16-byte prologue via Unicorn with a
small controlled initial register state. The syscall instruction
raises UC_HOOK_INSN_SYSCALL; we capture rax at that point = syscall ID.

Also: catalog every XOR constant. The set of constants IS valuable
even without dynamic resolution — it's a fingerprint of EAC's syscall
obfuscation scheme.
"""
import pefile, capstone, re, struct, json, os
from unicorn import *
from unicorn.x86_const import *

B = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll'
raw = open(B, 'rb').read()
pe = pefile.PE(B, fast_load=True)
IB = pe.OPTIONAL_HEADER.ImageBase
text = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.text')
text_data = text.get_data()
text_va = IB + text.VirtualAddress

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)

# Find every syscall
syscall_sites = [m.start() for m in re.finditer(rb'\x0f\x05', text_data)]
print(f'[+] {len(syscall_sites)} syscall sites')

# For each site, disassemble 32 bytes PRECEDING + the syscall itself,
# and catalog the XOR constants used.
sites_info = []
for off in syscall_sites:
    pre_off = max(0, off - 32)
    va_start = text_va + pre_off
    pre_bytes = text_data[pre_off:off + 2]
    insns = list(md.disasm(pre_bytes, va_start))
    # Collect the XOR constants used
    xor_consts = []
    xor_mnems = []
    movs = []
    for ins in insns:
        if ins.mnemonic == 'xor':
            ops = ins.op_str.split(',')
            if len(ops) == 2 and ops[1].strip().startswith('0x'):
                try:
                    c = int(ops[1].strip(), 16)
                    xor_consts.append(c)
                except: pass
            xor_mnems.append(f'{ins.mnemonic} {ins.op_str}')
        if ins.mnemonic == 'mov':
            movs.append(f'{ins.mnemonic} {ins.op_str}')
    sites_info.append({
        'va': hex(text_va + off),
        'preceding_xor_constants': [hex(c) for c in xor_consts],
        'preceding_xor_insns': xor_mnems[-4:],  # last 4 xors
        'preceding_mov_insns': movs[-5:],
        'has_std_syscall_prologue': any('r10' in m for m in movs),
    })

# Count unique XOR constants
all_consts = []
for s in sites_info:
    for c in s['preceding_xor_constants']:
        all_consts.append(c)
from collections import Counter
c_counts = Counter(all_consts)
print(f'\n[+] {len(set(all_consts))} unique XOR constants, {len(all_consts)} total usages')
print('[+] Top 20 XOR constants:')
for c, n in c_counts.most_common(20):
    print(f'  {c}: used {n} times')

# How many sites have the std r10/syscall prologue (vs. being embedded in larger code)
std = sum(1 for s in sites_info if s['has_std_syscall_prologue'])
print(f'\n[+] Sites with "mov r10, ...; syscall" std prologue: {std}/{len(sites_info)}')

# Now try to EMULATE each site to resolve the syscall ID.
# Strategy: load the preceding 64 bytes into Unicorn, start at the beginning,
# step until we hit syscall, read rax = syscall id.
# Seed every register to 0 initially; if the site depends on earlier state
# (ebp, [rsp+N], ecx) we'll get a wrong ID but at least it'll resolve.
#
# Unicorn needs full image loaded + a stack page. Minimal setup:

PAGE = 0x1000
def pad(x): return (x + 0xFFF) & ~0xFFF

mu = Uc(UC_ARCH_X86, UC_MODE_64)
img_size = pad(pe.OPTIONAL_HEADER.SizeOfImage)
mu.mem_map(IB, img_size)
# Map sections
for s in pe.sections:
    va = IB + s.VirtualAddress
    data = s.get_data()
    if data:
        try:
            mu.mem_write(va, data[:max(s.Misc_VirtualSize, 0)])
        except: pass

# Stack
STACK = 0x7FFE_0000_0000
mu.mem_map(STACK, 0x100000)

resolved = []
SYSCALL_RESOLVED = {}

def emu_syscall_hook(uc, user_data):
    rax = uc.reg_read(UC_X86_REG_RAX)
    SYSCALL_RESOLVED['rax'] = rax
    uc.emu_stop()

mu.hook_add(UC_HOOK_INSN, emu_syscall_hook, None, 1, 0, UC_X86_INS_SYSCALL)

def mem_unmapped(uc, access, addr, size, value, data):
    try:
        page = addr & ~0xFFF
        uc.mem_map(page, 0x1000)
        return True
    except: return False
mu.hook_add(UC_HOOK_MEM_UNMAPPED, mem_unmapped)

# Also: when the preceding code accesses arbitrary memory (uninitialized ebp/[rsp]),
# just return a known value so the XOR chain produces a stable result.

for i, s in enumerate(sites_info):
    va = int(s['va'], 16)
    # Find start: scan backward until we hit a clean prologue or go back 48 bytes
    start_va = va - 48
    try:
        # Reset registers
        for r in [UC_X86_REG_RAX, UC_X86_REG_RBX, UC_X86_REG_RCX, UC_X86_REG_RDX,
                  UC_X86_REG_RSI, UC_X86_REG_RDI, UC_X86_REG_RBP, UC_X86_REG_R8,
                  UC_X86_REG_R9, UC_X86_REG_R10, UC_X86_REG_R11, UC_X86_REG_R12,
                  UC_X86_REG_R13, UC_X86_REG_R14, UC_X86_REG_R15]:
            mu.reg_write(r, 0)
        mu.reg_write(UC_X86_REG_RSP, STACK + 0x80000)
        SYSCALL_RESOLVED['rax'] = None
        mu.emu_start(start_va, va + 2, timeout=1_000_000, count=100)
        if SYSCALL_RESOLVED['rax'] is not None:
            resolved.append({'va': s['va'], 'resolved_syscall_id': hex(SYSCALL_RESOLVED['rax'] & 0xFFFFFFFF),
                             'resolved_rax_full': hex(SYSCALL_RESOLVED['rax'])})
    except UcError as e:
        pass
    except Exception as e:
        pass

print(f'\n[+] Successfully emulated {len(resolved)}/{len(sites_info)} syscall sites')
# Count unique resolved IDs
ids = Counter(r['resolved_syscall_id'] for r in resolved)
print(f'[+] Unique resolved IDs (first 30): {list(ids.most_common(30))}')

# Save everything
OUT = r'C:\Users\user\Downloads\eac\extract\bdll_syscalls_resolved.json'
json.dump({'sites_info': sites_info, 'resolved': resolved,
           'xor_constants_counts': [(c, n) for c, n in c_counts.most_common()]},
          open(OUT,'w'), indent=2)
print(f'[+] -> {OUT}')
