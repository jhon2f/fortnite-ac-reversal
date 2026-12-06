import pefile
pe = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
image_base = pe.OPTIONAL_HEADER.ImageBase
print(f"ImageBase=0x{image_base:x}")
print(f"NumberOfSections={pe.FILE_HEADER.NumberOfSections}")
for s in pe.sections:
    print(f"  {s.Name.decode(errors='ignore').strip(chr(0)):10s} VA=0x{image_base+s.VirtualAddress:x} RVA=0x{s.VirtualAddress:x} VSize=0x{s.Misc_VirtualSize:x} Raw=0x{s.SizeOfRawData:x} Char=0x{s.Characteristics:x}")

print("\n--- IMPORTS ---")
if hasattr(pe, 'DIRECTORY_ENTRY_IMPORT'):
    for ent in pe.DIRECTORY_ENTRY_IMPORT:
        print(f"DLL: {ent.dll.decode()}")
        for imp in ent.imports:
            name = imp.name.decode() if imp.name else f"ord_{imp.ordinal}"
            print(f"  IAT=0x{imp.address:x} RVA=0x{imp.address-image_base:x}  {name}")
else:
    print("NO IMPORTS DIRECTORY")

# check for Cm, Ob in the strings portion
raw = open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",'rb').read()
import re
pat = re.compile(rb'(?:Cm|Ob|Ps|Zw|Mm|Ex|Ke|Rtl|Io|Fl)[A-Za-z]{4,40}')
hits = pat.findall(raw)
unique = sorted(set(h.decode('ascii','ignore') for h in hits))
print(f"\nPlaintext Nt-like API name candidates: {len(unique)}")
for u in unique[:200]:
    print(f"  {u}")
