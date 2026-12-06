import pefile, struct
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(p, fast_load=True)
pe.parse_data_directories()
ib = pe.OPTIONAL_HEADER.ImageBase

# locate .pdata
pdata = None
for s in pe.sections:
    if s.Name.startswith(b'.pdata'):
        pdata = s
raw = pe.get_data(pdata.VirtualAddress, pdata.Misc_VirtualSize)
funcs = []
for i in range(0, len(raw) - 11, 12):
    fs = struct.unpack_from("<III", raw, i)
    if fs == (0,0,0): continue
    funcs.append((ib+fs[0], ib+fs[1], ib+fs[2]))

def findf(va):
    for lo,hi,ui in funcs:
        if lo <= va < hi:
            return (lo,hi,ui)
    return None

targets = {
    "parser_fn"      : 0x1800fb3a0,  # contains all error returns
    "game_bin_opener": 0x1801cdbdd,
    "H_not_found"    : 0x1800fb493,
    "Corrupt"        : 0x1800fba46,
    "Revoked"        : 0x1800fb6cd,
    "Could_not_loc"  : 0x1800fb949,
}

for n,va in targets.items():
    f = findf(va)
    if f:
        print(f"{n:20s} {hex(va)} IN func {hex(f[0])}-{hex(f[1])} (size={f[1]-f[0]:#x}) unwind={hex(f[2])}")
    else:
        print(f"{n:20s} {hex(va)} NOT in pdata")

# Also check function at 0x1800fb3xx - find where 'Corrupt/Hash_Catalogue_not_found' live
f1 = findf(0x1800fb493)
f2 = findf(0x1800fba46)
print("function covering Corrupt+Hash Catalogue+Revoked:", f1, f2)
