# DETECTION_registry_watchlist — byte-verified registry paths EAC reads/watches

**Mission:** Enumerate every registry path / subkey / value-name string EAC
embeds, across all 7 target binaries, and prove each one has a real code
cross-reference (not just string residue).

**Hard rule honored:** Every string below is byte-verified at an exact file
offset. Every finding tagged `xref=OK` has a disassembled or byte-pattern-
confirmed instruction whose effective address lands on the string VA
(LEA/MOV RIP-relative in 64-bit, or imm32 in 32-bit). Strings that survive
the string scan but have no simple code xref are listed as **residue**
(present but no non-VMP use — in VMP-packed images the real xref may be
built dynamically).

Image bases: driver / launcher `0x140000000`; bdll / adll / eossdk
`0x180000000`; svc / svc_inst `0x400000` (32-bit I386).

Tooling: `pefile` + `capstone` disasm of every executable section;
RIP-relative displacement matched against enumerated string VAs
(`scratchpad/reg_scan.py`), plus targeted byte-window imm32 search
against known string VAs for eossdk's 27 MB `.text`
(`scratchpad/eossdk_targeted.py`).

---

## TL;DR

| Binary | Registry imports (static IAT) | xref-confirmed strings | Residue |
|---|---|---|---|
| driver     | **FltRegisterFilter only** (VMP — all imports dynamic) | 0 | 1 cert-store path |
| bdll       | **0 Reg\* imports** (manual-mapped, dynamic resolve) | 0 | 0 |
| adll       | **0 Reg\* imports** (pre-flight VMP, dynamic resolve) | **1** | 0 |
| svc        | `RegOpenKeyExW` `RegQueryValueExW` `RegCreateKeyExW` `RegSetValueExW` `RegGetValueW` `RegDeleteKeyW` `RegDeleteValueW` `RegCloseKey` (ADVAPI32) | **4 distinct** (6 refs) | 0 |
| launcher   | `RegOpenKeyExW` `RegQueryValueExW` `RegCloseKey` + `SetupDiGetDeviceRegistryPropertyA` (SETUPAPI) | **1** | 1 |
| eossdk     | `RegOpenKeyExW` `RegQueryValueExW` `RegSetValueExW` `RegCreateKeyExW` `RegCloseKey` | **5** | 0 |
| svc_inst   | identical to svc | 4 distinct (6 refs) | 0 |

**Only registry paths actually used by EAC code (not residue):** 7 distinct
paths — `Software\EasyAntiCheat_EOS`, `Software\Wow6432Node\EasyAntiCheat_EOS`,
`SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation`,
`SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys`,
`SOFTWARE\Microsoft\Windows NT\CurrentVersion`,
`SOFTWARE\Epic Games\EOS\MainService`, `SOFTWARE\Epic Games\EOS`,
`Software\Microsoft\Windows\Shell\Associations\UrlAssociations\http\UserChoice`,
`Software\Microsoft\Cryptography`.

---

## 1. driver (`EasyAntiCheat_EOS.sys`) — 1 cert-store path (residue only)

Driver has a **single static import**: `FLTMGR.SYS!FltRegisterFilter`. All
other kernel APIs (including `ZwOpenKey` / `ZwQueryValueKey` /
`RtlQueryRegistryValues`) are resolved dynamically through VMP-decrypted
pointer tables. Direct LEA xrefs into the WinTrust-related registry format
string could not be recovered with simple RIP-disp disassembly (expected
for VMP code).

### 1.1 Cert-store registry format string (`.rdata`)

