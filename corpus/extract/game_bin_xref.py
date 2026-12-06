import pefile, struct, re
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(p, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()

targets = {
    "game.bin_W"                  : 0x180304524,
    "Hash_Catalogue_not_found"    : 0x1802ee300,
    "Corrupt_Hash_Catalogue"      : 0x1802ee330,
    "EAC_index_cert_revoked"      : 0x1802ee360,
    "Unknown_file_version"        : 0x1802ee380,
    "Missing_required"            : 0x1802ee3a0,
    "Unknown_game_file"           : 0x1802ee3c0,
    "Untrusted_system_file"       : 0x1802ee3e0,
    "Forbidden_module"            : 0x1802ee400,
    "Forbidden_tool"              : 0x1802ee431,
    "Could_not_locate_exec"       : 0x1802ee4d0,
    "executable_not_hashed"       : 0x18030395a,
}

# Look for 'lea reg, [rip+disp32]' where imm32 encodes the target address
# or absolute 64-bit references inside .text/.rdata

def find_rip_refs(target_va):
    hits = []
    # 'lea r/m64, [rip+disp32]' → bytes: 48 8d XX disp32  (XX second byte lowbits 101)
    # We'll scan .text for pattern 48 8d .. .. .. .. .. and check if next_rip+disp32 == target_va
    text = pe.sections[0]
    base = text.VirtualAddress
    raw = pe.get_data(base, text.Misc_VirtualSize)
    for i in range(len(raw)-7):
        if raw[i]==0x48 and raw[i+1]==0x8d:
            modrm = raw[i+2]
            if (modrm & 0xC7) == 0x05:  # mod=00, rm=101 → rip-relative
                disp = struct.unpack_from("<i", raw, i+3)[0]
                insn_va = ib + base + i
                next_rip = insn_va + 7
                if next_rip + disp == target_va:
                    hits.append(insn_va)
        if raw[i]==0x4c and raw[i+1]==0x8d:
            modrm = raw[i+2]
            if (modrm & 0xC7) == 0x05:
                disp = struct.unpack_from("<i", raw, i+3)[0]
                insn_va = ib + base + i
                next_rip = insn_va + 7
                if next_rip + disp == target_va:
                    hits.append(insn_va)
    return hits

for name, va in targets.items():
    hits = find_rip_refs(va)
    print(f"{name:35s} @ 0x{va:x}  xrefs: {['0x%x'%h for h in hits]}")
