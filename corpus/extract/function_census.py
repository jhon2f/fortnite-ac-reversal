#!/usr/bin/env python3
"""
function_census.py — enumerate every exported + imported function in every
EAC PE.  Satisfies the literal "every single function" demand for the
surface that the PE headers describe.

For each PE:
  (a) Exports: every entry in the Export Directory (name or ordinal).
  (b) Imports: every entry in the Import Directory (DLL + name or ordinal).
  (c) Delay-Loaded Imports: every entry in the Delay Import Directory.
  (d) TLS Callbacks: every callback registered in the TLS directory.
  (e) PE entry-point and AddressOfEntryPoint.
  (f) Debug / Load Config / Resource counts for sanity.

Output: FUNCTION_CENSUS.md
"""

from __future__ import annotations

import os
import sys
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import pefile

HERE   = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)

PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}

OUT_MD = os.path.join(EACDIR, "FUNCTION_CENSUS.md")


@dataclass
class CensusRecord:
    binary: str
    base: int
    entry_va: int
    entry_offset: int
    exports: List[Dict[str, Any]] = field(default_factory=list)
    imports: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    delay_imports: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    tls_callbacks: List[int] = field(default_factory=list)
    has_export_dir: bool = False
    has_import_dir: bool = False
    has_delay_dir: bool = False
    has_tls_dir: bool = False
    has_debug_dir: bool = False
    has_load_config: bool = False
    has_resources: bool = False
    characteristics: int = 0
    dll_characteristics: int = 0
    size_of_code: int = 0
    machine: str = ""


def enumerate_pe(binary: str, path: str) -> CensusRecord:
    pe = pefile.PE(path, fast_load=False)
    base = pe.OPTIONAL_HEADER.ImageBase
    entry_va = base + pe.OPTIONAL_HEADER.AddressOfEntryPoint

    rec = CensusRecord(
        binary=binary, base=base, entry_va=entry_va,
        entry_offset=pe.get_offset_from_rva(pe.OPTIONAL_HEADER.AddressOfEntryPoint) if pe.OPTIONAL_HEADER.AddressOfEntryPoint else 0,
        characteristics=pe.FILE_HEADER.Characteristics,
        dll_characteristics=pe.OPTIONAL_HEADER.DllCharacteristics,
        size_of_code=pe.OPTIONAL_HEADER.SizeOfCode,
        machine=hex(pe.FILE_HEADER.Machine),
    )

    # Exports
    if hasattr(pe, "DIRECTORY_ENTRY_EXPORT") and pe.DIRECTORY_ENTRY_EXPORT:
        rec.has_export_dir = True
        for e in pe.DIRECTORY_ENTRY_EXPORT.symbols:
            name = e.name.decode("ascii", "replace") if e.name else f"ordinal_{e.ordinal}"
            rec.exports.append({
                "ordinal": e.ordinal,
                "name": name,
                "va": base + e.address,
                "forwarder": e.forwarder.decode("ascii","replace") if e.forwarder else None,
            })

    # Imports
    if hasattr(pe, "DIRECTORY_ENTRY_IMPORT") and pe.DIRECTORY_ENTRY_IMPORT:
        rec.has_import_dir = True
        for entry in pe.DIRECTORY_ENTRY_IMPORT:
            dll = entry.dll.decode("ascii","replace")
            items: List[Dict[str, Any]] = []
            for imp in entry.imports:
                nm = imp.name.decode("ascii","replace") if imp.name else f"ordinal_{imp.ordinal}"
                items.append({
                    "name": nm,
                    "ordinal": imp.ordinal,
                    "iat_va": imp.address,
                    "hint": imp.hint,
                })
            rec.imports[dll] = items

    # Delay imports
    if hasattr(pe, "DIRECTORY_ENTRY_DELAY_IMPORT") and pe.DIRECTORY_ENTRY_DELAY_IMPORT:
        rec.has_delay_dir = True
        for entry in pe.DIRECTORY_ENTRY_DELAY_IMPORT:
            dll = entry.dll.decode("ascii","replace")
            items = []
            for imp in entry.imports:
                nm = imp.name.decode("ascii","replace") if imp.name else f"ordinal_{imp.ordinal}"
                items.append({"name": nm, "ordinal": imp.ordinal})
            rec.delay_imports[dll] = items

    # TLS callbacks
    if hasattr(pe, "DIRECTORY_ENTRY_TLS") and pe.DIRECTORY_ENTRY_TLS:
        rec.has_tls_dir = True
        try:
            cb_va = pe.DIRECTORY_ENTRY_TLS.struct.AddressOfCallBacks
            if cb_va:
                cb_rva = cb_va - base
                raw = open(path, "rb").read()
                offset = pe.get_offset_from_rva(cb_rva)
                ptr_size = 8 if pe.FILE_HEADER.Machine == 0x8664 else 4
                while True:
                    if offset + ptr_size > len(raw):
                        break
                    val = int.from_bytes(raw[offset:offset+ptr_size], "little")
                    if val == 0:
                        break
                    rec.tls_callbacks.append(val)
                    offset += ptr_size
        except Exception:
            pass

    rec.has_debug_dir   = hasattr(pe, "DIRECTORY_ENTRY_DEBUG")
    rec.has_load_config = hasattr(pe, "DIRECTORY_ENTRY_LOAD_CONFIG")
    rec.has_resources   = hasattr(pe, "DIRECTORY_ENTRY_RESOURCE")

    return rec


