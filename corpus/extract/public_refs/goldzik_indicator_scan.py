#!/usr/bin/env python3
"""Pull interesting strings out of a binary and group them by what they hint at.

A first-pass triage tool: it extracts ASCII and UTF-16LE strings and matches
them against a watchlist of API names and markers that tend to show up in
anti-cheat / anti-tamper code — anti-debug, process enumeration, signature
checks, VM detection, TPM, and so on. It doesn't decode or defeat anything;
it just tells you where to start reading.

Point it at any component you legitimately have (service EXE, module, ...):

    python indicator_scan.py <path-to-binary> [--offsets]

On the driver itself expect very little to match — it resolves almost all of
its imports by hash, which is itself the finding.
"""

import re
import sys

WATCHLIST = {
    "anti-debug": [
        "IsDebuggerPresent", "CheckRemoteDebuggerPresent", "NtQueryInformationProcess",
        "ProcessDebugPort", "ProcessDebugFlags", "ProcessDebugObjectHandle",
        "ThreadHideFromDebugger", "DbgUiRemoteBreakin", "DebugActiveProcess",
        "OutputDebugString", "KdDebuggerEnabled", "SystemKernelDebuggerInformation",
    ],
    "process/thread/module enum": [
        "CreateToolhelp32Snapshot", "Process32", "Module32", "Thread32", "Heap32",
        "EnumProcesses", "EnumProcessModules", "GetModuleBaseName",
        "QueryFullProcessImageName", "SystemProcessInformation",
        "SystemHandleInformation", "SystemModuleInformation",
    ],
    "cross-process memory": [
        "NtReadVirtualMemory", "NtProtectVirtualMemory", "NtQueryVirtualMemory",
        "NtGetContextThread", "NtCreateThreadEx", "VirtualQuery",
    ],
    "signature / catalog": [
        "WinVerifyTrust", "WTHelperGetProvSignerFromChain", "WTHelperProvDataFromStateData",
        "CryptCATAdminAcquireContext", "CryptCATAdminCalcHashFromFileHandle",
        "CryptCATAdminEnumCatalogFromHash", "wintrust", "SystemCodeIntegrityInformation",
    ],
    "vm / sandbox / hypervisor": [
        "VMware", "VirtualBox", "VBOX", "qemu", "Hyper-V", "hypervisor",
        "sandboxie", "SbieDll", "vmtoolsd", "vboxservice", "VEN_15AD", "cpuid", "rdtsc",
    ],
    "tpm / attestation": [
        "Tbsi_", "TpmCoreProvisioning", "TpmRetrieveEkCertificate", "PlatformQuoteKeys",
        "Attestation", "PcpTpm", "NCryptOpenStorageProvider", "NCryptExportKey", "NCryptImportKey",
    ],
    "hardware / firmware id": [
        "GetAdaptersInfo", "GetAdaptersAddresses", "GetSystemFirmwareTable",
        "EnumSystemFirmwareTables", "SetupDiGetClassDevs", "SetupDiEnumDeviceInfo",
        "PhysicalDrive", "GetVolumeInformation",
    ],
    "device / driver / io": [
        "NtLoadDriver", "DeviceIoControl", "\\\\Device\\\\", "\\\\DosDevices", "\\\\.\\",
    ],
    "known analysis tools": [
        "ollydbg", "x64dbg", "x32dbg", "windbg", "dbgview", "cheatengine", "cheat engine",
        "HxD", "procexp", "procmon", "wireshark", "processhacker", "Process Hacker",
        "ReClass", "scylla", "fiddler", "httpdebugger",
    ],
}


def extract(data):
    found = {}
    for m in re.finditer(rb"[\x20-\x7e]{4,}", data):
        found.setdefault(m.group().decode("latin1"), m.start())
    for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data):
        try:
            found.setdefault(m.group().decode("utf-16le"), m.start())
        except UnicodeDecodeError:
            pass
    return found


def main(path, show_offsets):
    with open(path, "rb") as f:
        strings = extract(f.read())

    total = 0
    for category, tokens in WATCHLIST.items():
        hits = {}
        for s, off in strings.items():
            low = s.lower()
            if any(t.lower() in low for t in tokens):
                hits[s] = off
        if not hits:
            continue
        total += len(hits)
        print(f"\n[{category}]  {len(hits)}")
        for s in sorted(hits):
            print(f"  {hits[s]:08x}  {s}" if show_offsets else f"  {s}")

    print(f"\n{total} indicator string(s) across {path}")
    if total == 0:
        print("nothing matched — on a hash-resolved or encrypted image that's expected")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--offsets"]
    if len(args) != 1:
        sys.exit(__doc__)
    main(args[0], "--offsets" in sys.argv)
