#!/usr/bin/env python3
"""
import_categories.py — for every PE, enumerate every imported function
and classify by capability (file-io / process / memory / registry / crypto /
network / debug / threading / GUI / string / time / misc).

Output: IMPORT_CATEGORIES.md
"""

from __future__ import annotations

import os
import re
import sys
import time
from collections import defaultdict
from typing import Any, Dict, List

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
OUT_MD = os.path.join(EACDIR, "IMPORT_CATEGORIES.md")


CATEGORY_RULES = [
    ("file-io",      re.compile(r"CreateFile|ReadFile|WriteFile|DeleteFile|CopyFile|MoveFile|FindFile|GetFileAttr|SetFilePointer|FlushFile|LockFile|UnlockFile|NtCreateFile|NtReadFile|NtWriteFile|NtQueryInformationFile|NtSetInformationFile|ZwCreateFile", re.IGNORECASE)),
    ("process",      re.compile(r"CreateProcess|TerminateProcess|OpenProcess|GetProcess|EnumProcesses|SuspendProcess|ResumeProcess|NtOpenProcess|NtCreateProcess|NtTerminateProcess|NtQueryInformationProcess|NtSuspendProcess|NtResumeProcess|PsLookupProcess|PsGetCurrentProcess|GetCurrentProcess", re.IGNORECASE)),
    ("thread",       re.compile(r"CreateThread|SuspendThread|ResumeThread|TerminateThread|OpenThread|GetThread|SetThread|NtCreateThread|NtOpenThread|NtTerminateThread|PsCreateSystem|KeGetCurrentThread", re.IGNORECASE)),
    ("memory",       re.compile(r"VirtualAlloc|VirtualFree|VirtualProtect|VirtualQuery|HeapAlloc|HeapFree|HeapCreate|HeapDestroy|LocalAlloc|GlobalAlloc|ReadProcessMemory|WriteProcessMemory|NtAllocateVirtualMemory|NtFreeVirtualMemory|NtProtectVirtualMemory|NtReadVirtualMemory|NtWriteVirtualMemory|MmAllocateNonCachedMemory|ExAllocatePool|ExFreePool|RtlCopyMemory|RtlZeroMemory", re.IGNORECASE)),
    ("registry",     re.compile(r"RegOpenKey|RegCreateKey|RegCloseKey|RegQueryValue|RegSetValue|RegDeleteKey|RegEnumKey|RegEnumValue|NtOpenKey|NtCreateKey|NtQueryKey|NtQueryValueKey|NtSetValueKey|NtDeleteKey|ZwOpenKey|ZwCreateKey|ZwQueryValueKey|ZwSetValueKey", re.IGNORECASE)),
    ("crypto",       re.compile(r"BCrypt|NCrypt|CryptAcquireContext|CryptCreateHash|CryptHashData|CryptEncrypt|CryptDecrypt|CryptGenKey|CryptImportKey|CryptExportKey|CryptSignHash|CryptVerifySignature|CertOpen|CertCreate|CertFind|CertVerify|CertFree|SslHandshake|Tls|AES|SHA|RSA|CryptBinaryToString|CryptStringToBinary", re.IGNORECASE)),
    ("network",      re.compile(r"WSA|socket|connect|send|recv|listen|bind|accept|gethost|getaddrinfo|freeaddrinfo|InternetOpen|InternetConnect|HttpOpen|HttpSend|WinHttp|URLDownload|curl_", re.IGNORECASE)),
    ("debug",        re.compile(r"IsDebuggerPresent|CheckRemoteDebugger|OutputDebugString|DebugBreak|DebugActiveProcess|NtQueryInformationProcess|NtQuerySystemInformation|KdDisableDebugger|KdEnableDebugger|DbgPrint|KeBugCheck", re.IGNORECASE)),
    ("gui",          re.compile(r"CreateWindow|ShowWindow|MessageBox|GetDC|ReleaseDC|LoadIcon|LoadCursor|RegisterClass|DialogBox|FindWindow|SendMessage|PostMessage|TranslateMessage|DispatchMessage|GetWindow|EnumWindow", re.IGNORECASE)),
    ("time",         re.compile(r"GetSystemTime|GetLocalTime|QueryPerformance|GetTickCount|Sleep|WaitForSingleObject|WaitForMultipleObjects|timeBeginPeriod|SetTimer|KillTimer|NtDelayExecution|KeQueryPerformanceCounter|KeQuerySystemTime", re.IGNORECASE)),
    ("string",       re.compile(r"lstrlen|strlen|strcpy|strcat|sprintf|snprintf|_wprintf|_wcslen|_wcscpy|_wcscat|MultiByteToWideChar|WideCharToMultiByte|RtlInitUnicodeString|RtlFreeUnicodeString|RtlCompareUnicodeString", re.IGNORECASE)),
    ("module",       re.compile(r"LoadLibrary|FreeLibrary|GetProcAddress|GetModuleHandle|GetModuleFileName|EnumProcessModules|NtLoadDriver|NtUnloadDriver|PsLoadedModuleList|LdrLoad|LdrGet", re.IGNORECASE)),
    ("ipc",          re.compile(r"CreateEvent|SetEvent|ResetEvent|OpenEvent|CreateMutex|OpenMutex|ReleaseMutex|CreateSemaphore|OpenSemaphore|ReleaseSemaphore|CreateFileMapping|MapViewOfFile|UnmapViewOfFile|OpenFileMapping|CreateNamedPipe|OpenPipe|DeviceIoControl", re.IGNORECASE)),
    ("tpm",          re.compile(r"Tbs|Tpm|NCryptImportKey", re.IGNORECASE)),
]


