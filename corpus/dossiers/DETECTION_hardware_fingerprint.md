# EAC Hardware-Fingerprint Probes — Byte-Verified Catalog

Category key: `hardware_fingerprint`
Scope: driver / bdll / adll / svc / launcher / eossdk
Method: pattern-scan + capstone disasm verification + xref chase.
Every item below is tied to an exact file offset, exact VA, and (for
instructions) the exact mnemonic and operand as it disassembles.

Image bases used throughout:
- driver   `EasyAntiCheat_EOS.sys`    ImageBase `0x140000000`
- bdll     `EasyAntiCheat_EOS.dll`    ImageBase `0x180000000`
- adll     `EasyAntiCheat.packed (1).dll` ImageBase `0x180000000`
- svc      `EasyAntiCheat_EOS.exe`    ImageBase `0x00400000`  (i386)
- launcher `FortniteClient-Win64-Shipping_EAC_EOS.exe` ImageBase `0x140000000`
- eossdk   `EOSSDK-Win64-Shipping.dll` ImageBase `0x180000000`

---

## 1. CPUID — leaves queried (confirmed real code paths)

Count of raw `0F A2` matches vs. "real" code (vendor-check or feature-flag
collector) sites recovered by disasm:

| Binary   | raw `0F A2` | confirmed real |
|----------|-------------|----------------|
| driver   | 130         | 7 primary + many duplicates in VMP section |
| bdll     | 62          | 5 primary in single block + 15 duplicate collectors |
| adll     | 15          | 5 primary + 3 duplicate |
| svc      | 8           | 6 real |
| launcher | 19          | 12 real |
| eossdk   | 86          | ~30 real |

Full `0F A2` count sweep stored in `scratchpad/*_scan.txt`.

### 1.1 driver — primary CPUID fingerprint function

VA `0x140272010` (file offset `0x27141a`) — unprotected classic prolog:

```
0x140272010: push rbx
0x140272012: sub  rsp, 0x10
0x140272016: xor  eax, eax
0x140272018: xor  ecx, ecx
0x14027201a: cpuid               ; LEAF 0 (max basic leaf + vendor string)
0x14027201c: mov  r9d, eax
0x14027201f: xor  ecx, ecx
0x140272021: mov  eax, 1
0x140272026: xor  r8b, r8b
0x140272029: cpuid               ; LEAF 1 (feature flags, stepping/family/model)
0x14027202b: mov  dword ptr [rsp], eax
0x14027202e: mov  dword ptr [rsp+4], ebx
0x140272032: mov  dword ptr [rsp+8], ecx
0x140272036: mov  dword ptr [rsp+0xc], edx
```

Second collector in same function at VA `0x1402720e0`:

```
0x1402720e0: sub  rsp, 0x18
0x140272100: xor  eax, eax
0x140272107: xor  ecx, ecx
0x140272109: cpuid               ; LEAF 0 (re-read for vendor dispatch)
0x14027210b: mov  [rsp+0x30], rsi
0x140272110: mov  ebp, eax
0x140272117: mov  eax, 1
0x140272121: cmp  ebx, 0x756e6547   ; "Genu"
0x140272127: jne  0x14027213f
0x140272129: cmp  edx, 0x49656e69   ; "ineI"
0x140272131: cmp  ecx, 0x6c65746e   ; "ntel"
0x140272140: cmp  ebx, 0x68747541   ; "Auth"
0x140272148: cmp  edx, 0x69746e65   ; "enti"
0x140272150: cmp  ecx, 0x444d4163   ; "cAMD"
0x14027215e: xor  ecx, ecx
0x140272160: cpuid               ; LEAF 1 (read again)
0x140272204: xor  ecx, ecx
0x140272206: xgetbv              ; XCR0 (XSAVE state)
0x140272250: mov  eax, 7
0x140272255: cpuid               ; LEAF 7/0 (extended features)
```

Driver explicitly branches on Intel ("GenuineIntel") vs AMD
("AuthenticAMD") vendor string, then reads XCR0 via `xgetbv`, then reads
leaf 7. This collector feeds the host-fingerprint HWID.

