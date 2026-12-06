#!/usr/bin/env python3
"""
Stage 2 analysis — deep dives that stage 1 extraction doesn't cover.

Per binary, produces:
  stage2/debug_record.txt   - raw bytes of debug directory + decoded RSDS
  stage2/imports_detail.txt - every import with address + hint
  stage2/vm_deep.txt        - VM analysis on named sections + monster section identification
  stage2/vm_entries.json    - CALL/JMP sites from .text into monster section (precise)
  stage2/section_slices.txt - entropy histogram per 4KB of each section (identifies boundaries)
  stage2/driver_ioctls.txt  - CTL_CODE candidates (IRP_MJ_DEVICE_CONTROL dispatch)
  stage2/function_classifier.json - per-function: has_import_call, has_vm_call, call_depth, contains_hash_constant
  stage2/payload_signature.txt - deep scan of packed.dll .data for embedded PE within
"""
import os, sys, json, struct, re, hashlib, math
from pathlib import Path
from collections import Counter, defaultdict
import pefile, capstone

if len(sys.argv) < 3:
    print("Usage: python stage2.py <binary> <outdir>", file=sys.stderr)
    sys.exit(1)

BIN = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

raw = BIN.read_bytes()
pe = pefile.PE(data=raw, fast_load=False)
pe.parse_data_directories()

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

# -------- 1. raw debug record bytes --------
print("[+] debug record raw bytes", flush=True)
dbg_dir = pe.OPTIONAL_HEADER.DATA_DIRECTORY[6]
with (OUT / "debug_record.txt").open("w") as f:
    f.write(f"IMAGE_DIRECTORY_ENTRY_DEBUG  VA={dbg_dir.VirtualAddress:#x}  Size={dbg_dir.Size:#x}\n\n")
    if hasattr(pe, "DIRECTORY_ENTRY_DEBUG"):
        for dbg in pe.DIRECTORY_ENTRY_DEBUG:
            s = dbg.struct
            f.write(f"IMAGE_DEBUG_DIRECTORY\n")
            f.write(f"  Characteristics:  {s.Characteristics:#x}\n")
            f.write(f"  TimeDateStamp:    {s.TimeDateStamp:#x}\n")
            f.write(f"  MajorVersion:     {s.MajorVersion}\n")
            f.write(f"  MinorVersion:     {s.MinorVersion}\n")
            f.write(f"  Type:             {s.Type} ({pefile.DEBUG_TYPE.get(s.Type, '?')})\n")
            f.write(f"  SizeOfData:       {s.SizeOfData:#x}\n")
            f.write(f"  AddressOfRawData: {s.AddressOfRawData:#x}\n")
            f.write(f"  PointerToRawData: {s.PointerToRawData:#x}\n")
            # dump raw bytes
            if s.PointerToRawData and s.SizeOfData:
                data = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfData]
                f.write(f"\n  Raw hex ({s.SizeOfData} bytes):\n")
                for i in range(0, len(data), 16):
                    chunk = data[i:i+16]
                    hex_part = " ".join(f"{b:02x}" for b in chunk)
                    asc = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
                    f.write(f"    {i:04x}  {hex_part:<48s}  {asc}\n")
                # try to decode as CodeView RSDS
                if len(data) >= 24 and data[:4] == b"RSDS":
                    guid1, guid2, guid3 = struct.unpack("<IHH", data[4:12])
                    guid4 = data[12:20]
                    age = struct.unpack("<I", data[20:24])[0]
                    pdb = data[24:].rstrip(b"\x00").decode("latin-1", errors="replace")
                    f.write(f"\n  Decoded RSDS:\n")
                    f.write(f"    GUID: {guid1:08x}-{guid2:04x}-{guid3:04x}-{guid4[:2].hex()}-{guid4[2:].hex()}\n")
                    f.write(f"    Age: {age}\n")
                    f.write(f"    PDB: '{pdb}'  (len={len(pdb)})\n")
            f.write("\n")

