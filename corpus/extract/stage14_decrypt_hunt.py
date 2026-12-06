#!/usr/bin/env python3
"""
Stage 14 — attempt to find/trigger decryption of a.dll's 34 MB .data payload.
Approach:
 1. Load a.dll into Unicorn
 2. Call each of the 5 exports (a, b, c, d, e) with plausible stub args
 3. Watch memory accesses on the .data section (VA 0x180103000, size 0x2110ec0)
 4. If any pass READS encrypted data and later WRITES plaintext (PE/MZ header),
    we've located the decryption routine
 5. Capture register state at the decryption-site to extract the key
"""
import struct, pefile, json
from pathlib import Path
from collections import Counter, defaultdict
import capstone
from unicorn import *
from unicorn.x86_const import *

BIN = r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll'
OUT = Path(r'C:\Users\user\Downloads\eac\extract\adll\decrypt_hunt')
OUT.mkdir(parents=True, exist_ok=True)

raw = open(BIN,'rb').read()
pe = pefile.PE(BIN, fast_load=False)
pe.parse_data_directories()
IB = pe.OPTIONAL_HEADER.ImageBase
IMG_SIZE = pe.OPTIONAL_HEADER.SizeOfImage

print(f'[+] a.dll loaded: IB={IB:#x}, size={IMG_SIZE:#x}')

# Locate .data section (the 34 MB payload)
data_section = None
for s in pe.sections:
    nm = s.Name.rstrip(b'\x00').decode('latin-1', errors='replace')
    if nm == '.data':
        data_section = s
        break

if not data_section:
    print('[!] No .data section')
    exit(1)

PAYLOAD_VA = IB + data_section.VirtualAddress
PAYLOAD_SIZE = data_section.Misc_VirtualSize
print(f'[+] Payload: VA={PAYLOAD_VA:#x}, size={PAYLOAD_SIZE:#x} ({PAYLOAD_SIZE/1024/1024:.1f} MB)')

# Get exports
exports = []
if hasattr(pe, 'DIRECTORY_ENTRY_EXPORT'):
    for exp in pe.DIRECTORY_ENTRY_EXPORT.symbols:
        name = exp.name.decode('latin-1', errors='replace') if exp.name else f'ord_{exp.ordinal}'
        exports.append({'name': name, 'rva': exp.address, 'va': IB + exp.address})
print(f'[+] Exports: {[(e["name"], hex(e["va"])) for e in exports]}')

def pad4k(x): return (x + 0xFFF) & ~0xFFF

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

def run_export(export, max_ins=5_000_000):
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
    mu.reg_write(UC_X86_REG_RSP, STACK + 0x200_0000)

    HEAP = 0x6000_0000_0000
    mu.mem_map(HEAP, 0x100_0000)
    for i in range(0, 0x100_0000, 8):
        mu.mem_write(HEAP + i, struct.pack('<Q', HEAP + (i + 0x1000) % 0x100_0000))

    # Seed registers
    for r, off in [
        (UC_X86_REG_RCX, HEAP), (UC_X86_REG_RDX, HEAP + 0x1000),
        (UC_X86_REG_R8, HEAP + 0x2000), (UC_X86_REG_R9, HEAP + 0x3000),
    ]:
        mu.reg_write(r, off)

    stats = {
        'ins': 0,
        'data_section_reads': 0,
        'data_section_writes': 0,
        'write_mz_site': None,
        'write_sites': Counter(),
        'last_pc': 0,
        'err': None,
        'key_candidates': set(),
    }

    def code_hook(uc, address, size, user_data):
        stats['ins'] += 1
        stats['last_pc'] = address
        if stats['ins'] >= max_ins:
            uc.emu_stop()
        # Track movabs loads (possible key loads)
        if stats['ins'] < 100000:
            try:
                code = uc.mem_read(address, min(size, 15))
                for ins in md.disasm(bytes(code), address):
                    if ins.mnemonic == 'movabs':
                        for op in ins.operands:
                            if op.type == capstone.x86.X86_OP_IMM:
                                stats['key_candidates'].add(op.imm & 0xFFFFFFFFFFFFFFFF)
                    break
            except: pass

    def mem_read_hook(uc, access, address, size, value, user_data):
        if PAYLOAD_VA <= address < PAYLOAD_VA + PAYLOAD_SIZE:
            stats['data_section_reads'] += 1

    def mem_write_hook(uc, access, address, size, value, user_data):
        if PAYLOAD_VA <= address < PAYLOAD_VA + PAYLOAD_SIZE:
            stats['data_section_writes'] += 1
            stats['write_sites'][uc.reg_read(UC_X86_REG_RIP)] += 1
            # Check if we wrote MZ
            if value == 0x4D5A and stats['write_mz_site'] is None:
                stats['write_mz_site'] = uc.reg_read(UC_X86_REG_RIP)
                print(f'  [!] MZ header write detected at PC={stats["write_mz_site"]:#x}, address={address:#x}')

    def unmapped(uc, access, addr, size, value, data):
        try:
            page = addr & ~0xFFF
            if 0 < page < 0x1_0000_0000_0000_0000:
                try:
                    uc.mem_map(page, 0x1000)
                    # chain of pointers
                    chain = b''.join(struct.pack('<Q', page + i + 8) for i in range(0, 0x1000, 8))
                    uc.mem_write(page, chain)
                    return True
                except: return False
        except: return False

    mu.hook_add(UC_HOOK_CODE, code_hook)
    mu.hook_add(UC_HOOK_MEM_READ, mem_read_hook)
    mu.hook_add(UC_HOOK_MEM_WRITE, mem_write_hook)
    mu.hook_add(UC_HOOK_MEM_UNMAPPED, unmapped)

    try:
        mu.emu_start(export['va'], export['va'] + 0x100000000, timeout=120_000_000, count=max_ins)
    except UcError as e:
        stats['err'] = str(e)

    return stats

results = []
for exp in exports:
    print(f'\n[+] Running export {exp["name"]} @ {exp["va"]:#x}...')
    stats = run_export(exp, max_ins=2_000_000)
    results.append({
        'export': exp['name'],
        'va': hex(exp['va']),
        'ins_executed': stats['ins'],
        'last_pc': hex(stats['last_pc']),
        'err': stats['err'],
        'data_reads': stats['data_section_reads'],
        'data_writes': stats['data_section_writes'],
        'mz_written_at': hex(stats['write_mz_site']) if stats['write_mz_site'] else None,
        'top5_write_sites': [(hex(a), c) for a,c in stats['write_sites'].most_common(5)],
        'key_candidate_count': len(stats['key_candidates']),
        'key_candidates_hex_sample': [hex(k) for k in list(stats['key_candidates'])[:20]],
    })
    print(f'    ins={stats["ins"]}, reads to .data={stats["data_section_reads"]}, writes={stats["data_section_writes"]}, MZ_written={stats["write_mz_site"]}, err={stats["err"]}')

(OUT / 'decrypt_hunt.json').write_text(json.dumps(results, indent=2))
print(f'\n[+] Results saved to {OUT}/decrypt_hunt.json')
