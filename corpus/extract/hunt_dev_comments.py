#!/usr/bin/env python3
"""Hunt for developer-style '#' comments in EAC binaries."""
import re
PES = {
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":    r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
    "adll":   r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
}
# Lines starting with '# ' followed by alpha
RE = re.compile(rb"# [A-Za-z][A-Za-z0-9 .,:/\'()@&-]{15,200}")
for name, path in PES.items():
    b = open(path, "rb").read()
    hits = set()
    for m in re.finditer(RE, b):
        s = m.group(0).decode("ascii", errors="ignore")
        if "cheat" in s.lower() or "cert" in s.lower() or "epic" in s.lower() or "digicert" in s.lower() or "fingerprint" in s.lower() or "signing" in s.lower() or "note" in s.lower() or "warning" in s.lower() or "fixme" in s.lower() or "todo" in s.lower() or "important" in s.lower() or "embed" in s.lower() or "system store" in s.lower() or "Linux" in s or "verify" in s.lower():
            hits.add(s)
    print(f"=== {name}: {len(hits)} relevant # comments ===")
    for s in sorted(hits)[:30]:
        safe = s.replace("|", "")[:200]
        print(f"  {safe}")
    print()
