#!/usr/bin/env python3
"""
parse_adll_minidump.py - parse adll_loaded.dmp Windows minidump and
extract: (1) loaded-module list + bases, (2) for each loaded module in
the user-mode-hi VA range, extract its export table from the embedded
memory, (3) match adll's 1,626 pool pointers against these.
"""
from __future__ import annotations
import os, struct, sys
from collections import Counter
from minidump.minidumpfile import MinidumpFile
import pefile

DUMP = r"C:\Users\user\Downloads\eac\tools\dumps\adll_loaded.dmp"
RUNTIME_DATA = r"C:\Users\user\Downloads\eac\tools\dumps\adll__data_runtime.bin"
OUT = r"C:\Users\user\Downloads\eac\ADLL_MINIDUMP_RESOLVE.md"

POOL_OFFSET_IN_DATA = 0x20cd500
POOL_SCAN_SIZE = 0x30000


def main() -> int:
    mdf = MinidumpFile.parse(DUMP)
    # Dump module list
    mods = []
    if mdf.modules:
        for m in mdf.modules.modules:
            mods.append({
                "name": m.name,
                "base": m.baseaddress,
                "size": m.size,
                "timestamp": m.timestamp,
                "checksum": m.checksum,
            })
    print(f"[dmp] {len(mods)} loaded modules")

    # Identify ranges of interest
    user_mode_hi = [m for m in mods if 0x00007FF000000000 <= m["base"] <= 0x00007FFFFFFFFFFF]
    print(f"[dmp] {len(user_mode_hi)} user-mode-hi modules")

    # Load adll's pool pointers from runtime data file
    runtime_data = open(RUNTIME_DATA, "rb").read()
    pointers = []
    for off in range(POOL_OFFSET_IN_DATA, min(POOL_OFFSET_IN_DATA + POOL_SCAN_SIZE, len(runtime_data) - 7), 8):
        p = struct.unpack_from("<Q", runtime_data, off)[0]
        if 0x00007FF000000000 <= p <= 0x00007FFFFFFFFFFF:
            pointers.append((off, p))

    # For each user-mode module, check how many pool pointers fall inside its [base, base+size) range
    mod_pointer_counts = Counter()
    for off, p in pointers:
        for m in user_mode_hi:
            if m["base"] <= p < m["base"] + m["size"]:
                mod_pointer_counts[m["name"]] += 1
                break
    print(f"[dmp] pointer-to-module coverage:")
    for mn, c in mod_pointer_counts.most_common(10):
        print(f"       {c:5d}  {mn}")

    # Now extract the loaded-ntdll's PE bytes from the dump memory segments
    # and parse its export table.
    def extract_pe_from_dump(mod):
        """Read the module's PE image from the dump's memory."""
        base = mod["base"]
        size = mod["size"]
        # The minidump stores memory in memory_segments
        data = b""
        if mdf.memory_segments_64:
            segs = mdf.memory_segments_64.memory_segments
        elif mdf.memory_segments:
            segs = mdf.memory_segments.memory_segments
        else:
            return b""
        reader = mdf.get_reader().get_buffered_reader()
        # Try reading from base
        try:
            reader.move(base)
            data = reader.read(min(size, 0x400000))
            return data
        except Exception as e:
            print(f"       read fail {hex(base)}: {e}")
            return b""

    # Pick top-3 modules that contain pointers; extract + parse
    top_mods = [m for m in user_mode_hi if m["name"] in [x for x, _ in mod_pointer_counts.most_common(5)]]
    print(f"[dmp] extracting PE images for top-{len(top_mods)} modules")
    module_exports = {}
    for m in top_mods:
        data = extract_pe_from_dump(m)
        if not data or data[:2] != b"MZ":
            print(f"       {m['name']}: no PE header found")
            continue
        # Write to tmp + parse
        tmp = os.path.join(os.path.dirname(OUT), f"tmp_{os.path.basename(m['name'])}.bin")
        with open(tmp, "wb") as fh: fh.write(data)
        try:
            pe = pefile.PE(data=data, fast_load=True)
            pe.parse_data_directories(directories=[
                pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]
            ])
            exports = {}
            if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
                for sym in pe.DIRECTORY_ENTRY_EXPORT.symbols:
                    if sym.name:
                        try: exports[sym.address] = sym.name.decode("ascii")
                        except UnicodeDecodeError: pass
            module_exports[m["name"]] = (m["base"], exports)
            pe.close()
            print(f"       {m['name']} base={hex(m['base'])}: {len(exports)} exports")
        except Exception as e:
            print(f"       {m['name']}: parse fail {e}")
        try: os.remove(tmp)
        except: pass

    # Resolve pool pointers by EXACT RVA match (no nearest-neighbor fake matches)
    resolved = []
    for off, p in pointers:
        for mod_name, (base, exports) in module_exports.items():
            if base <= p < base + 0x1000000:
                rva = p - base
                if rva in exports:
                    resolved.append((off, p, mod_name, exports[rva]))
                    break

    print(f"[dmp] EXACT-match resolved {len(resolved)}/{len(pointers)} pool pointers")

    # Write report
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# adll Minidump — Loaded Modules + Resolver Pool Resolution\n\n")
        fh.write(f"Dump: `{DUMP}` ({os.path.getsize(DUMP):,} bytes)\n")
        fh.write(f"Total loaded modules: {len(mods)}\n\n")

        fh.write("## All loaded modules\n\n")
        fh.write("| name | base | size |\n|---|---|---:|\n")
        for m in sorted(mods, key=lambda m: m["base"]):
            nm = os.path.basename(m["name"]) if m["name"] else "?"
            fh.write(f"| `{nm}` | `0x{m['base']:x}` | {m['size']:,} |\n")
        fh.write("\n")

        fh.write("## Pool pointers per module\n\n")
        fh.write("| module | pool-pointer count |\n|---|---:|\n")
        for mn, c in mod_pointer_counts.most_common():
            fh.write(f"| `{os.path.basename(mn)}` | {c} |\n")
        fh.write("\n")

        fh.write(f"## EXACT-match API resolution\n\n")
        fh.write(f"Pool pointers found: {len(pointers)}\n")
        fh.write(f"EXACT-RVA-match resolved: **{len(resolved)}** ({100*len(resolved)//max(1,len(pointers))}%)\n\n")
        fh.write("| pool off | ptr VA | module | API name |\n|---|---|---|---|\n")
        for off, p, mod_name, name in resolved[:400]:
            mn = os.path.basename(mod_name)
            safe = name.replace("|", "\\|")
            fh.write(f"| `0x{off:x}` | `0x{p:x}` | `{mn}` | `{safe}` |\n")
        if len(resolved) > 400:
            fh.write(f"\n_(...+{len(resolved)-400} more)_\n")

    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
