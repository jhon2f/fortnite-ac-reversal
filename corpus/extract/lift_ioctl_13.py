import pefile, capstone, sys, json

DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
pe = pefile.PE(DRV, fast_load=True)
pe.parse_data_directories()
base = pe.OPTIONAL_HEADER.ImageBase
image = pe.get_memory_mapped_image()

cs = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
cs.detail = True

targets = [
    ("0x22E007","0xC79C0"),
    ("0x22E017","0xCAEC2"),
    ("0x22E01B","0xCB391"),
    ("0x22E01F","0xCB637"),
    ("0x22E023","0xCC32F"),
    ("0x22E047","0xCC729"),
    ("0x22E04F","0xCD26C"),
    ("0x22E053","0xCD4FA"),
    ("0x22E05B","0xCD89E"),
    ("0x22E063","0xCDD2E"),
    ("0x22E067","0xCE12D"),
    ("0x22E06B","0xCE405"),
]

N = 180
for ioctl, rva_s in targets:
    rva = int(rva_s, 16)
    va = base + rva
    data = image[rva:rva+1200]
    print(f"\n============ IOCTL {ioctl}  handler VA=0x{va:x}  RVA={rva_s} ============")
    count = 0
    for insn in cs.disasm(data, va):
        print(f"0x{insn.address:x}:  {insn.mnemonic:8s} {insn.op_str}")
        count += 1
        if count >= N:
            break
        if insn.mnemonic in ("ret","jmp"):
            if insn.mnemonic == "ret":
                print("  --- ret ---")
                break
