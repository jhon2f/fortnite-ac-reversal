import pefile, sys
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

pe = pefile.PE(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys', fast_load=True)
base = pe.OPTIONAL_HEADER.ImageBase
sections = []
for s in pe.sections:
    sections.append((base+s.VirtualAddress, s.Misc_VirtualSize, s.PointerToRawData, s.SizeOfRawData, s.Name))

def va_to_off(va):
    for (sva, sz, ptr, rawsz, name) in sections:
        if sva <= va < sva + max(sz, rawsz):
            return ptr + (va - sva)
    return None

def read(va, n):
    off = va_to_off(va)
    with open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys', 'rb') as f:
        f.seek(off); return f.read(n)

md = Cs(CS_ARCH_X86, CS_MODE_64); md.detail=False

def dis(va, n):
    data = read(va, n)
    for i in md.disasm(data, va):
        print(f"0x{i.address:x}: {i.mnemonic}\t{i.op_str}")

for arg in sys.argv[1:]:
    parts = arg.split(':')
    va = int(parts[0], 16)
    n  = int(parts[1]) if len(parts) > 1 else 160
    print(f"=== {va:#x} ===")
    dis(va, n)
