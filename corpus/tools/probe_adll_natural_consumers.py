#!/usr/bin/env python3
"""Probe adll exports with valid input pointers and hash self-memory before/after."""

from __future__ import annotations

import argparse
import ctypes
import ctypes.wintypes as wt
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DLL = ROOT / "EasyAntiCheat.packed (1).dll"
OUTPUT = ROOT / "extract" / "adll_natural_consumer_probe.json"
MEM_COMMIT = 0x1000
PAGE_NOACCESS = 0x01
PAGE_GUARD = 0x100

k32 = ctypes.WinDLL("kernel32", use_last_error=True)


class MemoryBasicInformation(ctypes.Structure):
    _fields_ = [
        ("BaseAddress", ctypes.c_void_p),
        ("AllocationBase", ctypes.c_void_p),
        ("AllocationProtect", wt.DWORD),
        ("PartitionId", wt.WORD),
        ("RegionSize", ctypes.c_size_t),
        ("State", wt.DWORD),
        ("Protect", wt.DWORD),
        ("Type", wt.DWORD),
    ]


k32.LoadLibraryW.argtypes = [wt.LPCWSTR]
k32.LoadLibraryW.restype = wt.HMODULE
k32.GetProcAddress.argtypes = [wt.HMODULE, wt.LPCSTR]
k32.GetProcAddress.restype = ctypes.c_void_p
k32.GetCurrentProcess.restype = wt.HANDLE
k32.VirtualQueryEx.argtypes = [
    wt.HANDLE,
    ctypes.c_void_p,
    ctypes.POINTER(MemoryBasicInformation),
    ctypes.c_size_t,
]
k32.VirtualQueryEx.restype = ctypes.c_size_t
k32.ReadProcessMemory.argtypes = [
    wt.HANDLE,
    ctypes.c_void_p,
    ctypes.c_void_p,
    ctypes.c_size_t,
    ctypes.POINTER(ctypes.c_size_t),
]
k32.ReadProcessMemory.restype = wt.BOOL


def snapshot() -> dict[int, dict[str, object]]:
    process = k32.GetCurrentProcess()
    regions: dict[int, dict[str, object]] = {}
    address = 0
    while address < 0x0000800000000000:
        mbi = MemoryBasicInformation()
        queried = k32.VirtualQueryEx(
            process, ctypes.c_void_p(address), ctypes.byref(mbi), ctypes.sizeof(mbi)
        )
        if not queried:
            break
        base = int(mbi.BaseAddress or 0)
        size = int(mbi.RegionSize)
        if (
            mbi.State == MEM_COMMIT
            and not mbi.Protect & PAGE_NOACCESS
            and not mbi.Protect & PAGE_GUARD
            and mbi.Protect != 0
        ):
            buffer = (ctypes.c_ubyte * size)()
            read = ctypes.c_size_t(0)
            if k32.ReadProcessMemory(
                process, ctypes.c_void_p(base), buffer, size, ctypes.byref(read)
            ) and read.value:
                content = bytes(buffer[: read.value])
                regions[base] = {
                    "size": size,
                    "bytes_read": read.value,
                    "sha256": hashlib.sha256(content).hexdigest(),
                    "nonzero": sum(byte != 0 for byte in content),
                    "has_mz": b"MZ" in content,
                    "has_pe": b"PE\0\0" in content,
                }
        next_address = base + size
        if next_address <= address:
            break
        address = next_address
    return regions


def write_progress(payload: dict[str, object]) -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def call_export(module: int, name: bytes, argument: int | None) -> int:
    address = k32.GetProcAddress(module, name)
    if not address:
        raise OSError(ctypes.get_last_error(), f"missing export {name!r}")
    if argument is None:
        function = ctypes.CFUNCTYPE(ctypes.c_ulonglong)(address)
        return int(function())
    function = ctypes.CFUNCTYPE(ctypes.c_ulonglong, ctypes.c_void_p)(address)
    return int(function(argument))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("control", "a", "e", "a_e"), default="a_e")
    parser.add_argument("--output", type=Path)
    return parser.parse_args()


def main() -> int:
    global OUTPUT
    args = parse_args()
    OUTPUT = args.output or ROOT / "extract" / f"adll_natural_consumer_probe_{args.mode}.json"
    report: dict[str, object] = {"dll": str(DLL), "phases": [], "mode": args.mode}
    write_progress(report)
    module = k32.LoadLibraryW(str(DLL))
    if not module:
        raise OSError(ctypes.get_last_error(), "LoadLibraryW failed")
    report["module"] = f"0x{module:X}"

    input_buffer = ctypes.create_string_buffer(0x10000)
    input_address = ctypes.addressof(input_buffer)
    report["input_pointer"] = f"0x{input_address:X}"
    phases = report["phases"]
    assert isinstance(phases, list)

    result_b = call_export(module, b"b", input_address)
    phases.append({"export": "b(valid_pointer)", "result": f"0x{result_b:X}"})
    write_progress(report)

    before = snapshot()
    phases.append({"capture": "after_b_before_a_e", "regions": len(before)})
    write_progress(report)

    if args.mode in ("a", "a_e"):
        result_a = call_export(module, b"a", input_address)
        phases.append({"export": "a(valid_pointer)", "result": f"0x{result_a:X}"})
        write_progress(report)

    if args.mode in ("e", "a_e"):
        result_e = call_export(module, b"e", input_address)
        phases.append({"export": "e(valid_pointer)", "result": f"0x{result_e:X}"})
        write_progress(report)

    after = snapshot()
    changed = []
    for base, after_record in after.items():
        before_record = before.get(base)
        if before_record is None or before_record["sha256"] != after_record["sha256"]:
            changed.append(
                {
                    "base": f"0x{base:X}",
                    "before": before_record,
                    "after": after_record,
                }
            )
    removed = [f"0x{base:X}" for base in before.keys() - after.keys()]
    report["memory_diff"] = {
        "before_regions": len(before),
        "after_regions": len(after),
        "changed_or_new_count": len(changed),
        "changed_or_new": changed,
        "removed": removed,
        "scope": (
            f"Self-memory changes for mode={args.mode} in one disposable Python host. "
            "Runtime/allocator noise is possible; changes are not automatically causal."
        ),
    }
    report["status"] = "completed"
    write_progress(report)
    print(
        f"PASS mode={args.mode} b=0x{result_b:X} "
        f"changed_or_new_regions={len(changed)} removed={len(removed)}"
    )
    print(f"wrote {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
