import struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

BDLL = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll"
with open(BDLL,"rb") as f: data = f.read()
pe_off = struct.unpack_from("<I", data, 0x3C)[0]
image_base = struct.unpack_from("<Q", data, pe_off+24+24)[0]
nsec = struct.unpack_from("<H", data, pe_off+6)[0]
szOptHdr = struct.unpack_from("<H", data, pe_off+20)[0]
sections_off = pe_off + 24 + szOptHdr
secs=[]
for i in range(nsec):
    e = sections_off + i*40
    name = data[e:e+8].rstrip(b'\x00').decode(errors='replace')
    vsize = struct.unpack_from("<I", data, e+8)[0]
    vaddr = struct.unpack_from("<I", data, e+12)[0]
    rsize = struct.unpack_from("<I", data, e+16)[0]
    raddr = struct.unpack_from("<I", data, e+20)[0]
    secs.append((name,vaddr,vsize,raddr,rsize))

def va_to_off(va):
    rva = va - image_base
    for n,v,vs,r,rs in secs:
        if v <= rva < v + max(vs,rs):
            return r + (rva - v)
    return None

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True

for label, start_va, end_va in [
    ("game_bin_fn", 0x1801cc138, 0x1801cdcb8),
    ("err_dispatch", 0x1800fb2d2, 0x1800fc078),
]:
    off = va_to_off(start_va)
    sz = end_va - start_va
    code = data[off:off+sz]
    imms = []
    cmps = []
    movs = []
    for i in md.disasm(code, start_va):
        for op in i.operands:
            if op.type == 2:  # X86_OP_IMM
                v = op.imm & 0xFFFFFFFFFFFFFFFF
                # fit as signed 32
                if 0x100 <= abs(op.imm) <= 0xFFFFFFFF:
                    imms.append((i.address, i.mnemonic, i.op_str, op.imm))
                    if i.mnemonic == "cmp": cmps.append((i.address, i.op_str, op.imm))
                    if i.mnemonic == "mov": movs.append((i.address, i.op_str, op.imm))
    print(f"\n{label}: imms>=0x100 total={len(imms)}  cmp={len(cmps)}  mov={len(movs)}")
    for addr, mnem, ops, imm in imms[:20]:
        print(f"  0x{addr:x} {mnem} {ops}   (imm=0x{imm:x})")
