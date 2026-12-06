import pefile, capstone
DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(DRV, fast_load=True); pe.parse_data_directories()
base = pe.OPTIONAL_HEADER.ImageBase
image = pe.get_memory_mapped_image()
cs = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64); cs.detail=True

# For stuck entries, try a few skipped start offsets
hard = [("0x22E017","0xCAEC2"), ("0x22E063","0xCDD2E"), ("0x22E04F","0xCD26C")]
for ioctl, rva_s in hard:
    rva = int(rva_s,16); va = base + rva
    for skip in range(0,10):
        print(f"\n--- {ioctl} start+{skip} ---")
        data = image[rva+skip:rva+skip+800]
        cnt = 0
        for insn in cs.disasm(data, va+skip):
            print(f"0x{insn.address:x}:  {insn.mnemonic:8s} {insn.op_str}")
            cnt+=1
            if cnt>=50: break
        if cnt>=20: break
