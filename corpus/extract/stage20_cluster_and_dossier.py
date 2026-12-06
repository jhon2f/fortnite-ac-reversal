#!/usr/bin/env python3
"""
Stage 20 — cluster the 11,915 analyzed functions by behavioral signature,
produce a cluster-level markdown dossier per binary, AND a full per-function
index CSV for drill-down.

Clustering signature = tuple of:
  (size_bucket, prologue_shape_hash, mnemonic_profile, call_pattern)

Output:
  extract/fn_dossier/{label}_clusters.md  — human-readable cluster dossier
  extract/fn_dossier/{label}_index.csv    — every function as a CSV row
  extract/fn_dossier/ALL_CLUSTERS.md      — cross-binary summary
"""
import json, os, csv
from collections import defaultdict, Counter
import hashlib

DIR = r'C:\Users\user\Downloads\eac\extract\fn_dossier'
BINS = ['driver', 'bdll', 'adll', 'svc']

def sig_key(info):
    # Build a compact behavioral key
    prologue = tuple(info.get('prologue', [])[:4])
    # Normalize call pattern into buckets
    dc = info.get('direct_calls_count', 0)
    ic = info.get('indirect_calls_count', 0)
    dc_bucket = 0 if dc == 0 else (1 if dc <= 2 else (2 if dc <= 8 else 3))
    ic_bucket = 0 if ic == 0 else (1 if ic <= 2 else 2)
    size_b = info.get('size_bucket', '?')
    if not size_b:
        sz = info.get('size', 0)
        size_b = 'tiny' if sz < 32 else 'small' if sz < 256 else 'medium' if sz < 1024 else 'large' if sz < 4096 else 'huge'
    # Top 3 mnemonics (excluding mov/ret/etc. common ones) to spot specializations
    tops = sorted(info.get('top_mnemonics', {}).items(), key=lambda x: -x[1])
    top_set = tuple(sorted([m for m, _ in tops[:3] if m not in ('mov','ret','nop')]))
    term = info.get('terminal', '?')
    return (size_b, prologue, top_set, dc_bucket, ic_bucket, term)


