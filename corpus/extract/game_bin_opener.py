import pefile, struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(p, fast_load=True)
pe.parse_data_directories()
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = True

# Opener function containing 'game.bin' wide string xref
F_START = 0x1801cc138
F_END   = 0x1801cdcb8

off = F_START - ib
code = data[off:F_END-F_START+off]

# Print only interesting lines: calls, lea refs, cmp with imm, and bytes reading
# Also collect all lea targets
LEA_TARGETS = []
CALLS = []
CMPS = []
MOVIMMs = []
for insn in md.disasm(code, F_START):
    if insn.mnemonic == "lea" and len(insn.operands) >= 2 and insn.operands[1].type == 3:  # mem
        m = insn.operands[1].mem
        if m.base == 0 or m.base == 41:  # 41 == X86_REG_RIP
            disp = m.disp
            tgt = insn.address + insn.size + disp
            LEA_TARGETS.append((insn.address, tgt, insn.op_str))
    if insn.mnemonic == "call":
        CALLS.append((insn.address, insn.op_str))
    if insn.mnemonic in ("cmp","test"):
        CMPS.append((insn.address, insn.op_str))
    if insn.mnemonic == "mov" and insn.op_str.find(",") != -1:
        pass

print("=== LEA RIP targets ===")
# Only show those that land in .rdata / .data
rdata = next(s for s in pe.sections if s.Name.startswith(b'.rdata'))
rdata_lo = ib + rdata.VirtualAddress; rdata_hi = rdata_lo + rdata.Misc_VirtualSize
data_sect_lo = ib + 0x30a000; data_sect_hi = ib + 0x30a000 + 0x76f94
for src, tgt, opstr in LEA_TARGETS:
    if rdata_lo <= tgt < rdata_hi or data_sect_lo <= tgt < data_sect_hi:
        # read a short preview
        try:
            peek = data[tgt-ib:tgt-ib+32]
            # try wide and ascii
            s_a = peek.split(b'\x00',1)[0]
            s_w = peek[::2].split(b'\x00',1)[0]
            label = ""
            if all(32<=c<127 for c in s_a) and len(s_a)>=3:
                label = f"ASCII={s_a!r}"
            elif all(32<=c<127 for c in s_w) and len(s_w)>=3:
                label = f"WIDE={s_w!r}"
            else:
                label = "HEX=" + peek.hex()
            print(f"  lea @0x{src:x} -> 0x{tgt:x}  {label}")
        except: pass

print("\n=== CALLS (first 50) ===")
for a,op in CALLS[:50]:
    print(f"  @0x{a:x} call {op}")

print("\n=== CMPS first 50 ===")
for a,op in CMPS[:50]:
    print(f"  @0x{a:x} cmp {op}")

