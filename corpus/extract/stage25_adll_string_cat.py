#!/usr/bin/env python3
"""Stage 25 — categorize all a.dll string refs."""
import json, os
from collections import defaultdict

DEEP = r'C:\Users\user\Downloads\eac\extract\fn_dossier\adll_deep.json'
data = json.loads(open(DEEP,'r',encoding='utf-8').read())

all_refs = []
for va, info in data.items():
    for s_site, s_tgt, s_text in info.get('string_refs', []):
        all_refs.append({'fn': va, 'site': s_site, 'tgt': s_tgt, 'str': s_text})

GLOBAL_PREFIX = 'Global' + chr(0x5c)
cats = defaultdict(list)
for r in all_refs:
    s = r['str']
    if 'error_' in s:
        cats['error_enum'].append(r)
    elif GLOBAL_PREFIX in s:
        cats['named_obj'].append(r)
    elif 'EAC_' in s or 'EasyAntiCheat' in s:
        cats['eac_identifier'].append(r)
    elif 'epicgames' in s:
        cats['epic_url'].append(r)
    elif any(x in s for x in ['Cheat', 'Xenos', 'HideTool', 'WinDbg', 'LiveKD', 'PCHunter',
                                'PowerTool', 'WIN64AST', 'BattlEye', 'ACE-BASE', 'EchoAC',
                                'mhyprot', 'MyhProt', 'RTCore', 'GDRV', 'DBUTIL', 'ATSZIO',
                                'AsIO', 'EneIo', 'cpuz', 'WinRing', 'WinIO', 'RWDrv',
                                'WinPmem', 'WinDivert', 'Moonlight']):
        cats['blacklist'].append(r)
    elif any(x in s for x in ['Attestation', 'AIK', 'TPM', 'Tbsi']):
        cats['tpm'].append(r)
    else:
        cats['other'].append(r)

OUT = r'C:\Users\user\Downloads\eac\ADLL_STRING_CATEGORIZED.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f'# a.dll — string refs categorized\n\n')
    f.write(f'All {len(all_refs)} string references from a.dll functions.\n\n---\n\n')
    for cat, refs in sorted(cats.items(), key=lambda kv: -len(kv[1])):
        f.write(f'## {cat} ({len(refs)})\n\n')
        for r in refs:
            f.write(f'- fn `{r["fn"]}` -> `{r["str"][:70]}`\n')
        f.write('\n---\n\n')
print(f'-> {OUT}  ({os.path.getsize(OUT):,} B)')
for cat, refs in sorted(cats.items(), key=lambda kv: -len(kv[1])):
    print(f'  {cat}: {len(refs)}')
