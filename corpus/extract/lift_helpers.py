import pefile, capstone
DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(DRV, fast_load=True); pe.parse_data_directories()
base = pe.OPTIONAL_HEADER.ImageBase
image = pe.get_memory_mapped_image()
cs = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64); cs.detail=True

for va_s in ("0x14027be40","0x14027c200","0x1402482a0","0x14027bf40"):
    va = int(va_s,16); rva = va-base
    print(f"\n--- helper at {va_s} RVA=0x{rva:x} ---")
    data = image[rva:rva+256]
    for i, insn in enumerate(cs.disasm(data, va)):
        print(f"0x{insn.address:x}:  {insn.mnemonic:8s} {insn.op_str}")
        if i>60 or insn.mnemonic=="ret": break
