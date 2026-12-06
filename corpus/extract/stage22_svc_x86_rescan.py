#!/usr/bin/env python3
"""
Stage 22 — CRITICAL CORRECTION — svc.exe is 32-bit (I386)

Prior analysis treated svc.exe as x86-64 (CS_MODE_64). The PE header
shows Machine=0x14c (IMAGE_FILE_MACHINE_I386). This invalidates:
  - stage19 deep dossier for svc
  - stage20 clustering for svc (partially; size/call counts still valid)
  - stage21 syscall scan (0F 05 isn't valid in 32-bit; uses int 2E)
  - String refs (32-bit uses absolute `mov eax, 0xADDR`, not `lea [rip+disp]`)

This stage redoes svc.exe with CS_MODE_32 + 32-bit prologue signatures.
"""
import pefile, capstone, re, struct, json, os
from collections import defaultdict, Counter

md32 = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md32.detail = True

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
raw = open(P, 'rb').read()
pe = pefile.PE(P, fast_load=True)
pe.parse_data_directories()
IB = pe.OPTIONAL_HEADER.ImageBase
print(f'svc.exe ImageBase={IB:#x}, Machine={pe.FILE_HEADER.Machine:#x} (I386)')

text = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.text')
rdata = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.rdata')
text_data = raw[text.PointerToRawData:text.PointerToRawData + text.SizeOfRawData]
text_va = IB + text.VirtualAddress

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

def resolve_str(va, min_len=4):
    off = va_to_off(va)
    if off is None or off >= len(raw): return None
    s_a = []
    for i in range(off, min(off + 512, len(raw))):
        b = raw[i]
        if b == 0: break
        if 0x20 <= b <= 0x7e:
            s_a.append(b)
        else:
            s_a = []
            break
    if len(s_a) >= min_len:
        return 'A:' + bytes(s_a).decode('ascii', errors='replace')
    s_w = []
    for i in range(off, min(off + 1024, len(raw) - 1), 2):
        c = struct.unpack_from('<H', raw, i)[0]
        if c == 0: break
        if 0x20 <= c <= 0x7e:
            s_w.append(chr(c))
        else:
            s_w = []
            break
    if len(s_w) >= min_len:
        return 'W:' + ''.join(s_w)
    return None

# IAT
iat_map = {}
if hasattr(pe, 'DIRECTORY_ENTRY_IMPORT'):
    for mod in pe.DIRECTORY_ENTRY_IMPORT:
        for imp in mod.imports:
            nm = imp.name.decode() if imp.name else f'ord_{imp.ordinal}'
            iat_map[imp.address] = f'{mod.dll.decode("latin-1")}!{nm}'
print(f'IAT slots: {len(iat_map)}')

# Prologue scan — 32-bit standard patterns
PROLOGUES = [
    rb'\x55\x8b\xec',          # push ebp; mov ebp, esp (classic)
    rb'\x55\x89\xe5',           # push ebp; mov ebp, esp (gcc)
    rb'\x53\x56\x57',           # push ebx; push esi; push edi
    rb'\x56\x57',               # push esi; push edi
    rb'\x83\xec',               # sub esp, imm8
    rb'\x81\xec',               # sub esp, imm32
    rb'\x8b\xff\x55\x8b\xec',   # mov edi, edi; push ebp; mov ebp, esp (hotpatchable MSVC)
]
candidates = set()
for pat in PROLOGUES:
    for m in re.finditer(pat, text_data):
        candidates.add(text_va + m.start())
# Call targets (E8 rel32)
for m in re.finditer(rb'\xe8', text_data):
    pos = m.start()
    if pos + 5 > len(text_data): continue
    rel = struct.unpack_from('<i', text_data, pos + 1)[0]
    tgt = text_va + pos + 5 + rel
    if text_va <= tgt < text_va + text.Misc_VirtualSize:
        candidates.add(tgt)
candidates = sorted(candidates)
# Build (start, next_start) pairs — approx end
fns = []
for i, va in enumerate(candidates):
    next_va = candidates[i+1] if i+1 < len(candidates) else text_va + text.Misc_VirtualSize
    fns.append((va, min(next_va, va + 0x8000)))
print(f'[+] {len(fns)} candidate fns via prologue-scan (32-bit)')

