#!/usr/bin/env python3
"""
Stage 10 — CORRECTED chain walker.

The handler/entry pattern is actually:
  LEA rsp, [rsp - 0x1c0]        48 8d a4 24 40 fe ff ff
  CALL rel32                     e8 ?? ?? ?? ??
  [optional body: MOVABS + MOV + arithmetic, any size]
  AND rsp, -16                   48 83 e4 f0
  SUB rsp, 8                     48 83 ec 08
  JMP rel32                      e9 ?? ?? ?? ??    OR indirect jmp/call

Match this with a size-bounded body between CALL and AND (0..200 bytes).
"""
import re, struct, pefile, json, bisect
from pathlib import Path
from collections import defaultdict

BIN = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
OUT = Path(r'C:\Users\user\Downloads\eac\extract\driver\stage10')
OUT.mkdir(parents=True, exist_ok=True)

raw = open(BIN,'rb').read()
pe = pefile.PE(BIN, fast_load=True)

def va_of(off):
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return pe.OPTIONAL_HEADER.ImageBase + (off - s.PointerToRawData) + s.VirtualAddress
    return None

def off_of(va):
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

def section_of(va):
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.Name.rstrip(b'\x00').decode('latin-1', errors='replace') or '<unnamed>'
    return '?'

prolog_prefix = bytes.fromhex('488da42440feffff') + b'\xe8'  # LEA + CALL opcode
stack_align = bytes.fromhex('4883e4f04883ec08')               # AND + SUB

# Find all prologs (LEA + CALL)
prologs = []  # list of (prolog_start_offset, call_target_va)
import re
prolog_pat = re.compile(re.escape(bytes.fromhex('488da42440feffff')) + b'\xe8(....)', re.DOTALL)
for m in prolog_pat.finditer(raw):
    off = m.start()
    call_rel = struct.unpack('<i', m.group(1))[0]
    va = va_of(off)
    call_tgt = va + 8 + 5 + call_rel
    prologs.append((off, va, call_tgt))

print(f'[+] prolog sites (LEA+CALL): {len(prologs)}')

# Count call targets
from collections import Counter
call_tgt_count = Counter(p[2] for p in prologs)
print(f'Unique CALL targets: {len(call_tgt_count)}')
for tgt, c in call_tgt_count.most_common(5):
    sec = section_of(tgt)
    print(f'  {tgt:#x}  (sec={sec}): called {c} times')

# For each prolog, scan forward (0 to 200 bytes) to find the AND+SUB sequence
# Then after that, the JMP rel32 or indirect jmp/call gives the NEXT handler
prolog_entries = []  # (prolog_start_va, call_target, next_handler_va, next_handler_mnem)
for off, va, call_tgt in prologs:
    # Search for stack_align starting right after the 13-byte prolog
    # i.e., at off+13 within 0..200 bytes
    search_start = off + 13
    search_end = min(off + 13 + 220, len(raw))
    chunk = raw[search_start:search_end]
    sa_pos = chunk.find(stack_align)
    if sa_pos < 0:
        continue
    # After stack_align (8 bytes), the next instruction is either JMP rel32 (e9) or indirect
    after_sa = search_start + sa_pos + 8
    next_byte = raw[after_sa] if after_sa < len(raw) else 0
    if next_byte == 0xe9:
        # JMP rel32
        jmp_rel = struct.unpack('<i', raw[after_sa+1:after_sa+5])[0]
        jmp_src_va = va_of(after_sa)
        next_va = jmp_src_va + 5 + jmp_rel
        prolog_entries.append((va, call_tgt, next_va, 'jmp_rel32'))
    elif next_byte == 0xff:
        # Indirect jmp/call via register or [reg]
        next_byte2 = raw[after_sa+1]
        # ff e0..e7 = jmp reg
        # ff 25 .. = jmp [rip+disp]
        # ff 14 24 = call [rsp]
        if 0xe0 <= next_byte2 <= 0xe7:
            prolog_entries.append((va, call_tgt, None, f'jmp_r{next_byte2 - 0xe0}'))
        elif 0x20 <= next_byte2 <= 0x27:
            prolog_entries.append((va, call_tgt, None, f'jmp_mem_r{next_byte2 - 0x20}'))
        elif next_byte2 == 0x54:
            # call qword ptr [rsp+disp8]
            prolog_entries.append((va, call_tgt, None, 'call_rsp_disp8'))
        else:
            prolog_entries.append((va, call_tgt, None, f'indirect_ff_{next_byte2:02x}'))
    elif next_byte == 0x41:
        # REX + indirect jmp r8..r15: 41 ff e0..e7
        if raw[after_sa+1] == 0xff and 0xe0 <= raw[after_sa+2] <= 0xe7:
            r = (raw[after_sa+2] - 0xe0) + 8
            prolog_entries.append((va, call_tgt, None, f'jmp_r{r}'))

