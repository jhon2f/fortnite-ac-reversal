#!/usr/bin/env python3
"""
Stage 3 analysis — targeted deep dives.

For each binary, produces:
  stage3/manifest_tags.txt        - precise 4-char-tag manifest (driver)
  stage3/x509_parsed.txt          - parsed x509 cert candidates with Subject/Issuer
  stage3/aes_fingerprints.txt     - AES SBOX / mbedTLS fingerprint locations
  stage3/hash_resolver.txt        - candidate hash-resolver function identification
  stage3/payload_header.bin       - first 1MB of packed .data for external inspection
  stage3/kernel_api_hashes.txt    - precomputed hash lookups
"""
import os, sys, struct, re, hashlib, math
from pathlib import Path
from collections import Counter
import pefile

if len(sys.argv) < 3:
    print("Usage: python stage3.py <binary> <outdir>", file=sys.stderr)
    sys.exit(1)

BIN = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

raw = BIN.read_bytes()
pe = pefile.PE(data=raw, fast_load=False)
pe.parse_data_directories()

# -------- 1. precise 4-char manifest tag extraction --------
# Look for the known manifest tags around the "ClfC ClfI ClfO Clfs..." sequence
known_tags = [
    b"ClfC", b"ClfI", b"ClfO", b"Clfs",
    b"CM11", b"CM13", b"CM16", b"CM17", b"CM20", b"CM25", b"CM26", b"CM27", b"CM28", b"CM29", b"CM31", b"CM32",
    b"CMAl", b"CMCa", b"CMSb", b"CMSc",
    b"Cont", b"Dcdd",
    b"Devi", b"EtwB", b"UdMI", b"Uref", b"UsbC",
    b"WDIs", b"Wdog", b"WfpC", b"WfpS",
    b"ViMm", b"Nhfs",
    b"Ntf0", b"NtFB", b"NtFf", b"NtFL",
    b"Obt ", b"PcSi", b"Uswd",
    b"Plcl", b"ScCB", b"SmBf", b"SmMm", b"SmMs",
]
with (OUT / "manifest_tags.txt").open("w") as f:
    f.write("# Precise 4-char manifest tag scan (known tag names from prior passes)\n\n")
    for tag in known_tags:
        hits = [m.start() for m in re.finditer(re.escape(tag), raw)]
        f.write(f"  {tag.decode('latin-1'):4s}  count={len(hits):3d}  offsets={hits[:5]}\n")

    # also find any tag-like 4-byte sequence in the rdata region around the first tag hit
    first_tag_offs = []
    for tag in known_tags:
        for m in re.finditer(re.escape(tag), raw):
            first_tag_offs.append(m.start())
    first_tag_offs.sort()

    if first_tag_offs:
        f.write(f"\n# all tag-hit offsets (sorted): {first_tag_offs[:20]} ... (+ {max(0, len(first_tag_offs)-20)} more)\n")
        # find a dense cluster: consecutive hits within 64 bytes of each other
        clusters = []
        current = []
        for off in first_tag_offs:
            if not current or off - current[-1] <= 64:
                current.append(off)
            else:
                if len(current) >= 5:
                    clusters.append(current)
                current = [off]
        if current and len(current) >= 5:
            clusters.append(current)
        clusters.sort(key=len, reverse=True)
        f.write(f"\n# dense tag clusters (len>=5):\n")
        for cl in clusters[:5]:
            f.write(f"\n  Cluster @ {cl[0]:#x}..{cl[-1]:#x}  len={len(cl)}\n")
            for off in cl:
                tag = raw[off:off+4].decode("latin-1", errors="replace")
                # read 16 bytes before the tag for the hash blob claim
                back = raw[max(0,off-16):off].hex() if off >= 16 else ""
                f.write(f"    @{off:#010x}  {tag}  prev16={back}\n")