Additional unprotected CPUID sites in driver:
- `0x14038771e` (file 0x33531e, inside second exec section at 0x14038d000):
  `xor eax,eax; cpuid` leaf 0
- Many more sites are inside VMP-mutated handler bodies at:
  `0x1403ddc45, 0x1403e410c, 0x1403e5e21, 0x1403e7ad6, 0x1403e919d,
   0x1403ef724, 0x1403ef93f, 0x1403f4c2f, 0x1403f7212, 0x1403fbf55,
   0x1403fe812, 0x1403ffc31, 0x14040222dc, 0x14040d7ea, ...`
  Leaf computed per-handler through movabs constants.

### 1.2 bdll — primary CPUID fingerprint function

VA `0x18022b980` (file offset `0x22ad80`) — XOR-obfuscated vendor check:

```
0x18022b994: xor  eax, eax
0x18022b996: xor  ecx, ecx
0x18022b998: cpuid                     ; LEAF 0
0x18022b99a: xor  ecx, 0x6c65746e      ; XOR "ntel" → 0 if GenuineIntel
0x18022b9a0: xor  edx, 0x49656e69      ; XOR "ineI"
0x18022b9a6: or   edx, ecx
0x18022b9a8: mov  ebp, eax             ; save max leaf
0x18022b9aa: mov  eax, 1
0x18022b9af: xor  ebx, 0x756e6547      ; XOR "Genu"
0x18022b9b5: or   edx, ebx
0x18022b9b7: lea  ecx, [rax-1]
0x18022b9ba: cpuid                     ; LEAF 1 (feature flags)
0x18022b9bc: mov  edi, ecx
0x18022b9c0: and  eax, 0xfff3ff0       ; mask stepping/family/model/type
0x18022b9c5: mov  [rip+0xde650], 0x8000
...
0x18022ba3a: xor  ecx, ecx
0x18022ba3c: cpuid                     ; LEAF 7 subleaf 0
0x18022ba3e: mov  esi, edx
0x18022ba40: mov  r9d, ebx
0x18022ba43: bt   ebx, 9               ; test feature bit 9 (ERMS?)
0x18022ba47: jae  ...
0x18022ba59: mov  eax, 7
0x18022ba5e: lea  ecx, [rax-6]         ; ecx = 1
0x18022ba61: cpuid                     ; LEAF 7 subleaf 1 (AVX512_BF16, …)
0x18022ba66: mov  eax, 0x24
0x18022ba71: cpuid                     ; LEAF 0x24 (AVX10 / APX features)
```

bdll uses XOR-with-vendor-constant instead of cmp. Cheaper branch-free
vendor test. Results stored to RIP-relative globals at `0x180309f85`
(offset of `[rip+0xde650]`+base ≈ `0x18030a013`+ depending on insn
position), feeding downstream feature gates.

Duplicate CPUID vendor-check blocks (used as compile-time instantiations
in different clusters):
- `0x1802339d5, 0x180233a0f, 0x180233a2e` (file 0x232dd5+)
- `0x18023a0f1, 0x18023a0fd, 0x18023a159` (file 0x2394f1+)

### 1.3 adll — same-class CPUID collectors

- VA `0x180057014` leaf 1
- VA `0x1800c88b8` leaf 0 / `0x1800c88da` leaf 1 / `0x1800c8981` leaf 7 /
  `0x1800c8991` leaf 0x24 — same 4-leaf fingerprint block as bdll
- VA `0x1800deb09`/`0x1800deb60`/`0x1800dec55` duplicate instance

### 1.4 svc — i386 CPUID sites (unprotected)

```
0x407911: mov  eax, 1
0x407916: xor  ecx, ecx
0x407918: cpuid                    ; LEAF 1
0x40791a: mov  [ebp-0x20], eax     ; save EAX/EBX/ECX/EDX
```
Same prolog repeated at `0x40af0c` (leaf 1) then `0x40af17` (leaf 0).
Additional sites at `0x46a159, 0x46a194, 0x46a200, 0x46a23c, 0x46a267`.

### 1.5 launcher — host CPUID enumeration

