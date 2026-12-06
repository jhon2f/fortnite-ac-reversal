import pefile, struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(p, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True

def disas_range(va, size, limit=None):
    off = va - ib
    code = data[off:off+size]
    count = 0
    for insn in md.disasm(code, va):
        print(f"0x{insn.address:x}  {' '.join('%02x'%b for b in insn.bytes):<30}  {insn.mnemonic} {insn.op_str}")
        count += 1
        if limit and count >= limit:
            break

print("=== PARSER FN (first 180 insn) ===")
disas_range(0x1800fb2d2, 0xda6, limit=180)
