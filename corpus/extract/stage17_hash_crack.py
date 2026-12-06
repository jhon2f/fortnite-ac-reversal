#!/usr/bin/env python3
"""
Stage 17 — attempt to crack b.dll's API hash tables.

b.dll has ZERO imports. APIs must be resolved by hashing names against
embedded hash tables. We found 395 candidate hash-like runs in .rdata,
top 6 by size: 290, 263, 263, 258, 233, 218 qwords.

Try: hash a list of common NT/Win32/Rtl/Zw API names under several
schemes (FNV-1a-64, splitmix-m2 variants, djb2, EAC-custom-seed) and
match against the combined set.
"""
import pefile, struct

B = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll'
raw = open(B, 'rb').read()
pe = pefile.PE(B, fast_load=True)
IB = pe.OPTIONAL_HEADER.ImageBase

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

TABLES = [
    (0x180302b00, 290),
    (0x1802fa758, 263),
    (0x1802fb6a8, 263),
    (0x180300d60, 258),
    (0x1802fea88, 233),
    (0x1802f71d0, 218),
    (0x1802fffb8, 172),
    (0x1802fdff8, 163),
    (0x1802f81c0, 160),
    (0x1802f9a88, 157),
]

all_hashes = {}
for va, n in TABLES:
    off = va_to_off(va)
    tbl = set()
    for i in range(n):
        q = struct.unpack_from('<Q', raw, off + i*8)[0]
        tbl.add(q)
    all_hashes[va] = tbl
    print(f'Table @ {va:#x}: {len(tbl)} unique qwords')

combined = set()
for t in all_hashes.values(): combined |= t
print(f'\nCombined candidate hash set: {len(combined)} unique values')

