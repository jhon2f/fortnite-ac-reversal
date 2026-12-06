#!/usr/bin/env python
import json, struct

DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
IMG_BASE = 0x140000000

with open(DRV,"rb") as f:
    data = f.read()

d = json.load(open(r"C:\Users\user\Downloads\eac\extract\driver\pdata_funcs.json"))
funcs = d["functions"]

targets = [0xbb97, 0xdb50, 0xda90, 0x4ef0]
for t in targets:
    best = None
    for e in funcs:
        if e["begin_rva"] <= t < e["end_rva"]:
            best = e
            break
    print(f"0x{IMG_BASE+t:x}: pdata={best}")

# Find the pdata entry starting at 0xbb97
print("\npdata entries starting at 0xa000..0xf000:")
for e in funcs:
    if 0xa000 <= e["begin_rva"] <= 0xf000:
        print(f"  begin_rva=0x{e['begin_rva']:x} end=0x{e['end_rva']:x} size={e['size']}")

