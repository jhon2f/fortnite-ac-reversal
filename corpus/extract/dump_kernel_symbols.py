#!/usr/bin/env python3
"""
dump_kernel_symbols.py - extract every exported + importable symbol name
from the locally-installed Windows kernel binaries. This is the wordlist
corpus for fmix64 preimage attack.
"""
from __future__ import annotations
import os, sys
import pefile

EACDIR = r"C:\Users\user\Downloads\eac"
OUT = os.path.join(EACDIR, "windows_kernel_symbols.txt")

TARGETS = [
    r"C:\Windows\System32\ntoskrnl.exe",
    r"C:\Windows\System32\ntdll.dll",
    r"C:\Windows\System32\kernel32.dll",
    r"C:\Windows\System32\kernelbase.dll",
    r"C:\Windows\System32\hal.dll",
    r"C:\Windows\System32\drivers\fltmgr.sys",
    r"C:\Windows\System32\drivers\tcpip.sys",
    r"C:\Windows\System32\drivers\ndis.sys",
    r"C:\Windows\System32\drivers\ksecdd.sys",
    r"C:\Windows\System32\drivers\cng.sys",
    r"C:\Windows\System32\drivers\bam.sys",
    r"C:\Windows\System32\drivers\pcw.sys",
    r"C:\Windows\System32\drivers\dxgkrnl.sys",
    r"C:\Windows\System32\drivers\win32kbase.sys",
    r"C:\Windows\System32\win32k.sys",
    r"C:\Windows\System32\win32kfull.sys",
    r"C:\Windows\System32\user32.dll",
    r"C:\Windows\System32\advapi32.dll",
    r"C:\Windows\System32\psapi.dll",
    r"C:\Windows\System32\ole32.dll",
    r"C:\Windows\System32\oleaut32.dll",
    r"C:\Windows\System32\msvcrt.dll",
    r"C:\Windows\System32\crypt32.dll",
    r"C:\Windows\System32\bcrypt.dll",
    r"C:\Windows\System32\bcryptprimitives.dll",
    r"C:\Windows\System32\winhttp.dll",
    r"C:\Windows\System32\ws2_32.dll",
    r"C:\Windows\System32\iphlpapi.dll",
    r"C:\Windows\System32\dbghelp.dll",
    r"C:\Windows\System32\setupapi.dll",
    r"C:\Windows\System32\gdi32.dll",
    r"C:\Windows\System32\shell32.dll",
    r"C:\Windows\System32\wintrust.dll",
    r"C:\Windows\System32\dbgcore.dll",
]


def main() -> int:
    names = set()
    for p in TARGETS:
        if not os.path.exists(p):
            continue
        try:
            pe = pefile.PE(p, fast_load=True)
            pe.parse_data_directories(directories=[
                pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"],
                pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"],
            ])
            if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
                for sym in pe.DIRECTORY_ENTRY_EXPORT.symbols:
                    if sym.name:
                        try: names.add(sym.name.decode("ascii"))
                        except UnicodeDecodeError: pass
                    if sym.forwarder:
                        try: names.add(sym.forwarder.decode("ascii"))
                        except UnicodeDecodeError: pass
            if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
                for mod in pe.DIRECTORY_ENTRY_IMPORT:
                    for imp in mod.imports:
                        if imp.name:
                            try: names.add(imp.name.decode("ascii"))
                            except UnicodeDecodeError: pass
            pe.close()
            print(f"  {os.path.basename(p)}: cumulative {len(names)} unique names", flush=True)
        except Exception as e:
            print(f"  SKIP {p}: {e}", flush=True)

    # Also add common anti-cheat-relevant prefixes/suffixes expanded manually
    common = [
        "NtClose", "NtCreateFile", "NtOpenFile", "NtReadFile", "NtWriteFile",
        "NtQueryInformationProcess", "NtQueryInformationThread",
        "NtQuerySystemInformation", "NtCreateSection", "NtMapViewOfSection",
        "NtUnmapViewOfSection", "NtOpenProcess", "NtOpenThread",
        "NtQueryVirtualMemory", "NtReadVirtualMemory", "NtWriteVirtualMemory",
        "NtProtectVirtualMemory", "NtAllocateVirtualMemory", "NtFreeVirtualMemory",
        "ObReferenceObjectByHandle", "ObReferenceObjectByName",
        "ObDereferenceObject", "ObOpenObjectByName",
        "PsLookupProcessByProcessId", "PsLookupThreadByThreadId",
        "PsGetProcessImageFileName", "PsSetCreateProcessNotifyRoutineEx",
        "PsSetCreateThreadNotifyRoutine", "PsSetLoadImageNotifyRoutine",
        "MmGetPhysicalMemoryRanges", "MmMapIoSpace", "MmUnmapIoSpace",
        "MmMapLockedPagesSpecifyCache", "MmUnmapLockedPages",
        "MmProbeAndLockPages", "MmAllocateContiguousMemory", "MmFreeContiguousMemory",
        "MmSystemRangeStart", "MmGetSystemRoutineAddress",
        "KeStackAttachProcess", "KeUnstackDetachProcess",
        "KeDelayExecutionThread", "KeInitializeDpc", "KeInsertQueueDpc",
        "ExAllocatePool", "ExAllocatePoolWithTag", "ExFreePool", "ExFreePoolWithTag",
        "ExAllocatePool2", "ExAllocatePool3",
        "ZwClose", "ZwCreateFile", "ZwOpenFile", "ZwReadFile", "ZwWriteFile",
        "ZwQueryInformationProcess", "ZwQuerySystemInformation",
        "IoGetCurrentProcess", "IoCreateDevice", "IoDeleteDevice",
        "IoCreateSymbolicLink", "IoDeleteSymbolicLink",
        "IoRegisterDriverReinitialization", "IoAttachDeviceToDeviceStack",
        "ZwQuerySystemInformationEx", "RtlInitUnicodeString", "RtlCopyUnicodeString",
        "RtlEqualUnicodeString", "RtlCompareUnicodeString",
        "RtlGetVersion", "RtlQueryRegistryValues", "RtlWriteRegistryValue",
        "FltRegisterFilter", "FltUnregisterFilter", "FltStartFiltering",
        "FltSendMessage", "FltGetFileNameInformation", "FltCreateFile",
        "SeAccessCheck", "SeSinglePrivilegeCheck", "SePrivilegeCheck",
        "CmRegisterCallbackEx", "CmUnRegisterCallback",
        "PsLookupProcessThreadByCid", "ZwOpenProcess", "ZwOpenThread",
        "RtlPcToFileHeader", "RtlLookupFunctionEntry",
        "KeGetCurrentIrql", "KeRaiseIrql", "KeLowerIrql",
        "KeAcquireSpinLock", "KeReleaseSpinLock",
        "HalGetInterruptVector", "HalpCheckForEventTranslations",
        "DbgPrintEx", "DbgBreakPoint", "KdChangeOption",
        "PsInitialSystemProcess", "PsGetProcessId", "PsGetProcessPeb",
        "PsGetProcessWin32Process", "PsGetThreadProcess",
    ]
    names.update(common)

    with open(OUT, "w") as fh:
        for n in sorted(names):
            fh.write(n + "\n")
    print(f"total: {len(names)} unique kernel symbol names -> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
