"""
LoadLibrary a.dll, then directly dump its loaded image memory via
ReadProcessMemory on ourselves. Specifically dump the .data section
and compare to the on-disk version to see what got decrypted.
"""
import ctypes
import ctypes.wintypes as wt
import os
import struct
import pefile

DLL   = r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll"
OUT   = r"C:\Users\user\Downloads\eac\tools\dumps"
os.makedirs(OUT, exist_ok=True)

# Parse the on-disk PE to know section layout
pe = pefile.PE(DLL, fast_load=True)
IB_on_disk = pe.OPTIONAL_HEADER.ImageBase
IMG_SIZE   = pe.OPTIONAL_HEADER.SizeOfImage
sections = []
for s in pe.sections:
    nm = s.Name.rstrip(b'\x00').decode('latin-1', errors='replace')
    sections.append((nm, s.VirtualAddress, s.Misc_VirtualSize))
print(f"[+] a.dll on-disk ImageBase={IB_on_disk:#x}  SizeOfImage={IMG_SIZE:#x}")
for nm, rva, sz in sections:
    print(f"    {nm:12}  RVA {rva:#010x}  size {sz:#x}")

k32 = ctypes.windll.kernel32
k32.LoadLibraryW.restype  = wt.HMODULE
k32.LoadLibraryW.argtypes = [wt.LPCWSTR]
k32.GetProcAddress.restype  = ctypes.c_void_p
k32.GetProcAddress.argtypes = [wt.HMODULE, wt.LPCSTR]

h = k32.LoadLibraryW(DLL)
if not h:
    err = ctypes.get_last_error()
    print(f"[!] LoadLibraryW failed, err={err:#x}")
    exit(1)
print(f"[+] a.dll loaded at runtime base {h:#x}")

# Give DllMain + any TLS callbacks + VM dispatcher time to run
import time
print(f"[+] Sleeping 10s for DLL_PROCESS_ATTACH processing...")
time.sleep(10)
print(f"[+] Woke up — now dumping sections directly from our own address space")

# Dump each section of the LOADED image
on_disk_raw = open(DLL, 'rb').read()
for idx, (nm, rva, vsz) in enumerate(sections):
    runtime_va = h + rva
    try:
        # Read runtime bytes
        buf = (ctypes.c_ubyte * vsz)()
        ctypes.memmove(buf, runtime_va, vsz)
        rt_bytes = bytes(buf)
    except Exception as e:
        print(f"    {nm:12}  READ FAILED: {e}")
        continue
    # Compare to on-disk
    try:
        on_disk_off = next((s.PointerToRawData for s in pe.sections if s.Name.rstrip(b'\x00').decode('latin-1','replace') == nm), None)
        on_disk_bytes = on_disk_raw[on_disk_off:on_disk_off+vsz] if on_disk_off else b''
        if len(on_disk_bytes) < vsz:
            on_disk_bytes = on_disk_bytes + b'\x00' * (vsz - len(on_disk_bytes))
    except Exception:
        on_disk_bytes = b''
    diff_bytes = sum(1 for a, b in zip(rt_bytes, on_disk_bytes) if a != b)
    pct = (100.0 * diff_bytes / vsz) if vsz else 0
    # Write runtime copy
    safe_name = nm.replace('.', '_').strip() or 'unnamed'
    out_path = os.path.join(OUT, f"adll_{idx:02d}_{safe_name}_runtime.bin")
    with open(out_path, 'wb') as f:
        f.write(rt_bytes)
    print(f"    {nm:12}  {vsz:#x} bytes  diff vs disk: {diff_bytes:,}/{vsz:,} ({pct:.1f}%)  -> {out_path}")

    # Special: scan for MZ header or PE header inside the section (indicating b.dll was decrypted here)
    mz_offsets = []
    for i in range(0, len(rt_bytes) - 2, 16):
        if rt_bytes[i:i+2] == b'MZ':
            mz_offsets.append(i)
    if mz_offsets:
        print(f"      !!! Found 'MZ' header at section offsets: {[hex(x) for x in mz_offsets[:10]]}")
        # For each, check if a valid PE signature follows at the expected offset
        for mz_off in mz_offsets[:5]:
            try:
                e_lfanew = struct.unpack_from('<I', rt_bytes, mz_off + 0x3c)[0]
                if 0 < e_lfanew < 0x400:
                    pe_sig = rt_bytes[mz_off + e_lfanew:mz_off + e_lfanew + 4]
                    if pe_sig == b'PE\x00\x00':
                        print(f"         VALID PE header at section offset {mz_off:#x} (e_lfanew={e_lfanew:#x})")
            except Exception:
                pass

print()
print(f"[+] Done — all runtime section dumps in {OUT}")
