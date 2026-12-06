import pefile, struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(p, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
md = Cs(CS_ARCH_X86, CS_MODE_64)

# Find all callers of the error-formatter at 0x1800fb2d2
# Pattern: E8 disp32 or E9 disp32 landing on 0x1800fb2d2
text = pe.sections[0]
base = text.VirtualAddress
raw = pe.get_data(base, text.Misc_VirtualSize)

TARGET = 0x1800fb2d2
callers = []
for i in range(len(raw)-4):
    if raw[i] == 0xE8:
        disp = struct.unpack_from("<i", raw, i+1)[0]
        va_next = ib + base + i + 5
        if va_next + disp == TARGET:
            callers.append(("call", ib + base + i))

print(f"Callers of error-formatter 0x{TARGET:x}:")
for k,va in callers:
    print(f"  {k} @ 0x{va:x}")

# Load pdata to find function for each caller
pdata = next(s for s in pe.sections if s.Name.startswith(b'.pdata'))
praw = pe.get_data(pdata.VirtualAddress, pdata.Misc_VirtualSize)
funcs = []
for i in range(0, len(praw)-11, 12):
    s,e,u = struct.unpack_from("<III", praw, i)
    if s==0: continue
    funcs.append((ib+s, ib+e, ib+u))
def findf(va):
    for lo,hi,ui in funcs:
        if lo <= va < hi: return (lo,hi)
    return None
print("\nFunctions containing callers:")
seen = set()
for _,va in callers:
    f = findf(va)
    if f and f not in seen:
        seen.add(f)
        print(f"  func 0x{f[0]:x} - 0x{f[1]:x} (size={f[1]-f[0]:#x})")
