# DETECTION_tpm_attestation — EAC TPM / attestation surface

**Scope.** Every TPM/attestation byte EAC executes lives in `svc.exe`. `driver`,
`bdll`, `adll`, `launcher`, and `eossdk` contain *no* TBS/NCrypt/PCP strings or
imports (verified below). All offsets are VAs; ImageBase of svc.exe is
`0x400000`.

The bottom line up front:

* Static `tbs.dll` imports (5) and static `ncrypt.dll` imports (4) — IAT
  trampolines decoded.
* Only one TPM2 command is manually assembled and submitted:
  **TPM2_EvictControl (TPM_CC = 0x120)**.
* A full 115-entry TPM_CC → handle-count dispatch table (standard TPM 2.0
  library table) sits in `.rdata` at `0x4b4d60`; no code path reaches any entry
  other than EvictControl.
* All other attestation work (signing, key import/export, PCR reads, EK
  cert retrieval) is routed through Microsoft Platform Crypto Provider via
  NCrypt and the `TpmCoreProvisioning.dll!TpmRetrieveEkCertificate` entry
  resolved dynamically with LoadLibraryW/GetProcAddress.
* AIK material + TPM status are persisted under
  `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation`.
  The persistent TPM handle used by EAC is looked up from Microsoft's own
  `HKLM\SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys\EacQuoteKey`
  value.

---

## 1. Import / trampoline map (byte-verified)

Thunks at `0x4afdf0..0x4afe56` (all `jmp dword ptr [imm32]`):

| Trampoline VA | IAT slot  | Resolves to                              |
|---------------|-----------|------------------------------------------|
| `0x4afdf0`    | `0x4cc244`| `ncrypt!NCryptOpenStorageProvider`       |
| `0x4afdf6`    | `0x4cc240`| `ncrypt!NCryptImportKey`                 |
| `0x4afdfc`    | `0x4cc23c`| `ncrypt!NCryptFreeObject`                |
| `0x4afe02`    | `0x4cc238`| `ncrypt!NCryptExportKey`                 |
| `0x4afe3e`    | `0x4cc31c`| `tbs!Tbsip_Submit_Command`               |
| `0x4afe44`    | `0x4cc318`| `tbs!Tbsip_Context_Close`                |
| `0x4afe4a`    | `0x4cc314`| `tbs!Tbsip_Cancel_Commands`              |
| `0x4afe50`    | `0x4cc30c`| `tbs!Tbsi_Context_Create`                |
| `0x4afe56`    | `0x4cc310`| `tbs!Tbsi_GetDeviceInfo`                 |

Cross-checked against the on-disk ASCII IAT name blobs at
`0x4cd1e4..0x4cd496`.

## 2. TBS low-level provider (vtable factory at 0x433bb0)

`init_TPM_provider(ctx)` writes a self-describing vtable at `[edi..edi+0x30]`
then does `Tbsi_Context_Create` and `Tbsi_GetDeviceInfo`:

```
0x433bcd  mov [edi+4],  0xfbf2afa3         ; magic cookie word A
0x433bd4  mov [edi],    0x761e188a         ; magic cookie word B
0x433bda  mov [edi+8],  2                  ; provider type (TPM 2.0)
0x433be1  mov [edi+0xc], 0x433a30          ; vtbl: ?
0x433be8  mov [edi+0x10], 0x433a90         ; vtbl: submit_command
0x433bef  mov [edi+0x14], 0x433b30         ; vtbl: context_close
0x433bf6  mov [edi+0x18], 0x433b80         ; vtbl: cancel_commands
0x433bfd  mov [edi+0x1c], 0x433ba0         ; vtbl: stub (ret 0xa0002)
0x433c04  mov [edi+0x20], 0x433ba0         ; vtbl: stub
0x433c0b  mov [edi+0x28], 0x433ba0         ; vtbl: stub
...
0x433c2e  mov dword ptr [esp+0x10], 2      ; TBS_CONTEXT_PARAMS version = 2
0x433c26  mov dword ptr [esp+0x14], 4      ; includeTpm20=1 (bit 2)
0x433c3f  call Tbsi_Context_Create(&params, &hCtx)
0x433c52  call Tbsi_GetDeviceInfo(0x10, &devInfo)
0x433c5b  cmp dword ptr [esp+4], 2         ; require TPM 2.0
0x433c62  push 0x1000                      ; alloc 4KiB command/response buf
0x433c67  call 0x49b3e0                    ; malloc
```