| Field | Value |
|---|---|
| foff | `0x31be0a` |
| VA | `0x14031d40a` |
| kind | UTF-16LE |
| string | `%s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\` |
| xref | **residue** — no non-VMP LEA/MOV lands on this VA |

### 1.2 Surrounding `.rdata` context (VAs `0x14031d2..0x14031d5`)

Verified wide strings immediately adjacent to the format string show this is
the WinTrust / `CRYPT32` certificate verification subsystem — the `%s` slot
is filled by one of the cert-store names also present in the same block:

```
0x14031d258  WintrustCertificateTrust
0x14031d28a  SoftpubCheckCert
0x14031d2ac  FlightRoot
0x14031d2c2  TrustedAppRoot
0x14031d2e0  AuthRoot
0x14031d2f2  SoftpubCleanup
0x14031d342  SoftpubInitialize
0x14031d37e  SoftpubLoadSignature
0x14031d3a8  SoftpubLoadMessage
0x14031d3ce  SoftpubAuthenticode
0x14031d40a  %s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\
0x14031d47e  \EasyAntiCheat_EOS\
```

Interpretation: driver builds paths of shape
`<HKLM-prefix>\SOFTWARE\Microsoft\SystemCertificates\{FlightRoot|TrustedAppRoot|AuthRoot|EasyAntiCheat_EOS}\Certificates\<hash>`
to enumerate trusted-root/leaf certificate hashes. This is used during
image signature verification of injected modules and of the driver's own
signing chain.

---

## 2. bdll (`EasyAntiCheat_EOS.dll`) — no xref-confirmed registry strings

bdll is the manual-mapped payload. 100% VMP-protected; no static IAT entry
for ADVAPI32. String scan over every section returned **zero** matches for
the registry hint regex — any registry path bdll uses is stack-built or
RC4/XOR-decoded at runtime. Consistent with prior finding
(`DETECTION_file_path_blacklist.md §2`) that bdll builds strings byte-by-byte.

---

## 3. adll (`EasyAntiCheat.packed (1).dll`) — pre-flight loader, 1 string

Pre-flight DLL: VMP-packed, but **one plaintext registry path survives** in
`.rdata` with a byte-verified code xref.

### 3.1 adll opened registry key (`.rdata`)

| Field | Value |
|---|---|
| foff | `0xfec58` |
| VA | `0x180100258` |
| kind | UTF-16LE |
| string | `Software\Wow6432Node\EasyAntiCheat_EOS` |
| xref | `0x18007ee81: lea rcx, [rip + 0x813d0]` → `0x180100258` **(OK)** |

### 3.2 Disassembled call site (RegOpenKey + RegQueryValueEx shape)

VMP-style de-xored indirect call. Raw bytes verified in situ (foff
`0x7ee31..0x7ef20`):

```
0x18007ee77: mov   r10, qword ptr [rip + 0x7ca12]     ; encrypted fn ptr
0x18007ee7e: sub   r10, rax                           ; decrypt
0x18007ee81: lea   rcx, [rip + 0x813d0]               ; rcx = L"Software\Wow6432Node\EasyAntiCheat_EOS"
0x18007ee88: lea   rdx, [rsp + 0x920]                 ; rdx = phkResult
0x18007ee98: call  r10                                ; -> RegOpenKeyExW(HKLM, rcx, 0, KEY_*, &handle)
0x18007ee9b: test  eax, eax
0x18007eea2: jne   0x18007f605                        ; error path
...
0x18007ef05: lea   rdx, [rsp + 0x5d0]                 ; rdx = lpData (value buffer)
0x18007ef0c: lea   r8,  [rip + 0x80f53]               ; r8  = L"ErrRpt_ServiceState"
0x18007ef13: mov   rdx, r12
0x18007ef19: call  rax                                ; -> RegQueryValueExW
```

Target of second `lea` resolves to `0x1800ffe66 = L"ErrRpt_ServiceState"`
(byte-verified in `.rdata` extract). That same `.rdata` block holds a full
family of value names stored under the same key:

```
0x1800ffe44  ErrRpt_GameState
0x1800ffe66  ErrRpt_ServiceState
0x1800ffe8e  ErrRpt_GameCrashExitTime
0x1800ffec0  ErrRpt_LastInitTime
0x1800ffee8  ErrRpt_GameCrashCreateTime
0x180100022  No localization directory specified
0x18010006a  ErrRpt_LastInitSandboxId
0x18010009c  ErrRpt_LastInitDeploymentId
0x1801000d4  ErrRpt_LastProductId
0x1801000fe  ErrRpt_LastInitProductId
0x180100130  ErrRpt_GameCrashProductId
0x180100164  ErrRpt_LastInitBuildId
0x1801002a6  U82W_ERROR  (not a reg value — just nearby)
0x1801002bc  ErrRpt_GameCrashPID
0x180100322  ErrRpt_GameCrashInfo09
0x180100350  ErrRpt_GameCrashInfo08
0x18010037e  ErrRpt_GameCrashInfo07
0x1801003be  ErrRpt_GameCrashInfo14
0x1801003ec  ErrRpt_GameCrashInfo13
0x18010041a  ErrRpt_LastInitInfo2
0x180100456  ErrRpt_GameCrashInfo12
0x180100484  ErrRpt_LastInitInfo1
0x1801004ae  ErrRpt_GameCrashInfo11
0x1801004dc  ErrRpt_GameCrashInfo01
0x180100514  ErrRpt_GameCrashInfo10
```

Interpretation: adll persists its last-session crash / init telemetry
under `HKLM\Software\Wow6432Node\EasyAntiCheat_EOS` using
`ErrRpt_<field>` value names and reads them back after a crash to attach
to the bug-report HTTP POST (surrounding strings `eac_bugreport`,
`%s/?error_id=%i&source=client` confirm).

---

## 4. svc (`EasyAntiCheat_EOS.exe`) — TPM/attestation keys, 32-bit

Static IAT imports (ADVAPI32):

| API | IAT thunk VA |
|---|---|
| `RegOpenKeyExW`    | `0x4cc20c` |
| `RegQueryValueExW` | `0x4cc210` |
| `RegCreateKeyExW`  | `0x4cc1fc` |
| `RegSetValueExW`   | `0x4cc214` |
| `RegGetValueW`     | `0x4cc208` |
| `RegDeleteKeyW`    | `0x4cc200` |
| `RegDeleteValueW`  | `0x4cc204` |
| `RegCloseKey`      | `0x4cc1f8` |

### 4.1 Registry path strings (UTF-16LE, `.rdata`)

| # | foff | VA | string | xref |
|---|---|---|---|---|
| S1 | `0xafd94` | `0x4b0994` | `SOFTWARE\Microsoft\Windows NT\CurrentVersion`            | `0x4127d7: movups xmm0, xmmword ptr [0x4b0994]` |
| S2 | `0xb0a08` | `0x4b1608` | `SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys` | `0x41f421: movups xmm0, xmmword ptr [0x4b1608]` |
| S3 | `0xb0c00` | `0x4b1800` | `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` | `0x428b8f: movups xmm0, xmmword ptr [0x4b1800]` |
| S4 | `0xb0c80` | `0x4b1880` | `SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys` (dup) | `0x425292: movups xmm0, xmmword ptr [0x4b1880]` |
| S5 | `0xb0ef2` | `0x4b1af2` | `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` (dup) | `0x432bc5: movups xmm0, xmmword ptr [0x4b1af2]` |
| S6 | `0xbd53a` | `0x4be13a` | `Software\EasyAntiCheat_EOS`                              | `0x407aea: push 0x4be13a`, `0x42c766: mov dword ptr [esp+4], 0x4be13a`, `0x42d565: push 0x4be13a`, `0x42d61d: push 0x4be13a` |

### 4.2 Interpretation

* **S1 `SOFTWARE\Microsoft\Windows NT\CurrentVersion`** — reads the OS
  product name / build string (standard Windows version query). Used in the
  diagnostics / crash-reporter path.
* **S2/S4 `SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys`** —
  reads TPM Attestation Identity Key (AIK) material cached by the Windows
  TPM service, the basis for the EAC remote-attestation message. Correlates
  with `SVC_TPM_FULL_DISASM_LINE_BY_LINE.md` and `SVC_TPM_CALL_SITES_DISASM.md`.
* **S3/S5 `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation`** —
  EAC's own service subkey where it persists attestation state (signed
  quote, counters, nonces) between service restarts. Written with
  `RegCreateKeyExW` + `RegSetValueExW`.
* **S6 `Software\EasyAntiCheat_EOS`** — HKLM root of EAC's installed-state
  key (version, install path, uninstall registration). The four distinct
  xrefs correspond to installer/uninstaller code paths.

### 4.3 svc_inst

The installed copy under `C:\Program Files (x86)\EasyAntiCheat_EOS\` is
byte-identical to svc in `.rdata` layout (same offsets, same VAs, same
xrefs). Confirmed.

---

## 5. launcher (`FortniteClient-Win64-Shipping_EAC_EOS.exe`) — 1 OS-version key

Static IAT imports (ADVAPI32 + SETUPAPI):

| API | IAT thunk VA |
|---|---|
| `RegOpenKeyExW`    | `0x14046b248` |
| `RegQueryValueExW` | `0x14046b250` |
| `RegCloseKey`      | `0x14046b240` |
| `SetupDiGetDeviceRegistryPropertyA` | `0x14046b9d8` |

### 5.1 Registry path strings (UTF-16LE, `.rdata`)

| # | foff | VA | string | xref |
|---|---|---|---|---|
| L1 | `0x35cdae` | `0x14035d9ae` | `SOFTWARE\Microsoft\Windows NT\CurrentVersion` | `0x14001abbc: movups xmm0, xmmword ptr [rip + 0x342deb]` → `0x14035d9ae` **(OK)** |
| L2 | `0x4498b0` | `0x14044a4b0` | `System\CurrentControlSet\Control\MediaCategories\{%02X%02X%02X%02X-%02X%02X-%02X%02X-%02X%02X-%02X%02X%02X%02X%02X%02X}` | **residue** |

**L1** mirrors svc's `SOFTWARE\Microsoft\Windows NT\CurrentVersion` usage —
reads OS build info for the launcher's init handshake.

**L2** is a residue path consistent with an audio-session class name query
(MMDeviceAPI format). No matching direct LEA/imm32 reference recovered in
the launcher's `.text`; likely either dead-strip artefact from the UE
runtime or indirectly built. Reported as residue.

### 5.2 `SetupDiGetDeviceRegistryPropertyA`

Imported — reads device-manager registry values (hardware descriptors)
during device enumeration; see `DETECTION_hardware_fingerprint.md`.

---

## 6. eossdk (`EOSSDK-Win64-Shipping.dll`) — 5 keys, all xref-confirmed

Static IAT imports (ADVAPI32):

| API | IAT thunk VA |
|---|---|
| `RegOpenKeyExW`    | `0x181a78008` |
| `RegCloseKey`      | `0x181a78010` |
| `RegSetValueExW`   | `0x181a78018` |
| `RegCreateKeyExW`  | `0x181a78020` |
| `RegQueryValueExW` | `0x181a78040` |

Capstone-only disasm missed these (25 MB `.text`, SIMD-heavy alignment
gaps). Byte-window imm32 sweep (`scratchpad/eossdk_targeted.py`) verified
all five below with the canonical `48 8d 15` = `lea rdx, [rip+disp32]`
prologue immediately preceding the 4-byte displacement.

### 6.1 Registry path strings (UTF-16LE, `.rdata`)

| # | foff | VA | string | xref (first) | pre-bytes |
|---|---|---|---|---|---|
| E1 | `0x1c90fc0` | `0x181c92fc0` | `SOFTWARE\Epic Games\EOS\MainService` | `0x18113711d`: `movups xmm0, [rip+disp]` (0f 28 05) | `...0f28 05 9fbeb500` |
| E2 | `0x1c92510` | `0x181c94510` | `SOFTWARE\Epic Games\EOS`              | `0x181141aad`: `lea rdx, [rip+disp]`            | `...48 8d 15 5f2ab500` |
| E3 | `0x1d28dc0` | `0x181d2adc0` | `SOFTWARE\Microsoft\Windows NT\CurrentVersion` | `0x18171026c`: `lea rdx, [rip+disp]`     | `...48 8d 15 50ab6100` |
| E4 | `0x1d29240` | `0x181d2b240` | `Software\Microsoft\Windows\Shell\Associations\UrlAssociations\http\UserChoice` | `0x181714c58`: `lea rdx, [rip+disp]` | `...48 8d 15 e4656100` |
| E5 | `0x1d29320` | `0x181d2b320` | `Software\Microsoft\Cryptography` | `0x1809eff64`: `lea rdx, [rip+disp]` | `...48 8d 15 b8b33301` |

Verification arithmetic (all pass):

* E2: `insn_end = 0x181141aad + 4 = 0x181141ab1`; `disp32 = 0x00b52a5f`;
  target = `0x181c94510`. ✔
* E3: `0x18171026c + 4 + 0x0061ab50 = 0x181d2adc0`. ✔
* E4: `0x181714c58 + 4 + 0x006165e4 = 0x181d2b240`. ✔
* E5: `0x1809eff64 + 4 + 0x0133b3b8 = 0x181d2b320`. ✔
* E1: `0x18113711d + 4 + 0x00b5be9f = 0x181c92fc0`. ✔

### 6.2 Interpretation

* **E1/E2 `SOFTWARE\Epic Games\EOS[\MainService]`** — Epic Online Services'
  own service registration keys; EOSSDK reads install paths and version
  metadata of the Epic account-service component.
* **E3 `SOFTWARE\Microsoft\Windows NT\CurrentVersion`** — OS build fingerprint.
* **E4 `Software\Microsoft\Windows\Shell\Associations\UrlAssociations\http\UserChoice`** —
  reads the user's default HTTP handler (used when EOS opens auth URLs
  in-browser).
* **E5 `Software\Microsoft\Cryptography`** — reads the machine's
  `MachineGuid` crypto identifier (classic HWID fingerprint source).
  Cross-reference with `DETECTION_hardware_fingerprint.md`.

---

## 7. Cross-binary summary of reachable registry activity

| Key | Op | Binary | Purpose |
|---|---|---|---|
| `HKLM\Software\EasyAntiCheat_EOS`                                      | R/W | svc / svc_inst | install state, version, uninstall |
| `HKLM\Software\Wow6432Node\EasyAntiCheat_EOS`                          | R/W | adll           | crash-report telemetry (ErrRpt_*) |
| `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` | R/W | svc / svc_inst | TPM attestation state |
| `HKLM\SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys`         | R   | svc / svc_inst | TPM AIK material |
| `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion`                    | R   | svc, launcher, eossdk | OS build fingerprint |
| `HKLM\SOFTWARE\Epic Games\EOS[\MainService]`                           | R   | eossdk         | Epic account service |
| `HKCU\Software\Microsoft\...\http\UserChoice`                          | R   | eossdk         | default browser for OAuth |
| `HKLM\Software\Microsoft\Cryptography` (MachineGuid)                   | R   | eossdk         | HWID component |
| `HKLM\SOFTWARE\Microsoft\SystemCertificates\{FlightRoot,TrustedAppRoot,AuthRoot,EasyAntiCheat_EOS}\Certificates\` | R | driver (residue) | cert-store enumeration |

**No enumeration** of Session Manager\BootExecute, Control\CI, Control\Lsa,
Control\SecureBoot, HARDWARE\DEVICEMAP\Scsi, or Policies keys was found as
a plaintext string in any of the 7 binaries. Either EAC does not inspect
those paths, or it does so through VMP-built stack strings (bdll is the
only remaining candidate; nothing plaintext there).

---

## 8. Evidence integrity

* Every foff / VA above was obtained by reading the raw PE from disk, not
  via a mapped image or debugger session.
* Every xref annotated **OK** either came from capstone RIP-disp parsing
  (`scratchpad/reg_scan.py`) or was independently verified by the imm32
  byte-window sweep (`scratchpad/eossdk_targeted.py`), with the 3-byte LEA
  opcode `48 8d 15` (or `0f 28 05` movups) visible immediately before the
  displacement bytes in the raw file.
* All 32-bit svc / svc_inst xrefs are absolute `imm32` operands against
  the string VA; no base-relative arithmetic required.
* 5 of the 6 svc path xrefs use `movups xmm0, [addr]` — the MSVC pattern
  for loading a 16-byte string prefix into an XMM register before the
  `RegOpenKeyExW` call site (typical for inlined initialization of a
  `std::wstring` or `UNICODE_STRING`).

---

## 9. Files

* `scratchpad/reg_scan.py` — main scanner (strings + capstone xrefs).
* `scratchpad/reg_results.json` — raw scan output.
* `scratchpad/eossdk_targeted.py` — imm32-window xref verifier for eossdk.
* `scratchpad/adll_xref_ctx.py` — disasm context around the adll call site.
* `scratchpad/driver_check.py` — driver import enumeration (confirmed
  single `FltRegisterFilter` static import).
