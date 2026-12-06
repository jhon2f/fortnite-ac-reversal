#!/usr/bin/env python3
"""
Stage 9 — robust chain walker. Use the handler-exit edge map directly.
From each exit site, we know the next-handler address. Walk forward across
the 1,850 monster-to-monster edges to discover all distinct handler chains.
"""
import re, struct, pefile, json
from collections import defaultdict
from pathlib import Path

BIN = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
OUT = Path(r'C:\Users\user\Downloads\eac\extract\driver\stage9')
OUT.mkdir(parents=True, exist_ok=True)

raw = open(BIN,'rb').read()
pe = pefile.PE(BIN, fast_load=True)

def va_of(off):
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return pe.OPTIONAL_HEADER.ImageBase + (off - s.PointerToRawData) + s.VirtualAddress
    return None

def section_of(va):
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return s.Name.rstrip(b'\x00').decode('latin-1', errors='replace') or '<unnamed>'
    return '?'

exit_prefix = bytes.fromhex('488da42440feffff')
exit_mid = bytes.fromhex('4883e4f04883ec08')

# Index: for each handler body (where exit pattern starts), get next_va
# Also build: next_va -> set of previous exit VAs
exits_by_start = {}   # exit_pattern_start_va -> next_va
exit_pat = re.compile(
    re.escape(exit_prefix)
    + b'\xe8(....)'
    + re.escape(exit_mid)
    + b'\xe9(....)',
    re.DOTALL
)
for m in exit_pat.finditer(raw):
    off = m.start()
    va_e = va_of(off)
    next_rel = struct.unpack('<i', m.group(2))[0]
    next_va = va_e + 30 + next_rel
    exits_by_start[va_e] = next_va

print(f'[+] indexed {len(exits_by_start)} handler-exit patterns')

# For each exit pattern, we know its START address (where LEA begins).
# But the HANDLER BODY starts somewhere BEFORE the exit pattern.
# Previous handler's next_va should point to current handler's body start — NOT to the exit pattern start.
# So the "handler ENTRY address" for most handlers is the next_va from the previous exit.
# To walk a chain, start at any handler-exit LEA address, find its next_va, then search for the NEXT exit pattern
# that's close to (or following) that next_va.

# Build mapping: handler_body_start -> handler_body_exit_start
# We don't know body starts exactly, but we know exits.
# Chain walking: given a next_va, find the NEAREST exit pattern AFTER it.

exit_starts_sorted = sorted(exits_by_start.keys())
import bisect

def next_exit_after(va):
    i = bisect.bisect_left(exit_starts_sorted, va)
    if i >= len(exit_starts_sorted):
        return None
    candidate = exit_starts_sorted[i]
    # The candidate must be "close" to va (same handler body = within ~0x400 bytes typically)
    if candidate - va > 0x400:
        return None  # too far — handler body not contiguous
    return candidate

# Walk chains starting from each exit's target
chains_seen = {}  # chain start -> list of handlers
chain_terminations = defaultdict(int)

def walk_chain(start_va, max_len=1000):
    chain = []
    cur = start_va
    visited = set()
    while cur not in visited:
        visited.add(cur)
        sec = section_of(cur)
        chain.append((cur, sec))
        if sec != '<unnamed>':
            return chain, 'vmexit_to_' + sec
        exit_va = next_exit_after(cur)
        if exit_va is None:
            return chain, 'no_nearby_exit'
        if exit_va not in exits_by_start:
            return chain, 'exit_not_indexed'
        cur = exits_by_start[exit_va]
        if len(chain) >= max_len:
            return chain, 'max_len'
    return chain, 'cycle'

# Walk from every known next_va to discover the full set of chains
# First, get the set of all next_vas that are inside monster
monster_next_vas = [n for n in exits_by_start.values() if section_of(n) == '<unnamed>']
text_exits = [e for e, n in exits_by_start.items() if section_of(n) == '.text']
print(f'Monster-targeting edges: {len(monster_next_vas)}')
print(f'Text-targeting (VM-EXIT) edges: {len(text_exits)}')

# Walk from the 12 VM entries ALL exits (via nearest-exit-after)
entries = [
    0x140421634, 0x14043d1b8, 0x1403feec1, 0x1403f96c4,
    0x14040320f, 0x1403c58b7, 0x14048d793, 0x140420445,
    0x14049504d, 0x140499df5, 0x14044c66e, 0x14041aa62,
]

all_chains = {}
for entry in entries:
    chain, term = walk_chain(entry, max_len=600)
    all_chains[hex(entry)] = {'length': len(chain), 'termination': term, 'first5': [hex(v) for v,s in chain[:5]], 'last5': [(hex(v), s) for v,s in chain[-5:]]}
    print(f'Entry {entry:#x}: {len(chain)} handlers, term={term}')

# Also: walk from the TARGETS of each VM entry (what each JMP actually jumps TO in monster)
# But we already have those 12 entries' handler counts

# Walk from a sample of other handlers to see if chains converge or diverge
import random
random.seed(42)
sample_starts = random.sample(monster_next_vas, min(30, len(monster_next_vas)))

sample_chains = []
for start in sample_starts:
    chain, term = walk_chain(start, max_len=300)
    sample_chains.append({'start': hex(start), 'length': len(chain), 'termination': term, 'first3': [hex(v) for v,s in chain[:3]], 'last_va': hex(chain[-1][0]), 'last_sec': chain[-1][1]})

# Summarize
print(f'\n=== 30-sample chain statistics ===')
lengths = [c['length'] for c in sample_chains]
print(f'Chain lengths: min={min(lengths)} max={max(lengths)} avg={sum(lengths)/len(lengths):.1f}')
term_counts = defaultdict(int)
for c in sample_chains:
    term_counts[c['termination']] += 1
for t, c in term_counts.items():
    print(f'  {t}: {c}')

with (OUT / 'entry_chains.json').open('w') as f:
    json.dump({'entries': all_chains, 'sample': sample_chains}, f, indent=2)

print(f'\n[+] saved to {OUT}/entry_chains.json')
