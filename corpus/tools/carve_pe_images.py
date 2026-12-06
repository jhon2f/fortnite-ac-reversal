"""
We just dumped a.dll's runtime .data section and found 10 MZ headers.
Carve each as a candidate PE, validate, and match against known EAC binaries.
"""
import os
import struct
import hashlib
import pefile

DUMP = r"C:\Users\user\Downloads\eac\tools\dumps\adll__data_runtime.bin"
OUT  = r"C:\Users\user\Downloads\eac\tools\carved"
os.makedirs(OUT, exist_ok=True)

data = open(DUMP, 'rb').read()
print(f"[+] .data runtime dump size: {len(data):,} bytes")

# Also load known EAC binaries for hash comparison
KNOWN = {
    'adll': r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll',
    'bdll': r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll',
    'sys':  r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys',
    'svc':  r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe',
}
known_sha = {}
for k, p in KNOWN.items():
    b = open(p, 'rb').read()
    known_sha[hashlib.sha256(b).hexdigest()[:16]] = (k, len(b))

# Find every MZ in the dump
hits = []
i = 0
while True:
    i = data.find(b'MZ', i)
    if i == -1: break
    # Check for valid PE header
    try:
        if i + 0x40 > len(data):
            i += 2; continue
        e_lfanew = struct.unpack_from('<I', data, i + 0x3c)[0]
        if 0 < e_lfanew < 0x400 and i + e_lfanew + 4 <= len(data):
            sig = data[i + e_lfanew : i + e_lfanew + 4]
            if sig == b'PE\x00\x00':
                hits.append((i, e_lfanew))
    except Exception:
        pass
    i += 2

print(f"[+] Valid PE candidates (MZ + PE signature match): {len(hits)}")

# For each, parse the headers and extract the full image
carved = []
for idx, (off, e_lfanew) in enumerate(hits):
    try:
        # Parse COFF header fields
        coff_off = off + e_lfanew + 4   # skip 'PE\0\0'
        if coff_off + 20 > len(data): continue
        machine, nsec, timestamp, _ptr_sym, _nsym, opt_size, chars = struct.unpack_from('<HHIIIHH', data, coff_off)
        opt_off = coff_off + 20
        if opt_off + 2 > len(data): continue
        magic = struct.unpack_from('<H', data, opt_off)[0]
        is_pe32plus = (magic == 0x20b)
        # Minimum sanity
        if nsec == 0 or nsec > 96: continue
        if machine not in (0x8664, 0x14c): continue

        # Compute end of PE by walking section headers
        sec_table_off = opt_off + opt_size
        max_raw_end = sec_table_off + nsec * 40  # at least the headers
        for s in range(nsec):
            sh_off = sec_table_off + s * 40
            if sh_off + 40 > len(data): break
            _name = data[sh_off:sh_off+8]
            vsz  = struct.unpack_from('<I', data, sh_off + 8)[0]
            _rva = struct.unpack_from('<I', data, sh_off + 12)[0]
            raw_sz = struct.unpack_from('<I', data, sh_off + 16)[0]
            raw_ptr = struct.unpack_from('<I', data, sh_off + 20)[0]
            if raw_ptr and raw_sz:
                end = raw_ptr + raw_sz
                if end > max_raw_end: max_raw_end = end

        # Carve
        carved_size = max_raw_end
        img = data[off : off + carved_size]
        if len(img) < 1024: continue

        # Save
        machine_str = 'x64' if machine == 0x8664 else 'x86'
        out_path = os.path.join(OUT, f"carved_{idx:02d}_at_{off:08x}_{machine_str}_{nsec}sec_{carved_size:x}B.bin")
        with open(out_path, 'wb') as f: f.write(img)

        # Try pefile parse on the carved image
        parse_ok = False
        exports = []
        try:
            cpe = pefile.PE(data=img, fast_load=True)
            parse_ok = True
            if hasattr(cpe, 'DIRECTORY_ENTRY_EXPORT'):
                for exp in cpe.DIRECTORY_ENTRY_EXPORT.symbols[:10]:
                    exports.append(exp.name.decode() if exp.name else f'ord_{exp.ordinal}')
        except Exception as e:
            pass

        sha16 = hashlib.sha256(img).hexdigest()[:16]
        known_match = known_sha.get(sha16, None)
        exp_str = ', '.join(exports[:5]) if exports else '(no exports / unparsed)'
        print(f"  [{idx:02d}] offset {off:#08x}  size {carved_size:#x}  {machine_str}  {nsec} sect  pefile={'OK' if parse_ok else 'FAIL'}")
        print(f"       sha256[:16]={sha16}  exports: {exp_str}")
        if known_match:
            print(f"       *** MATCHES KNOWN {known_match[0]} ({known_match[1]} bytes) ***")
        print(f"       -> {out_path}")
        carved.append({'idx': idx, 'off': off, 'size': carved_size, 'nsec': nsec,
                        'machine': machine_str, 'sha16': sha16, 'exports': exports,
                        'parse_ok': parse_ok, 'known_match': known_match,
                        'path': out_path})
    except Exception as e:
        print(f"  [{idx:02d}] offset {off:#x}: carve failed: {e}")

print()
print(f"[+] {len(carved)} images carved to {OUT}")

# Save manifest
import json
with open(os.path.join(OUT, '_manifest.json'), 'w') as f:
    json.dump(carved, f, indent=2, default=str)
print(f"[+] Manifest -> {os.path.join(OUT, '_manifest.json')}")
