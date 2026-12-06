#!/usr/bin/env python3
"""
extract_stub_bytes_v2.py - read stub bytes from adll_loaded.dmp by directly
walking memory64 stream entries.
"""
from __future__ import annotations
import os, struct, sys
from minidump.minidumpfile import MinidumpFile
import pefile

DUMP = r"C:\Users\user\Downloads\eac\tools\dumps\adll_loaded.dmp"
RUNTIME_DATA = r"C:\Users\user\Downloads\eac\tools\dumps\adll__data_runtime.bin"
OUT = r"C:\Users\user\Downloads\eac\ADLL_STUBS_DECODED.md"

POOL_OFFSET_IN_DATA = 0x20cd500
POOL_SCAN_SIZE = 0x30000


def build_memory_map(mdf):
    """Return sorted list of (start_va, end_va, file_offset) tuples."""
    segs = []
    if mdf.memory_segments_64:
        for s in mdf.memory_segments_64.memory_segments:
            segs.append((s.start_virtual_address,
                         s.start_virtual_address + s.size,
                         s.start_file_address))
    elif mdf.memory_segments:
        for s in mdf.memory_segments.memory_segments:
            segs.append((s.start_virtual_address,
                         s.start_virtual_address + s.size,
                         s.start_file_address))
    segs.sort()
    return segs


def read_va(mdf_bytes, segs, va, size):
    """Read `size` bytes at virtual address `va` from dump bytes."""
    import bisect
    starts = [s[0] for s in segs]
    idx = bisect.bisect_right(starts, va) - 1
    if idx < 0: return None
    s_va, e_va, f_off = segs[idx]
    if va < s_va or va + size > e_va:
        return None
    delta = va - s_va
    return mdf_bytes[f_off + delta : f_off + delta + size]


