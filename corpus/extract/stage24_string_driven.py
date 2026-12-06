#!/usr/bin/env python3
"""Stage 24 — enumerate functions that reference specific keyword-tagged strings."""
import json, os
from collections import defaultdict

DEEP_DIR = r'C:\Users\user\Downloads\eac\extract\fn_dossier'
OUT = r'C:\Users\user\Downloads\eac\STRING_DRIVEN_FNS.md'

KEYWORDS = {
    'blacklist': ['Cheat Engine', 'Xenos', 'HideToolz', 'WinDbg', 'LiveKD',
                  'PCHunter64', 'PowerTool', 'WIN64AST', 'BlEM', 'CAIs', 'CPU-Z',
                  'WinIO', 'RWDrv', 'WinPmem', 'WinDivert', 'Moonlight',
                  'BattlEye', 'ACE-BASE', 'EchoAC', 'mhyprot', 'MyhProt',
                  'RTCore', 'GDRV', 'DBUTIL', 'ATSZIO', 'AsIO', 'EneIo',
                  'AMDRyzenMaster', 'cpuz141', 'cpuz149', 'GLCKIO2', 'WinRing0',
                  'rzpnk', 'iqvw64e', 'TermDD', 'NalDrv'],
    'error_enum': ['error_'],
    'global_obj': [chr(0x47)+'lobal' + chr(0x5c)],  # 'Global\\' without backslash in literal
    'regkey': ['SYSTEM' + chr(0x5c), 'SOFTWARE' + chr(0x5c), 'HKLM'],
    'url': ['http:' + chr(0x2f) + chr(0x2f), 'https:' + chr(0x2f) + chr(0x2f)],
    'epic_identifier': ['EasyAntiCheat', 'epicgames', 'EOS', 'Epic'],
    'tpm': ['Tbsi_', 'TPM', 'AIK', 'Attestation'],
    'driver_name': ['.sys'],
}

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# EAC — functions that reference specific anti-cheat strings\n\n')
    f.write('For each keyword category, list every function that references a string containing that keyword. Byte-verified via per-function disasm string resolution.\n\n---\n\n')
    for lbl in ['driver','bdll','adll','svc']:
        deep_p = os.path.join(DEEP_DIR, (lbl + '_deep_x86.json' if lbl == 'svc' and os.path.exists(os.path.join(DEEP_DIR, 'svc_deep_x86.json')) else lbl + '_deep.json'))
        if not os.path.exists(deep_p): continue
        deep = json.loads(open(deep_p,'r',encoding='utf-8').read())
        fn_strings = defaultdict(set)
        for va, info in deep.items():
            for s_site, s_tgt, s_text in info.get('string_refs', []):
                fn_strings[s_text].add(va)
        f.write(f'## {lbl}\n\n')
        for cat, kws in KEYWORDS.items():
            hits = defaultdict(list)
            for s_text, fn_set in fn_strings.items():
                for kw in kws:
                    if kw in s_text:
                        hits[s_text].extend(fn_set)
            if hits:
                f.write(f'### {cat} ({len(hits)} unique strings)\n\n')
                for s, fns in sorted(hits.items())[:40]:
                    fns = sorted(set(fns), key=lambda v: int(v,16))
                    f.write(f'- `' + s[:80] + '` -> fns: `' + ', '.join(fns[:10]) + '`')
                    if len(fns) > 10: f.write(' +' + str(len(fns)-10) + ' more')
                    f.write('\n')
                f.write('\n')
        f.write('---\n\n')
print(f'[+] -> {OUT}  ({os.path.getsize(OUT):,} bytes)')
