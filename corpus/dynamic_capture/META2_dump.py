#!/usr/bin/env python
# Invocation: python META2_dump.py   (-I would hide the user-site install of pefile)
# META2_dump.py -- Capture unpacked FortniteClient-Win64-Shipping.exe + EOSSDK image.
#
# Fortnite's game binary is packed on disk (no IAT, no section names, 475 MB
# RWX blob -- verified via pefile against the pinned copy). Static disasm of
# the EOS_AntiCheat_* call sites inside the Fortnite binary is therefore not
# tractable until the loader+TLS callbacks have unpacked the code in memory.
# This script reads the unpacked image bytes back out of the live process.
#
# What it captures (writes under --out, default: this script's directory):
#   fortnite_unpacked.bin     raw bytes of FortniteClient-Win64-Shipping.exe module
#   fortnite_unpacked.json    sidecar: module base, size, sections, PID, timestamps
#   eossdk_live.bin           raw bytes of EOSSDK-Win64-Shipping.dll module
#   eossdk_live.json          sidecar: base, size, exports, checksum
#   capture_manifest.json     capture-level manifest (PIDs, versions, time deltas)
#
# Phases the script understands:
#   LAUNCHER  -- EAC_EOS.exe is up, Fortnite not yet mapped. Not the target.
#   PREFLIGHT -- FortniteClient-Win64-Shipping.exe is spawned but EOSSDK not yet
#                loaded. Too early; the IAT cross-refs may still be stubbed.
#   LIVE      -- FortniteClient has EOSSDK-Win64-Shipping.dll in its module
#                list. This is the window we want to dump.
#   GAMEPLAY  -- Session active. Later than LIVE; call sites are the same
#                bytes, but capture latency is higher.
#
# Admin required: Yes (ReadProcessMemory on a protected game image).
# Irreversible: No. Read-only -- no writes to the Fortnite process, no
#   SetWindowsHookEx, no VirtualProtect, no ntdll patches. Scripts only
#   touch disk inside --out.
# OPSEC: output files stay local; no network traffic; no HWID in the
#   manifest beyond PID + module paths (which the PE already carries).

import argparse
import ctypes
import ctypes.wintypes as wt
import datetime as _dt
import hashlib
import json
import os
import struct
import sys
import time
from pathlib import Path

FORTNITE_MOD = "FortniteClient-Win64-Shipping.exe"
EOSSDK_MOD   = "EOSSDK-Win64-Shipping.dll"

# ---------------------------------------------------------------------------
# Win32 bindings
# ---------------------------------------------------------------------------

PROCESS_QUERY_INFORMATION = 0x0400
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
PROCESS_VM_READ = 0x0010
LIST_MODULES_ALL = 0x03
MEM_COMMIT = 0x1000
PAGE_NOACCESS = 0x01
PAGE_GUARD = 0x100

INVALID_HANDLE_VALUE = wt.HANDLE(-1).value

k32   = ctypes.WinDLL("kernel32", use_last_error=True)
psapi = ctypes.WinDLL("kernel32", use_last_error=True)   # K32* entrypoints
ntdll = ctypes.WinDLL("ntdll",    use_last_error=True)

class PROCESSENTRY32W(ctypes.Structure):
    _fields_ = [
        ("dwSize",              wt.DWORD),
        ("cntUsage",            wt.DWORD),
        ("th32ProcessID",       wt.DWORD),
        ("th32DefaultHeapID",   ctypes.c_void_p),
        ("th32ModuleID",        wt.DWORD),
        ("cntThreads",          wt.DWORD),
        ("th32ParentProcessID", wt.DWORD),
        ("pcPriClassBase",      ctypes.c_long),
        ("dwFlags",             wt.DWORD),
        ("szExeFile",           wt.WCHAR * 260),
    ]

class MODULEINFO(ctypes.Structure):
    _fields_ = [
        ("lpBaseOfDll", ctypes.c_void_p),
        ("SizeOfImage", wt.DWORD),
        ("EntryPoint",  ctypes.c_void_p),
    ]

class MEMORY_BASIC_INFORMATION(ctypes.Structure):
    _fields_ = [
        ("BaseAddress",       ctypes.c_void_p),
        ("AllocationBase",    ctypes.c_void_p),
        ("AllocationProtect", wt.DWORD),
        ("PartitionId",       wt.WORD),
        ("RegionSize",        ctypes.c_size_t),
        ("State",             wt.DWORD),
        ("Protect",           wt.DWORD),
        ("Type",              wt.DWORD),
    ]