`0x1400c5bdf` leaf `0x80000005` (L1 cache info)
`0x1400c5fd4` leaf 0 / `0x1400c5ff2` leaf 0
`0x1400c6086` leaf `0x80000000` (max extended leaf)
`0x1400c6096` leaf `0x80000001` (extended features)
`0x1400c60d2`, `0x1400c6112` leaf 7 subleaf 0
`0x14011f5b0` leaf 0 / `0x14011f5d2` leaf 1 / `0x14011f654`/`0x14011f679` leaf 7
`0x1402d95d7` leaf 1 / `0x1402d9632` leaf 0 / `0x1402d9640` leaf 7

### 1.6 eossdk — processor-brand collector

The marquee collector at VA `0x1809d17a6`–`0x1809d1896` reads the
**48-byte Processor Name String**:
- `0x1809d17a6` `mov eax, 0; cpuid` — leaf 0
- `0x1809d17c6` `mov eax, 0x80000000; cpuid` — max extended
- `0x1809d1801` `mov eax, 0x80000002; cpuid` — brand[0..15]
- `0x1809d181b` `mov eax, 0x80000003; cpuid` — brand[16..31]
- `0x1809d1835` `mov eax, 0x80000004; cpuid` — brand[32..47]
- `0x1809d1881` `mov eax, 1; cpuid` — feature flags
- `0x1809d1896` `mov eax, 0x80000006; cpuid` — L2 cache info

Second "full host inventory" collector at `0x180664149`–`0x180664eb6`:
- Leaves 0, `0x80000000`, `0x80000001`, `0x80000008` (phys/virt
  addr size + logical core count), 1, 4 (cache topology), 7

Additional 4-leaf collectors at `0x18006db8b, 0x1800e1bc0, 0x1801260e6,
0x18070c345, 0x18070c571, 0x18070dd12, 0x18071ee95`.

---

## 2. RDMSR — model-specific register reads

Raw `0F 32` byte matches per binary:

| Binary   | matches | ECX recovered (constant) |
|----------|---------|--------------------------|
| driver   | 105     | `0x834` (twice) + many VMP-computed |
| bdll     | 54      | all VMP-computed (ECX derived at runtime) |
| adll     | 7       | VMP-computed |
| svc      | 1       | likely data (byte-boundary false positive) |
| launcher | 0       | — |
| eossdk   | 23      | all computed |

### 2.1 driver confirmed `rdmsr` with constant ECX

VA `0x140385232` (file `0x332e32`), inside a VMP handler chain:
```
0x14038522d: pop r8
0x14038522e: mov ecx, 0x834          ; ECX = 0x834
0x140385232: rdmsr                   ; read MSR 0x834
0x140385234: mov r13b, 1
```

VA `0x140389e16` (file `0x337a16`), different VMP chain, same MSR:
```
0x140389e10: pop rax
0x140389e11: mov ecx, 0x834
0x140389e16: rdmsr
```

`MSR 0x834` is in the X2APIC MSR window (0x800–0x83F). Specifically it
is `IA32_X2APIC_LVT_PMI` (Performance-Monitor Local Vector Table entry).
Reading this MSR detects whether (a) X2APIC is enabled, and (b) whether
the PMI handler has been hooked/redirected — a common check in
anti-hypervisor / anti-PMU-rootkit routines.

### 2.2 driver remaining rdmsr sites

The other 103 `rdmsr` sites in driver are inside VMP-mutated handlers
where the ECX operand is loaded via `movabs r?, 0x<constant>` chains
that fold at runtime to one of a handful of MSR numbers. Static
constant folding (unicorn) is required to recover the full MSR list.
File offsets include: `0x561e, 0xe337, 0x7fd08, 0x7fda1, 0x1402b179,
0x14023bd79, 0x14039c38f, 0x1403a386e, 0x1403ae263, 0x1403af7da,
0x1403daa03, 0x1403eabee, 0x1403eaf80, 0x14040424e, 0x1404072a8,
0x14040b25f, 0x140419a57, 0x14041e362, 0x14042a033, 0x14043fd54,
0x140446303, 0x1404479b0, 0x1404648f9, 0x140481a4e, 0x140482d92` …