def main() -> int:
    mdf = MinidumpFile.parse(DUMP)
    segs = build_memory_map(mdf)
    print(f"[dmp] {len(segs)} memory segments")
    dump_bytes = open(DUMP, "rb").read()
    print(f"[dmp] loaded {len(dump_bytes):,} bytes")

    # Find adll's load address
    adll_mod = None
    for m in mdf.modules.modules:
        if "EasyAntiCheat" in (m.name or ""):
            adll_mod = m
            break
    print(f"[dmp] adll base={hex(adll_mod.baseaddress)}, size={hex(adll_mod.size)}")

    # Load pool pointers
    runtime_data = open(RUNTIME_DATA, "rb").read()
    pointers = []
    for off in range(POOL_OFFSET_IN_DATA, min(POOL_OFFSET_IN_DATA + POOL_SCAN_SIZE, len(runtime_data) - 7), 8):
        p = struct.unpack_from("<Q", runtime_data, off)[0]
        if 0x00007FF000000000 <= p <= 0x00007FFFFFFFFFFF:
            pointers.append((off, p))
    print(f"[dmp] {len(pointers)} pool pointers")

    # For each unique pool pointer, read 32 bytes + disassemble to find mov rax, imm64; jmp rax
    from capstone import Cs, CS_ARCH_X86, CS_MODE_64
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    seen = {}
    unresolved = 0
    for off, p in pointers:
        if p in seen: continue
        stub = read_va(dump_bytes, segs, p, 32)
        if not stub:
            unresolved += 1
            continue
        # Look for `48 b8 XX XX XX XX XX XX XX XX ff e0` (movabs rax, imm64; jmp rax)
        # Also variants: 48 b9 rcx, 48 ba rdx, FF 25 for memory-indirect jmp
        api_target = None
        stub_type = "unknown"
        try:
            insns = list(md.disasm(stub, p))
            if insns:
                i0 = insns[0]
                if i0.mnemonic == "movabs" and len(insns) >= 2 and insns[1].mnemonic == "jmp":
                    # Parse imm64 from movabs
                    op = i0.op_str
                    if ", 0x" in op:
                        api_target = int(op.split(", 0x")[-1], 16)
                        stub_type = "movabs+jmp"
                elif i0.mnemonic == "jmp" and i0.op_str.startswith("qword ptr"):
                    stub_type = "indirect jmp"
                elif i0.mnemonic == "jmp":
                    # rel32 jmp
                    try:
                        api_target = int(i0.op_str, 16)
                        stub_type = "rel32 jmp"
                    except: pass
                elif i0.mnemonic == "mov" and "rax" in i0.op_str and ", qword ptr" in i0.op_str:
                    # mov rax, [rip+...] ; jmp rax
                    if len(insns) >= 2 and insns[1].mnemonic == "jmp":
                        stub_type = "rip-relative-load jmp"
        except: pass
        seen[p] = (stub, api_target, stub_type)

    print(f"[dmp] unique pool targets: {len(seen)}")
    print(f"[dmp] unresolved (outside segments): {unresolved}")

    # Classify
    from collections import Counter
    type_counts = Counter(st for _, _, st in seen.values())
    print(f"[dmp] stub type distribution:")
    for t, c in type_counts.most_common():
        print(f"       {c:4d}  {t}")

    # Resolve api_target against loaded modules
    resolved = []
    for ptr_to_stub, (stub_bytes, api_target, st) in seen.items():
        if api_target is None: continue
        # Find module containing api_target
        for m in mdf.modules.modules:
            if m.baseaddress <= api_target < m.baseaddress + m.size:
                rva = api_target - m.baseaddress
                mod_name = os.path.basename(m.name or "?")
                # Try to extract module from dump + read exports
                pe_bytes = read_va(dump_bytes, segs, m.baseaddress, min(m.size, 0x200000))
                if pe_bytes and pe_bytes[:2] == b"MZ":
                    try:
                        pe = pefile.PE(data=pe_bytes, fast_load=True)
                        pe.parse_data_directories(directories=[
                            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]
                        ])
                        name = "?"
                        if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
                            for sym in pe.DIRECTORY_ENTRY_EXPORT.symbols:
                                if sym.address == rva and sym.name:
                                    try: name = sym.name.decode("ascii")
                                    except: pass
                                    break
                            else:
                                # No exact match; find nearest
                                best = min((abs(sym.address - rva), sym.name.decode("ascii","ignore") if sym.name else "?", sym.address)
                                           for sym in pe.DIRECTORY_ENTRY_EXPORT.symbols if sym.name)
                                dist, nm, naddr = best
                                if dist < 0x1000:
                                    name = f"{nm}+0x{rva-naddr:x}" if rva > naddr else f"{nm}-0x{naddr-rva:x}"
                        pe.close()
                        resolved.append((ptr_to_stub, api_target, mod_name, rva, name, st))
                    except Exception as e:
                        resolved.append((ptr_to_stub, api_target, mod_name, rva, f"[parse-fail: {e}]", st))
                else:
                    resolved.append((ptr_to_stub, api_target, mod_name, rva, "[no-PE-header]", st))
                break

    print(f"[dmp] resolved to API names: {len(resolved)}")

    # Write report
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# adll Stub Decoding — API Resolution from Minidump\n\n")
        fh.write(f"Dump: {os.path.basename(DUMP)} ({os.path.getsize(DUMP):,} bytes)\n")
        fh.write(f"adll runtime base: `0x{adll_mod.baseaddress:x}` (size {adll_mod.size:,})\n")
        fh.write(f"Memory segments: {len(segs)}\n")
        fh.write(f"Pool pointers: {len(pointers)}\n")
        fh.write(f"Unique stub targets: **{len(seen)}**\n")
        fh.write(f"Stubs with decodable API pointer: **{sum(1 for _,(_,t,_) in seen.items() if t)}**\n")
        fh.write(f"API-name resolved: **{len(resolved)}**\n\n")

        fh.write("## Stub type distribution\n\n")
        fh.write("| stub type | count |\n|---|---:|\n")
        for t, c in type_counts.most_common():
            fh.write(f"| {t} | {c} |\n")
        fh.write("\n")

        # Dump first 20 unique stubs as raw bytes + disasm
        fh.write("## Raw stub byte-dumps (first 20 unique)\n\n")
        for i, (ptr, (stub, api_target, st)) in enumerate(list(seen.items())[:20]):
            fh.write(f"### Stub #{i+1} @ `0x{ptr:x}` (type={st})\n\n")
            fh.write(f"Raw: `{stub.hex()}`\n\n```asm\n")
            try:
                for j, insn in enumerate(md.disasm(stub, ptr)):
                    if j >= 10: break
                    fh.write(f"0x{insn.address:x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
            except: pass
            fh.write("```\n\n")


        fh.write(f"## Resolved APIs (first 300)\n\n")
        fh.write("| stub VA | API target VA | module | RVA | name | stub type |\n|---|---|---|---|---|---|\n")
        for stub_va, api_va, mod, rva, name, st in resolved[:300]:
            safe = name.replace("|", "\\|")
            fh.write(f"| `0x{stub_va:x}` | `0x{api_va:x}` | `{mod}` | `0x{rva:x}` | `{safe}` | {st} |\n")
        if len(resolved) > 300:
            fh.write(f"\n_(...+{len(resolved)-300} more)_\n")

    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
