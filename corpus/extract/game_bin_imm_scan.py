import pefile, struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(p, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
md = Cs(CS_ARCH_X86, CS_MODE_64)

# Scan error-formatter function for all lea-string targets
F_LO = 0x1800fb2d2; F_HI = 0x1800fc078
off = F_LO - ib
code = data[off:off+(F_HI-F_LO)]

leas = []
for insn in md.disasm(code, F_LO):
    if insn.mnemonic == "lea" and "rip" in insn.op_str:
        try:
            bs = insn.bytes
            if len(bs) >= 7:
                disp = struct.unpack("<i", bs[-4:])[0]
                tgt = insn.address + insn.size + disp
                peek = data[tgt-ib:tgt-ib+48]
                # Show both ASCII-null and wide decoding
                s_a = peek.split(b'\x00', 1)[0]
                s_w = peek[::2].split(b'\x00', 1)[0]
                label=""
                if all(32<=c<127 for c in s_a) and len(s_a) >= 3:
                    label = f"A={s_a!r}"
                elif all(32<=c<127 for c in s_w) and len(s_w) >= 3:
                    label = f"W={s_w!r}"
                else:
                    label = "HEX="+peek[:16].hex()
                leas.append((insn.address, tgt, label))
        except: pass

for a,t,l in leas:
    print(f"  @0x{a:x} lea -> 0x{t:x} {l}")
