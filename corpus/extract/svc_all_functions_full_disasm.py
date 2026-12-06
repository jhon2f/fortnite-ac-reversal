#!/usr/bin/env python3
"""Line-by-line disasm of ALL 1,341 svc.exe functions."""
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
print(f'svc.exe functions: {len(fn_data)}')

# IAT trampoline map
iat_map = {}
pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    for imp in entry.imports:
        n = imp.name.decode() if imp.name else f'Ord{imp.ordinal}'
        iat_map[imp.address] = f'{entry.dll.decode()}!{n}'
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

# Write all 1341 fns, each to its own section
OUT = r'C:\Users\user\Downloads\eac\SVC_ALL_1341_FUNCTIONS_LINE_BY_LINE.md'
total_insns_dumped = 0
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# svc.exe - ALL 1,341 functions line-by-line disassembled\n\n')
    f.write(f'Byte-verified. {len(fn_data)} functions.\n\n')
    for i, info in enumerate(sorted(fn_data, key=lambda x: int(x['va'], 16))):
        va = int(info['va'], 16)
        size = info['size']
        off = va_to_off(va)
        if off is None: continue
        body = raw[off:off+size]
        f.write(f'\n## `{info["va"]}` ({info["insns"]} insns, {size} B)\n\n```asm\n')
        cnt = 0
        for ins in md.disasm(body, va):
            annot = ''
            if ins.mnemonic == 'call':
                if ins.op_str.startswith('0x'):
                    tgt = int(ins.op_str, 16)
                    if tgt in tramp_map:
                        annot = f'  ; {tramp_map[tgt]}'
                elif ins.op_str.startswith('dword ptr [0x'):
                    m2 = re.search(r'0x[0-9a-fA-F]+', ins.op_str)
                    if m2:
                        iat_tgt = int(m2.group(), 16)
                        if iat_tgt in iat_map:
                            annot = f'  ; {iat_map[iat_tgt]}'
            f.write(f'{ins.address:x}: {ins.mnemonic:10s} {ins.op_str}{annot}\n')
            cnt += 1
            total_insns_dumped += 1
            if cnt > 2000:  # safety cap per fn
                f.write(f'... (fn too long, truncated at 2000)\n')
                break
        f.write('```\n')

print(f'-> {OUT}')
print(f'Total instructions dumped: {total_insns_dumped:,}')