# -------- 2. x509 candidate parsing (minimal) --------
# Scan for `30 82 LL LL 30 82 ...` cert outer SEQUENCE, then try to find Subject CN / Issuer CN strings
print("[+] x509 candidates", flush=True)
cert_pattern = re.compile(rb"\x30\x82[\x00-\xff][\x00-\xff]\x30\x82[\x00-\xff][\x00-\xff]")
cert_candidates = []
seen = set()
for m in cert_pattern.finditer(raw):
    off = m.start()
    if off in seen:
        continue
    seen.add(off)
    try:
        outer_len = struct.unpack(">H", raw[off+2:off+4])[0] + 4
        if outer_len > 16384 or outer_len < 100:
            continue
        inner_len = struct.unpack(">H", raw[off+6:off+8])[0]
        blob = raw[off:off+outer_len]
        # scan for CN= strings inside — look for ASN.1 printable string pattern "13 LL" or "0c LL"
        # Better: look for "AttributeTypeAndValue" with OID 2.5.4.3 (commonName) = 55 04 03
        cn_hits = []
        for cm in re.finditer(rb"\x55\x04\x03", blob):
            after = blob[cm.end():]
            if len(after) > 3:
                tag, length = after[0], after[1]
                if tag in (0x0c, 0x13, 0x14, 0x16) and 0 < length < 128 and cm.end() + 2 + length <= len(blob):
                    cn_hits.append(after[2:2+length].decode("latin-1", errors="replace"))
        cert_candidates.append({
            "offset": off,
            "outer_len": outer_len,
            "inner_len": inner_len,
            "head_hex": blob[:32].hex(),
            "cn_hits": cn_hits,
        })
    except Exception as e:
        continue

with (OUT / "x509_parsed.txt").open("w") as f:
    f.write(f"# x509 cert candidate SEQUENCEs parsed: {len(cert_candidates)}\n\n")
    for c in cert_candidates[:40]:
        f.write(f"@ {c['offset']:#010x}  outer_len={c['outer_len']}  inner_len={c['inner_len']}\n")
        f.write(f"  head: {c['head_hex']}\n")
        for cn in c['cn_hits'][:6]:
            f.write(f"  CN: {cn}\n")
        f.write("\n")

# -------- 3. AES SBOX fingerprint --------
# AES forward SBOX constants (classic 256-byte table)
AES_SBOX = bytes([
    0x63,0x7c,0x77,0x7b,0xf2,0x6b,0x6f,0xc5,0x30,0x01,0x67,0x2b,0xfe,0xd7,0xab,0x76,
    0xca,0x82,0xc9,0x7d,0xfa,0x59,0x47,0xf0,0xad,0xd4,0xa2,0xaf,0x9c,0xa4,0x72,0xc0,
    0xb7,0xfd,0x93,0x26,0x36,0x3f,0xf7,0xcc,0x34,0xa5,0xe5,0xf1,0x71,0xd8,0x31,0x15,
    0x04,0xc7,0x23,0xc3,0x18,0x96,0x05,0x9a,0x07,0x12,0x80,0xe2,0xeb,0x27,0xb2,0x75,
    0x09,0x83,0x2c,0x1a,0x1b,0x6e,0x5a,0xa0,0x52,0x3b,0xd6,0xb3,0x29,0xe3,0x2f,0x84,
    0x53,0xd1,0x00,0xed,0x20,0xfc,0xb1,0x5b,0x6a,0xcb,0xbe,0x39,0x4a,0x4c,0x58,0xcf,
    0xd0,0xef,0xaa,0xfb,0x43,0x4d,0x33,0x85,0x45,0xf9,0x02,0x7f,0x50,0x3c,0x9f,0xa8,
    0x51,0xa3,0x40,0x8f,0x92,0x9d,0x38,0xf5,0xbc,0xb6,0xda,0x21,0x10,0xff,0xf3,0xd2,
    0xcd,0x0c,0x13,0xec,0x5f,0x97,0x44,0x17,0xc4,0xa7,0x7e,0x3d,0x64,0x5d,0x19,0x73,
    0x60,0x81,0x4f,0xdc,0x22,0x2a,0x90,0x88,0x46,0xee,0xb8,0x14,0xde,0x5e,0x0b,0xdb,
    0xe0,0x32,0x3a,0x0a,0x49,0x06,0x24,0x5c,0xc2,0xd3,0xac,0x62,0x91,0x95,0xe4,0x79,
    0xe7,0xc8,0x37,0x6d,0x8d,0xd5,0x4e,0xa9,0x6c,0x56,0xf4,0xea,0x65,0x7a,0xae,0x08,
    0xba,0x78,0x25,0x2e,0x1c,0xa6,0xb4,0xc6,0xe8,0xdd,0x74,0x1f,0x4b,0xbd,0x8b,0x8a,
    0x70,0x3e,0xb5,0x66,0x48,0x03,0xf6,0x0e,0x61,0x35,0x57,0xb9,0x86,0xc1,0x1d,0x9e,
    0xe1,0xf8,0x98,0x11,0x69,0xd9,0x8e,0x94,0x9b,0x1e,0x87,0xe9,0xce,0x55,0x28,0xdf,
    0x8c,0xa1,0x89,0x0d,0xbf,0xe6,0x42,0x68,0x41,0x99,0x2d,0x0f,0xb0,0x54,0xbb,0x16,
])
# match first 32 bytes to detect SBOX
aes_hits = [m.start() for m in re.finditer(re.escape(AES_SBOX[:32]), raw)]
# Also AES MixColumns table (first 32 bytes of Te0)
TE0_START = bytes([0xc6,0x63,0x63,0xa5,0xf8,0x7c,0x7c,0x84,0xee,0x77,0x77,0x99,0xf6,0x7b,0x7b,0x8d,
                   0xff,0xf2,0xf2,0x0d,0xd6,0x6b,0x6b,0xbd,0xde,0x6f,0x6f,0xb1,0x91,0xc5,0xc5,0x54])