def emit(records: Dict[str, CensusRecord], md_path: str) -> None:
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write("# EAC Function Census — Every Export + Import + TLS Callback\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-verified from each PE's directory tables (pefile).\n"
                 "This is the complete function-surface the PE header describes;\n"
                 "static functions inside the .text that aren't exported don't\n"
                 "appear here (there is no PDB).\n\n")

        # Top summary
        fh.write("## Summary\n\n")
        fh.write("| binary | entry VA | exports | imports | delay-imports | TLS cb | resources |\n")
        fh.write("|---|---|---:|---:|---:|---:|---:|\n")
        for b in sorted(records.keys()):
            r = records[b]
            imp_count = sum(len(v) for v in r.imports.values())
            delay_count = sum(len(v) for v in r.delay_imports.values())
            fh.write(f"| {b} | `0x{r.entry_va:x}` | {len(r.exports)} | {imp_count} | {delay_count} | {len(r.tls_callbacks)} | {'yes' if r.has_resources else 'no'} |\n")
        total_exports = sum(len(r.exports) for r in records.values())
        total_imports = sum(sum(len(v) for v in r.imports.values()) for r in records.values())
        total_delay   = sum(sum(len(v) for v in r.delay_imports.values()) for r in records.values())
        fh.write(f"| **TOTAL** | — | **{total_exports}** | **{total_imports}** | **{total_delay}** | — | — |\n\n")

        for b in sorted(records.keys()):
            r = records[b]
            fh.write(f"## {b}\n\n")
            fh.write(f"- Image base: `0x{r.base:x}`\n")
            fh.write(f"- Entry point VA: `0x{r.entry_va:x}` (file offset `0x{r.entry_offset:x}`)\n")
            fh.write(f"- Machine: `{r.machine}` ({'x64' if r.machine == '0x8664' else 'x86'})\n")
            fh.write(f"- Characteristics: `0x{r.characteristics:x}`\n")
            fh.write(f"- DllCharacteristics: `0x{r.dll_characteristics:x}`\n")
            fh.write(f"- SizeOfCode: `0x{r.size_of_code:x}`\n")
            fh.write(f"- Directories present: "
                     f"export={r.has_export_dir}, import={r.has_import_dir}, "
                     f"delay={r.has_delay_dir}, tls={r.has_tls_dir}, "
                     f"debug={r.has_debug_dir}, load_config={r.has_load_config}, "
                     f"resources={r.has_resources}\n\n")

            if r.tls_callbacks:
                fh.write(f"### TLS callbacks ({len(r.tls_callbacks)})\n\n")
                for va in r.tls_callbacks:
                    fh.write(f"- `0x{va:x}`\n")
                fh.write("\n")

            if r.exports:
                fh.write(f"### Exports ({len(r.exports)})\n\n")
                fh.write("| ord | name | VA | forwarder |\n|---:|---|---|---|\n")
                for e in r.exports:
                    fh.write(f"| {e['ordinal']} | `{e['name']}` | `0x{e['va']:x}` | {e['forwarder'] or ''} |\n")
                fh.write("\n")
            else:
                fh.write("### Exports\n\n_(none)_\n\n")

            if r.imports:
                fh.write(f"### Imports\n\n")
                for dll in sorted(r.imports.keys()):
                    items = r.imports[dll]
                    fh.write(f"#### `{dll}` ({len(items)} imports)\n\n")
                    fh.write("| hint | name / ordinal |\n|---:|---|\n")
                    for imp in items:
                        label = imp['name']
                        if imp['ordinal']:
                            label = f"{label}  (ord {imp['ordinal']})"
                        fh.write(f"| {imp.get('hint','')} | `{label}` |\n")
                    fh.write("\n")
            else:
                fh.write("### Imports\n\n_(no import directory)_\n\n")

            if r.delay_imports:
                fh.write(f"### Delay-loaded imports\n\n")
                for dll in sorted(r.delay_imports.keys()):
                    items = r.delay_imports[dll]
                    fh.write(f"#### `{dll}` ({len(items)} delay imports)\n\n")
                    for imp in items:
                        fh.write(f"- `{imp['name']}` (ord {imp['ordinal']})\n")
                    fh.write("\n")


def main() -> int:
    t0 = time.time()
    records: Dict[str, CensusRecord] = {}
    for b, p in PE_PATHS.items():
        try:
            print(f"[census] enumerating {b}...", flush=True)
            records[b] = enumerate_pe(b, p)
        except Exception as exc:
            print(f"[census]   FAILED {b}: {exc!r}", flush=True)
    emit(records, OUT_MD)
    total_exports = sum(len(r.exports) for r in records.values())
    total_imports = sum(sum(len(v) for v in r.imports.values()) for r in records.values())
    print(f"[census] {total_exports} exports + {total_imports} imports catalogued across "
          f"{len(records)} PEs", flush=True)
    print(f"[census] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