Argument constants for `Tbsip_Submit_Command` (at `0x433af2`):

```
0x433ae8  push 0xc8     ; Priority = 200  = TBS_COMMAND_PRIORITY_HIGH
0x433aed  push 0        ; Locality = 0    = TBS_COMMAND_LOCALITY_ZERO
0x433aef  push [esi+0x48]  ; hContext
```

## 3. TPM2 command marshaller (all in svc.exe)

| VA         | Role                                                                                     |
|------------|------------------------------------------------------------------------------------------|
| `0x433580` | `TPM2_cmd_begin(ctx, cc)` — writes tag `0x8001` (TPM_ST_NO_SESSIONS) + CC (bswap) at `[buf+6]`, sets state. Single caller. |
| `0x433950` | `TPM2_write_u32_BE(val, buf, buflen, &off)` — `bswap` then store, bump offset. 5 callers. |
| `0x4338d0` | `TPM2_read_u32_BE` — mirror helper, 4 callers.                                           |
| `0x4339b0` | `TPM2_read_bytes` — 5 callers.                                                           |
| `0x433870` | `TPM2_write_u16_BE` (`rol ax,8`).                                                        |
| `0x434310` | `TPM2_write_handle_triplet` — writes TPML_HA / handle list.                              |
| `0x434380` | `TPM2_append_auth_area` — writes TPMS_AUTH_COMMAND (session handle + nonce + attrs + hmac). |
| `0x433cc0` | `TPM2_finalize_header` — fixes up tag (`0x8002` / TPM_ST_SESSIONS), command size at `[buf+2]` (bswap), and PCR-select SIMD accumulator. |
| `0x4341a0` | `TPM2_parse_response` — enforces `[buf+0x16] == 0x8002`, walks sessions list.             |

### 3a. TPM_CC → handle-count dispatch table

115 entries, 12 bytes each, at `0x4b4d60..0x4b52c4` (sentinel = `(0,-1,-1)`).
Entry shape = `{ DWORD TPM_CC, DWORD nhandles, DWORD flags }`.

Entries cover the full TPM2 command space: `CreatePrimary (0x131)`,
`Startup (0x133)`, `Shutdown (0x13C)`, `SelfTest (0x13A)`,
`EvictControl (0x120)`, `Load (0x157)`, `Unseal (0x14B)`,
`StartAuthSession (0x176)`, `Create (0x153)`, `Sign (0x15D)`,
`Certify (0x148)`, `Quote (0x158)`, `ReadPublic (0x173)`,
`PCR_Read (0x17E)`, `PCR_Extend (0x182)`, `PolicyPCR (0x17F)`,
`GetRandom (0x17B)`, `ActivateCredential (0x147)`,
`MakeCredential (0x14A)`, `NV_Read (0x14E)`, `NV_Certify (0x163)`,
`ReadClock (0x187)`, `GetCapability (0x17A)`, `FlushContext (0x165)`,
…and 89 more.

The table is a **capability** list the marshaller is *able* to build —
not proof that each CC is used. The only CC that actually reaches
`TPM2_cmd_begin` from live code is **0x120 EvictControl** (next section).

## 4. The one TPM2 command actually assembled: EvictControl

Wrapper at `0x433370` (`TPM2_EvictControl(ctx, objHandle, authHandle, persistHandle)`):

