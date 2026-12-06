import pefile, struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
pe.parse_data_directories()
image_base = pe.OPTIONAL_HEADER.ImageBase

image = bytearray(pe.OPTIONAL_HEADER.SizeOfImage)
for s in pe.sections:
    data = s.get_data()
    rva = s.VirtualAddress
    image[rva:rva+len(data)] = data

# Jump table claim: at RVA 0x31cb30, 115 entries (0x73), default 0x1400ca0c5
tbl_rva = 0x31cb30
tbl_base_va = image_base + tbl_rva
n = 0x73
targets = []
for i in range(n):
    off = tbl_rva + 4*i
    disp = struct.unpack("<i", image[off:off+4])[0]
    tgt = tbl_base_va + disp
    targets.append(tgt)

from collections import Counter
c = Counter(targets)
print(f"Table at VA 0x{tbl_base_va:x}, {n} entries")
print(f"Unique targets: {len(c)}")
default = c.most_common(1)[0]
print(f"Most common: 0x{default[0]:x} x{default[1]}")
print(f"Min target: 0x{min(targets):x}")
print(f"Max target: 0x{max(targets):x}")

# Known handler RVAs (from dossier 13):
known_handlers = [0xc79c0, 0xca4a3, 0xcaec2, 0xcb391, 0xcb637, 0xcc32f, 0xcd26c,
                  0xce12d, 0xcd4fa, 0xcd89e, 0xcc729, 0xcdd2e, 0x576e6, 0xcc7f2]
print("\nMatches against known handler RVAs:")
for h in known_handlers:
    va = image_base + h
    hit_count = sum(1 for t in targets if t == va)
    if hit_count:
        print(f"  RVA 0x{h:x} VA 0x{va:x}: {hit_count} hits")
print("None of 14 handlers hit:", all(image_base+h not in c for h in known_handlers))

# Now check the parent function prologue at 0x1400c7788
va = 0x1400c7788
rva = va - image_base
# find pdata size to disasm from start
# per prior analysis, [0xc7788..0xcb129] - 14753 bytes. Disasm prologue first 80 bytes
md = Cs(CS_ARCH_X86, CS_MODE_64)
data = bytes(image[rva:rva+80])
print(f"\n=== Prologue at 0x{va:x} ===")
for ins in md.disasm(data, va):
    print(f"0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")