te0_hits = [m.start() for m in re.finditer(re.escape(TE0_START), raw)]
# SHA-256 initial hash values h0-h7 (big-endian)
SHA256_H = struct.pack(">8I", 0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
                              0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)
sha256_hits = [m.start() for m in re.finditer(re.escape(SHA256_H), raw)]
# SHA-256 K constants (first 32 bytes BE)
SHA256_K = struct.pack(">8I", 0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5,
                              0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5)
sha256_k_hits = [m.start() for m in re.finditer(re.escape(SHA256_K), raw)]

with (OUT / "aes_fingerprints.txt").open("w") as f:
    f.write(f"AES SBOX (first 32 bytes) hits: {len(aes_hits)}  offsets={aes_hits[:10]}\n")
    f.write(f"AES Te0  (first 32 bytes) hits: {len(te0_hits)}  offsets={te0_hits[:10]}\n")
    f.write(f"SHA-256 H init  hits:          {len(sha256_hits)}  offsets={sha256_hits[:10]}\n")
    f.write(f"SHA-256 K[0..7] hits:          {len(sha256_k_hits)}  offsets={sha256_k_hits[:10]}\n")

# -------- 4. kernel API hash lookups --------
# MurmurHash3 fmix64 variant — take first 64 bits of murmur3_x64_128 for a well-known API name,
# compare against the constant table inside the driver .text
# For now: compute hashes using common algorithms for known APIs, and look for them in binary
def mmh3_fmix64(h):
    h ^= h >> 33
    h = (h * 0xFF51AFD7ED558CCD) & 0xFFFFFFFFFFFFFFFF
    h ^= h >> 33
    h = (h * 0xC4CEB9FE1A85EC53) & 0xFFFFFFFFFFFFFFFF
    h ^= h >> 33
    return h

