import pefile, capstone, struct
PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(PATH, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)

targets = [0x18000544d, 0x180012e99, 0x1800180e0, 0x180007f3f, 0x180291f30, 0x1802925d0, 0x180004550]
for t in targets:
    print("===", hex(t), "===")
    off = t - ib
    for i, ins in enumerate(md.disasm(data[off:off+200], t)):
        if i >= 25: break
        print(f"  0x{ins.address:x}: {ins.mnemonic:8s} {ins.op_str}")
        if ins.mnemonic in ("ret",) :
            break
        if ins.mnemonic == "jmp" and i > 0:
            break
