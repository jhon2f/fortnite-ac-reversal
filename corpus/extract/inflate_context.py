#!/usr/bin/env python
"""Dig deeper: pdata entry for inflate fn, imports (RtlDecompressBuffer etc), and search for IOCTL/dispatch tables holding fn ptr."""
import struct, os, json

DRV = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
IMG_BASE = 0x140000000

with open(DRV,"rb") as f:
    data = f.read()

# pdata section
# load pdata from pe.json
with open(r"C:\Users\user\Downloads\eac\extract\driver\pe.json") as f:
    pe = json.load(f)

# find pdata
pdata_sec = None
for s in pe["sections"]:
    if s["name"] == ".pdata":
        pdata_sec = s
# not present - look at exception-dir via NT headers; check the 4th unnamed section
# Actually pdata info is in a json already:
pdfile = r"C:\Users\user\Downloads\eac\extract\driver\pdata_funcs.json"
with open(pdfile) as f:
    pd = json.load(f)
# find entry that contains 0x14000bb97
target_offsets = [0xbb97, 0xdb50, 0xda90]
for off in target_offsets:
    va = IMG_BASE + off
    for e in pd:
        begin = e.get("BeginAddress") or e.get("begin") or e.get("Begin")
        end = e.get("EndAddress") or e.get("end") or e.get("End")
        if begin is None: continue
        bva = IMG_BASE + (begin if isinstance(begin,int) else int(begin,16))
        eva = IMG_BASE + (end   if isinstance(end  ,int) else int(end  ,16))
        if bva <= va < eva:
            print(f"0x{va:x} inside pdata entry [0x{bva:x} .. 0x{eva:x}] size=0x{eva-bva:x}")
            break
    else:
        print(f"0x{va:x} NOT in any pdata entry")

# also print first pdata entries for context
print("\nFirst pdata entries covering 0x14000a000..0x14000f000:")
cnt = 0
for e in pd:
    begin = e.get("BeginAddress") or e.get("begin") or e.get("Begin")
    end = e.get("EndAddress") or e.get("end") or e.get("End")
    if begin is None: continue
    b = begin if isinstance(begin,int) else int(begin,16)
    en = end if isinstance(end,int) else int(end,16)
    bva = IMG_BASE + b
    eva = IMG_BASE + en
    if 0x14000a000 <= bva <= 0x14000f000:
        print(f"  [0x{bva:x} .. 0x{eva:x}] size=0x{eva-bva:x}")
        cnt += 1
        if cnt > 25: break
