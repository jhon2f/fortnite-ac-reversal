#!/usr/bin/env python
"""Search for immediate 0x14000bb97 anywhere in driver (mov rax, imm64 pattern 48 B8 ...)."""
import struct
DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
with open(DRV,"rb") as f: data=f.read()

needle = struct.pack("<Q", 0x14000bb97)
off=0; n=0
while True:
    p = data.find(needle, off)
    if p<0: break
    # back up 2 bytes to look for mov imm64 opcode (48 B8..BF)
    pre = data[max(0,p-2):p]
    print(f"off=0x{p:x}  prev={pre.hex()}  ctx={data[max(0,p-6):p+16].hex()}")
    n+=1; off = p+1
print(f"Total: {n} occurrences of qword 0x14000bb97")

# Also search 32-bit 0xbb97 with leading opcode patterns for 'push imm32', 'mov r32, imm32'
needle32 = struct.pack("<I", 0xbb97)
off=0; n=0
TEXT_RAW, TEXT_SIZE = 0x400, 0x27b464
text = data[TEXT_RAW:TEXT_RAW+TEXT_SIZE]
while True:
    p = text.find(needle32, off)
    if p<0: break
    pre = text[max(0,p-2):p]
    # Filter: must be preceded by a plausible opcode:
    # B8-BF (mov r32,imm32) or 68 (push imm32) or C7 (mov r/m32,imm32)
    if len(pre) and (pre[-1] in range(0xb8,0xc0) or pre[-1] == 0x68 or pre[-1] == 0xc7):
        print(f"  text@0x{0x140000000+0x1000+p:x} pre={pre.hex()} ctx={text[max(0,p-6):p+8].hex()}")
        n+=1
    off=p+1
print(f"Plausible 32-bit imm 0xbb97 refs in .text: {n}")
