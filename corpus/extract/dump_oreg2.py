import pefile, struct

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase

# All executable section ranges
exec_ranges = []
for s in p.sections:
    if s.Characteristics & 0x20000000:
        va = IB + s.VirtualAddress
        exec_ranges.append((va, va + s.Misc_VirtualSize))

def in_exec(v):
    for lo, hi in exec_ranges:
        if lo <= v < hi: return True
    return False

candidates = [0x14027e12e, 0x1402ced80, 0x140312350]

for cand in candidates:
    print(f"\n=== Sentinel @ {hex(cand)} ===")
    for s in p.sections:
        va = IB + s.VirtualAddress
        if va <= cand < va + s.SizeOfRawData:
            data = s.get_data()
            off = cand - va
            entries = []
            cur = off - 32
            while cur >= 0:
                major = struct.unpack("<I", data[cur:cur+4])[0]
                pre_op = struct.unpack("<Q", data[cur+8:cur+16])[0]
                post_op = struct.unpack("<Q", data[cur+16:cur+24])[0]
                res1 = struct.unpack("<Q", data[cur+24:cur+32])[0]
                if major >= 0x80 or not (in_exec(pre_op) or pre_op == 0):
                    break
                if not (in_exec(post_op) or post_op == 0):
                    break
                if res1 != 0:
                    break
                entries.insert(0, (va + cur, major, pre_op, post_op, res1))
                cur -= 32
                if len(entries) > 20: break
            for e in entries:
                print(f"  entry@{hex(e[0])}  major=0x{e[1]:02x}  pre_op={hex(e[2])}  post_op={hex(e[3])}")
            break
