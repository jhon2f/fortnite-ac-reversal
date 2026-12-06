#!/usr/bin/env python3
"""Bulk per-function disassembly of svc.exe — identify all functions via int3 padding."""
import pefile, capstone, re, json
from collections import Counter

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()
def off_to_va(off):
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return IB + s.VirtualAddress + (off - s.PointerToRawData)
def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)

# .text section
text_sec = next(s for s in pe.sections if s.Name.rstrip(b'\x00').decode() == '.text')
text_start_va = IB + text_sec.VirtualAddress
text_end_va = text_start_va + text_sec.Misc_VirtualSize
text_off = text_sec.PointerToRawData

# Identify function boundaries via int3 padding (0xCC) runs
# Functions start right after a run of 0xCC bytes (compiler alignment)
int3_runs = []
in_run = False
run_start = 0
for i, b in enumerate(raw[text_off:text_off + text_sec.SizeOfRawData]):
    if b == 0xcc:
        if not in_run:
            in_run = True
            run_start = i
    else:
        if in_run:
            in_run = False
            if i - run_start >= 2:  # >=2 int3 bytes
                int3_runs.append((run_start, i))

print(f'Int3 runs in .text: {len(int3_runs)}')

# Function starts = (int3_run_end) within .text
fn_starts = set()
# Add entry point as function
fn_starts.add(pe.OPTIONAL_HEADER.AddressOfEntryPoint + IB)
for run_s, run_e in int3_runs:
    fn_start_off = text_off + run_e
    if fn_start_off < text_off + text_sec.SizeOfRawData:
        fn_starts.add(off_to_va(fn_start_off))

# Filter: must have proper prologue (push ebp; mov ebp, esp; OR push esi; sub esp; etc)
valid_fns = []
for va in sorted(fn_starts):
    off = va_to_off(va)
    if off is None: continue
    # Check first 2 bytes
    b2 = raw[off:off+2]
    # Common I386 prologues:
    if b2 in (b'\x55\x8b', b'\x55\x89', b'\x56\x57', b'\x8b\xff', b'\x53\x56', b'\x53\x57'):
        valid_fns.append(va)
    elif raw[off] == 0x55:  # push ebp
        valid_fns.append(va)
    elif raw[off] == 0x56:  # push esi
        valid_fns.append(va)
    elif raw[off] == 0x57:  # push edi
        valid_fns.append(va)
    elif raw[off] == 0x53:  # push ebx
        valid_fns.append(va)
    elif b2 == b'\x8b\xff':  # mov edi, edi (hotpatch)
        valid_fns.append(va)
    elif raw[off] == 0xe9:  # jmp (thunk)
        valid_fns.append(va)
    elif raw[off] == 0x83:  # sub/add esp
        valid_fns.append(va)
    elif raw[off] == 0x81:  # sub/add esp big
        valid_fns.append(va)

print(f'Valid function starts: {len(valid_fns)}')

# Now disassemble each — find its body size + mnemonic distribution + any API/string refs
fn_data = []
for va in valid_fns:
    off = va_to_off(va)
    if off is None: continue
    # Scan up to 5000 bytes or hit int3-run
    max_scan = min(5000, text_off + text_sec.SizeOfRawData - off)
    body_end = None
    for i in range(1, max_scan - 2):
        if raw[off+i] == 0xcc and raw[off+i+1] == 0xcc:
            body_end = i
            break
    if body_end is None: body_end = max_scan
    body = raw[off:off + body_end]
    if len(body) < 3: continue
    # Disasm
    asm = list(md.disasm(body, va))
    if not asm: continue
    mnems = Counter(i.mnemonic for i in asm)
    # Find ending (ret/jmp)
    last = asm[-1]
    fn_data.append({
        'va': hex(va),
        'size': body_end,
        'insns': len(asm),
        'mnems': dict(mnems.most_common(10)),
        'last_insn': f'{last.mnemonic} {last.op_str}'
    })

print(f'Disassembled {len(fn_data)} functions')
total_insns = sum(f['insns'] for f in fn_data)
print(f'Total instructions: {total_insns:,}')

OUT_JSON = r'C:\Users\user\Downloads\eac\extract\svc_all_functions.json'
with open(OUT_JSON, 'w') as f:
    json.dump(fn_data, f)

OUT = r'C:\Users\user\Downloads\eac\SVC_ALL_FUNCTIONS_DISASM.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f'# svc.exe - all functions byte-identified + disassembled\n\n')
    f.write(f'Function boundaries identified via int3-padding detection in .text section.\n\n')
    f.write(f'## Summary\n\n')
    f.write(f'- Functions detected: {len(fn_data)}\n')
    f.write(f'- Total instructions disassembled: {total_insns:,}\n')
    f.write(f'- Mean function size: {total_insns // len(fn_data) if fn_data else 0} insns\n\n')
    # Function size distribution
    sizes = sorted(f['insns'] for f in fn_data)
    if sizes:
        f.write(f'## Size distribution\n\n')
        f.write(f'- Min: {sizes[0]} insns\n- Max: {sizes[-1]} insns\n- Median: {sizes[len(sizes)//2]} insns\n\n')
    # Top 100 largest
    fn_data.sort(key=lambda x: -x['insns'])
    f.write(f'## Top 50 largest functions\n\n')
    f.write(f'| VA | Insns | Size (B) | Last insn | Top mnems |\n|---|---|---|---|---|\n')
    for info in fn_data[:50]:
        mnems = ', '.join(f'{k}:{v}' for k, v in info['mnems'].items())[:70]
        f.write(f'| `{info["va"]}` | {info["insns"]} | {info["size"]} | `{info["last_insn"][:40]}` | {mnems} |\n')
print(f'-> {OUT}')
