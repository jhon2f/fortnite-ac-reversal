import pefile
DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(DRV, fast_load=True); pe.parse_data_directories()
image = pe.get_memory_mapped_image()
for rva_s in ("0xCAEC2","0xCB391","0xCD26C","0xCDD2E","0xCE12D"):
    rva = int(rva_s,16)
    print(rva_s, image[rva:rva+40].hex())