# -------- 2. imports (detailed) --------
print("[+] imports detail", flush=True)
with (OUT / "imports_detail.txt").open("w") as f:
    if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
        for lib in pe.DIRECTORY_ENTRY_IMPORT:
            libname = lib.dll.decode("latin-1") if isinstance(lib.dll, bytes) else lib.dll
            f.write(f"\n=== {libname} ===\n")
            for imp in lib.imports:
                name = imp.name.decode("latin-1", errors="replace") if imp.name else f"ordinal_{imp.ordinal}"
                hint = imp.hint if hasattr(imp, "hint") else None
                bound = imp.bound if hasattr(imp, "bound") else None
                f.write(f"  {name}  addr={hex(imp.address) if imp.address else '-'}  hint={hint}  bound={bound}\n")

# -------- 3. deep VM analysis: per-section analysis --------
print("[+] per-section VM analysis", flush=True)

def entropy(buf):
    if not buf:
        return 0.0
    c = Counter(buf)
    n = len(buf)
    return -sum((cc/n) * math.log2(cc/n) for cc in c.values())

with (OUT / "vm_deep.txt").open("w") as f:
    # for each section, compute per-4KB entropy
    f.write("# Per-section 4KB entropy histogram (identifies encrypted/VM boundaries)\n")
    for s in pe.sections:
        nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace") or "<unnamed>"
        data = s.get_data()
        vsize = s.Misc_VirtualSize
        is_exec = bool(s.Characteristics & 0x20000000)
        f.write(f"\n--- SECTION {nm}  VA={s.VirtualAddress:#x}  VSize={vsize:#x}  Raw={s.PointerToRawData:#x}  Exec={is_exec} ---\n")
        f.write(f"  overall_entropy={entropy(data):.4f}\n")
        if vsize > 100_000:
            # bucket entropy per 4KB
            step = 4096
            buckets = []
            for i in range(0, len(data), step):
                buckets.append(entropy(data[i:i+step]))
            avg = sum(buckets)/len(buckets)
            mn, mx = min(buckets), max(buckets)
            f.write(f"  4KB buckets: n={len(buckets)}  min={mn:.3f}  max={mx:.3f}  avg={avg:.3f}\n")
            # find big transitions (section boundaries within section)
            transitions = []
            for i in range(1, len(buckets)):
                if abs(buckets[i] - buckets[i-1]) > 1.0:
                    transitions.append((i*step, buckets[i-1], buckets[i]))
            if transitions:
                f.write(f"  entropy transitions (>1.0 delta):\n")
                for off, prev, cur in transitions[:30]:
                    f.write(f"    @{off:#x}  {prev:.3f} -> {cur:.3f}\n")

# -------- 4. VM entries: CALLs from .text into monster/unnamed-exec sections --------
print("[+] VM entry call sites", flush=True)
# Find monster section = large exec section that is NOT .text and has lots of code
monster_sections = []
text_section = None
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace") or "<unnamed>"
    is_exec = bool(s.Characteristics & 0x20000000)
    vsize = s.Misc_VirtualSize
    if nm == ".text":
        text_section = s
    elif is_exec and vsize > 50_000:
        monster_sections.append((nm, s))

vm_entries = []
if text_section and monster_sections:
    text_data = text_section.get_data()
    text_base = pe.OPTIONAL_HEADER.ImageBase + text_section.VirtualAddress
    try:
        for ins in md.disasm(text_data, text_base):
            if ins.mnemonic in ("call", "jmp") and len(ins.operands) == 1:
                op = ins.operands[0]
                if op.type == capstone.x86.X86_OP_IMM:
                    tgt = op.imm
                    tgt_rva = tgt - pe.OPTIONAL_HEADER.ImageBase
                    for mname, ms in monster_sections:
                        if ms.VirtualAddress <= tgt_rva < ms.VirtualAddress + ms.Misc_VirtualSize:
                            vm_entries.append({
                                "src_va": hex(ins.address),
                                "src_rva": hex(ins.address - pe.OPTIONAL_HEADER.ImageBase),
                                "mnem": ins.mnemonic,
                                "tgt_va": hex(tgt),
                                "tgt_rva": hex(tgt_rva),
                                "tgt_section": mname,
                            })
                            break
    except Exception as e:
        print(f"disasm err: {e}", file=sys.stderr)

with (OUT / "vm_entries.json").open("w") as f:
    json.dump({
        "monster_sections": [(n, hex(s.VirtualAddress), hex(s.Misc_VirtualSize)) for n, s in monster_sections],
        "entries": vm_entries,
        "count": len(vm_entries),
    }, f, indent=2)

