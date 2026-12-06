import pefile, capstone, struct
PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(PATH, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)

fns = [(0x180002e6a, "parent-of-4550/45a0/5440"),
       (0x180007c1e, "parent-of-7e90"),
       (0x180017be0, "parent-of-180a0"),
       (0x180001342, "parent-of-1420"),
       (0x18000de4b, "parent-of-df30"),
       (0x18001283e, "parent-of-13840"),
       (0x18000a9d0, "near 0a9ee (DllMain?)")]
for va, lbl in fns:
    print(f"=== {hex(va)} {lbl} ===")
    for i, ins in enumerate(md.disasm(data[va-ib:va-ib+200], va)):
        if i >= 15: break
        print(f"  0x{ins.address:x}: {ins.mnemonic:8s} {ins.op_str}")
