import pefile, struct
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(p, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()

def dump_wide_region(va, count=40):
    off = va - ib
    print(f"\n--- Wide dump around 0x{va:x} (file offset 0x{off:x}) ---")
    # scan backward to start of string
    start = off
    while start > off - 200 and (data[start-2] or data[start-1]):
        start -= 2
    # forward scan print successive wide strings
    i = start
    end = off + 400
    while i < end:
        s = []
        while i < end and (data[i] or data[i+1]):
            s.append(data[i] | (data[i+1] << 8))
            i += 2
        if s:
            try:
                txt = ''.join(chr(c) for c in s)
                print(f"  0x{ib+i-2*len(s):x}: {txt!r}")
            except: pass
        i += 2

for va in [0x1803047f6, 0x18030452c, 0x180304524, 0x1803049b4, 0x1802ee300, 0x1802ee500, 0x1803039b0]:
    dump_wide_region(va)
