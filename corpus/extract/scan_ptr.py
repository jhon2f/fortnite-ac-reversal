import pefile, struct
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(p, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()

TARGET = 0x1800fb2d2
# Search for 64-bit pointer anywhere and 32-bit rva
tb = struct.pack("<Q", TARGET)
rb = struct.pack("<I", TARGET - ib)

print("64-bit pointer occurrences:")
i=0
while True:
    j = data.find(tb, i)
    if j<0: break
    print(f"  0x{ib+j:x}")
    i = j+1

print("32-bit RVA occurrences (lots noise):")
i=0; hits=[]
while True:
    j = data.find(rb, i)
    if j<0: break
    hits.append(ib+j)
    i = j+1
# show section for each
def sect(va):
    for s in pe.sections:
        lo = ib + s.VirtualAddress; hi = lo + s.Misc_VirtualSize
        if lo<=va<hi: return s.Name.rstrip(b'\x00').decode(errors='ignore')
    return "?"
for h in hits[:20]:
    print(f"  0x{h:x} in {sect(h)}")