CreateToolhelp32Snapshot = k32.CreateToolhelp32Snapshot
CreateToolhelp32Snapshot.argtypes = [wt.DWORD, wt.DWORD]
CreateToolhelp32Snapshot.restype  = wt.HANDLE

Process32FirstW = k32.Process32FirstW
Process32FirstW.argtypes = [wt.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
Process32FirstW.restype  = wt.BOOL

Process32NextW = k32.Process32NextW
Process32NextW.argtypes = [wt.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
Process32NextW.restype  = wt.BOOL

CloseHandle = k32.CloseHandle
CloseHandle.argtypes = [wt.HANDLE]
CloseHandle.restype  = wt.BOOL

OpenProcess = k32.OpenProcess
OpenProcess.argtypes = [wt.DWORD, wt.BOOL, wt.DWORD]
OpenProcess.restype  = wt.HANDLE

ReadProcessMemory = k32.ReadProcessMemory
ReadProcessMemory.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.c_void_p,
                              ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t)]
ReadProcessMemory.restype  = wt.BOOL

VirtualQueryEx = k32.VirtualQueryEx
VirtualQueryEx.argtypes = [wt.HANDLE, ctypes.c_void_p,
                           ctypes.POINTER(MEMORY_BASIC_INFORMATION),
                           ctypes.c_size_t]
VirtualQueryEx.restype  = ctypes.c_size_t

K32EnumProcessModulesEx = psapi.K32EnumProcessModulesEx
K32EnumProcessModulesEx.argtypes = [wt.HANDLE,
                                    ctypes.POINTER(ctypes.c_void_p),
                                    wt.DWORD,
                                    ctypes.POINTER(wt.DWORD),
                                    wt.DWORD]
K32EnumProcessModulesEx.restype  = wt.BOOL

K32GetModuleFileNameExW = psapi.K32GetModuleFileNameExW
K32GetModuleFileNameExW.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.LPWSTR, wt.DWORD]
K32GetModuleFileNameExW.restype  = wt.DWORD

K32GetModuleInformation = psapi.K32GetModuleInformation
K32GetModuleInformation.argtypes = [wt.HANDLE, ctypes.c_void_p,
                                    ctypes.POINTER(MODULEINFO), wt.DWORD]
K32GetModuleInformation.restype  = wt.BOOL

# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def _die(msg: str, code: int = 1) -> None:
    sys.stderr.write(f"META2_dump: {msg}\n")
    sys.exit(code)

def _utc_iso() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def find_pids_by_name(name_lower: str) -> list:
    snap = CreateToolhelp32Snapshot(0x2, 0)   # TH32CS_SNAPPROCESS
    if snap == INVALID_HANDLE_VALUE:
        _die(f"CreateToolhelp32Snapshot failed, winerr={ctypes.get_last_error()}")
    try:
        pe = PROCESSENTRY32W()
        pe.dwSize = ctypes.sizeof(PROCESSENTRY32W)
        out = []
        if Process32FirstW(snap, ctypes.byref(pe)):
            while True:
                if pe.szExeFile.lower() == name_lower:
                    out.append((pe.th32ProcessID, pe.szExeFile))
                if not Process32NextW(snap, ctypes.byref(pe)):
                    break
        return out
    finally:
        CloseHandle(snap)

def enum_modules(hproc) -> list:
    needed = wt.DWORD(0)
    # First call to size the buffer.
    if not K32EnumProcessModulesEx(hproc,
                                   ctypes.cast(0, ctypes.POINTER(ctypes.c_void_p)),
                                   0, ctypes.byref(needed),
                                   LIST_MODULES_ALL):
        _die(f"K32EnumProcessModulesEx sizing failed, winerr={ctypes.get_last_error()}")
    if needed.value == 0:
        _die("K32EnumProcessModulesEx returned success with zero module bytes")
    count = needed.value // ctypes.sizeof(ctypes.c_void_p)
    arr = (ctypes.c_void_p * count)()
    if not K32EnumProcessModulesEx(hproc, arr, needed.value,
                                   ctypes.byref(needed), LIST_MODULES_ALL):
        _die(f"K32EnumProcessModulesEx failed, winerr={ctypes.get_last_error()}")
    out = []
    buf = ctypes.create_unicode_buffer(32768)
    for i in range(count):
        base = arr[i]
        if base is None:
            continue
        got = K32GetModuleFileNameExW(hproc, ctypes.c_void_p(base), buf, 32768)
        if not got:
            continue
        mi = MODULEINFO()
        if not K32GetModuleInformation(hproc, ctypes.c_void_p(base),
                                       ctypes.byref(mi),
                                       ctypes.sizeof(MODULEINFO)):
            continue
        out.append({
            "base":  int(base),
            "size":  int(mi.SizeOfImage),
            "entry": int(mi.EntryPoint) if mi.EntryPoint else 0,
            "path":  buf.value,
            "name":  os.path.basename(buf.value),
        })
    return out