# Deep analysis per function
data = {}
xrefs_in = defaultdict(list)
for fn_va, fn_end in fns:
    size = fn_end - fn_va
    off = va_to_off(fn_va)
    if off is None: continue
    fn_bytes = raw[off:off + min(size, 4096)]
    try:
        insns = list(md32.disasm(fn_bytes, fn_va))
    except: continue
    if len(insns) < 2: continue

    direct_calls = []
    indirect_calls = []
    iat_refs = set()
    string_refs = []
    constants = []
    hot = Counter()
    for ins in insns:
        hot[ins.mnemonic] += 1
        if ins.mnemonic == 'call':
            op = ins.op_str.strip()
            if op.startswith('0x'):
                try: direct_calls.append((ins.address, int(op, 16)))
                except: pass
            elif op.startswith('dword ptr ['):
                # Look for `call dword ptr [IMM_ADDR]` — IAT call
                m = re.search(r'\[\s*(0x[0-9a-fA-F]+)\s*\]', op)
                if m:
                    iat_va = int(m.group(1), 16)
                    sym = iat_map.get(iat_va, None)
                    indirect_calls.append((ins.address, iat_va, sym))
                    if sym: iat_refs.add(sym)
        elif ins.mnemonic in ('mov','push','lea'):
            # 32-bit string refs: look for operand containing a plain 0x4b????? style abs addr
            m = re.search(r'0x([0-9a-fA-F]+)', ins.op_str)
            if m:
                try:
                    v = int('0x' + m.group(1), 16)
                    if 0x4b0000 <= v < 0x4d2000:  # .rdata range
                        s = resolve_str(v)
                        if s and (ins.address, v, s[:80]) not in string_refs:
                            string_refs.append((ins.address, v, s[:80]))
                except: pass
        elif ins.mnemonic == 'push' and ins.op_str.startswith('0x'):
            try:
                v = int(ins.op_str, 16)
                if 0x4b0000 <= v < 0x4d2000:
                    s = resolve_str(v)
                    if s: string_refs.append((ins.address, v, s[:80]))
            except: pass

    data[fn_va] = {
        'va': hex(fn_va),
        'end': hex(fn_end),
        'size': size,
        'insn_count': len(insns),
        'prologue': [i.mnemonic for i in insns[:5]],
        'terminal': insns[-1].mnemonic if insns else '?',
        'direct_calls_count': len(direct_calls),
        'direct_calls_out': [(hex(s), hex(t)) for s,t in direct_calls[:40]],
        'indirect_calls_count': len(indirect_calls),
        'iat_refs': sorted(iat_refs),
        'string_refs': [(hex(s), hex(t), st) for s,t,st in string_refs[:20]],
        'string_refs_count': len(string_refs),
        'top_mnemonics': dict(hot.most_common(8)),
    }
    for site_h, tgt_h in data[fn_va]['direct_calls_out']:
        try: xrefs_in[int(tgt_h, 16)].append((fn_va, int(site_h, 16)))
        except: pass

for fn_va, info in data.items():
    info['callers_count'] = len(xrefs_in.get(fn_va, []))

# Save
OUT = r'C:\Users\user\Downloads\eac\extract\fn_dossier\svc_deep_x86.json'
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump({hex(va): info for va, info in data.items()}, f, indent=1)
print(f'[+] svc x86 deep -> {OUT} ({os.path.getsize(OUT):,} bytes), {len(data)} fns')

# String cross-ref
by_str = defaultdict(list)
for va, info in data.items():
    for s_site, s_tgt, s_text in info.get('string_refs', []):
        by_str[s_text].append((hex(va), s_site))

out2 = r'C:\Users\user\Downloads\eac\extract\fn_dossier\strings_xref\svc_strings_x86.md'
with open(out2, 'w', encoding='utf-8') as f:
    f.write(f'# svc.exe (I386) — strings cross-reference\n\n')
    f.write(f'{len(by_str)} unique strings across {len(data)} 32-bit fns.\n\n---\n\n')
    for s, refs in sorted(by_str.items(), key=lambda kv: -len(kv[1]))[:500]:
        f.write(f'## `{s[:100]}` ({len(refs)} refs)\n')
        for fn, site in refs[:8]:
            f.write(f'- fn `{fn}` site `0x{site:x}`\n')
        f.write('\n')
print(f'[+] svc strings -> {out2}  ({os.path.getsize(out2):,} bytes)')
print(f'[+] {len(by_str)} unique strings found')
