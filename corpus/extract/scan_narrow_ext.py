import re

with open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", "rb") as f:
    all_bytes = f.read()

exts = [".exe", ".dll", ".sys", ".ini", ".pak", ".bin", ".dat", ".cfg", ".txt",
        ".log", ".cab", ".msi", ".ocx", ".drv", ".cpl", ".scr", ".ps1", ".bat",
        ".cmd", ".vbs", ".js", ".lua", ".asi", ".mod", ".sfx", ".pck", ".pkg",
        ".rpf", ".map", ".ani", ".uasset", ".uexp", ".umap", ".ubulk", ".utoc",
        ".ucas", ".uptnl", ".manifest", ".config", ".version", ".pak_patch",
        ".dinput8", ".dll_", ".tmp", ".bak", ".old", ".new", ".enc", ".crc",
        ".acf", ".vpk", ".gcf", ".ncf", ".bsp", ".mdl", ".vmt", ".vtf",
        ".ttf", ".otf", ".fnt", ".wem", ".bnk", ".fsb", ".ogg", ".wav",
        ".mp3", ".dds", ".tga", ".png", ".jpg", ".bmp", ".xml", ".json",
        ".yaml", ".toml", ".csv"]

# Narrow count
for e in exts:
    b = e.encode('ascii')
    idx = 0
    count = 0
    while True:
        pos = all_bytes.find(b, idx)
        if pos < 0: break
        count += 1
        idx = pos + 1
    if count:
        print(f"{e!r:20s} narrow hits: {count}")

# Also look for "^.[a-z0-9]{2,8}$" terminated strings (null-terminated)
# Null-prefixed, null-suffixed
print("\n--- all .ext-like narrow strings ---")
pat = re.compile(rb'\.[a-z0-9_]{2,8}\x00')
hits = {}
for m in pat.finditer(all_bytes):
    s = m.group()[:-1].decode('ascii')
    hits[s] = hits.get(s, 0) + 1
# Only common extensions
for k in sorted(hits.keys()):
    if hits[k] >= 1 and len(k) <= 9:
        print(f"  {k!r:20s} {hits[k]}")
