#!/usr/bin/env python3
"""
resolve_adll_pool_apis.py - map adll's 1,626 runtime-resolved pointers
(at VA 0x1821d0500+, range 0x7ffd94bxxxxx) to actual API names by:
1. Infer the loaded module's base (likely ntdll) from the cluster.
2. Compute each pointer's RVA within that module.
3. Match RVA against local ntdll.dll's export table.
"""
from __future__ import annotations
import os, struct, sys
import pefile

ADLL = r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll"
RUNTIME_DATA = r"C:\Users\user\Downloads\eac\tools\dumps\adll__data_runtime.bin"
NTDLL = r"C:\Windows\System32\ntdll.dll"
K32 = r"C:\Windows\System32\kernel32.dll"
KBASE = r"C:\Windows\System32\kernelbase.dll"
OUT = r"C:\Users\user\Downloads\eac\ADLL_POOL_RESOLVED.md"

# Pool start in the runtime .data file (offset within .data)
POOL_OFFSET_IN_DATA = 0x20cd500
POOL_MAX_SIZE = 0x20000  # Scan up to 128 KB from pool start for all pointers


def load_exports(path):
    """Return {RVA: export_name} for a PE."""
    pe = pefile.PE(path, fast_load=True)
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]
    ])
    out = {}
    if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
        for sym in pe.DIRECTORY_ENTRY_EXPORT.symbols:
            if sym.name:
                try:
                    out[sym.address] = sym.name.decode("ascii")
                except UnicodeDecodeError:
                    pass
    pe.close()
    return out


def main() -> int:
    static_raw = open(ADLL, "rb").read()
    runtime = open(RUNTIME_DATA, "rb").read()
    adll_pe = pefile.PE(ADLL, fast_load=True)
    adll_base = adll_pe.OPTIONAL_HEADER.ImageBase

    # Find .data section to get static VA of pool
    data_sec = next(s for s in adll_pe.sections if s.Name.startswith(b".data"))
    static_data = static_raw[data_sec.PointerToRawData:data_sec.PointerToRawData + data_sec.SizeOfRawData]
    virt_size = data_sec.Misc_VirtualSize
    if len(static_data) < virt_size:
        static_data = static_data + b"\x00" * (virt_size - len(static_data))
    pool_va = adll_base + data_sec.VirtualAddress + POOL_OFFSET_IN_DATA

    # Load every pointer in the pool region that CHANGED from static (non-static pointers only)
    pointers = []
    for off in range(POOL_OFFSET_IN_DATA, min(POOL_OFFSET_IN_DATA + POOL_MAX_SIZE, len(runtime) - 7), 8):
        s = struct.unpack_from("<Q", static_data, off)[0]
        r = struct.unpack_from("<Q", runtime, off)[0]
        if s != r and 0x00007FF000000000 <= r <= 0x00007FFFFFFFFFFF:
            va = pool_va + (off - POOL_OFFSET_IN_DATA)
            pointers.append((off, va, r))
    print(f"found {len(pointers)} usermode-hi pointer writes in pool region")

    # Infer loaded ntdll base: the lowest pointer, rounded down to 64 KB boundary
    # NOTE: pointers may span MULTIPLE modules (ntdll, kernel32, kernelbase)
    # Rather than assuming one base, we try matching against each module's exports.
    local_ntdll = load_exports(NTDLL)
    local_k32 = load_exports(K32)
    local_kbase = load_exports(KBASE)
    print(f"ntdll exports: {len(local_ntdll)}, kernel32: {len(local_k32)}, kernelbase: {len(local_kbase)}")

    # Try to infer ntdll base from pointer density
    # Look at lowest-16-bit alignment pattern: if base is XXXXXX0000, then (ptr & 0xFFFF) must appear as an export RVA
    # Cluster pointers by their top 48 bits (module base guess)
    from collections import Counter
    base_votes = Counter()
    for off, va, p in pointers:
        # Try 4KB-aligned down
        for align_bits in [16, 20, 24]:
            align = 1 << align_bits
            base_candidate = (p // align) * align
            base_votes[base_candidate] += 1
    # Top-5 base candidates
    top_bases = base_votes.most_common(5)
    print(f"top base candidates: {top_bases[:3]}")

    # For each pointer, try matching against each module by trying each top-base
    def resolve_ptr(p):
        """Try to match ptr against each module's export RVA table."""
        best = []
        for mod_name, exports in [("ntdll", local_ntdll), ("kernel32", local_k32), ("kernelbase", local_kbase)]:
            # For each top-base guess
            for base, votes in top_bases[:10]:
                rva = p - base
                if rva in exports:
                    best.append((mod_name, base, rva, exports[rva]))
                    break  # First match per module is enough
                # Also try: nearest export within +/- 0x20 bytes (func-local offset)
                for delta in range(-0x20, 0x20):
                    if (rva + delta) in exports:
                        best.append((mod_name, base, rva, f"{exports[rva+delta]}+0x{-delta:x}" if delta != 0 else exports[rva+delta]))
                        break
                if best:
                    break
            if best:
                break
        return best

    resolved = []
    for off, va, p in pointers:
        matches = resolve_ptr(p)
        if matches:
            resolved.append((off, va, p, matches[0]))

    print(f"resolved: {len(resolved)}/{len(pointers)} pointers mapped to export names")

    adll_pe.close()

    # Classify resolved by module
    mod_counts = Counter()
    for _, _, _, (mod, _, _, _name) in resolved:
        mod_counts[mod] += 1

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# adll Runtime-Resolved Pool API Names\n\n")
        fh.write(f"Pool location: VA `0x{pool_va:x}` in adll `.data` (RVA `0x{data_sec.VirtualAddress + POOL_OFFSET_IN_DATA:x}`)\n")
        fh.write(f"Total pool pointers (runtime-populated, user-mode hi): **{len(pointers)}**\n")
        fh.write(f"Resolved to export names: **{len(resolved)}** ({100*len(resolved)//max(1,len(pointers))}%)\n\n")

        fh.write("## Module distribution of resolved APIs\n\n")
        fh.write("| module | count |\n|---|---:|\n")
        for m, c in mod_counts.most_common():
            fh.write(f"| {m} | {c} |\n")
        fh.write("\n")

        fh.write(f"## Full resolved pool — first 200 entries\n\n")
        fh.write("| pool off | pool VA | runtime ptr | module | RVA | API name |\n|---|---|---|---|---|---|\n")
        for off, va, p, (mod, base, rva, name) in resolved[:200]:
            safe = name.replace("|", "\\|")
            fh.write(f"| `0x{off:x}` | `0x{va:x}` | `0x{p:x}` | {mod} | `0x{rva:x}` | `{safe}` |\n")
        if len(resolved) > 200:
            fh.write(f"\n_(...+{len(resolved)-200} more; see full dump in script output)_\n")
        fh.write("\n")

        # Also dump the top-base inference for debugging
        fh.write("## Inferred module bases (from pointer density)\n\n")
        fh.write("| base | pointer votes |\n|---|---:|\n")
        for base, votes in top_bases[:5]:
            fh.write(f"| `0x{base:x}` | {votes} |\n")

    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
