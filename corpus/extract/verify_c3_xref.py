import struct, re

BDLL = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll"
with open(BDLL,"rb") as f: data = f.read()
pe_off = struct.unpack_from("<I", data, 0x3C)[0]
image_base = struct.unpack_from("<Q", data, pe_off+24+24)[0]
nsec = struct.unpack_from("<H", data, pe_off+6)[0]
szOptHdr = struct.unpack_from("<H", data, pe_off+20)[0]
sections_off = pe_off + 24 + szOptHdr
secs=[]
for i in range(nsec):
    e = sections_off + i*40
    name = data[e:e+8].rstrip(b'\x00').decode(errors='replace')
    vsize = struct.unpack_from("<I", data, e+8)[0]
    vaddr = struct.unpack_from("<I", data, e+12)[0]
    rsize = struct.unpack_from("<I", data, e+16)[0]
    raddr = struct.unpack_from("<I", data, e+20)[0]
    secs.append((name,vaddr,vsize,raddr,rsize))

target_va = 0x1800fb2d2
target_rva = target_va - image_base

# Scan .text for CALL/JMP imm32 (E8 disp32, E9 disp32) and LEA/MOV rip-rel
text = [s for s in secs if s[0] == ".text"][0]
tname, tv, tvs, tr, trs = text

def section_of(off):
    for s in secs:
        if s[3] <= off < s[3]+s[4]: return s[0]
    return "?"

e8_refs = []
e9_refs = []
rip_refs = []
for off in range(tr, tr + trs - 5):
    b = data[off]
    if b in (0xE8, 0xE9):
        disp = struct.unpack_from("<i", data, off+1)[0]
        next_rip_rva = (off - tr) + tv + 5
        if next_rip_rva + disp == target_rva:
            if b == 0xE8: e8_refs.append(off)
            else: e9_refs.append(off)

# RIP-rel LEA/MOV: 48/4c 8D/8B modrm[rm=5,mod=0] disp32
for off in range(tr, tr + trs - 7):
    b0 = data[off]
    b1 = data[off+1]
    b2 = data[off+2]
    if b0 in (0x48,0x4C,0x49,0x4D) and b1 in (0x8D,0x8B,0x8A):
        if (b2 >> 6) == 0 and (b2 & 7) == 5:
            disp = struct.unpack_from("<i", data, off+3)[0]
            next_rip_rva = (off - tr) + tv + 7
            if next_rip_rva + disp == target_rva:
                rip_refs.append((off, hex(b0), hex(b1)))

# 64-bit absolute pointers anywhere in data file (data/rdata/etc)
qword = struct.pack("<Q", target_va)
ptr_refs = []
start = 0
while True:
    p = data.find(qword, start)
    if p < 0: break
    ptr_refs.append((p, section_of(p)))
    start = p+1

# 32-bit RVA references
dword = struct.pack("<I", target_rva)
rva_refs = []
start = 0
while True:
    p = data.find(dword, start)
    if p < 0: break
    # Must also appear in .pdata or data region; filter .pdata entries
    rva_refs.append((p, section_of(p)))
    start = p+1

print(f"target VA=0x{target_va:x} RVA=0x{target_rva:x}")
print(f"E8 CALLs to target: {len(e8_refs)}")
for o in e8_refs: print(f"  file=0x{o:x}")
print(f"E9 JMPs to target: {len(e9_refs)}")
for o in e9_refs: print(f"  file=0x{o:x}")
print(f"RIP-rel LEA/MOV: {len(rip_refs)}")
for o,b0,b1 in rip_refs[:20]: print(f"  file=0x{o:x} prefix={b0} opc={b1}")
print(f"\n64-bit absolute pointer hits (should include zero outside .pdata unwind info): {len(ptr_refs)}")
for p,s in ptr_refs[:20]: print(f"  file=0x{p:x} section={s}")
print(f"\n32-bit RVA 0x{target_rva:x} hits (filter .pdata noise): {len(rva_refs)}")
# Only show those outside .pdata
for p,s in rva_refs[:20]:
    if s != ".pdata":
        print(f"  file=0x{p:x} section={s}")
