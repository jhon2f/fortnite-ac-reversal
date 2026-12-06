import pefile, capstone, struct
PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(PATH, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)

# read raw bytes at various table slots used by stubs
slots = {
    "slot_180004550_r10": 0x1802f5e70,
    "slot_18000544d_rax": 0x180005462-7 + 0x2f09fe,  # mov rax,[rip+0x2f09fe] at 0x18000545b, next=0x180005462
    "slot_180001420_rbp": 0x1802f5d48,
    "slot_180001420_r14": 0x1802f5d50,
    "slot_18000df30_rax": 0x1802f6110,
    "slot_180013840_r10": 0x1802f6318,
    "slot_180013840_rax1": 0x180012ef3 + 7 + 0x2e3456,
    "slot_180013840_rax2": 0x180012f0d + 7 + 0x2e343c,
}
for name, va in slots.items():
    off = va - ib
    q = struct.unpack_from("<Q", data, off)[0]
    print(f"  {name}: va={hex(va)} qword={hex(q)}")

# 0x1800046be chain
print("\n=== 0x1800046be (second half of 0x180005440 chain) ===")
for i, ins in enumerate(md.disasm(data[0x1800046be-ib:0x1800046be-ib+300], 0x1800046be)):
    if i >= 40: break
    print(f"  0x{ins.address:x}: {ins.mnemonic:8s} {ins.op_str}")
    if ins.mnemonic == "ret": break
    if ins.mnemonic == "jmp" and i > 2: break

# locate the enclosing function of each stub (via .pdata)
print("\n=== .pdata ownership ===")
for sec in pe.sections:
    nm = sec.Name.rstrip(b'\x00').decode(errors='ignore')
    if nm == '.pdata':
        pdata_rva = sec.VirtualAddress
        pdata_sz = sec.SizeOfRawData
        pdata = data[pdata_rva:pdata_rva+pdata_sz]
        STUBS = [0x18000a9ee, 0x180004550, 0x1800045a0, 0x180005440, 0x180007e90, 0x1800180a0, 0x180001420, 0x18000df30, 0x180013840]
        for stub in STUBS:
            srva = stub - ib
            # pdata entries are 12 bytes (begin, end, unwind)
            found = None
            for i in range(0, len(pdata), 12):
                beg, end, unw = struct.unpack_from("<III", pdata, i)
                if beg <= srva < end:
                    found = (beg + ib, end + ib, unw)
                    break
            print(f"  stub {hex(stub)} -> fn [{hex(found[0])},{hex(found[1])})" if found else f"  stub {hex(stub)} -> NO pdata entry (orphan/mid-body)")
        break

# check the invariant register R12 at the start of each enclosing function
