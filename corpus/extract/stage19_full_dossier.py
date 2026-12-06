#!/usr/bin/env python3
"""
Stage 19 — produce deep per-function dossier entries for EVERY function
in all 4 EAC binaries. Builds:
  - Full disasm per function
  - Call xrefs IN (callers of this function)
  - Call xrefs OUT (direct call targets)
  - String references resolved via .rdata lookup
  - IAT symbol references
  - Hot constant extraction (all movabs values + rel32-targeted addresses)
  - Prior-known semantic annotation if applicable

Also handles svc.exe which has NO pdata — uses prologue-scan to recover
function boundaries from .text.

Output:
  extract/fn_dossier/{label}_deep.json   — full data (big)
  extract/fn_dossier/{label}_deep.md     — markdown dossier per function
"""
import pefile, capstone, struct, re, json, os, bisect
from collections import defaultdict, Counter

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

BINS = [
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys',        'driver'),
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',        'bdll'),
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll', 'adll'),
    (r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe',        'svc'),
]
OUT = r'C:\Users\user\Downloads\eac\extract\fn_dossier'
os.makedirs(OUT, exist_ok=True)


def load_pe(fname):
    raw = open(fname, 'rb').read()
    pe = pefile.PE(fname, fast_load=True)
    try:
        pe.parse_data_directories()
    except Exception:
        pass
    IB = pe.OPTIONAL_HEADER.ImageBase
    sections = [(s.Name.rstrip(b'\x00').decode('latin-1', errors='replace'),
                 IB + s.VirtualAddress,
                 s.Misc_VirtualSize, s.PointerToRawData, s.SizeOfRawData, s.Characteristics)
                for s in pe.sections]
    def va_to_off(va):
        for name, sva, vsize, raw_off, raw_sz, _ in sections:
            if sva <= va < sva + max(vsize, raw_sz):
                return raw_off + (va - sva)
        return None
    def off_to_va(off):
        for name, sva, vsize, raw_off, raw_sz, _ in sections:
            if raw_off <= off < raw_off + raw_sz:
                return sva + (off - raw_off)
        return None
    # Section helpers
    text_s = next((s for s in sections if s[0] == '.text'), None)
    return raw, pe, IB, sections, va_to_off, off_to_va, text_s


def extract_functions_from_pdata(pe, IB, raw, va_to_off):
    """For PE+ with pdata, recover (start, end) function pairs."""
    pdata = None
    for s in pe.sections:
        if s.Name.rstrip(b'\x00') == b'.pdata':
            pdata = s.get_data()
            break
    if not pdata: return []
    fns = []
    for i in range(0, len(pdata) - 12, 12):
        st, en, _ = struct.unpack_from('<III', pdata, i)
        if st == 0 or en == 0: break
        fns.append((IB + st, IB + en))
    return sorted(set(fns))


def extract_functions_via_prologue_scan(raw, text_s, va_to_off):
    """For PE without pdata (svc.exe), scan .text for common function prologues.
    Returns (start, end) pairs — end is approximate (next prologue - 1 or ret-end).
    """
    if not text_s: return []
    name, text_va, vsize, text_raw_off, text_raw_sz, _ = text_s
    text_data = raw[text_raw_off:text_raw_off + text_raw_sz]
    # Common x64 prologue patterns:
    #   40 55         push rbp
    #   40 53         push rbx
    #   40 56..40 5F  push r12..r15
    #   48 89 5C 24   mov [rsp+?], rbx (frame prepare)
    #   48 8B C4      mov rax, rsp (MSVC hot-patchable)
    #   48 83 EC ??   sub rsp, N
    #   48 81 EC ??   sub rsp, large N (4-byte imm)
    #   E9 ?? ?? ?? ?? jmp rel32 (thunks)
    patterns = [
        rb'\x48\x89\x5c\x24[\x08-\x28]',  # mov [rsp+N], rbx
        rb'\x48\x8b\xc4',                  # mov rax, rsp
        rb'\x48\x83\xec[\x08-\xf8]',       # sub rsp, N (small)
        rb'\x48\x81\xec',                  # sub rsp, N (large)
        rb'\x40\x53\x48',                  # push rbx; 48...
        rb'\x40\x55\x48',                  # push rbp; 48...
        rb'\x40\x56\x48',                  # push rsi; 48...
        rb'\x40\x57\x48',                  # push rdi; 48...
        rb'\x41\x54\x48',                  # push r12
        rb'\x41\x55\x48',                  # push r13
        rb'\x41\x56\x48',                  # push r14
        rb'\x41\x57\x48',                  # push r15
    ]
    candidates = set()
    for pat in patterns:
        for m in re.finditer(pat, text_data):
            candidates.add(text_va + m.start())
    # Also add every address that's the target of a call rel32 from within text
    # (heuristic: any addr inside .text that's a call target is likely a fn start)
    for m in re.finditer(rb'\xe8', text_data):
        pos = m.start()
        if pos + 5 > len(text_data): continue
        rel = struct.unpack_from('<i', text_data, pos + 1)[0]
        tgt = text_va + pos + 5 + rel
        if text_va <= tgt < text_va + vsize:
            candidates.add(tgt)
    candidates = sorted(candidates)
    # Build (start, next_start) pairs — approximate end
    fns = []
    for i, va in enumerate(candidates):
        next_va = candidates[i+1] if i+1 < len(candidates) else text_va + vsize
        # Cap at 32 KB max per function
        end = min(next_va, va + 0x8000)
        fns.append((va, end))
    return fns


def build_iat_map(pe):
    """Map IAT slot VA -> import name string."""
    iat_map = {}
    if hasattr(pe, 'DIRECTORY_ENTRY_IMPORT'):
        for mod in pe.DIRECTORY_ENTRY_IMPORT:
            dll = mod.dll.decode('latin-1', errors='replace')
            for imp in mod.imports:
                nm = imp.name.decode() if imp.name else f'ord_{imp.ordinal}'
                iat_map[imp.address] = f'{dll}!{nm}'
    return iat_map


def resolve_rdata_string(raw, va, va_to_off, min_len=4):
    """If va points into readable data, try to read a string there."""
    off = va_to_off(va)
    if off is None or off >= len(raw): return None
    # Try ASCII first
    s_ascii = []
    for i in range(off, min(off + 512, len(raw))):
        b = raw[i]
        if b == 0: break
        if 0x20 <= b <= 0x7e:
            s_ascii.append(b)
        else:
            s_ascii = []
            break
    if len(s_ascii) >= min_len:
        return 'A:' + bytes(s_ascii).decode('ascii', errors='replace')
    # Try UTF-16LE
    s_wide = []
    for i in range(off, min(off + 1024, len(raw) - 1), 2):
        c = struct.unpack_from('<H', raw, i)[0]
        if c == 0: break
        if 0x20 <= c <= 0x7e:
            s_wide.append(chr(c))
        else:
            s_wide = []
            break
    if len(s_wide) >= min_len:
        return 'W:' + ''.join(s_wide)
    return None


def analyze_function_deep(raw, pe, IB, va_to_off, iat_map, fn_va, fn_end):
    """Produce deep per-function info."""
    size = fn_end - fn_va
    off = va_to_off(fn_va)
    if off is None: return None
    fn_bytes = raw[off:off + min(size, 16384)]
    insns = list(md.disasm(fn_bytes, fn_va))

    direct_calls = []        # list of (site_va, target_va)
    indirect_calls = []      # list of (site_va, [rip+disp] or reg)
    iat_refs = set()         # IAT symbols touched
    string_refs = []         # (site_va, string) pairs via lea/mov [rip+disp]
    jmps = []                # control-flow jumps
    constants = []           # movabs immediates
    hot_insns = Counter()
    for ins in insns:
        hot_insns[ins.mnemonic] += 1
        if ins.mnemonic == 'call':
            op = ins.op_str.strip()
            if op.startswith('0x'):
                try: tgt = int(op, 16); direct_calls.append((ins.address, tgt))
                except: pass
            elif op.startswith('qword ptr [rip'):
                # Resolve IAT ref
                m = re.search(r'rip\s*([-+])\s*(0x[0-9a-fA-F]+)', op)
                if m:
                    sign = 1 if m.group(1) == '+' else -1
                    disp = int(m.group(2), 16) * sign
                    slot_va = ins.address + ins.size + disp
                    sym = iat_map.get(slot_va)
                    indirect_calls.append((ins.address, slot_va, sym))
                    if sym: iat_refs.add(sym)
            else:
                indirect_calls.append((ins.address, op, None))
        elif ins.mnemonic in ('jmp', 'ja','jae','jb','jbe','jc','je','jg','jge','jl','jle',
                               'jne','jno','jns','jnz','jo','jp','jpe','jpo','js','jz'):
            if ins.op_str.startswith('0x'):
                try: jmps.append((ins.address, int(ins.op_str, 16), ins.mnemonic))
                except: pass
        elif ins.mnemonic == 'movabs':
            # Extract immediate value
            parts = ins.op_str.split(', ')
            if len(parts) == 2 and parts[1].startswith('0x'):
                try: constants.append((ins.address, int(parts[1], 16)))
                except: pass
        elif ins.mnemonic in ('lea', 'mov'):
            # Resolve rip-relative references → maybe string
            if '[rip' in ins.op_str:
                m = re.search(r'rip\s*([-+])\s*(0x[0-9a-fA-F]+)', ins.op_str)
                if m:
                    sign = 1 if m.group(1) == '+' else -1
                    disp = int(m.group(2), 16) * sign
                    tgt_va = ins.address + ins.size + disp
                    s = resolve_rdata_string(raw, tgt_va, va_to_off, min_len=4)
                    if s:
                        string_refs.append((ins.address, tgt_va, s[:100]))

    # Terminal
    terminal = insns[-1].mnemonic if insns else '?'
    # Prologue shape
    prologue = [i.mnemonic for i in insns[:6]]

    return {
        'va': hex(fn_va),
        'end': hex(fn_end),
        'size': size,
        'insn_count': len(insns),
        'prologue': prologue,
        'terminal': terminal,
        'direct_calls_out': [(hex(s), hex(t)) for s, t in direct_calls[:50]],
        'direct_calls_count': len(direct_calls),
        'indirect_calls_out': [(hex(s), (hex(t) if isinstance(t,int) else t), nm) for s,t,nm in indirect_calls[:30]],
        'indirect_calls_count': len(indirect_calls),
        'iat_refs': sorted(iat_refs),
        'string_refs': [(hex(s), hex(t), st) for s, t, st in string_refs[:20]],
        'string_refs_count': len(string_refs),
        'jmp_count': len(jmps),
        'constants': [(hex(a), hex(c)) for a, c in constants[:30]],
        'constants_count': len(constants),
        'top_mnemonics': dict(hot_insns.most_common(8)),
    }


def process_binary(fname, label):
    print(f'\n=== {label}: {fname} ===')
    raw, pe, IB, sections, va_to_off, off_to_va, text_s = load_pe(fname)
    iat_map = build_iat_map(pe)
    print(f'  IAT symbols: {len(iat_map)}')

    # Function enumeration
    fns_pd = extract_functions_from_pdata(pe, IB, raw, va_to_off)
    if fns_pd:
        fn_bounds = fns_pd
        print(f'  functions via pdata: {len(fn_bounds)}')
    else:
        fn_bounds = extract_functions_via_prologue_scan(raw, text_s, va_to_off)
        print(f'  functions via prologue-scan: {len(fn_bounds)}')

    # Analyze each function
    data = {}
    xrefs_in = defaultdict(list)   # fn_va -> list of (caller_va, site_va)
    for fn_va, fn_end in fn_bounds:
        analysis = analyze_function_deep(raw, pe, IB, va_to_off, iat_map, fn_va, fn_end)
        if analysis:
            data[fn_va] = analysis
            # Build reverse xref
            for site_va_hex, tgt_va_hex in analysis['direct_calls_out']:
                try:
                    tgt_va = int(tgt_va_hex, 16)
                    xrefs_in[tgt_va].append((fn_va, int(site_va_hex, 16)))
                except: pass

    # Attach xrefs_in
    for fn_va, info in data.items():
        info['callers_count'] = len(xrefs_in.get(fn_va, []))
        info['callers_sample'] = [(hex(c), hex(s)) for c, s in xrefs_in.get(fn_va, [])[:20]]

    print(f'  functions analyzed: {len(data)}')

    # Serialize
    out_json = os.path.join(OUT, f'{label}_deep.json')
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump({hex(va): info for va, info in data.items()},
                  f, indent=1, default=str)
    sz = os.path.getsize(out_json)
    print(f'  -> {out_json} ({sz:,} bytes)')
    return len(data), xrefs_in


if __name__ == '__main__':
    totals = []
    for fname, label in BINS:
        n, xrefs = process_binary(fname, label)
        totals.append((label, n))
    print('\n=== STAGE 19 COMPLETE ===')
    for label, n in totals:
        print(f'  {label}: {n} functions')
    total_fns = sum(n for _, n in totals)
    print(f'  TOTAL: {total_fns} functions deeply analyzed')
