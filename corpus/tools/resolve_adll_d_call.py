#!/usr/bin/env python3
"""Resolve adll export d's first computed call using a live loaded adll image."""

from __future__ import annotations

import ctypes
import ctypes.wintypes as wt
import json
import struct
import sys
from pathlib import Path

import pefile

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "dynamic_capture"))
import META2_dump as capture

DLL = ROOT / "EasyAntiCheat.packed (1).dll"
OUTPUT = ROOT / "extract" / "adll_d_call_resolution.json"
GLOBAL_RVA = 0xFA540
CAPTURED_R12 = 0x2A5EB70E3132C76C
CAPTURED_RAX = 0x690B251F9E05DB28
CAPTURED_TARGET = 0x95436C24A6B4B450
MASK = (1 << 64) - 1


def read_qword(address: int) -> int:
    value = ctypes.c_uint64(0)
    ctypes.memmove(ctypes.byref(value), ctypes.c_void_p(address), ctypes.sizeof(value))
    return value.value


capture.k32.LoadLibraryW.argtypes = [wt.LPCWSTR]
capture.k32.LoadLibraryW.restype = wt.HMODULE
capture.k32.GetCurrentProcess.restype = wt.HANDLE


def main() -> int:
    raw = DLL.read_bytes()
    pe = pefile.PE(data=raw, fast_load=True)
    try:
        disk_global = struct.unpack_from("<Q", raw, pe.get_offset_from_rva(GLOBAL_RVA))[0]
        offline_target = (disk_global - CAPTURED_RAX) & MASK
        if offline_target != CAPTURED_TARGET:
            raise ValueError(
                f"offline formula mismatch: 0x{offline_target:X} != 0x{CAPTURED_TARGET:X}"
            )

        module = capture.k32.LoadLibraryW(str(DLL))
        if not module:
            raise OSError(ctypes.get_last_error(), "LoadLibraryW failed")
        base = int(module)
        live_global = read_qword(base + GLOBAL_RVA)
        target = (live_global - CAPTURED_RAX) & MASK
        modules = capture.enum_modules(capture.k32.GetCurrentProcess())
        containing = next(
            (entry for entry in modules if entry["base"] <= target < entry["base"] + entry["size"]),
            None,
        )
        report: dict[str, object] = {
            "global_rva": f"0x{GLOBAL_RVA:X}",
            "formula": "(qword[module+global_rva] - captured_rax) mod 2^64; captured_rax already includes imul by r12",
            "offline_global": f"0x{disk_global:X}",
            "offline_target": f"0x{offline_target:X}",
            "captured_target": f"0x{CAPTURED_TARGET:X}",
            "live_global": f"0x{live_global:X}",
            "live_target": f"0x{target:X}",
            "loaded_adll_base": f"0x{base:X}",
        }
        if containing is None:
            report["status"] = "target outside enumerated modules"
            OUTPUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
            print(f"FAIL target=0x{target:X} is outside loaded modules")
            print(f"wrote {OUTPUT}")
            return 1

        target_rva = target - containing["base"]
        report["target_module"] = containing["path"]
        report["target_module_rva"] = f"0x{target_rva:X}"
        report["target_module_base"] = f"0x{containing['base']:X}"
        report["target_export_exact"] = None
        target_pe = pefile.PE(containing["path"], fast_load=True)
        try:
            target_pe.parse_data_directories(
                directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]]
            )
            if hasattr(target_pe, "DIRECTORY_ENTRY_EXPORT"):
                for export in target_pe.DIRECTORY_ENTRY_EXPORT.symbols:
                    if export.address == target_rva and export.name:
                        report["target_export_exact"] = export.name.decode("ascii", "replace")
                        break
        finally:
            target_pe.close()

        process = capture.k32.GetCurrentProcess()
        mbi = capture.MEMORY_BASIC_INFORMATION()
        if not capture.VirtualQueryEx(
            process, ctypes.c_void_p(target), ctypes.byref(mbi), ctypes.sizeof(mbi)
        ):
            raise OSError(ctypes.get_last_error(), "VirtualQueryEx target failed")
        report["target_protect"] = f"0x{mbi.Protect:X}"
        report["target_state"] = f"0x{mbi.State:X}"
        if mbi.State == capture.MEM_COMMIT and not mbi.Protect & (
            capture.PAGE_NOACCESS | capture.PAGE_GUARD
        ):
            code = ctypes.create_string_buffer(32)
            ctypes.memmove(code, ctypes.c_void_p(target), 32)
            report["target_first_32_bytes"] = bytes(code).hex()
        report["status"] = "resolved"
        OUTPUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(
            f"PASS live_target=0x{target:X} module={containing['name']} "
            f"rva=0x{target_rva:X} export={report['target_export_exact']}"
        )
        print(f"wrote {OUTPUT}")
        return 0
    finally:
        pe.close()


if __name__ == "__main__":
    raise SystemExit(main())
