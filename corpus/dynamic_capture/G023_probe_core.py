# G023_probe_core.py
#
# Dynamic probe matrix for the EAC detection-vector gap G023.
#
# This file is the Python side of the probe harness. The PowerShell
# orchestrator (G023_probe_matrix.ps1) calls each sub-command once per
# probe and consumes the JSON printed on stdout.
#
# Policy honored (per C:\Users\user\Downloads\eac\CLAUDE.md and the
# G023 task spec):
#   - no network calls of any kind
#   - no writes outside the harness output directory
#   - every finding grounded in an actual syscall return / module list
#     that can be re-derived by hand
#
# The probes map to the detection surfaces catalogued in
# ATTACK_TREE_DETECTION_MODEL.md.  No probe needs the EAC driver to be
# running; where a probe depends on the driver or the stub DLL being
# injected, the probe reports "stub_absent" instead of inventing
# behavior.
#
# Ships as one file so the orchestrator never has to care about an
# import path. All ctypes use raw NTSTATUS semantics -- no exceptions
# cross the sub-command boundary.

import argparse
import ctypes
import ctypes.wintypes as wt
import json
import math
import os
import sys
import time

# ---------- NT types + prototypes ------------------------------------------

NTSTATUS = ctypes.c_long
SIZE_T   = ctypes.c_size_t
PVOID    = ctypes.c_void_p
HANDLE   = wt.HANDLE
ULONG    = wt.ULONG
BOOL     = wt.BOOL

NT_CURRENT_PROCESS = HANDLE(-1)

# access rights (winnt.h)
PROCESS_VM_READ            = 0x00000010
PROCESS_QUERY_LIMITED_INFO = 0x00001000
PROCESS_QUERY_INFORMATION  = 0x00000400

# NtAllocateVirtualMemory
MEM_COMMIT   = 0x00001000
MEM_RESERVE  = 0x00002000
MEM_RELEASE  = 0x00008000
PAGE_READWRITE = 0x04

# NtQuerySystemInformation class (ntddk.h / undocumented)
#   phnt/ntexapi.h lists SystemKernelDebuggerInformation as entry #35 (0x23).
#   Empirically probed on Windows 10 19045 (2026-12-05): class=35 returns
#   a 2-byte BOOLEAN pair; class=23 returns a 384-byte processor-performance
#   array (STATUS_INFO_LENGTH_MISMATCH for a 2-byte buffer).
SystemKernelDebuggerInformation = 35   # 0x23

# NtQueryInformationProcess class
ProcessDebugPort = 7

# NTSTATUS literals we distinguish
STATUS_SUCCESS                = 0x00000000
STATUS_ACCESS_DENIED          = -1073741790  # 0xC0000022 as signed long
STATUS_PARTIAL_COPY           = -1073741725  # 0xC0000232 vs 0x8000000D ERROR_PARTIAL_COPY
STATUS_INVALID_HANDLE         = -1073741816  # 0xC0000008
STATUS_INVALID_PARAMETER      = -1073741811  # 0xC000000D

ntdll = ctypes.WinDLL("ntdll.dll")
kernel32 = ctypes.WinDLL("kernel32.dll", use_last_error=True)
psapi = ctypes.WinDLL("psapi.dll", use_last_error=True)

# NtQuerySystemInformation
ntdll.NtQuerySystemInformation.restype = NTSTATUS
ntdll.NtQuerySystemInformation.argtypes = [ULONG, PVOID, ULONG, ctypes.POINTER(ULONG)]

# NtAllocateVirtualMemory
ntdll.NtAllocateVirtualMemory.restype = NTSTATUS
ntdll.NtAllocateVirtualMemory.argtypes = [
    HANDLE, ctypes.POINTER(PVOID), SIZE_T, ctypes.POINTER(SIZE_T),
    ULONG, ULONG
]

# NtFreeVirtualMemory
ntdll.NtFreeVirtualMemory.restype = NTSTATUS
ntdll.NtFreeVirtualMemory.argtypes = [
    HANDLE, ctypes.POINTER(PVOID), ctypes.POINTER(SIZE_T), ULONG
]

