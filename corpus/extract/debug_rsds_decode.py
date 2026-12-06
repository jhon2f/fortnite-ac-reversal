#!/usr/bin/env python3
"""
debug_rsds_decode.py - byte-decode IMAGE_DEBUG_DIRECTORY entries per PE.
Extracts every CodeView RSDS record (GUID + age + PDB path), reproducible
build record, VC feature record, POGO record, and any custom entries.
"""

from __future__ import annotations

import os, struct, sys, time
import pefile

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
OUT_MD = os.path.join(EACDIR, "DEBUG_RSDS_DECODE.md")

TYPE_NAMES = {
    0: "UNKNOWN", 1: "COFF", 2: "CODEVIEW", 3: "FPO", 4: "MISC",
    5: "EXCEPTION", 6: "FIXUP", 7: "OMAP_TO_SRC", 8: "OMAP_FROM_SRC",
    9: "BORLAND", 10: "RESERVED10", 11: "CLSID", 12: "VC_FEATURE",
    13: "POGO", 14: "ILTCG", 15: "MPX", 16: "REPRO",
    17: "EX_DLLCHARACTERISTICS", 20: "PDBCHECKSUM",
}


def decode_cv_record(raw: bytes, offset: int, size: int) -> dict:
    """Decode an RSDS/NB10 CodeView record from raw PE bytes."""
    if offset + 4 > len(raw): return {"error": "truncated"}
    sig = raw[offset:offset+4]
    if sig == b"RSDS":
        # RSDS record: 4-byte sig + 16-byte GUID + 4-byte age + null-terminated path
        if offset + 24 > len(raw): return {"error": "RSDS truncated"}
        guid_bytes = raw[offset+4:offset+20]
        # Windows GUID layout: 4-byte LE, 2-byte LE, 2-byte LE, 8-byte BE
        d1 = struct.unpack_from("<I", guid_bytes, 0)[0]
        d2 = struct.unpack_from("<H", guid_bytes, 4)[0]
        d3 = struct.unpack_from("<H", guid_bytes, 6)[0]
        d4 = guid_bytes[8:16]
        guid = f"{{{d1:08X}-{d2:04X}-{d3:04X}-{d4[0]:02X}{d4[1]:02X}-{d4[2]:02X}{d4[3]:02X}{d4[4]:02X}{d4[5]:02X}{d4[6]:02X}{d4[7]:02X}}}"
        age = struct.unpack_from("<I", raw, offset+20)[0]
        # PDB path starts at offset+24, null-terminated
        end = raw.find(b"\x00", offset+24, offset+size)
        if end < 0: end = offset + size
        path = raw[offset+24:end].decode("latin-1", "replace")
        return {"kind": "RSDS", "guid": guid, "age": age, "pdb_path": path}
    elif sig == b"NB10":
        # NB10 record: 4-byte sig + 4-byte offset + 4-byte timestamp + 4-byte age + path
        if offset + 16 > len(raw): return {"error": "NB10 truncated"}
        off_val = struct.unpack_from("<I", raw, offset+4)[0]
        ts = struct.unpack_from("<I", raw, offset+8)[0]
        age = struct.unpack_from("<I", raw, offset+12)[0]
        end = raw.find(b"\x00", offset+16, offset+size)
        if end < 0: end = offset + size
        path = raw[offset+16:end].decode("latin-1", "replace")
        return {"kind": "NB10", "offset": off_val, "timestamp": ts, "age": age, "pdb_path": path}
    else:
        return {"kind": "OTHER", "sig_hex": sig.hex(), "head_hex": raw[offset:offset+min(size,32)].hex()}


def main() -> int:
    t0 = time.time()
    results = {}
    for b, p in PE_PATHS.items():
        pe = pefile.PE(p, fast_load=True)
        pe.parse_data_directories(directories=[
            pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_DEBUG"]
        ])
        raw = open(p, "rb").read()
        entries = []
        if hasattr(pe, "DIRECTORY_ENTRY_DEBUG"):
            for dbg in pe.DIRECTORY_ENTRY_DEBUG:
                e = {
                    "Type": dbg.struct.Type,
                    "TypeName": TYPE_NAMES.get(dbg.struct.Type, "?"),
                    "TimeDateStamp": dbg.struct.TimeDateStamp,
                    "SizeOfData": dbg.struct.SizeOfData,
                    "AddressOfRawData": dbg.struct.AddressOfRawData,
                    "PointerToRawData": dbg.struct.PointerToRawData,
                    "MajorVersion": dbg.struct.MajorVersion,
                    "MinorVersion": dbg.struct.MinorVersion,
                }
                if dbg.struct.Type == 2 and dbg.struct.PointerToRawData:
                    decoded = decode_cv_record(raw, dbg.struct.PointerToRawData, dbg.struct.SizeOfData)
                    e["cv"] = decoded
                elif dbg.struct.Type in (12, 13, 14, 16, 17, 20) and dbg.struct.PointerToRawData:
                    e["raw_hex"] = raw[dbg.struct.PointerToRawData:dbg.struct.PointerToRawData + min(dbg.struct.SizeOfData, 64)].hex()
                entries.append(e)
        results[b] = entries
        pe.close()
        print(f"[dbg] {b}: {len(entries)} debug directory entries", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC IMAGE_DEBUG_DIRECTORY Full Byte-Decode\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every debug-directory entry decoded, including CodeView RSDS (GUID + age + PDB path).\n\n")

        # Summary
        fh.write("## Entry counts\n\n")
        fh.write("| binary | entries | types present |\n|---|---:|---|\n")
        for b in PE_PATHS:
            types = ", ".join(sorted(set(e["TypeName"] for e in results[b])))
            fh.write(f"| {b} | {len(results[b])} | {types} |\n")
        fh.write("\n")

        # RSDS record summary
        fh.write("## PDB RSDS records\n\n")
        fh.write("| binary | GUID | age | PDB path |\n|---|---|---:|---|\n")
        for b in PE_PATHS:
            for e in results[b]:
                if "cv" in e and e["cv"].get("kind") == "RSDS":
                    cv = e["cv"]
                    fh.write(f"| {b} | `{cv['guid']}` | {cv['age']} | `{cv['pdb_path']}` |\n")
        fh.write("\n")

        # Detail per PE
        for b in PE_PATHS:
            if not results[b]: continue
            fh.write(f"## {b}\n\n")
            for i, e in enumerate(results[b]):
                fh.write(f"### Entry {i} - {e['TypeName']} (type {e['Type']})\n\n")
                fh.write(f"- TimeDateStamp: `0x{e['TimeDateStamp']:x}`\n")
                fh.write(f"- MajorVersion.MinorVersion: {e['MajorVersion']}.{e['MinorVersion']}\n")
                fh.write(f"- SizeOfData: {e['SizeOfData']}\n")
                fh.write(f"- AddressOfRawData: `0x{e['AddressOfRawData']:x}`\n")
                fh.write(f"- PointerToRawData: `0x{e['PointerToRawData']:x}`\n")
                if "cv" in e:
                    cv = e["cv"]
                    fh.write(f"\n**CodeView** ({cv.get('kind','?')}):\n")
                    for k, v in cv.items():
                        if k == "kind": continue
                        fh.write(f"- {k}: `{v}`\n")
                if "raw_hex" in e:
                    fh.write(f"\n**Raw bytes (first 64 hex):** `{e['raw_hex']}`\n")
                fh.write("\n")

    print(f"[dbg] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