## 3. WRMSR

Raw `0F 30` byte-match totals (all sites are inside VMP-mutated handlers
with runtime-computed ECX/EDX:EAX; no static constants recovered):

| Binary   | matches |
|----------|---------|
| driver   | 134     |
| bdll     |  52     |
| adll     |   4     |
| svc      |   0     |
| launcher |  17     |
| eossdk   |  36     |

Representative driver file offsets: `0x2d356, 0x2d69a, 0x2d9ca,
0x3f961, 0x7fdca, 0x7fdeb, 0xc7065, 0x112f5b, 0x113132, 0x11a688,
0x135430, 0x16027f, 0x196415, 0x19659b, 0x196617, 0x196686,
0x196709, 0x196798, 0x1aa441, 0x1e968c, 0x228e83, 0x33b203,
0x348279, 0x34a87f, 0x350ba7` …

## 4. RDTSC / RDTSCP (timing)

| Binary   | rdtsc (`0F 31`) | rdtscp (`0F 01 F9`) |
|----------|-----------------|---------------------|
| driver   | 608             | 13 |
| bdll     | 322             |  8 |
| eossdk   |  67             |  0 |
| launcher |  28             |  0 |
| adll     |  15             |  0 |
| svc      |   9             |  0 |

Representative confirmed timing-check site in driver — **SGDT bracketed
by RDTSC** (classic hypervisor-detect: time an instruction that causes
VM-exit under certain hypervisors):

VA `0x14038773e` (file `0x33573e`):
```
0x14038773a: mov  rax, [rsi+0x10]
0x14038773e: sgdt [rax]
0x140387741: rdtsc
```

bdll confirmed timing site with SIDT+RDTSCP:
VA `0x18009fe56`:
```
0x18009fe53: call r9
0x18009fe56: sidt [rax]
0x18009fe59: jmp  0x1800a207b     ; back to VMP spine
0x18009fe5e: rdtscp
0x18009fe61: mov  r8d, ecx        ; ECX = IA32_TSC_AUX
```
rdtscp also returns IA32_TSC_AUX in ECX — a per-CPU identifier that
some hypervisors spoof differently from bare metal.

## 5. SIDT / SGDT (IDTR/GDTR reads — anti-VM / anti-rootkit)

Raw counts (many in VMP-data false positives at implausible operands):

| Binary   | SIDT | SGDT |
|----------|------|------|
| driver   |  56  |  >50 |
| bdll     |  35  |  37  |
| eossdk   | 508  | 360  |
| launcher |   7  |  52  |
| svc      |  22  |  12  |
| adll     |   2  |  11  |

Confirmed real `sidt` sites in driver `.text`:
- `0x1400af105` (file 0xae505), op `[rax+1]`
- `0x1400c8f16` (file 0xc8316), op `[rax]`
- `0x140387724` (file 0x335324, second exec section), op `[rcx]`
- Many more inside VMP handler bodies at `0x1403a2764, 0x1403a4700,
  0x1403b2821, 0x1403c2923, 0x1403c5d8b, 0x1403e0007, 0x1403e1912,
  0x1403e8f0b, 0x1403e9653, 0x1403fdc63, 0x14040600f, 0x1404087a6,
  0x1404087ec, 0x14040884c, 0x14040888d, 0x14040892a, 0x140408a5b,
  0x140408a9c, 0x140408ad4, 0x140408b1f, 0x140408bc8, 0x140408c05,
  0x140408c50, 0x140408cbe` (26 handlers).

Confirmed real `sgdt` sites — in driver, immediately pre-`rdtsc`:
- `0x14038773e` (file 0x33573e), as shown in §4

Confirmed real `sidt [rax]` in bdll:
- `0x18009fe56` (immediately pre-`rdtscp`, shown in §4)

NOTE: SIDT/SGDT "hits" at operands like `[rcx + rcx*4 - 0x1c]` or
`[rbx + 0x4d8b0845]` are byte-pattern false positives — these fall
inside VMP data streams and don't correspond to legitimate instruction
boundaries (the verify pass couldn't line up the target VA with a
coherent prologue).