```
0x433389  push 0x120          ; TPM_CC_EvictControl (hardcoded immediate)
0x43338e  push esi            ; ctx
0x43338f  call 0x433580       ; TPM2_cmd_begin  -> writes 0x8001 | len | 0x120
0x4333a8  push edi
0x4333a9  call TPM2_write_u32_BE   ; authHandle  (will be TPM_RH_OWNER)
0x4333bc  push ebx
0x4333bd  call TPM2_write_u32_BE   ; objectHandle (the transient AIK handle)
0x4333d0  push [esp+0xc]
0x4333d4  call TPM2_write_u32_BE   ; persistentHandle
0x4333e3  and dword ptr [esi+0x34], 0xfffffff4
0x4333e6  or  eax, 8                 ; state flag 8 = "has sessions"
0x4333ef  pop...
0x4333f4  jmp 0x433740               ; append password-auth session + submit
```

Called from `0x43342c` inside the `0x433410` “provision-persistent-AIK”
flow, which in turn is invoked from the top-level provisioning function
at `0x41f400`:

```
0x41f458  push 0xf003f                     ; access = KEY_ALL_ACCESS
0x41f465  call RegOpenKeyExW @ [0x4cc20c]  ; HKLM\SYSTEM\...\Tpm\PlatformQuoteKeys
0x41f476  call RegQueryValueExW @ [0x4cc204] ; value name "EacQuoteKey"
0x41f47f  call RegCloseKey @ [0x4cc1f8]
0x41f48d  call 0x432b60                    ; read stored AIK blob from EAC regkey
0x41f4b6  call 0x4331d0                    ; alloc TPM ctx
0x41f4c8  call 0x4332d0                    ; init
0x41f4e8  call 0x4332f0                    ; prep handle
0x41f513  mov  [ebp-0x244], 0x40000009     ; TPM_RS_PW  (password session handle)
0x41f522  push 0x40000001                  ; TPM_RH_OWNER (authHandle)
0x41f527  push esi                         ; ctx
0x41f528  call 0x433410                    ; EvictControl wrapper
0x41f531  call 0x433460                    ; teardown
```

So the only raw-TPM payload EAC submits is:

```
tag          : 0x8002  (TPM_ST_SESSIONS — final tag after add_auth)
commandSize  : (fixed up at finalize)
commandCode  : 0x00000120 (TPM_CC_EvictControl)
authHandle   : 0x40000001 (TPM_RH_OWNER)
objectHandle : <transient handle of the key being made persistent>
authArea     : { sessionHandle=0x40000009 (TPM_RS_PW), nonce=empty,
                 sessionAttrs=0, hmac=empty }   ;; standard empty-password
parameters   : persistentHandle (DWORD BE)
```

## 5. NCrypt flow (0x4250a0) — AIK storage import/export

Function `TPM_LoadAndCacheAIK` at `0x4250a0`:

```
0x4250de  call 0x432b60              ; read HKLM\...\Attestation\AttestationKey
0x4250e8  je  (no blob yet) -> status 2
0x425108  lea ebx,  [ebp-0x4c]        ; &hProv
0x42510d  push 0
0x42510d  push 0x4bd3aa  ("Microsoft Platform Crypto Provider", WIDE)
0x425113  call NCryptOpenStorageProvider

;; Build an EAC-shaped key reference struct (12-byte header)
0x42513c  mov [ebp-0xbc], 0x4d54504b   ; magic "KPTM" (EAC-specific marker)
0x425146  mov [ebp-0xb4], esi          ; esi = size of registry blob
0x42514c  mov [ebp-0xb8], 0xc          ; header/record size = 12

0x425166  push 0
0x425168  push 0xc                     ; cbData = 12
0x42516a  push eax                     ; pbData  = &header
0x42516b  push ecx                     ; phKey
0x42516e  push 0x4be094  ("PcpTpmPersistentKeyBlob", WIDE)
0x425173  push 0
0x425175  push [ebp-0x4c]              ; hProv
0x425178  call NCryptImportKey

;; Export opaque form (so EAC can cache it in its own regkey)
0x4251aa  push 0x4be0c4  ("OpaqueKeyBlob", WIDE)
0x4251b4  call NCryptExportKey        ; first call = get required size
0x42520d  call NCryptExportKey        ; second call = fill buffer

0x425225  call NCryptFreeObject (hKey)
0x42522d  call NCryptFreeObject (hProv)

;; Persist in registry
0x4252d6  call RegOpenKeyExW @ [0x4cc20c]   ; HKLM\...\EasyAntiCheat_EOS\Attestation
0x425300  call RegSetValueExW @ [0x4cc214]  ; name=AttestationKey  type=3 (REG_BINARY)
```

