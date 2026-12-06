#!/usr/bin/env python
"""Find callers of inflate decoder at 0x14000bb97 and 0x14000db50/0x14000da90."""
import sys, struct, os

DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
# image base from pe.json inspection; standard 0x140000000
IMG_BASE = 0x140000000
# section: .text VA=0x1000 size=0x27b464 raw=0x400 rawsize=0x27b600
TEXT_VA   = 0x1000
TEXT_SIZE = 0x27b464
TEXT_RAW  = 0x400

TARGETS = [0x14000bb97, 0x14000db50, 0x14000da90]

with open(DRV,"rb") as f:
    data = f.read()

text = data[TEXT_RAW:TEXT_RAW+TEXT_SIZE]
tbase = IMG_BASE + TEXT_VA  # 0x140001000

def find_rel32_calls_to(target_va):
    hits = []
    tgt = target_va
    # scan text for E8 (call rel32) and E9 (jmp rel32)
    for i in range(0, len(text)-5):
        b = text[i]
        if b == 0xE8 or b == 0xE9:
            rel = struct.unpack_from("<i", text, i+1)[0]
            src_va = tbase + i
            dst_va = (src_va + 5 + rel) & 0xFFFFFFFFFFFFFFFF
            if dst_va == tgt:
                hits.append((src_va, b))
    return hits

for t in TARGETS:
    hits = find_rel32_calls_to(t)
    print(f"=== callers of 0x{t:x} ({len(hits)} hits) ===")
    for va,op in hits[:60]:
        tag = "CALL" if op==0xE8 else "JMP "
        print(f"  {tag} from 0x{va:x}")