with (OUT / "vm_entries.txt").open("w") as f:
    f.write(f"# VM-entry call/jmp sites: {len(vm_entries)}\n")
    f.write(f"# monster sections: {[n for n, _ in monster_sections]}\n\n")
    for e in vm_entries[:500]:
        f.write(f"  {e['src_va']}  {e['mnem']}  ->  {e['tgt_va']}  ({e['tgt_section']})\n")
    if len(vm_entries) > 500:
        f.write(f"\n  ... +{len(vm_entries)-500} more entries\n")

# -------- 5. IOCTL CTL_CODE candidates (driver) --------
print("[+] IOCTL CTL_CODE candidates", flush=True)
# CTL_CODE format: ((DeviceType << 16) | (Access << 14) | (Function << 2) | Method)
# Common driver device types: FILE_DEVICE_UNKNOWN=0x22, FILE_DEVICE_NETWORK=0x12
# Many EAC IOCTLs use method METHOD_BUFFERED=0 or METHOD_NEITHER=3
# Pattern: dw & 0xffff == func*4 | method, dw >> 16 == device_type
# We scan code .text for 32-bit CMP constants in likely IOCTL dispatch locations
ioctl_hits = []
if ".text" in [s.Name.rstrip(b"\x00").decode("latin-1", errors="replace") for s in pe.sections]:
    # heuristic: scan for cmp eax, 0x22xxxxxx patterns (FILE_DEVICE_UNKNOWN=0x22)
    for s in pe.sections:
        nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
        if nm != ".text":
            continue
        text_data = s.get_data()
        # 3d XX XX XX XX = cmp eax, imm32
        for m in re.finditer(rb"\x3d([\x00-\xff]{4})", text_data):
            imm = struct.unpack("<I", m.group(1))[0]
            dev = imm >> 16
            # filter to FILE_DEVICE_* range (0x00-0x7F) with sensible method
            method = imm & 3
            function = (imm >> 2) & 0xFFF
            if dev in (0x22, 0x12, 0x23, 0x24, 0x30) and function > 0:
                ioctl_hits.append({"offset": s.PointerToRawData + m.start(), "imm": hex(imm), "device": hex(dev), "function": hex(function), "method": method})
        # 81 F8 XX XX XX XX = cmp eax, imm32 (alt)
        for m in re.finditer(rb"\x81\xf8([\x00-\xff]{4})", text_data):
            imm = struct.unpack("<I", m.group(1))[0]
            dev = imm >> 16
            method = imm & 3
            function = (imm >> 2) & 0xFFF
            if dev in (0x22, 0x12, 0x23, 0x24, 0x30) and function > 0:
                ioctl_hits.append({"offset": s.PointerToRawData + m.start(), "imm": hex(imm), "device": hex(dev), "function": hex(function), "method": method})
        break

# de-dupe by imm
seen = set()
uniq = []
for h in ioctl_hits:
    if h["imm"] in seen:
        continue
    seen.add(h["imm"])
    uniq.append(h)

with (OUT / "driver_ioctls.txt").open("w") as f:
    f.write(f"# IOCTL CTL_CODE candidates (32-bit cmp imm32 patterns in .text): {len(uniq)}\n")
    f.write(f"# format: imm = (DeviceType<<16)|(Access<<14)|(Function<<2)|Method\n\n")
    for h in sorted(uniq, key=lambda x: int(x["imm"], 16)):
        f.write(f"  @{h['offset']:#x}  IOCTL={h['imm']}  device={h['device']}  func={h['function']}  method={h['method']}\n")

# -------- 6. function classifier --------
print("[+] function classifier", flush=True)
# For each function from .pdata: does it call imports? does it call into VM? what's its size?
pdata_section = None
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    if nm == ".pdata":
        pdata_section = s
        break