print(f'\n[+] matched {len(prolog_entries)} prolog+stackalign+next entries')
# Classify next-handler mechanisms
mnems = Counter(e[3] for e in prolog_entries)
print('Next-mnemonic distribution:')
for m, c in mnems.most_common(10):
    print(f'  {m}: {c}')

# For jmp_rel32 entries, extract next_va and build the chain
jmp_edges = {e[0]: (e[2], e[3]) for e in prolog_entries if e[3] == 'jmp_rel32'}
print(f'\nDirect jmp-rel32 edges: {len(jmp_edges)}')

# Also count next-handler target sections
next_secs = Counter()
for src, (tgt, mnem) in jmp_edges.items():
    next_secs[section_of(tgt)] += 1
print(f'Direct-edge target sections:')
for s, c in next_secs.items():
    print(f'  {s}: {c}')

# Build inverse map: which handler VAs are jumped to
reached = set()
for src, (tgt, mnem) in jmp_edges.items():
    reached.add(tgt)

# Find ENTRIES (handlers that are not jumped to by any other) — these are top-level entries
all_sources = set(jmp_edges.keys())
entries_from_data = [t for t in reached if t not in all_sources and section_of(t) == '<unnamed>']
print(f'Handlers not jumped-to (likely top-level entries): {len(entries_from_data)}')
# But we already know the 12 VM entries from .text — are they in all_sources? Let's check
known_entries = [0x140421634, 0x14043d1b8, 0x1403feec1, 0x1403f96c4,
                 0x14040320f, 0x1403c58b7, 0x14048d793, 0x140420445,
                 0x14049504d, 0x140499df5, 0x14044c66e, 0x14041aa62]
in_sources = [e for e in known_entries if e in all_sources]
print(f'Known 12 VM entries in direct-edge sources: {len(in_sources)}/12')

# Walk chain from each of the 12 entries
def walk(start_va, max_len=600):
    chain = [start_va]
    visited = {start_va}
    cur = start_va
    while True:
        edge = jmp_edges.get(cur)
        if edge is None:
            return chain, 'no_edge'
        next_va, mnem = edge
        if next_va is None:
            return chain, 'indirect_' + mnem
        if next_va in visited:
            return chain, 'cycle'
        visited.add(next_va)
        chain.append(next_va)
        sec = section_of(next_va)
        if sec != '<unnamed>':
            return chain, 'vmexit_to_' + sec
        cur = next_va
        if len(chain) >= max_len:
            return chain, 'max_len'

all_chains = {}
for entry in known_entries:
    chain, term = walk(entry, max_len=800)
    all_chains[hex(entry)] = {'length': len(chain), 'termination': term,
                              'first3': [hex(v) for v in chain[:3]],
                              'last3': [hex(v) for v in chain[-3:]]}
    print(f'  entry {entry:#x}: {len(chain)} handlers, term={term}')

# Save output
with (OUT / 'chains.json').open('w') as f:
    json.dump({
        'prolog_count': len(prologs),
        'direct_jmp_edges': len(jmp_edges),
        'entries': all_chains,
    }, f, indent=2)

# Stats
lengths = [v['length'] for v in all_chains.values()]
print(f'\n=== 12-entry stats ===')
print(f'Chain lengths: min={min(lengths)} max={max(lengths)} avg={sum(lengths)/len(lengths):.1f}')
print(f'Total handlers reached: {sum(lengths)}')
# Combined unique handlers
unique = set()
for chain_info in all_chains.values():
    pass  # we only stored first/last; let me recompute

# Redo and store full chains
full_chains = {}
for entry in known_entries:
    chain, term = walk(entry, max_len=800)
    full_chains[hex(entry)] = {'length': len(chain), 'termination': term, 'chain': [hex(v) for v in chain]}
    for v in chain:
        unique.add(v)
print(f'Total unique handler VAs reached across 12 entries: {len(unique)}')

# Write full chains
with (OUT / 'full_chains.json').open('w') as f:
    json.dump(full_chains, f, indent=2)
print(f'\n[+] results in {OUT}')