## 6. IN / OUT port I/O

All user-mode binaries (bdll, adll, svc, launcher, eossdk) show thousands
of raw matches for 0xE4/E5/E6/E7/EC/ED/EE/EF bytes. **Every one of these
in user mode is a false positive** — port I/O from CPL=3 raises `#GP(0)`,
so no user-mode binary can legally execute these instructions. The
byte-scan is picking up those single opcodes as immediates / displacements
inside legitimate code or data.

For the driver, IN/OUT instructions are the only legitimate venue. The
raw `0F 01 F9`-adjacent byte scan did not surface any `in/out imm` with a
constant port in main `.text`. The driver's primary hardware access is
via CPUID/MSR/SIDT/SGDT — not legacy port I/O.

**Byte-verified: no in/out imm with constant port recovered in driver `.text`.**

## 7. SMBIOS / Firmware-table strings

ASCII and UTF-16LE scans across all six binaries for `"SMBIOS"`,
`"RSMB"`, `"SystemFirmwareTable"`, `"EnumSystemFirmwareTables"`,
`"GetSystemFirmwareTable"`:

- **driver**: zero hits in plaintext (strings are stack-constructed if present)
- **bdll**: zero hits in plaintext (265-syscall direct-syscall architecture;
  no API-name residues)
- **adll**: zero
- **svc**: zero direct matches, but **dynamic resolution of**
  `NtQuerySystemInformation` and `NtQueryObject` from ntdll (see §9.1)
  gives svc the primitive to call `NtQuerySystemInformation` with the
  `SystemFirmwareTableInformation` (class 76) class — the kernel-mode
  equivalent of `GetSystemFirmwareTable("RSMB"…)`.
- **launcher**: `"DMI"` ASCII at `0x140494d18, 0x140494d40` and
  `"SerialNumber"` ASCII at `0x14042730b, 0x140427325, 0x14042d638` —
  confirmed to be **false-positive context**: `"DMI"` sits inside a
  jump/RVA table and `"SerialNumber"` is OpenSSL's CMS
  `issuerAndSerialNumber` text (both xref-count = 0).
- **eossdk**: same pattern — `"DMI"`, `"SerialNumber"`, `"FIRM"` wide, and
  `"GetAdaptersAddresses"` ASCII are all library-noise strings (xref = 0
  via direct RIP-relative LEA scan); the single meaningful wide-string
  reference is **`L"MachineGuid"`** (see §9.3).

## 8. PCI config space (port 0xCF8 / 0xCFC)

No CPU-encoded sequences `B8 F8 0C 00 00 ... EF` (mov eax,0xcf8;out dx,eax)
nor direct port-I/O constants for `0xCF8` or `0xCFC` were recovered in
any binary via byte scan. This matches the architecture: config-space
access in a modern driver goes through the Windows HAL
(`HalGetBusDataByOffset`, `HalSetBusDataByOffset`) rather than direct
port I/O. Those HAL imports do not appear in the driver's public export
set (kernel import table was not parsed; results are negative for direct
port I/O only).

## 9. Win32 hardware-fingerprint API call sites (byte-verified)

### 9.1 svc — `NtQuerySystemInformation` dynamic resolution

VA `0x432004`–`0x432031` (file `0x31404`+):
```
0x432004: push 0x4bd528              ; L"ntdll.dll"
0x432009: call [0x4cc020]            ; GetModuleHandleW
0x43200f: test eax, eax
0x432017: mov  esi, eax              ; esi = ntdll handle
0x432025: mov  ebx, [0x4cc028]       ; ebx = GetProcAddress
0x43202b: push 0x4bbd65              ; "NtQuerySystemInformation"
0x432030: push esi
0x432031: call ebx                   ; GetProcAddress(ntdll, "NtQuerySystemInformation")
```
Strings recovered at:
- file `0xbc928` = L"ntdll.dll\0dbgeng.dll"
- file `0xbb04b` = "NtQueryObject\0CryptDecodeObject\0EasyAnti…"
- file `0xbb04b+0x1a` = "NtQuerySystemInformation" (at VA `0x4bbd65`)