String constants all live in `.rdata`:
`"Microsoft Platform Crypto Provider"` @ `0x4bd3aa`,
`"PcpTpmPersistentKeyBlob"`           @ `0x4be094`,
`"OpaqueKeyBlob"`                     @ `0x4be0c4`.

## 6. Dynamic TpmCoreProvisioning.dll resolution (0x424040)

```
0x424043  call GetCurrentThreadId? / Tbsi_GetDeviceInfo helper @ [0x4cb9d8]
0x424054  push 0x10 ; buf size
0x424056  call ecx                    ; Tbsi_GetDeviceInfo via earlier trampoline
0x424062  cmp [ebp-0x60], 2           ; require TPM 2.0 generation
0x42406f  mov [ebp-0x34..],  wide"TpmCoreProvisioning.dll"   ; literal at 0x4b17b6
0x42408a  call LoadLibraryW  @ [0x4cc0b8]
0x424096  mov [ebp-0x4b..], ascii"TpmRetrieveEkCertificate"  ; literal at 0x4b17e6
0x4240ad  call GetProcAddress @ [0x4cc028]
0x4240d1  call eax                    ; -> TpmRetrieveEkCertificate(…)
```

`TpmRetrieveEkCertificate` returns the TPM manufacturer’s Endorsement Key
certificate chain from TPM NV / platform cert store — i.e. EAC collects
the EK cert to bind the anti-cheat identity to a specific physical TPM.
No other `Tpm*` import name is referenced (grep of `.rdata` only hits the
single symbol).

## 7. Registry surface (all HKLM)

| Key                                                             | Value              | Type        | Meaning                                                                      |
|-----------------------------------------------------------------|--------------------|-------------|------------------------------------------------------------------------------|
| `SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys`       | `EacQuoteKey`      | (handle)    | Microsoft-PCP-managed persistent handle index for EAC’s attestation key.     |
| `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` | `AttestationKey`   | REG_BINARY  | OpaqueKeyBlob export wrapped in an EAC header with magic `0x1eac92f3`.       |
| `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` | `QuoteKeyStatus`   | REG_DWORD   | Written at `0x428bf1` — overall AIK/quote-key health (0..n).                 |
| `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` | `QuoteKeyStatusCode` | REG_DWORD | Written at `0x428c17` — detailed failure code from the AIK import/export.    |
| `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` | `LastBuildId`      | string      | OS build identifier, used to detect OS updates that would invalidate quotes. |

String literals (all WIDE, in `.rdata`):
`0x4b1608`  `"SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys"`
`0x4b1678`  `"EacQuoteKey"`
`0x4b1844`  `"SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation"`
`0x4b1b72`  `"AttestationKey"`
`0x4b1800`  `"SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation"`
`0x4bd276`  `"QuoteKeyStatus"`  (used as `pValueName` push imm at `0x428bf8`)
`0x4bdec2`  `"QuoteKeyStatusCode"`  (push imm at `0x428c0f`)
`0x4b1908`  `"LastBuildId"`
`0x4b17b6`  `"TpmCoreProvisioning.dll"` (WIDE, LoadLibraryW target)
`0x4b17e6`  `"TpmRetrieveEkCertificate"` (ASCII, GetProcAddress target)