# NtReadVirtualMemory
ntdll.NtReadVirtualMemory.restype = NTSTATUS
ntdll.NtReadVirtualMemory.argtypes = [
    HANDLE, PVOID, PVOID, SIZE_T, ctypes.POINTER(SIZE_T)
]

# NtQueryInformationProcess (anti-debug)
ntdll.NtQueryInformationProcess.restype = NTSTATUS
ntdll.NtQueryInformationProcess.argtypes = [
    HANDLE, ULONG, PVOID, ULONG, ctypes.POINTER(ULONG)
]

# OpenProcess / CloseHandle
kernel32.OpenProcess.restype = HANDLE
kernel32.OpenProcess.argtypes = [ULONG, BOOL, ULONG]
kernel32.CloseHandle.restype = BOOL
kernel32.CloseHandle.argtypes = [HANDLE]
kernel32.GetCurrentProcessId.restype = ULONG
kernel32.GetCurrentProcessId.argtypes = []
kernel32.GetCurrentProcess.restype = HANDLE
kernel32.GetCurrentProcess.argtypes = []

# Toolhelp32 for process enum
TH32CS_SNAPPROCESS = 0x00000002
INVALID_HANDLE_VALUE = HANDLE(-1).value

class PROCESSENTRY32W(ctypes.Structure):
    _fields_ = [
        ("dwSize",              ULONG),
        ("cntUsage",            ULONG),
        ("th32ProcessID",       ULONG),
        ("th32DefaultHeapID",   ctypes.c_void_p),
        ("th32ModuleID",        ULONG),
        ("cntThreads",          ULONG),
        ("th32ParentProcessID", ULONG),
        ("pcPriClassBase",      ctypes.c_long),
        ("dwFlags",             ULONG),
        ("szExeFile",           ctypes.c_wchar * 260),
    ]