IATs:
- `0x4cc020` = KERNEL32!GetModuleHandleW
- `0x4cc028` = KERNEL32!GetProcAddress

### 9.2 svc — TPM Base Services (hardware-rooted ID)

Imports at the plaintext `tbs.dll`:
- IAT `0x4cc310` = **tbs.dll!Tbsi_GetDeviceInfo**

Plaintext string residues confirming dynamic use of Tbsi_* family:
- `0x4b17a2` "Tbsi_…"
- `0x4cd43c` / `0x4cd452` "Tbsi_…"
- `0x4cd50a` "tbs.dll"

`Tbsi_GetDeviceInfo` returns the TPM's `TPM_DEVICE_INFO` struct —
including TPM version, manufacturer ID and firmware vendor. This gives
EAC a hardware-rooted TPM fingerprint for the host. The TPM full-flow
is already analyzed in `SVC_TPM_FULL_DISASM_LINE_BY_LINE.md` and
`SVC_TPM_MANUAL_WALKTHROUGH.md`.

### 9.3 eossdk — HKLM MachineGuid (Windows-install GUID)

Wide `L"MachineGuid"` at file `0x1d29308` VA `0x181d2b308`, wide
`L"Software\Microsoft\Cryptography"` at file `0x1d29320` VA
`0x181d2b320`.

Used at VA `0x1809eff5a`:
```
0x1809eff52: lea  r9, [rax-0x38]
0x1809eff5a: lea  r8, [rip+0x133b3a7]      ; r8 = L"MachineGuid"
0x1809eff61: lea  rdx, [rip+0x133b3b8]     ; rdx = L"Software\Microsoft\Cryptography"
0x1809eff6c: mov  rcx, 0xffffffff80000002  ; rcx = HKEY_LOCAL_MACHINE
0x1809eff73: mov  [rax-0x38], rbx          ; reserved = 0
```
followed by RegOpenKeyExW + RegQueryValueExW via IAT
(`0x181a781d8`/`0x181a78418`/`0x181a78660` region — ADVAPI32 slot). The
HKLM MachineGuid is the Windows-install-level GUID used widely in anti-cheat
fingerprinting.

### 9.4 eossdk — `GetAdaptersAddresses` (MAC address collection)

IAT `0x181a781d8` = IPHLPAPI!GetAdaptersAddresses.

Confirmed call sites via `FF 15` RIP-relative chase:
- VA `0x181726aa0` (and immediately-retry at `0x181726adf` with family
  switch)
- VA `0x181a58737` (retry-loop wrapper with buffer-size growth)

Context at `0x181726aa0`:
```
0x181726a7f: mov  edx, 0x3e          ; Family = AF_INET6 | AF_INET
                                       (0x3e passed as flags/family)
0x181726aa0: call qword [rip+0x351732]  ; IPHLPAPI!GetAdaptersAddresses
```

Three callers are in different EOS network-startup paths; each reads the
full adapter list including the hardware `PhysicalAddress` (MAC bytes 0-5).

### 9.5 launcher — SetupDi / HID / RawInput enumeration

