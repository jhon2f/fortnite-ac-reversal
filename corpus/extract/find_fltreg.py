import pefile, struct

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase
print("ImageBase:", hex(IB))

# Find FltRegisterFilter in imports
for entry in p.DIRECTORY_ENTRY_IMPORT:
    dll = entry.dll.decode()
    for imp in entry.imports:
        if imp.name and b'Flt' in imp.name:
            print(f"  {dll} -> {imp.name.decode()} @ IAT VA={hex(imp.address)}")
