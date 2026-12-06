import pefile, capstone

DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(DRV, fast_load=True)
pe.parse_data_directories()
base = pe.OPTIONAL_HEADER.ImageBase
image = pe.get_memory_mapped_image()

cs = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
cs.detail = True

# Extended with inline 0x22E043
targets = [
    ("0x22E017","0xCAEC2"),
    ("0x22E063","0xCDD2E"),
    ("0x22E067","0xCE12D"),
    ("0x22E06B","0xCE405"),
    ("0x22E04F","0xCD26C"),
]

N = 200
for ioctl, rva_s in targets:
    rva = int(rva_s, 16)
    va = base + rva
    data = image[rva:rva+1600]
    print(f"\n============ IOCTL {ioctl}  handler VA=0x{va:x}  RVA={rva_s} ============")
    count = 0
    stop = False
    for insn in cs.disasm(data, va):
        print(f"0x{insn.address:x}:  {insn.mnemonic:8s} {insn.op_str}")
        count += 1
        if count >= N:
            break
