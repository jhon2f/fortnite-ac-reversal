import pefile, struct

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase

# Check each candidate: dump 8 x 32-byte entries backwards from sentinel
candidates = [0x14027e12e, 0x1402ced80, 0x140312350]

# For each, find .rdata section and walk back entries with stride 32 until invalid
code_lo = IB + 0x1000  # .text
code_hi = IB + 0x27cc00  # end of .text

def in_code(v):
    return code_lo <= v < code_hi

for cand in candidates:
    print(f"\n=== Sentinel @ {hex(cand)} ===")
    # Find section
    for s in p.sections:
        va = IB + s.VirtualAddress
        if va <= cand < va + s.SizeOfRawData:
            data = s.get_data()
            off = cand - va
            # walk backward
            entries = []
            cur = off - 32
            while cur >= 0:
                major = struct.unpack("<I", data[cur:cur+4])[0]
                pre_op = struct.unpack("<Q", data[cur+8:cur+16])[0]
                post_op = struct.unpack("<Q", data[cur+16:cur+24])[0]
                res1 = struct.unpack("<Q", data[cur+24:cur+32])[0]
                # Validity: major < 0x40 (IRP_MJ_MAXIMUM is 0x1C currently, but QueryOpenEx is 0x25)
                if major >= 0x80 or not (in_code(pre_op) or pre_op == 0):
                    break
                entries.insert(0, (va + cur, major, pre_op, post_op, res1))
                cur -= 32
                if len(entries) > 20: break
            for e in entries:
                print(f"  entry@{hex(e[0])}  major=0x{e[1]:02x}  pre_op={hex(e[2])}  post_op={hex(e[3])}  reserved={hex(e[4])}")
            break
