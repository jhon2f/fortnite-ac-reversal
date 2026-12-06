#!/usr/bin/env python3
"""Per-line narrative interpretation for ALL 1,341 svc.exe functions."""
import pefile, capstone, re, json

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()
def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
fn_data = json.load(open(r'C:\Users\user\Downloads\eac\extract\svc_all_functions.json'))

iat_map = {}
pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    for imp in entry.imports:
        n = imp.name.decode() if imp.name else f'Ord{imp.ordinal}'
        iat_map[imp.address] = f'{entry.dll.decode().split(".")[0].lower()}!{n}'
tramp_map = {}
for m in re.finditer(b'\xff\x25', raw):
    off = m.start()
    if off + 6 > len(raw): continue
    iat_addr = int.from_bytes(raw[off+2:off+6], 'little')
    if iat_addr in iat_map:
        for s in pe.sections:
            if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
                tramp_va = IB + s.VirtualAddress + (off - s.PointerToRawData)
                tramp_map[tramp_va] = iat_map[iat_addr]
                break

def narrate(ins):
    m = ins.mnemonic; op = ins.op_str
    if m == 'push' and 'ebp' == op: return 'FRAME SETUP — push ebp (begin function frame)'
    if m == 'mov' and op == 'ebp, esp': return 'FRAME SETUP — mov ebp, esp (establish frame pointer)'
    if m == 'push': return f'PUSH — {op} (stack arg or save)'
    if m == 'pop': return f'POP — {op}'
    if m == 'sub' and 'esp' in op: return f'RESERVE STACK — {op}'
    if m == 'add' and 'esp' in op: return f'RELEASE STACK — {op}'
    if m == 'mov':
        if 'esp' in op or 'ebp' in op: return f'STACK MOV — {op}'
        return f'DATA MOVE — {op}'
    if m == 'call':
        if op.startswith('0x'):
            tgt = int(op, 16)
            if tgt in tramp_map: return f'IAT CALL — {op} ({tramp_map[tgt]})'
            return f'INTERNAL CALL — {op}'
        if op.startswith('dword ptr [0x'):
            m2 = re.search(r'0x[0-9a-fA-F]+', op)
            if m2:
                t = int(m2.group(), 16)
                if t in iat_map: return f'IAT CALL — {op} ({iat_map[t]})'
        return f'INDIRECT CALL — {op}'
    if m == 'ret': return 'RETURN — exit function'
    if m in ('add','sub'): return f'ARITHMETIC — {op}'
    if m in ('xor','and','or','not','neg'): return f'BITWISE — {op}'
    if m in ('shl','shr','sar','rol','ror'): return f'SHIFT — {op}'
    if m in ('cmp','test'): return f'COMPARE — {op} (sets flags)'
    if m.startswith('j'): return f'BRANCH — {op}'
    if m.startswith('set'): return f'FLAG→BYTE — {op}'
    if m.startswith('cmov'): return f'COND MOVE — {op}'
    if m == 'lea': return f'ADDRESS COMPUTE — {op}'
    if m.startswith('rep'): return f'STRING OP — {op}'
    if m == 'int3': return 'DEBUG BREAK — int3'
    if m == 'nop': return 'NO-OP'
    return f'{m.upper()} — {op}'

OUT = r'C:\Users\user\Downloads\eac\SVC_ALL_1341_FUNCTIONS_LINE_BY_LINE_NARRATIVE.md'
count = 0
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f'# svc.exe — ALL 1,341 functions LINE-BY-LINE narrative interpretation\n\n')
    for info in sorted(fn_data, key=lambda x: int(x['va'], 16)):
        va = int(info['va'], 16)
        size = min(info['size'], 2000)
        off = va_to_off(va)
        if off is None: continue
        body = raw[off:off+size]
        asm = list(md.disasm(body, va))
        f.write(f'\n## `{info["va"]}` ({info["insns"]} insns, {info["size"]}B)\n\n')
        shown = 0
        for ins in asm:
            narr = narrate(ins)
            f.write(f'`{ins.address:08x}: {ins.mnemonic} {ins.op_str}`\n> {narr}\n\n')
            shown += 1
            if shown >= 500:
                if info['insns'] > 500:
                    f.write(f'... (+{info["insns"]-500} more instructions)\n')
                break
        count += 1
        if count % 200 == 0: print(f'[{count}/1341]')
print(f'-> {OUT}')
print(f'{count} functions narrated line-by-line')
