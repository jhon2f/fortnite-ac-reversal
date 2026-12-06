#!/usr/bin/env python3
"""Hunt IPC primitives in launcher + installed svc."""
import re

BINS = [
    (r'C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe', 'Launcher'),
    (r'C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe', 'InstalledSvc'),
]

GLOBAL = bytes.fromhex('476c6f62616c5c')   # Global\
LOCAL  = bytes.fromhex('4c6f63616c5c')      # Local\
DEVICE = bytes.fromhex('5c4465766963655c')  # \Device\
EVENT_SRC = bytes.fromhex('5c535953544547')  # SYSTEG - partial match for registry EventLog path

for path, label in BINS:
    raw = open(path, 'rb').read()
    print(f'\n=== {label} ===')
    for prefix, pname in [(GLOBAL, 'Global\\'), (LOCAL, 'Local\\'), (DEVICE, '\\Device\\')]:
        seen = set()
        # ASCII
        for m in re.finditer(re.escape(prefix), raw):
            off = m.end()
            end = off
            while end < len(raw) and 0x20 <= raw[end] < 0x7f and raw[end] != 0:
                end += 1
            name = raw[m.start():end].decode('latin-1', errors='replace')
            if 5 < len(name) < 100 and name not in seen:
                seen.add(name)
                print(f'  [{pname} ASCII] {name}')
        # UTF-16LE
        u16 = b''.join(bytes([b, 0]) for b in prefix)
        for m in re.finditer(re.escape(u16), raw):
            off = m.start()
            end = m.end()
            while end + 1 < len(raw) and raw[end+1] == 0 and 0x20 <= raw[end] < 0x7f:
                end += 2
            name = raw[off:end].decode('utf-16-le', errors='replace').replace('\x00', '')
            if 5 < len(name) < 100 and name not in seen:
                seen.add(name)
                print(f'  [{pname} UTF-16] {name}')