func_classifications = []
if pdata_section:
    pdata_data = pdata_section.get_data()[:pdata_section.Misc_VirtualSize]
    funcs = []
    for i in range(0, len(pdata_data) - 11, 12):
        begin, end, unwind = struct.unpack("<III", pdata_data[i:i+12])
        if begin == 0 and end == 0:
            continue
        funcs.append((begin, end))

    import_vas = set()
    if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
        for lib in pe.DIRECTORY_ENTRY_IMPORT:
            for imp in lib.imports:
                if imp.address:
                    import_vas.add(imp.address)

    monster_ranges = [(ms.VirtualAddress + pe.OPTIONAL_HEADER.ImageBase, ms.VirtualAddress + ms.Misc_VirtualSize + pe.OPTIONAL_HEADER.ImageBase) for n, ms in monster_sections]

    def rva_off(rva):
        for s in pe.sections:
            vs = max(s.Misc_VirtualSize, s.SizeOfRawData)
            if s.VirtualAddress <= rva < s.VirtualAddress + vs:
                return rva - s.VirtualAddress + s.PointerToRawData
        return None

    for begin, end in funcs:
        off = rva_off(begin)
        if off is None:
            continue
        size = end - begin
        # disasm first 2KB
        slice_len = min(size, 2048) if size > 0 else 2048
        code = raw[off:off+slice_len]
        has_import = False
        has_vm_call = False
        has_murmur = False
        has_splitmix = False
        has_hash_constant = False
        try:
            for ins in md.disasm(code, pe.OPTIONAL_HEADER.ImageBase + begin):
                if ins.mnemonic == "call" and ins.operands:
                    op = ins.operands[0]
                    if op.type == capstone.x86.X86_OP_MEM and op.mem.base == capstone.x86.X86_REG_RIP:
                        tgt = ins.address + ins.size + op.mem.disp
                        if tgt in import_vas:
                            has_import = True
                    elif op.type == capstone.x86.X86_OP_IMM:
                        tgt = op.imm
                        for lo, hi in monster_ranges:
                            if lo <= tgt < hi:
                                has_vm_call = True
                                break
                # check for hash constants in immediate operands
                for op in ins.operands:
                    if op.type == capstone.x86.X86_OP_IMM:
                        if op.imm == 0xFF51AFD7ED558CCD:
                            has_murmur = True
                            has_hash_constant = True
                        elif op.imm == 0x94D049BB133111EB:
                            has_splitmix = True
                            has_hash_constant = True
        except Exception:
            pass

        func_classifications.append({
            "rva": hex(begin),
            "size": size,
            "import_call": has_import,
            "vm_call": has_vm_call,
            "has_murmur_const": has_murmur,
            "has_splitmix_const": has_splitmix,
        })

with (OUT / "function_classifier.json").open("w") as f:
    json.dump(func_classifications, f, indent=2)

# summary stats
stats = {
    "total": len(func_classifications),
    "with_import_call": sum(1 for x in func_classifications if x["import_call"]),
    "with_vm_call": sum(1 for x in func_classifications if x["vm_call"]),
    "with_murmur": sum(1 for x in func_classifications if x["has_murmur_const"]),
    "with_splitmix": sum(1 for x in func_classifications if x["has_splitmix_const"]),
    "pure_nonvm_nohash": sum(1 for x in func_classifications if not x["vm_call"] and not x["has_murmur_const"] and not x["has_splitmix_const"]),
}
with (OUT / "function_classifier_stats.txt").open("w") as f:
    f.write(json.dumps(stats, indent=2))

# -------- 7. packed .data payload: embedded PE header scan with strict validation --------
print("[+] packed payload deep scan", flush=True)
with (OUT / "payload_signature.txt").open("w") as f:
    # look for MZ followed by valid-looking PE header
    for m in re.finditer(rb"MZ", raw):
        off = m.start()
        try:
            e_lfanew = struct.unpack("<I", raw[off+0x3c:off+0x40])[0]
            if 0 < e_lfanew < 0x10000:
                if raw[off+e_lfanew:off+e_lfanew+4] == b"PE\x00\x00":
                    machine = struct.unpack("<H", raw[off+e_lfanew+4:off+e_lfanew+6])[0]
                    numsec = struct.unpack("<H", raw[off+e_lfanew+6:off+e_lfanew+8])[0]
                    tds = struct.unpack("<I", raw[off+e_lfanew+8:off+e_lfanew+12])[0]
                    if machine in (0x14c, 0x8664, 0xaa64) and 1 <= numsec <= 32:
                        f.write(f"EMBEDDED PE @ {off:#x}  machine={machine:#x}  numsec={numsec}  tds={tds:#x}\n")
        except Exception:
            pass

print("[+] stage2 done", flush=True)
