#!/usr/bin/env python
"""Scan .text for RIP-relative LEA / MOV / CMP that would compute addr of 0x14000bb97 (the inflate fn entry)."""
import struct

DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
IMG_BASE = 0x140000000
TEXT_RAW, TEXT_VA, TEXT_SIZE = 0x400, 0x1000, 0x27b464
with open(DRV,"rb") as f: data=f.read()
text = data[TEXT_RAW:TEXT_RAW+TEXT_SIZE]
tbase = IMG_BASE + TEXT_VA
TARGETS = {0x14000bb97, 0x14000db50, 0x14000da90, 0x140004ef0}
# scan every byte for 32-bit signed disp s.t. (va + instr_len + disp) in TARGETS, for instr_len of 7 (lea/mov r64,[rip+disp]) and 6 (cmp/mov [rip+disp], etc.)
# Also try 5 (just rel32 after single-byte opcode)
hits = []
for il in (5,6,7):
    for i in range(0, len(text)-il):
        disp = struct.unpack_from("<i", text, i+il-4)[0]
        src_va = tbase + i
        dst = (src_va + il + disp) & 0xFFFFFFFFFFFFFFFF
        if dst in TARGETS:
            # look at preceding bytes for sanity
            prefix = text[i:i+il].hex()
            hits.append((src_va, il, dst, prefix, text[max(0,i-4):i].hex()))

print(f"Potential RIP-relative references into inflate entry points ({len(hits)}):")
for h in hits[:40]:
    print(f"  src=0x{h[0]:x} il={h[1]} -> 0x{h[2]:x}  bytes={h[3]}  prev={h[4]}")

# Also search entire file for the 32-bit RVA 0xbb97 (little endian) in .data/.rdata
RDATA_RAW, RDATA_VA, RDATA_SIZE = 0x27ba00, 0x27d000, 0xa9834
DATA_RAW, DATA_VA, DATA_SIZE = 0x325400, 0x327000, 0x50d30
SECS = [(".rdata", RDATA_VA, RDATA_SIZE, RDATA_RAW),(".data", DATA_VA, DATA_SIZE, DATA_RAW)]

print("\nSearch other sections for RVA 32-bit 0x0000bb97, 0x0000db50, 0x0000da90, 0x00004ef0 or qword IMG+rva:")
for name,va,vs,raw in SECS:
    sec = data[raw:raw+min(vs,len(data)-raw)]
    for t in (0xbb97, 0xdb50, 0xda90, 0x4ef0):
        packed = struct.pack("<I", t)
        off=0; hits=[]
        while True:
            p = sec.find(packed, off)
            if p<0: break
            # Ensure dword-aligned
            hits.append((va+p, data[raw+max(0,p-4):raw+p+8].hex()))
            off = p+1
        if hits:
            print(f"  [{name}] RVA 0x{t:x}: {len(hits)} occurrences")
            for v,ctx in hits[:5]:
                print(f"    at 0x{IMG_BASE+v:x}  context={ctx}")
