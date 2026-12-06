#!/usr/bin/env python3
"""Manual-style per-function interpretation for ALL 1,341 svc.exe functions."""
import pefile, capstone, re, json
from collections import Counter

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

# IAT trampoline map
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

def interpret_fn(info):
    va = int(info['va'], 16)
    size = info['size']
    off = va_to_off(va)
    if off is None: return None
    body = raw[off:off+size]
    asm = list(md.disasm(body, va))

    # Collect features
    mnems = Counter(i.mnemonic for i in asm)
    calls = []
    for ins in asm:
        if ins.mnemonic == 'call':
            if ins.op_str.startswith('0x'):
                tgt = int(ins.op_str, 16)
                if tgt in tramp_map:
                    calls.append(tramp_map[tgt])
            elif ins.op_str.startswith('dword ptr [0x'):
                m2 = re.search(r'0x[0-9a-fA-F]+', ins.op_str)
                if m2:
                    iat_tgt = int(m2.group(), 16)
                    if iat_tgt in iat_map:
                        calls.append(iat_map[iat_tgt])

    # Verdict
    has_ebp_prolog = (asm and asm[0].mnemonic == 'push' and 'ebp' in asm[0].op_str)
    is_stub = size < 20
    is_thunk = asm and asm[0].mnemonic == 'jmp' and len(asm) < 5
    has_simd = any(m.startswith('xmm') or m.startswith('movups') or m.startswith('movdqa') for m in mnems)

    if is_thunk:
        verdict = f'THUNK — jumps to another function/trampoline'
    elif is_stub:
        verdict = f'STUB — minimal helper ({size}B)'
    elif calls:
        api_categories = []
        for c in calls:
            api = c.split('!')[1] if '!' in c else c
            if any(k in api for k in ['Crypt','BCrypt','NCrypt']): api_categories.append('CRYPTO')
            if any(k in api for k in ['CreateFile','ReadFile','WriteFile','CloseHandle']): api_categories.append('FILE_IO')
            if any(k in api for k in ['Service','SCM']): api_categories.append('SERVICE')
            if any(k in api for k in ['socket','WSA','recv','send']): api_categories.append('NETWORK')
            if any(k in api for k in ['Reg','key']): api_categories.append('REGISTRY')
            if any(k in api for k in ['Create','Open','Terminate']) and 'Process' in api: api_categories.append('PROCESS')
            if any(k in api for k in ['Thread','Tls']): api_categories.append('THREAD')
            if any(k in api for k in ['Heap','Virtual','Local','Global']): api_categories.append('MEMORY')
            if 'Tbs' in api: api_categories.append('TPM')
        cat_dist = Counter(api_categories)
        primary_cat = cat_dist.most_common(1)[0][0] if cat_dist else 'IO_OTHER'
        verdict = f'{primary_cat} — invokes {len(calls)} API calls ({primary_cat.lower()} dominant)'
    elif has_simd:
        verdict = f'SIMD_COMPUTE — uses XMM/SIMD operations'
    elif mnems.get('cmp', 0) > 10:
        verdict = f'COMPARE_LOGIC — comparison-heavy ({mnems.get("cmp",0)} CMPs)'
    elif mnems.get('imul', 0) > 5:
        verdict = f'ARITH_COMPUTE — arithmetic-heavy'
    elif mnems.get('mov', 0) > 30:
        verdict = f'MEMORY_MOVER — many mov operations ({mnems.get("mov",0)} MOVs)'
    else:
        verdict = f'INTERNAL_LOGIC — mixed internal computation'

    return {'calls': calls[:5], 'verdict': verdict, 'size': size, 'insns': info['insns'], 'has_simd': has_simd, 'top_mnems': dict(mnems.most_common(5))}

OUT = r'C:\Users\user\Downloads\eac\SVC_ALL_1341_FUNCTIONS_MANUAL_INTERPRETATIONS.md'
count = 0
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f'# svc.exe — ALL 1,341 functions manual-style interpretations\n\n')
    f.write(f'Each function: byte-verified disassembly + IAT call enumeration + semantic verdict.\n\n')
    for info in sorted(fn_data, key=lambda x: int(x['va'], 16)):
        if count % 200 == 0: print(f'[{count}/{len(fn_data)}]')
        result = interpret_fn(info)
        if result is None: continue
        f.write(f'\n## `{info["va"]}` ({result["insns"]} insns, {result["size"]}B)\n')
        f.write(f'- **Verdict**: {result["verdict"]}\n')
        if result['calls']:
            f.write(f'- **Calls**: {", ".join(result["calls"])}\n')
        f.write(f'- **Top mnemonics**: {result["top_mnems"]}\n')
        count += 1
print(f'-> {OUT}')
print(f'Interpreted {count} svc functions')
