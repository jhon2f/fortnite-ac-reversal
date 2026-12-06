#!/usr/bin/env python3
"""
Analyze EAC_Network_Trace.csv from netsh trace convert.
Filter for Fortnite/EAC processes and summarize endpoints.
"""
import csv
import sys
import collections
from pathlib import Path

CSV_PATH = Path(r'C:\Users\user\Downloads\eac\traces\EAC_Network_Trace.csv')
OUT_PATH = Path(r'C:\Users\user\Downloads\eac\traces\EAC_Network_Summary.txt')

EAC_PROCS = {
    'fortniteclient-win64-shipping.exe',
    'fortnitelauncher.exe',
    'easyanticheat_eos.exe',
    'fortniteclient-win64-shipping_eac_eos.exe',
    'epicgameslauncher.exe',
    'eosoverlayrenderer-win64-shipping.exe',
}

def main():
    if not CSV_PATH.exists():
        print(f'[!] CSV not found: {CSV_PATH}')
        sys.exit(1)

    rows = 0
    eac_rows = 0
    endpoints = collections.Counter()
    conns = collections.Counter()
    procs = collections.Counter()
    first_seen = {}

    with open(CSV_PATH, 'r', encoding='utf-8', errors='ignore') as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows += 1
            proc = r.get('ProcessName', '').lower().strip()
            if proc not in EAC_PROCS:
                continue
            eac_rows += 1
            procs[proc] += 1

            src = r.get('SrcAddr', '')
            dst = r.get('DstAddr', '')
            sport = r.get('SrcPort', '')
            dport = r.get('DstPort', '')
            proto = r.get('Protocol', '')
            time = r.get('TimeOffset', '')

            key = (dst, dport, proto)
            endpoints[key] += 1
            conns[(src, sport, dst, dport, proto)] += 1
            if key not in first_seen:
                first_seen[key] = time

    with open(OUT_PATH, 'w') as f:
        f.write(f'EAC/Fortnite Network Trace Summary\n')
        f.write(f'Total rows: {rows:,}\n')
        f.write(f'EAC-related rows: {eac_rows:,}\n\n')

        f.write('Processes:\n')
        for proc, n in procs.most_common():
            f.write(f'  {proc:50} {n:>8}\n')

        f.write('\nTop endpoints (dst IP / port / proto):\n')
        for (dst, dport, proto), n in endpoints.most_common(100):
            t = first_seen.get((dst, dport, proto), '')
            f.write(f'  {dst:40} {dport:>6}/{proto:<6} {n:>8}  first={t}\n')

        f.write('\nSample unique connections (src -> dst):\n')
        for (src, sport, dst, dport, proto), n in conns.most_common(50):
            f.write(f'  {src}:{sport} -> {dst}:{dport} {proto}  ({n})\n')

    print(f'[+] Wrote summary: {OUT_PATH}')
    print(f'    EAC rows: {eac_rows:,} / {rows:,}')

if __name__ == '__main__':
    main()
