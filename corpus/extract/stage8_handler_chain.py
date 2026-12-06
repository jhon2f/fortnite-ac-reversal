#!/usr/bin/env python3
"""
Stage 8 — handler chain walker.
Start at each of the 12 VM entries. Walk statically through the handler chain
by finding the LEA+CALL+AND+SUB+JMP exit pattern at the end of each handler's body.
Output: chain length per function + reachability graph.
"""
import re, struct, pefile, json, sys
from pathlib import Path
from collections import defaultdict

BIN = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
OUT = Path(r'C:\Users\user\Downloads\eac\extract\driver\stage8_chains')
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

# EXIT pattern: 26 bytes total
#  488da42440feffff (8) + e8+rel32 (5) + 4883e4f04883ec08 (8) + e9+rel32 (5)
exit_prefix = bytes.fromhex('488da42440feffff')
exit_mid = bytes.fromhex('4883e4f04883ec08')

# Index all exits by their START file offset
exits_by_offset = {}
# Scan for exit patterns
import re
exit_pat = re.compile(
    re.escape(exit_prefix)
    + b'\xe8(....)'
    + re.escape(exit_mid)
    + b'\xe9(....)',
    re.DOTALL
)
for m in exit_pat.finditer(raw):
    off = m.start()
    helper_rel = struct.unpack('<i', m.group(1))[0]
    next_rel = struct.unpack('<i', m.group(2))[0]
    va_e = va_of(off)
    exit_va = va_e + 25   # offset of last JMP instruction
    next_va = va_e + 30 + next_rel  # JMP target
    exits_by_offset[off] = (va_e, exit_va, next_va)

# Build next-handler map: va_e -> next_va
next_of_handler = {}  # va_at_handler_exit_start -> next_va (the next-handler address jumped to)
for off, (va_e, exit_va, next_va) in exits_by_offset.items():
    next_of_handler[va_e] = next_va

# Given a handler ENTRY address (start of the handler body), find its EXIT to get the next handler.
# A handler body starts at the entry address and ends at an exit pattern.
# Walk forward from entry; stop when we see the exit prefix bytes.
def find_next_exit(entry_va, max_scan=0x1000):
    off = off_of(entry_va)
    if off is None:
        return None
    # Scan for exit prefix starting at this offset, bounded
    search_region = raw[off:off+max_scan]
    pos = search_region.find(exit_prefix)
    if pos < 0:
        return None
    full_off = off + pos
    # Verify it's a complete exit pattern (LEA+CALL+AND+SUB+JMP = 26 bytes)
    if full_off in exits_by_offset:
        return exits_by_offset[full_off]
    # Otherwise the LEA might be part of a nested handler — keep looking
    # Look for the next AT the same position
    return None

# 12 VM entries
entries = [
    0x140421634, 0x14043d1b8, 0x1403feec1, 0x1403f96c4,
    0x14040320f, 0x1403c58b7, 0x14048d793, 0x140420445,
    0x14049504d, 0x140499df5, 0x14044c66e, 0x14041aa62,
]

# For each entry, walk the chain
all_chains = {}
for entry in entries:
    chain = []
    visited = set()
    cur = entry
    while cur not in visited:
        visited.add(cur)
        sec = section_of(cur)
        chain.append({'handler': hex(cur), 'section': sec})
        if sec != '<unnamed>':
            # Reached .text — VM EXIT
            chain[-1]['note'] = 'VM-EXIT to .text'
            break
        result = find_next_exit(cur)
        if result is None:
            chain[-1]['note'] = 'no exit found (orphan handler?)'
            break
        exit_entry_va, exit_last_jmp_va, next_va = result
        chain[-1]['exit_at'] = hex(exit_last_jmp_va)
        cur = next_va
        if len(chain) >= 500:  # sanity cap
            chain.append({'note': 'reached 500 handler cap'})
            break
    all_chains[hex(entry)] = chain
    print(f'Entry {entry:#x}: {len(chain)} handlers, {"VM-EXIT" if chain[-1].get("section")!="<unnamed>" else "still in monster"}', flush=True)

# Write out
(OUT / 'chains.json').write_text(json.dumps(all_chains, indent=2))

# Summary
print()
print('=== Summary ===')
total_handlers = sum(len(c) for c in all_chains.values())
print(f'Total handlers across 12 entries: {total_handlers}')
# Count unique handlers
unique = set()
for c in all_chains.values():
    for h in c:
        unique.add(h['handler'])
print(f'Unique handler addresses: {len(unique)}')

# Longest chain
longest = max(all_chains.items(), key=lambda kv: len(kv[1]))
print(f'Longest chain: entry {longest[0]} with {len(longest[1])} handlers')
# Shortest
shortest = min(all_chains.items(), key=lambda kv: len(kv[1]))
print(f'Shortest chain: entry {shortest[0]} with {len(shortest[1])} handlers')

# Write summary file
with (OUT / 'chain_summary.txt').open('w') as f:
    f.write(f'=== VM entry chain summary ===\n')
    for entry, chain in all_chains.items():
        last = chain[-1]
        f.write(f'\nEntry {entry}: {len(chain)} handlers\n')
        f.write(f'  Final: {last}\n')
        f.write(f'  First 5 handlers:\n')
        for h in chain[:5]:
            f.write(f'    {h}\n')
        f.write(f'  Last 5 handlers:\n')
        for h in chain[-5:]:
            f.write(f'    {h}\n')
print(f'\n[+] results in {OUT}')