Blob integrity: EAC’s stored AttestationKey record starts with magic
`0x1eac92f3` ("I'EAC" ≈ `1E AC 92 F3`); verified at `0x432c69`:

```
0x432c69  cmp dword ptr [ebp-0x24], 0x1eac92f3
0x432c70  jne  (invalid)
```

## 8. PCR index and Quote command payloads

No TPM2_CC_PCR_Read, TPM2_CC_Quote, TPM2_CC_Certify, TPM2_CC_ActivateCredential
or TPM2_CC_StartAuthSession command code is written to any TPM buffer by
svc.exe. Audit methodology:

1. Grep for `mov [...], imm32` / `push imm32` of `0x00000148`, `0x00000158`,
   `0x00000147`, `0x0000017e`, `0x00000176`, and their big-endian siblings.
   Hits are present only as entries inside the `0x4b4d60` lookup table and as
   incidental low-dword constants in unrelated code (confirmed by capstone
   context — no `push` / `mov` of those values targets the TPM2 header buffer).
2. `TPM2_cmd_begin (0x433580)` has exactly one static caller: `0x43338f` in
   the EvictControl wrapper, with hardcoded immediate `0x120`. No indirect
   call to `0x433580` exists (no data-section pointer to it).
3. `Tbsip_Submit_Command (0x433af2)` has one static caller — the generic
   vtable submit wrapper at `0x433a90`. The vtable is published only through
   the factory at `0x433bb0`; the code that *uses* the ctx structure does so
   via `[ctx+0x10]` indirect calls originating in `0x433410` (EvictControl
   finishing). No other call chain reaches the vtable.

Conclusion: PCR reads, quotes, and certify operations are *not* assembled
in-process. They are delegated to `ncrypt.dll` and the Microsoft Platform
Crypto Provider (which calls TPM2_Quote / TPM2_Certify under the hood
against the key referenced by the `PcpTpmPersistentKeyBlob` whose
persistent handle lives in `HKLM\...\Tpm\PlatformQuoteKeys\EacQuoteKey`).
The EK certificate is pulled through
`TpmCoreProvisioning!TpmRetrieveEkCertificate`.

## 9. “Not present” — negative byte-verified findings

The following were *searched for and not found*:

* No `strings` match for `AIK`, `Attestation`, `Tbs`, `tpm`, `TPM`,
  `NCrypt`, `PCR`, `Endorsement`, `OpaqueKeyBlob`, `PcpTpm`, `EvictControl`,
  `EacQuote` in `EasyAntiCheat_EOS.sys` (driver) — ASCII or UTF-16LE.
* Same keyword set in `EasyAntiCheat_EOS.dll` (bdll, manual-mapped) and
  `EasyAntiCheat.packed (1).dll` (adll) produces only incidental byte
  residue inside VMP-packed code (e.g. `otpmAS` at bdll `0xfe1ff8`, `TPM`
  substring at adll `0x36f51a` inside the string `@TPM62l`). Those are not
  real string objects; no code path references them.
* No TBS/NCrypt imports in driver, bdll, adll, launcher, eossdk.
* No `rdmsr`/`wrmsr`/`cpuid` intersecting the TPM code range in svc.exe.
* No raw PCR index immediate (`push 0..0x17`) followed by a
  `TPM2_write_*` helper call — i.e. no code assembles a `TPMS_PCR_SELECTION`
  by hand. The `0x433cc0` SIMD-accumulator loop IS wired to a PCR-select
  struct layout (strides of `0x8c`, matching sizeof(TPMS_PCR_SELECTION) +
  per-bank padding), but no caller reaches it with real PCR data in the
  current build.

## 10. Reproduce

