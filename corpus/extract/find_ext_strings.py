import pefile, struct, re

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase

exts = [".exe", ".dll", ".sys", ".ini", ".pak", ".uasset", ".uexp", ".pck", ".umap",
        ".bin", ".dat", ".cfg", ".txt", ".log", ".cab", ".msi", ".ocx", ".drv",
        ".cpl", ".scr", ".ps1", ".bat", ".cmd", ".vbs", ".js", ".lua", ".py",
        ".dll_", ".sfx", ".asi", ".dinput8", ".version", ".mod", ".pak_patch",
        ".ubulk", ".utoc", ".ucas", ".uptnl", ".manifest", ".config"]

# Search all sections for wide/narrow versions of these
for s in p.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='ignore')
    va = IB + s.VirtualAddress
    data = s.get_data()
    for e in exts:
        # Try wide UTF-16LE
        w = e.encode('utf-16-le') + b'\x00\x00'
        idx = 0
        while True:
            pos = data.find(w, idx)
            if pos < 0:
                break
            print(f"W {name} {e!r} @ {hex(va+pos)}")
            idx = pos + 1
