import pefile, capstone

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
image_base = p.OPTIONAL_HEADER.ImageBase

def va_to_off(va):
    rva = va - image_base
    for s in p.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + s.Misc_VirtualSize:
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return None

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
with open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", "rb") as f:
    data = f.read()

# Check 0x14017d886 for VMP preamble multipliers
va = 0x14017d886
off = va_to_off(va)
print(f"0x{va:x} first 40 insns (post-jmp - dead code or reachable?):")
code = data[off:off+600]
for i, ins in enumerate(md.disasm(code, va)):
    if i >= 40: break
    print(f"  0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")

# Verify the 45 encrypted .rdata loads target rip-relative .rdata (not .data)
print("\nFirst rip-relative load target: ")
# At 0x140087820 bytes = 48 8B 15 99 20 29 00 -> RIP after = 0x140087827 + 0x292099 = 0x1403198C0
target = 0x140087827 + 0x292099
print(f"  0x140087820 target = 0x{target:x}")
# which section?
for s in p.sections:
    base = image_base + s.VirtualAddress
    if base <= target < base + s.Misc_VirtualSize:
        print(f"  -> in section {s.Name.decode(errors='replace').strip(chr(0))}")
        break

# Check for computed-call site at 0x140087b84
va = 0x140087b84
off = va_to_off(va)
print(f"\nAround claimed computed-call 0x{va:x}:")
for i, ins in enumerate(md.disasm(data[off-20:off+40], va-20)):
    if i >= 15: break
    print(f"  0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")

# Check whether [rbp+0xB8] is written early in devctrl (saved IRP?)
va = 0x1400877c5
off = va_to_off(va)
print(f"\nSearching first 300 insns of 0x{va:x} for writes to [rbp+0xB8] or [rbp-0xB8]:")
for i, ins in enumerate(md.disasm(data[off:off+3600], va)):
    if i >= 300: break
    if 'rbp' in ins.op_str and '0xb8' in ins.op_str.lower() and ins.mnemonic == 'mov':
        print(f"  0x{ins.address:x}: {ins.mnemonic} {ins.op_str}")