```python
import pefile, capstone, struct
pe = pefile.PE(r"EasyAntiCheat_EOS.exe")
d = pe.get_memory_mapped_image(); ib = pe.OPTIONAL_HEADER.ImageBase
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)

# 1. TBS/NCrypt trampolines
for ins in md.disasm(d[0x4afdf0-ib:0x4afe5c-ib], 0x4afdf0):
    print(f"{ins.address:08x}: {ins.mnemonic} {ins.op_str}")

# 2. EvictControl wrapper (push 0x120)
for ins in md.disasm(d[0x433370-ib:0x4333a0-ib], 0x433370):
    print(f"{ins.address:08x}: {ins.mnemonic} {ins.op_str}")

# 3. TPM_CC lookup table at 0x4b4d60
off = 0x4b4d60 - ib
for i in range(115):
    cc,nh,fl = struct.unpack('<III', d[off+i*12:off+i*12+12])
    if cc == 0: break
    print(hex(cc), nh, hex(fl))
```

## 11. Quick-reference summary table of concrete findings

| # | Fact                                                                 | VA / offset           |
|---|----------------------------------------------------------------------|-----------------------|
| 1 | `tbs.dll` imports (5)                                                | thunks `0x4afe3e..56` |
| 2 | `ncrypt.dll` imports (4)                                             | thunks `0x4afdf0..02` |
| 3 | `Tbsi_Context_Create(ver=2,flags=4)` → TPM 2.0                       | `0x433c3f`            |
| 4 | `Tbsi_GetDeviceInfo` + TPM-2.0 gate                                  | `0x433c52`,`0x433c5b` |
| 5 | `Tbsip_Submit_Command` Priority=HIGH(0xc8) Locality=0                 | `0x433ae8`,`0x433af2` |
| 6 | `TPM_ST_NO_SESSIONS = 0x8001` tag write                              | `0x4335b1`            |
| 7 | Final tag flip to `TPM_ST_SESSIONS = 0x8002`                         | `0x433d27`            |
| 8 | Only live TPM_CC → `TPM_CC_EvictControl 0x120`                       | `0x433389`            |
| 9 | 115-entry TPM_CC → nhandles table                                    | `0x4b4d60..0x4b52c4`  |
|10 | `TPM_RH_OWNER 0x40000001` passed as authHandle                       | `0x41f522`            |
|11 | `TPM_RS_PW 0x40000009` password session                              | `0x41f513`            |
|12 | NCryptOpenStorageProvider("Microsoft Platform Crypto Provider")      | `0x425113`            |
|13 | NCryptImportKey blob = `PcpTpmPersistentKeyBlob`, cbData=12          | `0x425178`            |
|14 | NCryptExportKey blob = `OpaqueKeyBlob`                               | `0x4251b4`,`0x42520d` |
|15 | EAC PCP marker magic `0x4d54504b` ("KPTM")                           | `0x42513c`            |
|16 | EAC AttestationKey record magic `0x1eac92f3`                         | `0x432c69`            |
|17 | `LoadLibraryW("TpmCoreProvisioning.dll")`                            | `0x42408a`            |
|18 | `GetProcAddress("TpmRetrieveEkCertificate")`                         | `0x4240ad`            |
|19 | RegOpenKeyExW `HKLM\...\Tpm\PlatformQuoteKeys`                       | `0x41f465`            |
|20 | Value name `EacQuoteKey`                                             | `0x4b1678`            |
|21 | RegOpenKeyExW `HKLM\...\EasyAntiCheat_EOS\Attestation`               | `0x4252d6`,`0x432c07` |
|22 | RegSetValueExW `AttestationKey` (REG_BINARY)                         | `0x425300`            |
|23 | RegSetValueExW `QuoteKeyStatus` (REG_DWORD)                          | `0x428c00`            |
|24 | RegSetValueExW `QuoteKeyStatusCode` (REG_DWORD)                      | `0x428c17`            |
|25 | Driver / bdll / adll / launcher / eossdk: zero TPM references        | binary-wide grep      |
