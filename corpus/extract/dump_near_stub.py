import pefile, struct

p = pefile.PE(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys", fast_load=True)
p.parse_data_directories()
IB = p.OPTIONAL_HEADER.ImageBase

# FltRegisterFilter stub at 0x14027c400 (jmp to IAT 0x14031de78)
# .rdata is 0x14027d000..0x140326a00
# Dump some .rdata regions around candidate FLT_REGISTRATION layout
# FLT_REGISTRATION header:
#   USHORT Size, USHORT Version, ULONG Flags
#   PVOID Context, PVOID OpReg, PVOID UnloadCb, PVOID InstanceSetup, ...
# OpReg table entries: UCHAR MajorFunction, UCHAR Flags[3], PVOID PreOp, PVOID PostOp, PVOID Reserved1

# Find pattern of 2 bytes "Size" where likely value is 0x50..0x60, Version 0x100
# Then 32-bit Flags
# Followed by pointers

# Search for pattern: pair of code-pointers to text section
# OR find PVOID OpReg -> array ends with IRP_MJ_OPERATION_END (0x80)

# Scan .rdata for 0x80 byte followed by zeros
for s in p.sections:
    name = s.Name.rstrip(b'\x00').decode(errors='ignore')
    if name != '.rdata': continue
    va = IB + s.VirtualAddress
    data = s.get_data()
    # Look for FLT_OPERATION_REGISTRATION table: starts with a "major function" byte (0..0x3F usually), stride 24 bytes (1 + 3 flag + 8 + 8 + 8 wait no - UCHAR + UCHAR + USHORT Flags = 4 bytes? actually UCHAR MajorFunction then FLT_OPERATION_REGISTRATION_FLAGS 32-bit, then 3 PVOIDs = 1 + 3 + 24 = 28? let me think. Actually it's aligned to 8)
    # Entry layout:
    #   UCHAR MajorFunction      (+0)
    #   UCHAR Flags[3] = padding (+1..+3)  // actually ULONG Flags
    #   // 4 bytes padding to 8
    #   PVOID PreOp              (+8)
    #   PVOID PostOp             (+16)
    #   PVOID Reserved1          (+24)
    # stride = 32
    # The table ends with sentinel: {IRP_MJ_OPERATION_END (0x80), 0, 0, 0, 0}
    sentinel = struct.pack("<I", 0x80) + b'\x00' * 28
    idx = 0
    while True:
        pos = data.find(sentinel, idx)
        if pos < 0: break
        print(f"  possible FLT_OPREG table end @ {hex(va+pos)} (sentinel 0x80 + 28 zeros)")
        idx = pos + 1