NT_APIS = [
    "PsSetCreateProcessNotifyRoutineEx","PsSetCreateThreadNotifyRoutine",
    "PsSetLoadImageNotifyRoutine","PsGetCurrentProcess","PsGetCurrentProcessId",
    "PsGetCurrentThread","PsGetCurrentThreadId","PsLookupProcessByProcessId",
    "PsLookupThreadByThreadId","PsGetProcessImageFileName","PsGetThreadProcess",
    "ObRegisterCallbacks","ObUnRegisterCallbacks","ObReferenceObjectByHandle",
    "ObReferenceObject","ObDereferenceObject","ObOpenObjectByName",
    "CmRegisterCallbackEx","CmUnRegisterCallback","CmCallbackGetKeyObjectID",
    "KeRegisterBugCheckReasonCallback","KeDeregisterBugCheckReasonCallback",
    "KeBugCheck","KeBugCheckEx","KeQueryInterruptTime","KeQuerySystemTime",
    "KeGetCurrentIrql","KeStackAttachProcess","KeUnstackDetachProcess",
    "IoCreateDevice","IoCreateDeviceSecure","IoCreateSymbolicLink",
    "IoDeleteDevice","IoDeleteSymbolicLink","IoGetCurrentProcess",
    "IoGetCurrentIrpStackLocation","IofCompleteRequest","IoCompleteRequest",
    "ExAllocatePool","ExAllocatePoolWithTag","ExAllocatePool2",
    "ExFreePool","ExFreePoolWithTag","ExInitializeWorkItem",
    "ExQueueWorkItem","ExRegisterCallback","ExGetPreviousMode",
    "FltRegisterFilter","FltUnregisterFilter","FltStartFiltering",
    "MmGetSystemRoutineAddress","MmProbeAndLockPages","MmMapLockedPagesSpecifyCache",
    "MmUnmapLockedPages","MmUnlockPages","MmAllocateMappingAddress",
    "MmFreeMappingAddress","MmGetPhysicalAddress","MmGetVirtualForPhysical",
    "MmIsAddressValid","MmSecureVirtualMemory",
    "ZwQuerySystemInformation","ZwOpenProcess","ZwClose","ZwOpenFile",
    "ZwCreateFile","ZwReadFile","ZwWriteFile","ZwQueryInformationProcess",
    "ZwTerminateProcess","ZwDeviceIoControlFile","ZwOpenSection","ZwMapViewOfSection",
    "NtQuerySystemInformation","NtOpenProcess","NtClose","NtTerminateProcess",
    "NtQueryInformationProcess","NtQueryInformationThread","NtQueryVirtualMemory",
    "NtReadVirtualMemory","NtOpenKey","NtQueryValueKey","NtEnumerateKey",
    "NtSetValueKey","NtDeleteKey","NtOpenSection","NtMapViewOfSection",
    "RtlInitUnicodeString","RtlInitAnsiString","RtlCopyUnicodeString",
    "RtlCompareUnicodeString","RtlEqualUnicodeString","RtlFreeUnicodeString",
    "RtlUnicodeStringToAnsiString","RtlAnsiStringToUnicodeString",
    "RtlGetVersion","RtlRandomEx","RtlComputeCrc32","RtlLookupFunctionEntry",
    "DbgPrint","DbgPrintEx","DbgBreakPoint","DbgPrompt","vDbgPrintEx",
    "KdDisableDebugger","KdEnableDebugger","KeInitializeEvent","KeSetEvent",
    "KeWaitForSingleObject","KeInitializeSpinLock","KeAcquireSpinLockRaiseToDpc",
    "KeReleaseSpinLock","KeAcquireInStackQueuedSpinLock","KeReleaseInStackQueuedSpinLock",
    "SeAccessCheck","SeCreateClientSecurity","SeDeleteClientSecurity",
    "SeImpersonateClient","SeSinglePrivilegeCheck","SeQueryAuthenticationIdToken",
    "SeQueryInformationToken","SeLocateProcessImageName",
    "LoadLibraryA","LoadLibraryW","LoadLibraryExA","LoadLibraryExW",
    "GetProcAddress","GetModuleHandleA","GetModuleHandleW","GetModuleHandleExW",
    "FreeLibrary","CreateFileA","CreateFileW","CloseHandle","ReadFile","WriteFile",
    "DeviceIoControl","CreateFileMappingA","CreateFileMappingW","MapViewOfFile",
    "UnmapViewOfFile","OpenFileMappingA","OpenFileMappingW","CreateEventA","CreateEventW",
    "OpenEventA","OpenEventW","SetEvent","ResetEvent","WaitForSingleObject",
    "CreateMutexA","CreateMutexW","OpenMutexA","OpenMutexW","ReleaseMutex",
    "VirtualAlloc","VirtualFree","VirtualProtect","VirtualQuery","HeapAlloc",
    "HeapFree","GetProcessHeap","GetLastError","SetLastError","GetModuleFileNameA",
    "GetModuleFileNameW","GetCurrentProcess","GetCurrentThread","GetCurrentProcessId",
    "GetCurrentThreadId","Sleep","SleepEx","CreateThread","ExitProcess","TerminateProcess",
    "OpenProcess","OpenThread","CreateMutex","CreateProcessA","CreateProcessW",
    "GetTempPathW","GetTempFileNameW","DeleteFileW","DeleteFileA","MoveFileW","CopyFileW",
    "IsDebuggerPresent","CheckRemoteDebuggerPresent","OutputDebugStringA",
    "OutputDebugStringW","RegOpenKeyExW","RegQueryValueExW","RegCloseKey","RegCreateKeyExW",
    "RegSetValueExW","RegDeleteKeyW","RegDeleteValueW","RegEnumKeyExW","RegEnumValueW",
    "LookupPrivilegeValueW","AdjustTokenPrivileges","OpenProcessToken","OpenThreadToken",
    "GetTokenInformation","DuplicateTokenEx","CreateProcessAsUserW","ImpersonateLoggedOnUser",
    "RevertToSelf","CryptAcquireContextW","CryptGenRandom","CryptCreateHash","CryptHashData",
    "CryptGetHashParam","CryptDestroyHash","CryptReleaseContext","BCryptGenRandom",
    "BCryptOpenAlgorithmProvider","BCryptCloseAlgorithmProvider","BCryptCreateHash",
    "BCryptHashData","BCryptFinishHash","BCryptDestroyHash","CryptImportPublicKeyInfo",
    "CryptVerifySignatureW","Tbsi_Context_Create","Tbsi_GetDeviceInfo","Tbsip_Submit_Command",
    "Tbsip_Cancel_Commands","Tbsip_Context_Close","NCryptOpenStorageProvider",
    "NCryptImportKey","NCryptExportKey","NCryptFreeObject",
    "IsProcessorFeaturePresent","GetNativeSystemInfo","GetSystemInfo","GetTickCount",
    "GetTickCount64","QueryPerformanceCounter","QueryPerformanceFrequency",
    "__security_check_cookie","__security_init_cookie","__C_specific_handler",
    "memcpy","memmove","memset","memchr","strlen","wcslen",
    "_wcsnicmp","_stricmp","_strnicmp","_vsnprintf","_vsnwprintf",
    "MmGetSystemAddressForMdlSafe","IoAllocateMdl","IoFreeMdl","IoBuildDeviceIoControlRequest",
]