def read_vm(hproc, base: int, size: int, step: int = 4 * 1024 * 1024) -> bytes:
    # VirtualQueryEx-driven safe read: skip pages that are PAGE_NOACCESS /
    # PAGE_GUARD / MEM_FREE instead of failing the whole dump. Sparse pages
    # are returned as zeros so file offsets still match RVAs.
    out = bytearray(size)
    addr = base
    end  = base + size
    while addr < end:
        mbi = MEMORY_BASIC_INFORMATION()
        r = VirtualQueryEx(hproc, ctypes.c_void_p(addr),
                           ctypes.byref(mbi),
                           ctypes.sizeof(MEMORY_BASIC_INFORMATION))
        if r == 0:
            # VQ failed; skip one page and try again.
            addr = (addr & ~0xFFF) + 0x1000
            continue
        region_end = int(mbi.BaseAddress or 0) + int(mbi.RegionSize)
        slice_end  = min(region_end, end)
        slice_sz   = slice_end - addr
        if mbi.State != MEM_COMMIT \
           or (mbi.Protect & PAGE_NOACCESS) \
           or (mbi.Protect & PAGE_GUARD) \
           or mbi.Protect == 0:
            addr = slice_end
            continue
        cursor = addr
        while cursor < slice_end:
            chunk = min(step, slice_end - cursor)
            buf = (ctypes.c_ubyte * chunk)()
            got = ctypes.c_size_t(0)
            ok = ReadProcessMemory(hproc, ctypes.c_void_p(cursor),
                                   buf, chunk, ctypes.byref(got))
            if not ok or got.value == 0:
                # Partial-read fallback: advance one page, leave zeros in out.
                cursor += 0x1000
                continue
            out[cursor - base : cursor - base + got.value] = bytes(buf[:got.value])
            cursor += got.value
        addr = slice_end
    return bytes(out)

def parse_pe_sections(image: bytes) -> list:
    # Minimal PE header walk -- just enough to list sections for the sidecar.
    if len(image) < 0x40 or image[:2] != b"MZ":
        return []
    e_lfanew = struct.unpack_from("<I", image, 0x3C)[0]
    if e_lfanew + 24 > len(image) or image[e_lfanew:e_lfanew+4] != b"PE\0\0":
        return []
    coff = e_lfanew + 4
    num_sections = struct.unpack_from("<H", image, coff + 2)[0]
    size_opt     = struct.unpack_from("<H", image, coff + 16)[0]
    sh_off       = coff + 20 + size_opt
    secs = []
    for i in range(num_sections):
        off = sh_off + i * 40
        if off + 40 > len(image):
            break
        name = image[off:off+8].rstrip(b"\x00").decode("latin-1", "replace")
        vsize, va, rsize, roff = struct.unpack_from("<IIII", image, off + 8)
        chars = struct.unpack_from("<I", image, off + 36)[0]
        secs.append({"name": name, "va": va, "vsize": vsize,
                     "raw_off": roff, "raw_size": rsize,
                     "characteristics": chars})
    return secs

def dump_image(hproc, mod: dict, out_dir: Path, tag: str) -> dict:
    size = mod["size"]
    if size <= 0 or size > 2 * 1024 * 1024 * 1024:
        _die(f"implausible size for {tag}: {size}")
    print(f"[+] reading {size:,} bytes from {mod['name']} base={hex(mod['base'])}")
    t0 = time.perf_counter()
    image = read_vm(hproc, mod["base"], size)
    t1 = time.perf_counter()
    bin_path = out_dir / f"{tag}.bin"
    bin_path.write_bytes(image)
    sections = parse_pe_sections(image)
    sidecar = {
        "tag":     tag,
        "base":    mod["base"],
        "size":    size,
        "entry":   mod["entry"],
        "path":    mod["path"],
        "name":    mod["name"],
        "sha256":  hashlib.sha256(image).hexdigest(),
        "sections": sections,
        "read_seconds": round(t1 - t0, 3),
        "captured_utc": _utc_iso(),
    }
    (out_dir / f"{tag}.json").write_text(json.dumps(sidecar, indent=2))
    print(f"    wrote {bin_path.name} ({len(image):,} B) + {tag}.json")
    return sidecar

# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description="META2 dumper: capture unpacked "
                                 "FortniteClient + EOSSDK image bytes")
    ap.add_argument("--out", type=Path,
                    default=Path(__file__).resolve().parent,
                    help="Output directory (default: this script's folder)")
    ap.add_argument("--pid", type=int,
                    help="Specific Fortnite PID (bypasses process scan)")
    ap.add_argument("--wait", type=float, default=300.0,
                    help="Seconds to wait for EOSSDK to load (default 300; "
                         "0 = fail immediately if not already loaded)")
    ap.add_argument("--poll", type=float, default=1.0,
                    help="Poll interval in seconds (default 1.0)")
    ap.add_argument("--no-eossdk", action="store_true",
                    help="Skip capturing EOSSDK image (only grab Fortnite)")
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)

    # 1. Locate Fortnite PID.
    if args.pid:
        pid = args.pid
    else:
        matches = find_pids_by_name(FORTNITE_MOD.lower())
        if not matches:
            _die(f"no process matched {FORTNITE_MOD} -- is the game running?")
        if len(matches) > 1:
            print(f"[!] multiple Fortnite PIDs found: {matches}; using first")
        pid = matches[0][0]
    print(f"[+] Fortnite PID = {pid}")

    # 2. Open with the minimum rights needed.
    hproc = OpenProcess(PROCESS_QUERY_INFORMATION | PROCESS_VM_READ, False, pid)
    if not hproc:
        err = ctypes.get_last_error()
        hint = ""
        if err == 5:  # ERROR_ACCESS_DENIED
            hint = (" -- ERROR_ACCESS_DENIED. EAC likely has the process "
                    "protected. Escalate: (a) run as SYSTEM via psexec -s, "
                    "(b) use the ps1 fallback to procdump as SYSTEM, "
                    "(c) kernel-mode copy via livekd / !process, "
                    "(d) capture during the launcher window before EAC "
                    "attaches (phase=PREFLIGHT).")
        _die(f"OpenProcess(pid={pid}) failed, winerr={err}{hint}")
    print(f"[+] opened process handle")

    try:
        # 3. Wait for EOSSDK to appear.
        deadline = time.monotonic() + max(0.0, args.wait)
        fortnite_mod = None
        eossdk_mod   = None
        while True:
            mods = enum_modules(hproc)
            fortnite_mod = next((m for m in mods if m["name"].lower() == FORTNITE_MOD.lower()), None)
            eossdk_mod   = next((m for m in mods if m["name"].lower() == EOSSDK_MOD.lower()), None)
            if fortnite_mod and (eossdk_mod or args.no_eossdk):
                phase = "LIVE" if eossdk_mod else "PREFLIGHT"
                print(f"[+] phase={phase}; {len(mods)} modules mapped")
                break
            if time.monotonic() >= deadline:
                if not fortnite_mod:
                    _die("Fortnite module not visible in own PID (???)")
                _die("EOSSDK did not load within --wait; try again after game "
                     "has fully started, or pass --no-eossdk")
            time.sleep(args.poll)

        # 4. Dump Fortnite image (the unpacked one -- this is the point).
        fn_sidecar = dump_image(hproc, fortnite_mod, args.out, "fortnite_unpacked")

        # 5. Dump EOSSDK image (so the analyzer has the live copy to cross-check
        #    against the pinned on-disk copy).
        eos_sidecar = None
        if eossdk_mod and not args.no_eossdk:
            eos_sidecar = dump_image(hproc, eossdk_mod, args.out, "eossdk_live")

        # 6. Capture manifest.
        manifest = {
            "capture_utc":   _utc_iso(),
            "pid":           pid,
            "fortnite":      {"base": fortnite_mod["base"],
                              "size": fortnite_mod["size"],
                              "path": fortnite_mod["path"]},
            "eossdk":        ({"base": eossdk_mod["base"],
                               "size": eossdk_mod["size"],
                               "path": eossdk_mod["path"]}
                              if eossdk_mod else None),
            "fortnite_sidecar_sha256": fn_sidecar["sha256"],
            "eossdk_sidecar_sha256":   eos_sidecar["sha256"] if eos_sidecar else None,
            "host": {
                "python":  sys.version.split()[0],
                "cwd":     os.getcwd(),
            },
        }
        (args.out / "capture_manifest.json").write_text(json.dumps(manifest, indent=2))
        print(f"[+] wrote capture_manifest.json")
        print(f"[+] done. next: python META2_analyze.py --in {args.out}")
        return 0
    finally:
        CloseHandle(hproc)

if __name__ == "__main__":
    sys.exit(main())
