import re, pefile

with open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", "rb") as f:
    data = f.read()

# Any short ASCII string starting with '.' between 2 and 10 chars, null-terminated
# And also NOT null-terminated (may be packed)
pat = re.compile(rb'\.([A-Za-z_][A-Za-z0-9_]{1,8})(?=\x00|[^A-Za-z0-9_])')
seen = {}
for m in pat.finditer(data):
    s = '.' + m.group(1).decode('ascii')
    if len(s) < 3 or len(s) > 10: continue
    seen[s] = seen.get(s, 0) + 1

for k in sorted(seen.keys()):
    print(f"  {k!r:15s} count={seen[k]}")