def categorize(name: str) -> List[str]:
    out = []
    for cat, rx in CATEGORY_RULES:
        if rx.search(name):
            out.append(cat)
    return out or ["misc"]


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        pe = pefile.PE(p, fast_load=False)
        imports: List[Dict[str, Any]] = []
        if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
            for e in pe.DIRECTORY_ENTRY_IMPORT:
                dll = e.dll.decode("ascii","ignore")
                for imp in e.imports:
                    nm = imp.name.decode("ascii","ignore") if imp.name else f"ord_{imp.ordinal}"
                    cats = categorize(nm)
                    imports.append({"dll": dll, "name": nm, "cats": cats})
        reports.append({"binary": b, "imports": imports})
        print(f"[cat] {b}: {len(imports)} imports", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Imports — Categorized by Capability\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Every imported function per PE classified by capability category.\n\n")

        # Per-PE category matrix
        all_cats = [cat for cat, _rx in CATEGORY_RULES] + ["misc"]
        fh.write("## Per-PE capability matrix (import counts)\n\n")
        fh.write("| binary | " + " | ".join(all_cats) + " | total |\n")
        fh.write("|---|" + "---:|"*(len(all_cats)+1) + "\n")
        for r in reports:
            counts = defaultdict(int)
            for i in r["imports"]:
                for c in i["cats"]:
                    counts[c] += 1
            row = [str(counts.get(c, 0)) if counts.get(c, 0) else "·" for c in all_cats]
            fh.write(f"| {r['binary']} | " + " | ".join(row) + f" | **{len(r['imports'])}** |\n")
        fh.write("\n")

        for r in reports:
            fh.write(f"## {r['binary']} — {len(r['imports'])} imports\n\n")
            by_cat: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
            for i in r["imports"]:
                for c in i["cats"]:
                    by_cat[c].append(i)
            for cat in sorted(by_cat.keys()):
                items = by_cat[cat]
                fh.write(f"### {cat} ({len(items)})\n\n")
                fh.write("| dll | import |\n|---|---|\n")
                for it in items[:60]:
                    fh.write(f"| `{it['dll']}` | `{it['name']}` |\n")
                if len(items) > 60:
                    fh.write(f"\n_(…+{len(items)-60} more)_\n")
                fh.write("\n")

    print(f"[cat] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