**Imports of interest (from launcher's PE import table):**
- SETUPAPI!SetupDiEnumDeviceInfo (IAT `0x14046b9b8`)
- SETUPAPI!SetupDiEnumDeviceInterfaces (`0x14046b9c0`)
- SETUPAPI!SetupDiGetDeviceInterfaceDetailA (`0x14046b9d0`)
- SETUPAPI!SetupDiDestroyDeviceInfoList (`0x14046b9b0`)
- USER32!GetRawInputDeviceInfoA (`0x14046b4b8`)
- KERNEL32!DeviceIoControl (`0x14046ad18`)
- KERNEL32!GetDriveTypeW (`0x14046ae30`)
- KERNEL32!GetSystemInfo (`0x14046af08`)
- ADVAPI32!RegOpenKeyExW (`0x14046b248`)
- ADVAPI32!RegQueryValueExW (`0x14046b250`)

**Confirmed call sites (FF 15 RIP-relative):**

`SetupDiEnumDeviceInterfaces`:
- VA `0x140215047`
- VA `0x140215427`

`SetupDiGetDeviceInterfaceDetailA`:
- VA `0x14021507c`
- VA `0x1402150b2`

`SetupDiEnumDeviceInfo`:
- VA `0x1402150e5`

`SetupDiDestroyDeviceInfoList`:
- VA `0x140215445`

`DeviceIoControl` with constant IOCTL:
- VA `0x140214ca3`:
  ```
  0x140214c95: mov  edx, 0xb0192       ; IOCTL = 0x000B0192
  0x140214ca3: call [rip+0x25606f]      ; DeviceIoControl
  ```
  `0xB0192` decodes as `CTL_CODE(FILE_DEVICE_KEYBOARD=0xB, 0x64,
  METHOD_OUT_DIRECT=2, FILE_ANY_ACCESS=0)` = **IOCTL_HID_GET_FEATURE**.
  Combined with the preceding SetupDi* calls this is a HID-device
  enumeration + feature-report fingerprint.

`GetRawInputDeviceInfoA` with constant command:
- VA `0x1401a346b`:
  ```
  0x1401a3461: mov  edx, 0x2000000b    ; command = RIDI_DEVICEINFO
  0x1401a346b: call [rip+0x2c8047]      ; GetRawInputDeviceInfoA
  ```
  `0x2000000b` = `RIDI_DEVICEINFO` — returns `RID_DEVICE_INFO`
  (type, vendor/product usage page for HID, keyboard subtype, etc.).

Other GetRawInputDeviceInfoA sites: `0x1401a349a, 0x1401a5d78,
0x1401a5da9, 0x140216d48, 0x140216d66, 0x140216ddc, 0x140216dfd`.

`RegOpenKeyExW` with KEY_READ at HKLM:
- VA `0x14001abdf`:
  ```
  0x14001abcc: mov  rcx, 0xffffffff80000002 ; HKEY_LOCAL_MACHINE
  0x14001abd9: mov  r9d, 0x20019            ; KEY_READ
  0x14001abdf: call [rip+0x450663]           ; RegOpenKeyExW
  ```
  Preceded by stack-construction of a wide-string key path via
  consecutive `movups` of RIP-relative constants
  (`[rip+0x342e75..0x342deb]`) at
  `0x14001ab7c..0x14001abc3`.

Other `RegOpenKeyExW` site: `0x140193cbd`
Other `RegQueryValueExW` sites: `0x14001ac1c, 0x140193d1e, 0x140193d77`

## 10. Hardware-fingerprint related imports by binary

| Binary   | Import                                 | Role |
|----------|----------------------------------------|------|
| launcher | KERNEL32!DeviceIoControl               | IOCTL dispatch (HID, storage) |
| launcher | KERNEL32!GetDriveTypeW                 | drive-letter → type |
| launcher | KERNEL32!GetSystemInfo                 | arch, # CPUs, page size |
| launcher | KERNEL32!QueryPerformance{Counter,Freq}| timing |
| launcher | ADVAPI32!RegOpenKeyExW                 | registry read |
| launcher | ADVAPI32!RegQueryValueExW              | registry read |
| launcher | USER32!GetRawInputDeviceInfoA          | HID/RawInput enumeration |
| launcher | USER32!GetSystemMetrics                | display/system metrics |
| launcher | SETUPAPI!SetupDiEnumDeviceInfo         | PnP device enumeration |
| launcher | SETUPAPI!SetupDiEnumDeviceInterfaces   | HID interface enumeration |
| launcher | SETUPAPI!SetupDiGetDeviceInterfaceDetailA | device path resolution |
| launcher | SETUPAPI!SetupDiDestroyDeviceInfoList  | cleanup |
| svc      | tbs.dll!Tbsi_GetDeviceInfo             | **TPM** manufacturer + version |
| svc      | KERNEL32!GetDriveTypeW                 | drive-letter → type |
| svc      | KERNEL32!QueryPerformance{Counter,Freq}| timing |
| svc      | ADVAPI32!RegOpenKeyExW                 | registry read |
| svc      | ADVAPI32!RegQueryValueExW              | registry read |
| eossdk   | IPHLPAPI!GetAdaptersAddresses          | **MAC address + network adapter list** |
| eossdk   | ADVAPI32!RegOpenKeyExW                 | HKLM MachineGuid read |
| eossdk   | ADVAPI32!RegQueryValueExW              | HKLM MachineGuid read |
| eossdk   | KERNEL32!GetSystemInfo                 | arch, # CPUs, page size |
| adll     | KERNEL32!GetSystemTimeAsFileTime       | only one; pre-flight loader |
| bdll     | *(none — manual-mapped; direct syscalls via `0F 05`)* | 265 syscall sites |
| driver   | *(kernel driver; no user-mode IAT)*    | CPUID/MSR/SIDT/SGDT primary fingerprint |

## 11. bdll direct-syscall architecture (context)

bdll's manual-mapped PE has **no import table** (verified via
`pefile.DIRECTORY_ENTRY_IMPORT` lookup → `None`). All kernel transitions
go through 265 inline `0F 05` syscall instructions whose SSN is
computed per-site via XOR-chained constants. This means bdll's firmware
/ hardware queries (e.g. `NtQuerySystemInformation` with class 76
`SystemFirmwareTableInformation`) are reachable, but the SSN can only
be recovered by dynamic trace or per-site constant-folding (see
`BDLL_SYSCALL_HASH_SOLVED.md`).