kernel32.CreateToolhelp32Snapshot.restype = HANDLE
kernel32.CreateToolhelp32Snapshot.argtypes = [ULONG, ULONG]
kernel32.Process32FirstW.restype = BOOL
kernel32.Process32FirstW.argtypes = [HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
kernel32.Process32NextW.restype = BOOL
kernel32.Process32NextW.argtypes = [HANDLE, ctypes.POINTER(PROCESSENTRY32W)]

# psapi.EnumProcessModulesEx + GetModuleFileNameExW
LIST_MODULES_ALL = 0x03

psapi.EnumProcessModulesEx.restype = BOOL
psapi.EnumProcessModulesEx.argtypes = [
    HANDLE, ctypes.POINTER(wt.HMODULE), ULONG, ctypes.POINTER(ULONG), ULONG
]
psapi.GetModuleFileNameExW.restype = ULONG
psapi.GetModuleFileNameExW.argtypes = [HANDLE, wt.HMODULE, wt.LPWSTR, ULONG]

SYSTEM_KERNEL_DEBUGGER_INFORMATION = ctypes.c_ubyte * 2  # Enabled, NotPresent


# ---------- helpers --------------------------------------------------------

def _ntstatus_hex(status):
    return "0x%08X" % (status & 0xFFFFFFFF)


def _shannon_entropy(buf):
    if not buf:
        return 0.0
    counts = [0] * 256
    for b in buf:
        counts[b] += 1
    n = len(buf)
    e = 0.0
    for c in counts:
        if c:
            p = c / n
            e -= p * math.log2(p)
    return round(e, 4)


def _emit(obj):
    sys.stdout.write(json.dumps(obj, ensure_ascii=False))
    sys.stdout.write("\n")
    sys.stdout.flush()


# ---------- sub-commands ---------------------------------------------------

def cmd_self_pid(_args):
    _emit({"ok": True, "self_pid": int(kernel32.GetCurrentProcessId())})
    return 0


def cmd_find_proc(args):
    name_lower = args.name.lower()
    hits = []
    snap = kernel32.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
    if snap == INVALID_HANDLE_VALUE:
        _emit({"ok": False, "error": "snapshot_failed",
               "last_error": ctypes.get_last_error()})
        return 1
    try:
        pe = PROCESSENTRY32W()
        pe.dwSize = ctypes.sizeof(PROCESSENTRY32W)
        ok = kernel32.Process32FirstW(snap, ctypes.byref(pe))
        while ok:
            if pe.szExeFile.lower() == name_lower:
                hits.append({
                    "pid": int(pe.th32ProcessID),
                    "parent_pid": int(pe.th32ParentProcessID),
                    "name": pe.szExeFile,
                })
            ok = kernel32.Process32NextW(snap, ctypes.byref(pe))
    finally:
        kernel32.CloseHandle(snap)
    _emit({"ok": True, "query": args.name, "hits": hits})
    return 0


def _enum_modules_for(hproc):
    needed = ULONG(0)
    buf = (wt.HMODULE * 4096)()
    size = ULONG(ctypes.sizeof(buf))
    if not psapi.EnumProcessModulesEx(hproc, buf, size, ctypes.byref(needed),
                                      LIST_MODULES_ALL):
        return None
    count = needed.value // ctypes.sizeof(wt.HMODULE)
    names = []
    for i in range(min(count, 4096)):
        path_buf = ctypes.create_unicode_buffer(32768)
        n = psapi.GetModuleFileNameExW(hproc, buf[i], path_buf, 32768)
        if n:
            names.append(path_buf.value)
    return names


def cmd_enum_modules(args):
    pid = args.pid or 0
    if pid == 0 or pid == int(kernel32.GetCurrentProcessId()):
        hproc = kernel32.GetCurrentProcess()
        opened = False
    else:
        hproc = kernel32.OpenProcess(
            PROCESS_QUERY_LIMITED_INFO | 0x0010,  # +PROCESS_VM_READ
            False, pid)
        opened = True
        if not hproc:
            _emit({"ok": False, "error": "open_failed",
                   "last_error": ctypes.get_last_error(),
                   "pid": pid})
            return 1
    try:
        mods = _enum_modules_for(hproc)
        if mods is None:
            _emit({"ok": False, "error": "enum_failed",
                   "last_error": ctypes.get_last_error(),
                   "pid": pid})
            return 1
        stub_matches = [m for m in mods
                        if os.path.basename(m).lower().startswith("eac_usermode_")]
        _emit({
            "ok": True,
            "pid": pid or int(kernel32.GetCurrentProcessId()),
            "module_count": len(mods),
            "modules": mods,
            "eac_usermode_stub_loaded": bool(stub_matches),
            "eac_usermode_stub_paths": stub_matches,
        })
    finally:
        if opened:
            kernel32.CloseHandle(hproc)
    return 0


def cmd_probe_open(args):
    """Probe D4d: open a handle to a process with PROCESS_VM_READ.

    Records success + NTSTATUS so the ObReg-callback classification can
    be verified: if D4d stripped PROCESS_VM_READ or vetoed the open, the
    handle would come back NULL with GetLastError() = ERROR_ACCESS_DENIED.
    The dossier CORRECTIONS.md says D4d is AUDIT ONLY, so the expectation
    here is: handle is non-null, GLE==0.
    """
    pid = args.pid
    t0 = time.perf_counter()
    h = kernel32.OpenProcess(PROCESS_VM_READ, False, pid)
    gle = ctypes.get_last_error()
    t1 = time.perf_counter()
    if h:
        kernel32.CloseHandle(h)
    _emit({
        "ok": True,
        "probe": "P2_openprocess_vm_read",
        "pid": pid,
        "handle_valid": bool(h),
        "handle_raw": int(h) if h else 0,
        "last_error": gle,
        "latency_us": int((t1 - t0) * 1_000_000),
        "expected": "D4d is audit-only (CORRECTIONS.md Sec 4). Handle MUST be non-null and GLE==0 when the probe runs as admin and pid is live.",
    })
    return 0


def cmd_probe_alloc(_args):
    """Probe D2 slot 0 (NtAllocateVirtualMemory hook).

    Calls NtAllocateVirtualMemory on the current process.  The stub DLL,
    when injected, intercepts this call and records {type=0, pid, base,
    size} into the IPC ring described in
    EAC_USERMODE_STUB_ALL_TRAMPOLINES.md.  The probe also enumerates its
    own modules first so the orchestrator can tell whether the stub was
    actually mediating the call or whether the probe process ran raw.
    """
    pid = int(kernel32.GetCurrentProcessId())
    hproc = kernel32.GetCurrentProcess()
    mods = _enum_modules_for(hproc) or []
    stub_loaded = any(os.path.basename(m).lower().startswith("eac_usermode_")
                      for m in mods)
    base = PVOID(0)
    size = SIZE_T(0x1000)
    t0 = time.perf_counter()
    status = ntdll.NtAllocateVirtualMemory(
        hproc, ctypes.byref(base), 0, ctypes.byref(size),
        MEM_COMMIT | MEM_RESERVE, PAGE_READWRITE)
    t1 = time.perf_counter()
    freed = None
    if status == STATUS_SUCCESS:
        rbase = PVOID(base.value)
        rsize = SIZE_T(0)
        freed = ntdll.NtFreeVirtualMemory(hproc, ctypes.byref(rbase),
                                          ctypes.byref(rsize), MEM_RELEASE)
    _emit({
        "ok": True,
        "probe": "P3_ntallocatevirtualmemory_self",
        "self_pid": pid,
        "status": _ntstatus_hex(status),
        "status_decimal": int(status),
        "base": int(base.value or 0),
        "freed_status": _ntstatus_hex(freed) if freed is not None else None,
        "latency_us": int((t1 - t0) * 1_000_000),
        "eac_usermode_stub_loaded": stub_loaded,
        "arbitration": (
            "mediated_by_stub" if stub_loaded else "raw_syscall_path"
        ),
        "expected": "If stub is present, NtAllocateVirtualMemory passes through slot 0 trampoline (EAC_USERMODE_STUB_ALL_TRAMPOLINES.md). If stub is NOT present, call hits ntdll directly and no EAC telemetry is emitted -- that itself is the finding.",
    })
    return 0


def cmd_probe_read(args):
    """Probe D2 slot 1 (NtReadVirtualMemory hook) + hook arbitration.

    Opens a handle to the target PID with PROCESS_VM_READ and reads one
    page.  Captures the NTSTATUS, the number of bytes transferred, and
    the Shannon entropy of the first 128 bytes so the orchestrator can
    tell apart the three possible outcomes:

      status=0, data != zeroes            --> read passed, no veto
      status=0, data = zeroes, len=0x1000 --> synth-return (allow+zero)
      status=STATUS_ACCESS_DENIED         --> veto path

    The target VA defaults to 0x140000000 (FortniteClient image base per
    EAC_MASTER_DOSSIER_FINAL.md).  Caller may override.
    """
    pid = args.pid
    va  = int(args.va, 16) if args.va.startswith("0x") else int(args.va)
    nbytes = args.len
    hproc = kernel32.OpenProcess(PROCESS_VM_READ, False, pid)
    if not hproc:
        _emit({
            "ok": False,
            "probe": "P4_ntreadvirtualmemory_game",
            "pid": pid,
            "error": "openprocess_failed",
            "last_error": ctypes.get_last_error(),
        })
        return 1
    try:
        buf = (ctypes.c_ubyte * nbytes)()
        xferred = SIZE_T(0)
        t0 = time.perf_counter()
        status = ntdll.NtReadVirtualMemory(
            hproc, PVOID(va), buf, nbytes, ctypes.byref(xferred))
        t1 = time.perf_counter()
        head = bytes(buf[:128])
        entropy = _shannon_entropy(head)
        all_zero = all(b == 0 for b in head)
        mz = (head[:2] == b"MZ")
        if status == STATUS_SUCCESS:
            if all_zero:
                interp = "synth_return_zero"
            elif mz:
                interp = "raw_read_mz_dos_header"
            else:
                interp = "raw_read_nonzero_noMZ"
        elif status == STATUS_ACCESS_DENIED:
            interp = "access_denied_veto"
        else:
            interp = "other_nt_error"
        _emit({
            "ok": True,
            "probe": "P4_ntreadvirtualmemory_game",
            "pid": pid,
            "va": hex(va),
            "requested": nbytes,
            "transferred": int(xferred.value),
            "status": _ntstatus_hex(status),
            "status_decimal": int(status),
            "head_hex_first64": head[:64].hex(),
            "head_entropy_first128": entropy,
            "head_all_zero_first128": all_zero,
            "head_mz_signature": mz,
            "interpretation": interp,
            "latency_us": int((t1 - t0) * 1_000_000),
            "expected": "D2 slot 1 is a hybrid allow/veto/synth per EAC_USERMODE_STUB_ALL_TRAMPOLINES.md Slot 1. Stub must be injected into the probe process for mediation; otherwise the call lands raw on ntdll.",
        })
    finally:
        kernel32.CloseHandle(hproc)
    return 0


def cmd_probe_debug(_args):
    """Probe D13 + the kernel-debugger flag EAC's preflight reads.

    Reads:
      - NtQuerySystemInformation(SystemKernelDebuggerInformation=0x17)
        -> KernelDebuggerEnabled, KernelDebuggerNotPresent
      - NtQueryInformationProcess(current, ProcessDebugPort=7)
        -> DebugPort (non-null = debugger attached)

    No boot-state changes. Fully read-only.
    """
    buf = SYSTEM_KERNEL_DEBUGGER_INFORMATION()
    rl = ULONG(0)
    s1 = ntdll.NtQuerySystemInformation(
        SystemKernelDebuggerInformation,
        ctypes.byref(buf), ctypes.sizeof(buf), ctypes.byref(rl))
    kd_enabled = bool(buf[0])
    kd_not_present = bool(buf[1])

    dbg_port = PVOID(0)
    rl2 = ULONG(0)
    s2 = ntdll.NtQueryInformationProcess(
        kernel32.GetCurrentProcess(),
        ProcessDebugPort,
        ctypes.byref(dbg_port), ctypes.sizeof(dbg_port), ctypes.byref(rl2))

    _emit({
        "ok": True,
        "probe": "P5_kernel_debug_flag_probe",
        "SystemKernelDebuggerInformation": {
            "status": _ntstatus_hex(s1),
            "KernelDebuggerEnabled":   kd_enabled,
            "KernelDebuggerNotPresent": kd_not_present,
        },
        "ProcessDebugPort": {
            "status": _ntstatus_hex(s2),
            "value_nonzero": bool(dbg_port.value),
            "raw": int(dbg_port.value or 0),
        },
        "eac_mapping": (
            "adll ADLL_ANTIDEBUG_PROBE_TRACE.md uses both: PEB BeingDebugged "
            "(gs:[0x30]+2) and NtQueryInformationProcess(ProcessDebugPort). "
            "The driver also tests KernelDebuggerEnabled via its own call. "
            "If either is non-zero, launcher_error.error_debugger / "
            "error_kernel_debug fires."
        ),
        "expected": (
            "On a clean machine: KernelDebuggerEnabled=False, "
            "KernelDebuggerNotPresent=True, ProcessDebugPort=0. "
            "Enabling 'bcdedit /debug on' and rebooting will flip "
            "KernelDebuggerEnabled to True -- the orchestrator offers "
            "an OPT-IN step to do so and a reversal step."
        ),
    })
    return 0


# ---------- arg parsing ----------------------------------------------------

def build_parser():
    p = argparse.ArgumentParser(prog="G023_probe_core")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("self_pid")

    pf = sub.add_parser("find_proc")
    pf.add_argument("name")

    pem = sub.add_parser("enum_modules")
    pem.add_argument("--pid", type=int, default=0)

    po = sub.add_parser("probe_open")
    po.add_argument("--pid", type=int, required=True)

    sub.add_parser("probe_alloc")

    pr = sub.add_parser("probe_read")
    pr.add_argument("--pid", type=int, required=True)
    pr.add_argument("--va",  type=str, default="0x140000000")
    pr.add_argument("--len", type=int, default=0x1000)

    sub.add_parser("probe_debug")

    return p


HANDLERS = {
    "self_pid":     cmd_self_pid,
    "find_proc":    cmd_find_proc,
    "enum_modules": cmd_enum_modules,
    "probe_open":   cmd_probe_open,
    "probe_alloc":  cmd_probe_alloc,
    "probe_read":   cmd_probe_read,
    "probe_debug":  cmd_probe_debug,
}


def main(argv):
    parser = build_parser()
    args = parser.parse_args(argv)
    fn = HANDLERS[args.cmd]
    try:
        return fn(args)
    except Exception as e:
        _emit({"ok": False, "error": "unhandled_exception",
               "type": type(e).__name__, "msg": str(e)})
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