def splitmix64(x):
    x = (x + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return x ^ (x >> 31)

def fnv1a_64(s):
    h = 0xCBF29CE484222325
    for b in s:
        h ^= b
        h = (h * 0x100000001B3) & 0xFFFFFFFFFFFFFFFF
    return h

# common ntoskrnl / ntdll API names EAC calls
KERNEL_APIS = [
    "PsSetCreateProcessNotifyRoutineEx",
    "PsSetCreateProcessNotifyRoutine",
    "PsSetCreateProcessNotifyRoutineEx2",
    "PsSetLoadImageNotifyRoutine",
    "PsSetLoadImageNotifyRoutineEx",
    "PsSetCreateThreadNotifyRoutine",
    "PsSetCreateThreadNotifyRoutineEx",
    "ObRegisterCallbacks",
    "ObUnRegisterCallbacks",
    "IoCreateDevice",
    "IoCreateSymbolicLink",
    "IoDeleteDevice",
    "IoDeleteSymbolicLink",
    "IoRegisterShutdownNotification",
    "MmGetSystemRoutineAddress",
    "MmCopyVirtualMemory",
    "MmGetPhysicalAddress",
    "MmMapIoSpace",
    "ExAllocatePool",
    "ExAllocatePoolWithTag",
    "ExAllocatePool2",
    "ExAllocatePool3",
    "ExFreePool",
    "ExFreePoolWithTag",
    "KeStackAttachProcess",
    "KeUnstackDetachProcess",
    "KeDelayExecutionThread",
    "KeInitializeEvent",
    "KeWaitForSingleObject",
    "KeQueryActiveProcessors",
    "KeQueryActiveProcessorCount",
    "KeBugCheckEx",
    "KeGetCurrentProcessorNumber",
    "KeQuerySystemTime",
    "PsLookupProcessByProcessId",
    "PsGetCurrentProcess",
    "PsGetCurrentProcessId",
    "PsGetCurrentThread",
    "PsGetProcessId",
    "PsGetProcessImageFileName",
    "ZwCreateFile",
    "ZwOpenFile",
    "ZwReadFile",
    "ZwWriteFile",
    "ZwClose",
    "ZwOpenKey",
    "ZwCreateKey",
    "ZwQueryValueKey",
    "ZwSetValueKey",
    "ZwEnumerateKey",
    "ZwEnumerateValueKey",
    "ZwQuerySystemInformation",
    "ZwQueryInformationProcess",
    "ZwQueryInformationThread",
    "ZwSetInformationThread",
    "ZwSetInformationProcess",
    "ZwAllocateVirtualMemory",
    "ZwFreeVirtualMemory",
    "ZwMapViewOfSection",
    "ZwUnmapViewOfSection",
    "ZwLoadDriver",
    "ZwUnloadDriver",
    "RtlInitUnicodeString",
    "RtlInitAnsiString",
    "RtlUnicodeStringToAnsiString",
    "RtlAnsiStringToUnicodeString",
    "RtlCompareMemory",
    "RtlCompareUnicodeString",
    "RtlCompareString",
    "RtlEqualUnicodeString",
    "RtlCopyMemory",
    "RtlZeroMemory",
    "RtlMoveMemory",
    "RtlFillMemory",
    "FltRegisterFilter",
    "FltStartFiltering",
    "FltUnregisterFilter",
    "FltBuildDefaultSecurityDescriptor",
    "FltCreateCommunicationPort",
    "FltCloseCommunicationPort",
    "CmRegisterCallback",
    "CmRegisterCallbackEx",
    "CmUnRegisterCallback",
    "SeSinglePrivilegeCheck",
    "SeAccessCheck",
    "SeCaptureSubjectContext",
    "SeReleaseSubjectContext",
    "IofCompleteRequest",
    "IofCallDriver",
    "IoAllocateMdl",
    "IoFreeMdl",
    "IoGetCurrentProcess",
    "IoBuildSynchronousFsdRequest",
    "IoBuildAsynchronousFsdRequest",
    "DbgPrint",
    "DbgPrintEx",
    "KdDisableDebugger",
    "KdEnableDebugger",
    "KdRefreshDebuggerNotPresent",
    "KdIgnoreUmExceptions",
    "ExGetPreviousMode",
    "InterlockedExchange",
    "InterlockedCompareExchange",
    "RtlLookupFunctionEntry",
    "RtlInsertInvertedFunctionTable",
    "RtlRemoveInvertedFunctionTable",
    "KeSetSystemAffinityThread",
    "KeRevertToUserAffinityThread",
    "ExSystemTimeToLocalTime",
    "ZwQuerySymbolicLinkObject",
    "ZwOpenSymbolicLinkObject",
    "ObfDereferenceObject",
    "ObReferenceObjectByHandle",
    "ObReferenceObjectByPointer",
    "ObOpenObjectByName",
    "ObOpenObjectByPointer",
    "ObDereferenceObject",
    "ObInsertObject",
    "PsLookupThreadByThreadId",
    "PsReferencePrimaryToken",
    "PsDereferencePrimaryToken",
    "PsImpersonateClient",
    "IoGetDeviceObjectPointer",
    "IoDriverObjectType",
    "IoFileObjectType",
    "PsProcessType",
    "PsThreadType",
    "ExEventObjectType",
    "ExSemaphoreObjectType",
    "ObReferenceObject",
    "IoWMIRegistrationControl",
    "EtwRegister",
    "EtwUnregister",
    "EtwWrite",
    "EtwWriteTransfer",
    "EtwWriteString",
    "EtwRegisterGuids",
    "EtwNotificationRegister",
    "KeGetCurrentIrql",
    "KeLowerIrql",
    "KeRaiseIrql",
    "KeRaiseIrqlToDpcLevel",
    "KeSetBasePriorityThread",
    "KeSetPriorityThread",
    "ZwCreateEvent",
    "ZwOpenEvent",
    "ZwSetEvent",
    "ZwResetEvent",
    "NtQueryInformationProcess",
    "NtQueryInformationThread",
    "NtQuerySystemInformation",
    "RtlGetVersion",
    "KeQueryInterruptTimePrecise",
    "KeQueryUnbiasedInterruptTime",
    "KeQueryUnbiasedInterruptTimePrecise",
    "KeQueryTickCount",
    "KeGetProcessorIndexFromNumber",
    "ExAcquireFastMutex",
    "ExReleaseFastMutex",
    "IoRegisterLastChanceShutdownNotification",
    "KeInitializeMutex",
    "KeInitializeSpinLock",
    "KeAcquireSpinLockRaiseToDpc",
    "KeReleaseSpinLock",
    "KeAcquireInStackQueuedSpinLock",
    "KeReleaseInStackQueuedSpinLock",
    "KeInitializeDpc",
    "KeInsertQueueDpc",
    "KeRemoveQueueDpc",
    "KeInitializeTimer",
    "KeSetTimer",
    "KeCancelTimer",
    "RtlCreateHeap",
    "RtlDestroyHeap",
    "RtlAllocateHeap",
    "RtlFreeHeap",
    "RtlCreateUserThread",
    "RtlCreateUserProcess",
    "ExSystemTimeToLocalTime",
    "KeQueryTimeIncrement",
]

# Pre-compute hashes
api_hashes = {}
for api in KERNEL_APIS:
    b = api.encode("ascii")
    api_hashes[api] = {
        "mmh3_fmix64(len)": mmh3_fmix64(len(b)),
        "mmh3_fmix64(firstchar)": mmh3_fmix64(b[0]),
        "fnv1a_64": fnv1a_64(b),
        "fnv1a_64_lc": fnv1a_64(b.lower()),
        "splitmix64(len)": splitmix64(len(b)),
    }

# Scan for 64-bit hash matches of each API in the binary
with (OUT / "kernel_api_hashes.txt").open("w") as f:
    f.write("# Kernel API hash matches (FNV1a-64 only, byte-aligned)\n")
    f.write("# matches in the binary file indicate the API is in the hash dispatch table\n\n")
    for api, hashes in api_hashes.items():
        for scheme, h in hashes.items():
            if scheme not in ("fnv1a_64", "fnv1a_64_lc"):
                continue
            be = struct.pack("<Q", h)
            hits = [m.start() for m in re.finditer(re.escape(be), raw)]
            if hits:
                f.write(f"  {api}  {scheme}  {h:#018x}  hits={len(hits)}  first=@{hits[0]:#x}\n")

# -------- 5. dump first 1 MB of packed .data for external inspection --------
packed_section = None
for s in pe.sections:
    nm = s.Name.rstrip(b"\x00").decode("latin-1", errors="replace")
    if nm == ".data" and s.Misc_VirtualSize > 1_000_000:
        packed_section = s
        break
if packed_section:
    data = packed_section.get_data()
    (OUT / "payload_header.bin").write_bytes(data[:1024*1024])
    print(f"[+] dumped 1 MB of .data to payload_header.bin", flush=True)

print("[+] stage3 done", flush=True)