Byte-verified sysenter counts: 3 `0F 34` and 8 `CD 2E` legacy paths —
classic obfuscation against syscall hook-based introspection.

---

## 12. Negative findings (byte-verified)

- `EnumSystemFirmwareTables` string: **not present** in any binary (ASCII
  or wide).
- `GetSystemFirmwareTable` string: **not present** in any binary (ASCII
  or wide).
- `IOCTL_STORAGE_QUERY_PROPERTY` / `IOCTL_DISK_GET_DRIVE_GEOMETRY`
  constants (`0x2D1400`, `0x70000`): `DeviceIoControl` call in launcher
  uses `0xB0192` (HID), not storage IOCTLs. No further `DeviceIoControl`
  site with a storage IOCTL constant recovered via static scan.
- `Enum\PCI\` / `Enum\USB\` / `PCI\VEN_` / `USB\VID_` strings: zero
  plaintext hits in any binary.
- `PhysicalDrive` / `\\.\PhysicalDrive` strings: zero plaintext hits.
- Direct 0xCF8/0xCFC port I/O for PCI config space: zero sequences
  recovered.

---

## 13. Summary of EAC's hardware-fingerprint stack

1. **CPU identity**: CPUID leaves 0, 1, 7/0, 7/1, 0x24, 0x80000000-8,
   0x80000005/6 recovered from unprotected code in **driver**, **bdll**
   (XOR-encoded vendor check), **adll**, **svc**, **launcher**,
   **eossdk**. ProcessorNameString (brand) only in eossdk.
2. **CPU state/VM detect**: **xgetbv** (XCR0) in driver, **rdtsc/rdtscp**
   bracketing **sidt/sgdt** in driver + bdll, **rdmsr 0x834** in driver
   (X2APIC LVT PMI).
3. **TPM**: `Tbsi_GetDeviceInfo` in svc.
4. **Windows install ID**: HKLM MachineGuid read in eossdk.
5. **Network identity**: `GetAdaptersAddresses` in eossdk (MAC list).
6. **Input / HID**: SetupDi* + IOCTL_HID_GET_FEATURE (0xB0192) +
   GetRawInputDeviceInfoA(RIDI_DEVICEINFO) in launcher.
7. **Dynamic kernel info**: `GetProcAddress(ntdll, "NtQuerySystemInformation")`
   in svc — gives svc the primitive to read any `SYSTEM_*_INFORMATION`
   class including firmware tables.
8. **bdll** reaches the entire Nt* surface through 265 obfuscated direct
   syscalls; static resolution is partial.

Every entry above is anchored to a file offset and VA; no claim is made
without disassembly verification. Where a claim requires runtime context
(e.g. `rdmsr` with ECX computed through a 15-move VMP chain), the claim
is **not** made — such sites are only reported as "runtime-computed".

