import json
with open(r"C:\Users\user\Downloads\eac\workflow_dossier\13_Likely_EAC_function_names_for_15_BishopTopG_IOCTL_dispatchers__0x22Exxx_.json", 'r', encoding='utf-8', errors='ignore') as f:
    d = json.load(f)
# Just dump top-level keys and anything with "RVA" or "0x"
import re
txt = json.dumps(d, indent=1)
# search for RVAs near 0xc7xxx..0xce
for m in re.finditer(r'0x[0-9a-fA-F]{4,8}', txt):
    v = int(m.group(0), 16)
    if 0xc7000 <= v <= 0xcf000 or v == 0x576e6:
        start = max(0, m.start()-80)
        end = min(len(txt), m.end()+20)
        print(f"{m.group(0)}: ...{txt[start:end]}...")
