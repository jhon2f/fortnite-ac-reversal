import pefile, struct
PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(PATH, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
STUBS = [0x18000a9ee, 0x180004550, 0x1800045a0, 0x180005440, 0x180007e90, 0x1800180a0, 0x180001420, 0x18000df30, 0x180013840]
for sec in pe.sections:
    nm = sec.Name.rstrip(b'\x00').decode(errors='ignore')
    if nm == '.pdata':
        off = sec.VirtualAddress
        # use virtual size, not raw size; truncate to multiple of 12
        sz = min(sec.Misc_VirtualSize, sec.SizeOfRawData)
        sz = (sz // 12) * 12
        pdata = data[off:off+sz]
        ents = []
        for i in range(0, sz, 12):
            beg, end, unw = struct.unpack_from("<III", pdata, i)
            ents.append((beg, end, unw))
        for stub in STUBS:
            srva = stub - ib
            found = None
            for beg, end, unw in ents:
                if beg <= srva < end:
                    found = (beg + ib, end + ib, unw)
                    break
            if found:
                sz_fn = found[1]-found[0]
                mid = "entry" if stub == found[0] else f"mid+0x{stub-found[0]:x}"
                print(f"  stub {hex(stub)} -> fn [{hex(found[0])},{hex(found[1])}) size=0x{sz_fn:x} ({mid})")
            else:
                print(f"  stub {hex(stub)} -> NO pdata entry")
        break