def fnv1a_64(name, offset=0xCBF29CE484222325, prime=0x100000001B3, lower=False):
    h = offset
    for b in (name.lower() if lower else name).encode("ascii"):
        h ^= b
        h = (h * prime) & 0xFFFFFFFFFFFFFFFF
    return h

def djb2_64(name):
    h = 5381
    for b in name.encode("ascii"):
        h = ((h * 33) + b) & 0xFFFFFFFFFFFFFFFF
    return h

def smix_m2_add(name, m2=0x94D049BB133111EB, seed=0):
    h = seed
    for b in name.encode("ascii"):
        h = (h + b) & 0xFFFFFFFFFFFFFFFF
        h = (h * m2) & 0xFFFFFFFFFFFFFFFF
        h ^= (h >> 31)
    return h

def smix_m2_xor(name, m2=0x94D049BB133111EB, seed=0):
    h = seed
    for b in name.encode("ascii"):
        h ^= b
        h = (h * m2) & 0xFFFFFFFFFFFFFFFF
        h ^= (h >> 31)
    return h

def custom_eac_seed(name, seed=0x08266E79A7B37DA5, m2=0x94D049BB133111EB):
    h = seed
    for b in name.encode("ascii"):
        h ^= b
        h = (h * m2) & 0xFFFFFFFFFFFFFFFF
        h ^= (h >> 31)
    return h

def xxhash64_sim(name, seed=0, p1=0x9E3779B185EBCA87, p2=0xC2B2AE3D27D4EB4F,
                  p3=0x165667B19E3779F9, p4=0x85EBCA77C2B2AE63, p5=0x27D4EB2F165667C5):
    # Simplified xxhash64 for short names
    data = name.encode("ascii")
    L = len(data)
    acc = (seed + p5 + L) & 0xFFFFFFFFFFFFFFFF
    i = 0
    while i + 8 <= L:
        w = int.from_bytes(data[i:i+8], "little")
        acc ^= (w * p2) & 0xFFFFFFFFFFFFFFFF
        acc = (((acc << 27) | (acc >> 37)) & 0xFFFFFFFFFFFFFFFF) * p1 + p4
        acc &= 0xFFFFFFFFFFFFFFFF
        i += 8
    while i + 4 <= L:
        w = int.from_bytes(data[i:i+4], "little")
        acc ^= (w * p1) & 0xFFFFFFFFFFFFFFFF
        acc = (((acc << 23) | (acc >> 41)) & 0xFFFFFFFFFFFFFFFF) * p2 + p3
        acc &= 0xFFFFFFFFFFFFFFFF
        i += 4
    while i < L:
        acc ^= (data[i] * p5) & 0xFFFFFFFFFFFFFFFF
        acc = (((acc << 11) | (acc >> 53)) & 0xFFFFFFFFFFFFFFFF) * p1
        acc &= 0xFFFFFFFFFFFFFFFF
        i += 1
    acc ^= acc >> 33
    acc = (acc * p2) & 0xFFFFFFFFFFFFFFFF
    acc ^= acc >> 29
    acc = (acc * p3) & 0xFFFFFFFFFFFFFFFF
    acc ^= acc >> 32
    return acc

schemes = [
    ("fnv1a-64",       lambda n: fnv1a_64(n)),
    ("fnv1a-64-lower", lambda n: fnv1a_64(n, lower=True)),
    ("djb2-64",        djb2_64),
    ("smix-m2-add",    smix_m2_add),
    ("smix-m2-xor",    smix_m2_xor),
    ("eac-custom-seed",custom_eac_seed),
    ("xxhash64-seed0", lambda n: xxhash64_sim(n, 0)),
    ("xxhash64-seedM2",lambda n: xxhash64_sim(n, 0x94D049BB133111EB)),
    ("xxhash64-seedEAC",lambda n: xxhash64_sim(n, 0x08266E79A7B37DA5)),
]

print("\n=== Hash-matching Win64/NT API names against b.dll tables ===")
for scheme_name, hash_fn in schemes:
    hits = []
    for api in NT_APIS:
        try:
            h = hash_fn(api)
            if h in combined:
                # Which table was it in?
                for va, tbl in all_hashes.items():
                    if h in tbl:
                        hits.append((api, hex(h), va))
                        break
        except Exception as e:
            pass
    print(f"  {scheme_name:20s}: {len(hits)} API name hits of {len(NT_APIS)}")
    if hits:
        for api, h, va in hits[:20]:
            print(f"    {api:50s} -> {h}  in table @{va:#x}")

print("\n=== Done ===")
