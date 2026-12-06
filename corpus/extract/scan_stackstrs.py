import pefile, struct

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase

# Common extensions to search for as imm64 (stack-construct pattern)
exts_short = [".exe", ".dll", ".sys", ".ini", ".pak", ".bin", ".dat", ".cfg", ".txt",
              ".log", ".cab", ".msi", ".ocx", ".drv", ".cpl", ".scr", ".ps1", ".bat",
              ".cmd", ".vbs", ".js", ".lua", ".asi", ".mod", ".sfx", ".pck", ".cfg",
              ".pkg", ".rpf", ".asi", ".psm", ".map", ".ani"]
exts_long = [".uasset", ".uexp", ".umap", ".ubulk", ".utoc", ".ucas", ".uptnl", ".manifest",
             ".config", ".version", ".pak_patch", ".dinput8", ".dll_"]
# Encode wide
def wide(s):
    return s.encode('utf-16-le')

# Find any imm64 push/mov containing wide extension bytes
results = []
with open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", "rb") as f:
    all_bytes = f.read()
# Instead of PE section walk, just search raw file for every wide ext pattern
for e in exts_short + exts_long:
    w = wide(e)
    idx = 0
    count = 0
    while True:
        pos = all_bytes.find(w, idx)
        if pos < 0: break
        count += 1
        idx = pos + 1
    if count:
        # Convert to find out which section
        print(f"{e!r:20s} hits: {count}")