def build_binary_dossier(label):
    path = os.path.join(DIR, f'{label}_deep.json')
    if not os.path.exists(path):
        print(f'[!] no {label}_deep.json'); return None
    raw = open(path, 'r', encoding='utf-8', errors='replace').read()
    data = json.loads(raw)
    n = len(data)
    print(f'[+] {label}: {n} functions')

    # Cluster
    clusters = defaultdict(list)
    for va, info in data.items():
        key = sig_key(info)
        clusters[key].append((va, info))
    clusters_sorted = sorted(clusters.items(), key=lambda kv: -len(kv[1]))
    print(f'[+] {label}: {len(clusters_sorted)} distinct clusters')

    # Produce markdown
    md_out = os.path.join(DIR, f'{label}_clusters.md')
    with open(md_out, 'w', encoding='utf-8') as f:
        f.write(f'# {label} — function cluster dossier\n\n')
        f.write(f'**{n} functions analyzed, grouped into {len(clusters_sorted)} behavioral clusters.**\n\n')
        f.write(f'Clustering key = (size bucket, first-4-mnemonic prologue, top-3 non-trivial mnemonics, call-pattern bucket, terminal).\n\n')
        f.write('---\n\n')

        cumul = 0
        for cid, (key, members) in enumerate(clusters_sorted):
            sb, prologue, tops, dcb, icb, term = key
            # Representative = largest in cluster
            members.sort(key=lambda kv: -kv[1].get('size', 0))
            rep_va, rep_info = members[0]
            cumul += len(members)
            pct = 100.0 * len(members) / n
            cumul_pct = 100.0 * cumul / n

            f.write(f'## Cluster #{cid+1}: {len(members)} functions ({pct:.2f}%, cumul {cumul_pct:.2f}%)\n\n')
            f.write(f'- **Size bucket**: {sb}\n')
            f.write(f'- **Prologue**: `{" -> ".join(prologue) if prologue else "(none)"}`\n')
            f.write(f'- **Top mnemonics**: `{", ".join(tops) if tops else "(none)"}`\n')
            f.write(f'- **Call pattern**: direct={["0","1-2","3-8","9+"][dcb]}, indirect={["0","1-2","3+"][icb]}\n')
            f.write(f'- **Terminal**: `{term}`\n\n')

            f.write(f'### Representative function: `{rep_va}` ({rep_info.get("size", 0)} B)\n\n')
            f.write(f'- End VA: `{rep_info.get("end", "?")}`\n')
            f.write(f'- Instructions: {rep_info.get("insn_count", 0)}\n')
            f.write(f'- Top mnemonics: `{rep_info.get("top_mnemonics", {})}`\n')
            f.write(f'- Direct calls: {rep_info.get("direct_calls_count", 0)}\n')
            f.write(f'- Indirect calls: {rep_info.get("indirect_calls_count", 0)}\n')
            f.write(f'- IAT refs: {rep_info.get("iat_refs", [])}\n')
            if rep_info.get('string_refs'):
                f.write(f'- String refs ({rep_info.get("string_refs_count", 0)}):\n')
                for s_site, s_tgt, s_text in rep_info['string_refs'][:8]:
                    f.write(f'  - `{s_site}` -> `{s_tgt}`: `{s_text}`\n')
            if rep_info.get('constants'):
                hot_consts = [c for s,c in rep_info['constants'] if not c.startswith('0x0')]
                if hot_consts[:5]:
                    f.write(f'- Hot constants: `{", ".join(hot_consts[:5])}`\n')
            f.write(f'- Callers: {rep_info.get("callers_count", 0)}\n')

            # Semantic inference
            sem_hints = []
            if rep_info.get('iat_refs'): sem_hints.append(f"uses {len(rep_info['iat_refs'])} IAT imports")
            if 'syscall' in rep_info.get('top_mnemonics', {}): sem_hints.append("direct syscalls")
            if rep_info.get('insn_count', 0) < 10: sem_hints.append("very short - likely stub/thunk")
            if rep_info.get('direct_calls_count', 0) > 20: sem_hints.append("orchestrator")
            if rep_info.get('size', 0) > 4096: sem_hints.append("huge - probably state machine or large dispatcher")
            if sem_hints:
                f.write(f'- **Inferred role**: {"; ".join(sem_hints)}\n')

            f.write(f'\n### All {len(members)} VAs in cluster:\n\n')
            # Show first 20 VAs on one line, elide the rest
            va_list = [va for va, _ in members[:60]]
            f.write('`' + ', '.join(va_list) + '`')
            if len(members) > 60:
                f.write(f' ... **+{len(members)-60} more**')
            f.write('\n\n---\n\n')

    print(f'  -> {md_out}  ({os.path.getsize(md_out):,} bytes)')

    # Produce index CSV: every function as a row
    csv_out = os.path.join(DIR, f'{label}_index.csv')
    with open(csv_out, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['va','end','size','insn_count','prologue','terminal','direct_calls','indirect_calls','iat_refs_count','string_refs_count','callers_count','top_mnemonics'])
        for va, info in sorted(data.items(), key=lambda kv: int(kv[0], 16)):
            w.writerow([
                va, info.get('end',''), info.get('size',0), info.get('insn_count',0),
                '|'.join(info.get('prologue',[])[:5]),
                info.get('terminal',''),
                info.get('direct_calls_count',0),
                info.get('indirect_calls_count',0),
                len(info.get('iat_refs',[])),
                info.get('string_refs_count', 0),
                info.get('callers_count', 0),
                '|'.join(f'{k}={v}' for k,v in list(info.get('top_mnemonics',{}).items())[:4]),
            ])
    print(f'  -> {csv_out}  ({os.path.getsize(csv_out):,} bytes)')
    return label, len(data), len(clusters_sorted)


# Build per-binary dossiers
results = []
for lbl in BINS:
    r = build_binary_dossier(lbl)
    if r: results.append(r)

# Build cross-binary summary
master_md = os.path.join(DIR, 'ALL_CLUSTERS.md')
with open(master_md, 'w', encoding='utf-8') as f:
    f.write('# EAC — all-binary function cluster index\n\n')
    f.write('Per-binary cluster dossiers + CSV index for every function.\n\n')
    total_fn = 0
    total_cl = 0
    for label, n, c in results:
        f.write(f'## {label}\n\n')
        f.write(f'- Functions: {n}\n')
        f.write(f'- Clusters: {c}\n')
        f.write(f'- Dossier: `extract/fn_dossier/{label}_clusters.md`\n')
        f.write(f'- CSV: `extract/fn_dossier/{label}_index.csv`\n\n')
        total_fn += n
        total_cl += c
    f.write(f'## Totals\n\n')
    f.write(f'- **{total_fn} functions** analyzed across 4 binaries\n')
    f.write(f'- **{total_cl} distinct behavioral clusters**\n')
print(f'\n[+] Master index -> {master_md}')
