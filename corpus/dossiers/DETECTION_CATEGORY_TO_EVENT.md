# DETECTION category -> telemetry event bridge (Stage 2)

Built by `extract/detection_to_event_bridge.py` from the 13
`DETECTION_*.md` dossiers.  Every row below pins a detection VA to
its enclosing PE image and -- where that image is `svc.exe` -- to the
nearest known event-producer function and the candidate
`AntiCheat.*` event it is most likely to emit.

## Scope and limits

A static byte-level bridge is LOSSY BY DESIGN.  The reason is
architectural:

- **Most detections live in the kernel driver and `bdll`, not in `svc`.**
  They fire via hashed IPC (IOCTL from `bdll` -> driver, and IOCTL
  reply plus an in-process numeric event-id from the driver -> svc).
- The `hashed-id -> AntiCheat.* event-name` table lives **inside
  svc's IOCTL receive dispatcher** (the function that reads the
  Type3InputBuffer from the kernel reply and promotes the numeric
  id into the per-event `movups xmm0, [imm32]` cases at `0x00413440`).
  Stage 1 has carved the 24 event-emit cases and the 15 Stage-1b
  case-id mappings, but it has **not yet carved the hashed-id
  decoder** at the top of the IOCTL receive handler.
- Until that decoder is carved, **no driver VA or bdll VA can be
  statically bound to a concrete `AntiCheat.*` event name**; they
  can only be labeled 'cross-binary IPC'.
- Detections located directly inside `svc.exe` **can** be bound,
  and are bound below by proximity (<=0x2000 bytes) to one of 5
  known event-producer sites, plus by in-range membership of the
  24 `AntiCheat.*` event-name strings' `.rdata` window.

## Known event-producer VAs (svc.exe, ImageBase 0x00400000)

| VA | role |
|---|---|
| `0x00413440` | dispatcher fn (per-event movups emitter) |
| `0x00425570` | dispatcher wrapper fn |
| `0x004267a8` | dispatcher caller (inside wrapper) |
| `0x0042b650` | vtable writer |
| `0x0042b770` | wrapper caller (public entry) |

Event-name string `.rdata` window: `0x4b0a31..0x4b0cfe`.

## Totals

- Detection VAs processed:         **1795**
- Categories covered:              **13** (driver_blacklist, file_path_blacklist, hardware_fingerprint, injection_prevention, ioctl_semantics, memory_scan_targets, module_sig_verify, process_blacklist, registry_watchlist, syscall_resolution, tpm_attestation, trigger_to_event_xref, window_mutex_blacklist)
- Candidate bridge bindings:       **111** (svc VAs within 0x2000 of a producer or inside event-string .rdata)
- Concretely bound events:         **17** (resolved to a specific Stage-1b case_id)
- Unbridgeable (driver/bdll/adll/launcher/eossdk):   **1402**   (require IOCTL recv carve)

### Per-binary counts

| binary | VAs |
|---|---:|
| adll | 233 |
| bdll | 428 |
| driver | 540 |
| eossdk | 55 |
| launcher | 146 |
| svc | 393 |

## svc.exe detection VAs -> resolved event candidates

| category | detection_va | binary | nearest_producer | dist | candidate_event | primitive |
|---|---|---|---|---:|---|---|
| trigger_to_event_xref | `0x004136c8` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x288 | case 10 -> AntiCheat.*.SandboxEventInfoFile | 0x004136c8 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x004136ea` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x2aa | case 11 -> AntiCheat.*.TestValue | 0x004136ea / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413664` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x224 | case 12 -> AntiCheat.*.BugcheckDetailed | 0x00413664 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413718` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x2d8 | case 14 -> AntiCheat.*.GameException | 0x00413718 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x0041369a` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x25a | case 15 -> AntiCheat.*.NetworkProtocol | 0x0041369a / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413701` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x2c1 | case 17 -> AntiCheat.*.BadOSVersion | 0x00413701 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413683` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x243 | case 18 -> AntiCheat.*.ValidateError | 0x00413683 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x0041364d` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x20d | case 2 -> AntiCheat.*.GameTrust | 0x0041364d / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x0041372f` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x2ef | case 20 -> AntiCheat.*.ServiceUpdateFailed | 0x0041372f / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x004136b1` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x271 | case 21 -> AntiCheat.*.DriverInitTime | 0x004136b1 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413636` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x1f6 | case 3 -> AntiCheat.*.Bugcheck | 0x00413636 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413779` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x339 | case 5 -> AntiCheat.*.AbnormalShutdown | 0x00413779 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413751` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x311 | case 6 -> AntiCheat.*.SandboxInfo | 0x00413751 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413765` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x325 | case 6 -> AntiCheat.*.SandboxInfo | 0x00413765 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413798` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x358 | case 8 -> AntiCheat.*.IntegrityViolation | 0x00413798 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x004137b7` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x377 | case 8 -> AntiCheat.*.IntegrityViolation | 0x004137b7 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x004137cb` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x38b | case 8 -> AntiCheat.*.IntegrityViolation | 0x004137cb / movups xmm0, [imm32] / .text / 0x00413440 |
| file_path_blacklist | `0x00400000` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x13440 | none within 0x2000 of any producer | svc/svc_inst `0x400000` (32-bit I386). |
| file_path_blacklist | `0x00400000` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x13440 | none within 0x2000 of any producer | Base `0x400000`, 32-bit code. UTF-16 strings in `.rdata`, referenced via |
| hardware_fingerprint | `0x00400000` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x13440 | none within 0x2000 of any producer | - svc      `EasyAntiCheat_EOS.exe`    ImageBase `0x00400000`  (i386) |
| registry_watchlist | `0x00400000` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x13440 | none within 0x2000 of any producer | `0x180000000`; svc / svc_inst `0x400000` (32-bit I386). |
| tpm_attestation | `0x00400000` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x13440 | none within 0x2000 of any producer | `0x400000`. |
| trigger_to_event_xref | `0x00400000` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x13440 | none within 0x2000 of any producer | Built by `extract/svc_event_trigger_xref.py` from `EasyAntiCheat_EOS.exe` (1,041,336 bytes, I386, ImageBase 0x400000). |
| window_mutex_blacklist | `0x00405bac` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xd894 | none within 0x2000 of any producer | 14006583e  call  qword ptr [rip + 0x405bac] ; -> USER32!EnumWindows |
| hardware_fingerprint | `0x00407911` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xbb2f | none within 0x2000 of any producer | 0x407911: mov  eax, 1 |
| hardware_fingerprint | `0x00407916` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xbb2a | none within 0x2000 of any producer | 0x407916: xor  ecx, ecx |
| hardware_fingerprint | `0x00407918` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xbb28 | none within 0x2000 of any producer | 0x407918: cpuid                    ; LEAF 1 |
| hardware_fingerprint | `0x0040791a` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xbb26 | none within 0x2000 of any producer | 0x40791a: mov  [ebp-0x20], eax     ; save EAX/EBX/ECX/EDX |
| registry_watchlist | `0x00407aea` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xb956 | none within 0x2000 of any producer | S6 / 0xbd53a / 0x4be13a / Software\EasyAntiCheat_EOS / 0x407aea: push 0x4be13a`, `0x42c766: mov dword ptr [esp+4], 0x4be |
| hardware_fingerprint | `0x0040af0c` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x8534 | none within 0x2000 of any producer | Same prolog repeated at `0x40af0c` (leaf 1) then `0x40af17` (leaf 0). |
| hardware_fingerprint | `0x0040af17` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x8529 | none within 0x2000 of any producer | Same prolog repeated at `0x40af0c` (leaf 1) then `0x40af17` (leaf 0). |
| window_mutex_blacklist | `0x0040b295` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x81ab | none within 0x2000 of any producer | 14006026d  call  qword ptr [rip + 0x40b295]         ; -> USER32!GetWindowThreadProcessId |
| window_mutex_blacklist | `0x0040b2a3` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x819d | none within 0x2000 of any producer | 140060287  call  qword ptr [rip + 0x40b2a3]         ; -> USER32!IsWindowVisible |
| module_sig_verify | `0x00416343` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x2f03 | none within 0x2000 of any producer | - `0x140416f43` / file `0x416343`:  `"Anti-cheat module signature validation failed."` |
| module_sig_verify | `0x00416343` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x2f03 | none within 0x2000 of any producer | Hard-fail log string / file 0x416343 / LEA at VA 0x14004576e |
| module_sig_verify | `0x0041662a` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x31ea | none within 0x2000 of any producer | file 0x41662a / VA 0x14041722a / .rdata / null-terminated UTF-8 |
| module_sig_verify | `0x0041662a` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x31ea | none within 0x2000 of any producer | - `0x14041722a` / file `0x41662a`:  `"Module signature verification failed but is being overridden by '%s'."` |
| module_sig_verify | `0x0041662a` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x31ea | none within 0x2000 of any producer | Override-granted log string / file 0x41662a / wide text, LEA xref at VA 0x1400455cc |
| module_sig_verify | `0x00417474` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x4034 | none within 0x2000 of any producer | 0x140043b60  movups xmm0, [rip+0x3d450d]   ; -> VA 0x140418074 / file 0x417474 |
| module_sig_verify | `0x00417474` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x4034 | none within 0x2000 of any producer | Override-marker filename / file 0x4174ba (`allow_unsigned_module`), full template at 0x417474 / $HOME/.cache/com.epicgam |
| module_sig_verify | `0x00417484` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x4044 | none within 0x2000 of any producer | 0x140043b54  movups xmm0, [rip+0x3d4529]   ; -> VA 0x140418084 / file 0x417484 |
| module_sig_verify | `0x00417494` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x4054 | none within 0x2000 of any producer | 0x140043b48  movups xmm0, [rip+0x3d4545]   ; -> VA 0x140418094 / file 0x417494 |
| module_sig_verify | `0x004174a4` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x4064 | none within 0x2000 of any producer | 0x140043b3c  movups xmm0, [rip+0x3d4561]   ; -> VA 0x1404180a4 / file 0x4174a4 |
| module_sig_verify | `0x004174b4` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x4074 | none within 0x2000 of any producer | 0x140043b30  movups xmm0, [rip+0x3d457d]   ; -> VA 0x1404180b4 / file 0x4174b4 |
| module_sig_verify | `0x004174ba` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x407a | none within 0x2000 of any producer | `file 0x4174ba` as a standalone wide string. |
| module_sig_verify | `0x004174ba` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x407a | none within 0x2000 of any producer | Override-marker filename / file 0x4174ba (`allow_unsigned_module`), full template at 0x417474 / $HOME/.cache/com.epicgam |
| module_sig_verify | `0x004174c4` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x4084 | none within 0x2000 of any producer | 0x140043b24  movups xmm0, [rip+0x3d4599]   ; -> VA 0x1404180c4 / file 0x4174c4 |
| module_sig_verify | `0x004174d4` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x4094 | none within 0x2000 of any producer | 0x140043b18  movups xmm0, [rip+0x3d45b5]   ; -> VA 0x1404180d4 / file 0x4174d4 |
| module_sig_verify | `0x004175e6` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x41a6 | none within 0x2000 of any producer | 1st / 0x1400436d8 / rip+0x3d4b07 → 0x1404181e6 / 0x4175e6 / WINEHOMEDIR |
| module_sig_verify | `0x004175e6` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x41a6 | none within 0x2000 of any producer | HOME env vars tried / file 0x4175e6/0x4175fe/0x417612 / WINEHOMEDIR / WINE_HOST_HOME / HOME |
| module_sig_verify | `0x004175fe` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x41be | none within 0x2000 of any producer | 2nd / 0x140043749 / rip+0x3d4aae → 0x1404181fe / 0x4175fe / WINE_HOST_HOME |
| module_sig_verify | `0x004175fe` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x41be | none within 0x2000 of any producer | HOME env vars tried / file 0x4175e6/0x4175fe/0x417612 / WINEHOMEDIR / WINE_HOST_HOME / HOME |
| module_sig_verify | `0x00417612` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x41d2 | none within 0x2000 of any producer | 3rd / 0x14004381e / rip+0x3d49ed → 0x140418212 / 0x417612 / HOME |
| module_sig_verify | `0x00417612` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x41d2 | none within 0x2000 of any producer | HOME env vars tried / file 0x4175e6/0x4175fe/0x417612 / WINEHOMEDIR / WINE_HOST_HOME / HOME |
| module_sig_verify | `0x0041a478` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x7038 | none within 0x2000 of any producer | CMS_verify / 0x41a478 / OpenSSL function-name string |
| module_sig_verify | `0x0041a478` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x7038 | none within 0x2000 of any producer | OpenSSL `CMS_verify` / `X509_verify_cert` present / file 0x41a478 / 0x41d33a / err-table name strings (static link) |
| module_sig_verify | `0x0041a489` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x7049 | none within 0x2000 of any producer | PKCS7_verify / 0x41a489 / adjacent in OpenSSL err table |
| module_sig_verify | `0x0041a4c7` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x7087 | none within 0x2000 of any producer | CMS_Attributes_Verify / 0x41a4c7 / adjacent |
| module_sig_verify | `0x0041bffc` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x8bbc | none within 0x2000 of any producer | X509_STORE_CTX_new / 0x41bffc / adjacent |
| module_sig_verify | `0x0041c158` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x8d18 | none within 0x2000 of any producer | X509_STORE_new / 0x41c158 / adjacent |
| module_sig_verify | `0x0041d320` | svc | `0x00425570` (dispatcher wrapper fn) | 0x8250 | none within 0x2000 of any producer | cms_signerinfo_verify_cert / 0x41d320 / adjacent |
| module_sig_verify | `0x0041d33a` | svc | `0x00425570` (dispatcher wrapper fn) | 0x8236 | none within 0x2000 of any producer | X509_verify_cert / 0x41d33a / adjacent |
| module_sig_verify | `0x0041d33a` | svc | `0x00425570` (dispatcher wrapper fn) | 0x8236 | none within 0x2000 of any producer | OpenSSL `CMS_verify` / `X509_verify_cert` present / file 0x41a478 / 0x41d33a / err-table name strings (static link) |
| module_sig_verify | `0x0041d388` | svc | `0x00425570` (dispatcher wrapper fn) | 0x81e8 | none within 0x2000 of any producer | X509_STORE_add_cert / 0x41d388 / adjacent |
| module_sig_verify | `0x0041e538` | svc | `0x00425570` (dispatcher wrapper fn) | 0x7038 | none within 0x2000 of any producer | OpenSSL / 0x333c90, 0x41e538, 0x429958, 0x429970, 0x429990, 0x4299b0 / 15 total refs |
| tpm_attestation | `0x0041f400` | svc | `0x00425570` (dispatcher wrapper fn) | 0x6170 | none within 0x2000 of any producer | at `0x41f400`: |
| registry_watchlist | `0x0041f421` | svc | `0x00425570` (dispatcher wrapper fn) | 0x614f | none within 0x2000 of any producer | S2 / 0xb0a08 / 0x4b1608 / SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys / 0x41f421: movups xmm0, xmmword ptr [ |
| tpm_attestation | `0x0041f458` | svc | `0x00425570` (dispatcher wrapper fn) | 0x6118 | none within 0x2000 of any producer | 0x41f458  push 0xf003f                     ; access = KEY_ALL_ACCESS |
| tpm_attestation | `0x0041f465` | svc | `0x00425570` (dispatcher wrapper fn) | 0x610b | none within 0x2000 of any producer | 0x41f465  call RegOpenKeyExW @ [0x4cc20c]  ; HKLM\SYSTEM\...\Tpm\PlatformQuoteKeys |
| tpm_attestation | `0x0041f465` | svc | `0x00425570` (dispatcher wrapper fn) | 0x610b | none within 0x2000 of any producer | 19 / RegOpenKeyExW `HKLM\...\Tpm\PlatformQuoteKeys / 0x41f465 |
| tpm_attestation | `0x0041f476` | svc | `0x00425570` (dispatcher wrapper fn) | 0x60fa | none within 0x2000 of any producer | 0x41f476  call RegQueryValueExW @ [0x4cc204] ; value name "EacQuoteKey" |
| tpm_attestation | `0x0041f47f` | svc | `0x00425570` (dispatcher wrapper fn) | 0x60f1 | none within 0x2000 of any producer | 0x41f47f  call RegCloseKey @ [0x4cc1f8] |
| tpm_attestation | `0x0041f48d` | svc | `0x00425570` (dispatcher wrapper fn) | 0x60e3 | none within 0x2000 of any producer | 0x41f48d  call 0x432b60                    ; read stored AIK blob from EAC regkey |
| tpm_attestation | `0x0041f4b6` | svc | `0x00425570` (dispatcher wrapper fn) | 0x60ba | none within 0x2000 of any producer | 0x41f4b6  call 0x4331d0                    ; alloc TPM ctx |
| tpm_attestation | `0x0041f4c8` | svc | `0x00425570` (dispatcher wrapper fn) | 0x60a8 | none within 0x2000 of any producer | 0x41f4c8  call 0x4332d0                    ; init |
| tpm_attestation | `0x0041f4e8` | svc | `0x00425570` (dispatcher wrapper fn) | 0x6088 | none within 0x2000 of any producer | 0x41f4e8  call 0x4332f0                    ; prep handle |
| tpm_attestation | `0x0041f513` | svc | `0x00425570` (dispatcher wrapper fn) | 0x605d | none within 0x2000 of any producer | 0x41f513  mov  [ebp-0x244], 0x40000009     ; TPM_RS_PW  (password session handle) |
| tpm_attestation | `0x0041f513` | svc | `0x00425570` (dispatcher wrapper fn) | 0x605d | none within 0x2000 of any producer | 11 / TPM_RS_PW 0x40000009` password session / 0x41f513 |
| tpm_attestation | `0x0041f522` | svc | `0x00425570` (dispatcher wrapper fn) | 0x604e | none within 0x2000 of any producer | 0x41f522  push 0x40000001                  ; TPM_RH_OWNER (authHandle) |
| tpm_attestation | `0x0041f522` | svc | `0x00425570` (dispatcher wrapper fn) | 0x604e | none within 0x2000 of any producer | 10 / TPM_RH_OWNER 0x40000001` passed as authHandle / 0x41f522 |
| tpm_attestation | `0x0041f527` | svc | `0x00425570` (dispatcher wrapper fn) | 0x6049 | none within 0x2000 of any producer | 0x41f527  push esi                         ; ctx |
| tpm_attestation | `0x0041f528` | svc | `0x00425570` (dispatcher wrapper fn) | 0x6048 | none within 0x2000 of any producer | 0x41f528  call 0x433410                    ; EvictControl wrapper |
| tpm_attestation | `0x0041f531` | svc | `0x00425570` (dispatcher wrapper fn) | 0x603f | none within 0x2000 of any producer | 0x41f531  call 0x433460                    ; teardown |
| file_path_blacklist | `0x0041f602` | svc | `0x00425570` (dispatcher wrapper fn) | 0x5f6e | none within 0x2000 of any producer | EasyAntiCheat_Setup.exe.tmp / 0xbc7f0 / 0x4bd3f0 / 0x41f602  mov dword ptr [esp+8], 0x4bd3f0 |
| registry_watchlist | `0x00428b8f` | svc | `0x004267a8` (dispatcher caller (inside wrapper)) | 0x23e7 | none within 0x2000 of any producer | S3 / 0xb0c00 / 0x4b1800 / SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation / 0x428b8f: movups xmm0, xmmwo |
| tpm_attestation | `0x00428bf1` | svc | `0x004267a8` (dispatcher caller (inside wrapper)) | 0x2449 | none within 0x2000 of any producer | SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation / QuoteKeyStatus / REG_DWORD / Written at `0x428bf1` — o |
| tpm_attestation | `0x00428bf8` | svc | `0x004267a8` (dispatcher caller (inside wrapper)) | 0x2450 | none within 0x2000 of any producer | `0x4bd276`  `"QuoteKeyStatus"`  (used as `pValueName` push imm at `0x428bf8`) |
| tpm_attestation | `0x00428c00` | svc | `0x004267a8` (dispatcher caller (inside wrapper)) | 0x2458 | none within 0x2000 of any producer | 23 / RegSetValueExW `QuoteKeyStatus` (REG_DWORD) / 0x428c00 |
| tpm_attestation | `0x00428c0f` | svc | `0x004267a8` (dispatcher caller (inside wrapper)) | 0x2467 | none within 0x2000 of any producer | `0x4bdec2`  `"QuoteKeyStatusCode"`  (push imm at `0x428c0f`) |
| tpm_attestation | `0x00428c17` | svc | `0x004267a8` (dispatcher caller (inside wrapper)) | 0x246f | none within 0x2000 of any producer | SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation / QuoteKeyStatusCode / REG_DWORD / Written at `0x428c17` |
| tpm_attestation | `0x00428c17` | svc | `0x004267a8` (dispatcher caller (inside wrapper)) | 0x246f | none within 0x2000 of any producer | 24 / RegSetValueExW `QuoteKeyStatusCode` (REG_DWORD) / 0x428c17 |
| file_path_blacklist | `0x0042d8c8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x2158 | none within 0x2000 of any producer | DS4Windows.exe / 0x42d8c8 / 0x14042e4c8 |
| process_blacklist | `0x0042d8c8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x2158 | none within 0x2000 of any producer | 1 / DS4Windows.exe / 0x42d8c8 / 0x14042e4c8 / 0x1400d0f6f / lea rax, [rip+0x35d552] |
| file_path_blacklist | `0x0042d8d8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x2168 | none within 0x2000 of any producer | InputMapper.exe / 0x42d8d8 / 0x14042e4d8 |
| process_blacklist | `0x0042d8d8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x2168 | none within 0x2000 of any producer | 2 / InputMapper.exe / 0x42d8d8 / 0x14042e4d8 / 0x1400d0f7f / lea rax, [rip+0x35d552] |
| file_path_blacklist | `0x00431c81` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x6511 | none within 0x2000 of any producer | EasyAntiCheat_EOS.exe / 0xbd0ce / 0x4bdcce / 0x431c81  mov dword ptr [esp+8], 0x4bdcce`  (+ `0x431d17  add eax, 0x4bdcce |
| file_path_blacklist | `0x00431cd0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x6560 | none within 0x2000 of any producer | EasyAntiCheat_EOS.sys / 0xbc620 / 0x4bd220 / 0x431cd0  mov dword ptr [esp+8], 0x4bd220`  (+ `0x431d47  add eax, 0x4bd220 |
| file_path_blacklist | `0x00431d17` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x65a7 | none within 0x2000 of any producer | EasyAntiCheat_EOS.exe / 0xbd0ce / 0x4bdcce / 0x431c81  mov dword ptr [esp+8], 0x4bdcce`  (+ `0x431d17  add eax, 0x4bdcce |
| file_path_blacklist | `0x00431d47` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x65d7 | none within 0x2000 of any producer | EasyAntiCheat_EOS.sys / 0xbc620 / 0x4bd220 / 0x431cd0  mov dword ptr [esp+8], 0x4bd220`  (+ `0x431d47  add eax, 0x4bd220 |
| hardware_fingerprint | `0x00432004` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x6894 | none within 0x2000 of any producer | VA `0x432004`–`0x432031` (file `0x31404`+): |
| hardware_fingerprint | `0x00432009` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x6899 | none within 0x2000 of any producer | 0x432009: call [0x4cc020]            ; GetModuleHandleW |
| hardware_fingerprint | `0x0043200f` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x689f | none within 0x2000 of any producer | 0x43200f: test eax, eax |
| hardware_fingerprint | `0x00432017` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x68a7 | none within 0x2000 of any producer | 0x432017: mov  esi, eax              ; esi = ntdll handle |
| hardware_fingerprint | `0x00432025` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x68b5 | none within 0x2000 of any producer | 0x432025: mov  ebx, [0x4cc028]       ; ebx = GetProcAddress |
| hardware_fingerprint | `0x0043202b` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x68bb | none within 0x2000 of any producer | 0x43202b: push 0x4bbd65              ; "NtQuerySystemInformation" |
| hardware_fingerprint | `0x00432030` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x68c0 | none within 0x2000 of any producer | 0x432030: push esi |
| hardware_fingerprint | `0x00432031` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x68c1 | none within 0x2000 of any producer | VA `0x432004`–`0x432031` (file `0x31404`+): |
| tpm_attestation | `0x00432b60` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x73f0 | none within 0x2000 of any producer | 0x41f48d  call 0x432b60                    ; read stored AIK blob from EAC regkey |
| tpm_attestation | `0x00432b60` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x73f0 | none within 0x2000 of any producer | 0x4250de  call 0x432b60              ; read HKLM\...\Attestation\AttestationKey |
| registry_watchlist | `0x00432bc5` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7455 | none within 0x2000 of any producer | S5 / 0xb0ef2 / 0x4b1af2 / SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` (dup) / 0x432bc5: movups xmm0 |
| tpm_attestation | `0x00432c07` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7497 | none within 0x2000 of any producer | 21 / RegOpenKeyExW `HKLM\...\EasyAntiCheat_EOS\Attestation / 0x4252d6`,`0x432c07 |
| tpm_attestation | `0x00432c69` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x74f9 | none within 0x2000 of any producer | `0x1eac92f3` ("I'EAC" ≈ `1E AC 92 F3`); verified at `0x432c69`: |
| tpm_attestation | `0x00432c69` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x74f9 | none within 0x2000 of any producer | 16 / EAC AttestationKey record magic `0x1eac92f3 / 0x432c69 |
| tpm_attestation | `0x00432c70` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7500 | none within 0x2000 of any producer | 0x432c70  jne  (invalid) |
| tpm_attestation | `0x004331d0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7a60 | none within 0x2000 of any producer | 0x41f4b6  call 0x4331d0                    ; alloc TPM ctx |
| tpm_attestation | `0x004332d0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7b60 | none within 0x2000 of any producer | 0x41f4c8  call 0x4332d0                    ; init |
| tpm_attestation | `0x004332f0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7b80 | none within 0x2000 of any producer | 0x41f4e8  call 0x4332f0                    ; prep handle |
| tpm_attestation | `0x00433370` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c00 | none within 0x2000 of any producer | Wrapper at `0x433370` (`TPM2_EvictControl(ctx, objHandle, authHandle, persistHandle)`): |
| tpm_attestation | `0x00433370` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c00 | none within 0x2000 of any producer | for ins in md.disasm(d[0x433370-ib:0x4333a0-ib], 0x433370): |
| tpm_attestation | `0x00433389` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c19 | none within 0x2000 of any producer | 0x433389  push 0x120          ; TPM_CC_EvictControl (hardcoded immediate) |
| tpm_attestation | `0x00433389` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c19 | none within 0x2000 of any producer | 8 / Only live TPM_CC → `TPM_CC_EvictControl 0x120 / 0x433389 |
| tpm_attestation | `0x0043338e` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c1e | none within 0x2000 of any producer | 0x43338e  push esi            ; ctx |
| tpm_attestation | `0x0043338f` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c1f | none within 0x2000 of any producer | 0x43338f  call 0x433580       ; TPM2_cmd_begin  -> writes 0x8001 / len / 0x120 |
| tpm_attestation | `0x0043338f` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c1f | none within 0x2000 of any producer | 2. `TPM2_cmd_begin (0x433580)` has exactly one static caller: `0x43338f` in |
| tpm_attestation | `0x004333a0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c30 | none within 0x2000 of any producer | for ins in md.disasm(d[0x433370-ib:0x4333a0-ib], 0x433370): |
| tpm_attestation | `0x004333a8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c38 | none within 0x2000 of any producer | 0x4333a8  push edi |
| tpm_attestation | `0x004333a9` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c39 | none within 0x2000 of any producer | 0x4333a9  call TPM2_write_u32_BE   ; authHandle  (will be TPM_RH_OWNER) |
| tpm_attestation | `0x004333bc` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c4c | none within 0x2000 of any producer | 0x4333bc  push ebx |
| tpm_attestation | `0x004333bd` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c4d | none within 0x2000 of any producer | 0x4333bd  call TPM2_write_u32_BE   ; objectHandle (the transient AIK handle) |
| tpm_attestation | `0x004333d0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c60 | none within 0x2000 of any producer | 0x4333d0  push [esp+0xc] |
| tpm_attestation | `0x004333d4` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c64 | none within 0x2000 of any producer | 0x4333d4  call TPM2_write_u32_BE   ; persistentHandle |
| tpm_attestation | `0x004333e3` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c73 | none within 0x2000 of any producer | 0x4333e3  and dword ptr [esi+0x34], 0xfffffff4 |
| tpm_attestation | `0x004333e6` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c76 | none within 0x2000 of any producer | 0x4333e6  or  eax, 8                 ; state flag 8 = "has sessions" |
| tpm_attestation | `0x004333ef` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c7f | none within 0x2000 of any producer | 0x4333ef  pop... |
| tpm_attestation | `0x004333f4` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7c84 | none within 0x2000 of any producer | 0x4333f4  jmp 0x433740               ; append password-auth session + submit |
| tpm_attestation | `0x00433410` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7ca0 | none within 0x2000 of any producer | Called from `0x43342c` inside the `0x433410` “provision-persistent-AIK” |
| tpm_attestation | `0x00433410` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7ca0 | none within 0x2000 of any producer | via `[ctx+0x10]` indirect calls originating in `0x433410` (EvictControl |
| tpm_attestation | `0x0043342c` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7cbc | none within 0x2000 of any producer | Called from `0x43342c` inside the `0x433410` “provision-persistent-AIK” |
| tpm_attestation | `0x00433460` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7cf0 | none within 0x2000 of any producer | 0x41f531  call 0x433460                    ; teardown |
| tpm_attestation | `0x00433580` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7e10 | none within 0x2000 of any producer | 0x433580 / TPM2_cmd_begin(ctx, cc)` — writes tag `0x8001` (TPM_ST_NO_SESSIONS) + CC (bswap) at `[buf+6]`, sets state. Si |
| tpm_attestation | `0x00433580` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7e10 | none within 0x2000 of any producer | 0x43338f  call 0x433580       ; TPM2_cmd_begin  -> writes 0x8001 / len / 0x120 |
| tpm_attestation | `0x00433580` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7e10 | none within 0x2000 of any producer | 2. `TPM2_cmd_begin (0x433580)` has exactly one static caller: `0x43338f` in |
| tpm_attestation | `0x004335b1` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7e41 | none within 0x2000 of any producer | 6 / TPM_ST_NO_SESSIONS = 0x8001` tag write / 0x4335b1 |
| tpm_attestation | `0x00433740` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7fd0 | none within 0x2000 of any producer | 0x4333f4  jmp 0x433740               ; append password-auth session + submit |
| tpm_attestation | `0x00433870` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8100 | none within 0x2000 of any producer | 0x433870 / TPM2_write_u16_BE` (`rol ax,8`). |
| tpm_attestation | `0x004338d0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8160 | none within 0x2000 of any producer | 0x4338d0 / TPM2_read_u32_BE` — mirror helper, 4 callers. |
| tpm_attestation | `0x00433950` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x81e0 | none within 0x2000 of any producer | 0x433950 / TPM2_write_u32_BE(val, buf, buflen, &off)` — `bswap` then store, bump offset. 5 callers. |
| tpm_attestation | `0x004339b0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8240 | none within 0x2000 of any producer | 0x4339b0 / TPM2_read_bytes` — 5 callers. |
| tpm_attestation | `0x00433a30` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x82c0 | none within 0x2000 of any producer | 0x433be1  mov [edi+0xc], 0x433a30          ; vtbl: ? |
| tpm_attestation | `0x00433a90` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8320 | none within 0x2000 of any producer | 0x433be8  mov [edi+0x10], 0x433a90         ; vtbl: submit_command |
| tpm_attestation | `0x00433a90` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8320 | none within 0x2000 of any producer | vtable submit wrapper at `0x433a90`. The vtable is published only through |
| tpm_attestation | `0x00433ae8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8378 | none within 0x2000 of any producer | 0x433ae8  push 0xc8     ; Priority = 200  = TBS_COMMAND_PRIORITY_HIGH |
| tpm_attestation | `0x00433ae8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8378 | none within 0x2000 of any producer | 5 / Tbsip_Submit_Command` Priority=HIGH(0xc8) Locality=0 / 0x433ae8`,`0x433af2 |
| tpm_attestation | `0x00433aed` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x837d | none within 0x2000 of any producer | 0x433aed  push 0        ; Locality = 0    = TBS_COMMAND_LOCALITY_ZERO |
| tpm_attestation | `0x00433aef` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x837f | none within 0x2000 of any producer | 0x433aef  push [esi+0x48]  ; hContext |
| tpm_attestation | `0x00433af2` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8382 | none within 0x2000 of any producer | Argument constants for `Tbsip_Submit_Command` (at `0x433af2`): |
| tpm_attestation | `0x00433af2` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8382 | none within 0x2000 of any producer | 3. `Tbsip_Submit_Command (0x433af2)` has one static caller — the generic |
| tpm_attestation | `0x00433af2` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8382 | none within 0x2000 of any producer | 5 / Tbsip_Submit_Command` Priority=HIGH(0xc8) Locality=0 / 0x433ae8`,`0x433af2 |
| tpm_attestation | `0x00433b30` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x83c0 | none within 0x2000 of any producer | 0x433bef  mov [edi+0x14], 0x433b30         ; vtbl: context_close |
| tpm_attestation | `0x00433b80` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8410 | none within 0x2000 of any producer | 0x433bf6  mov [edi+0x18], 0x433b80         ; vtbl: cancel_commands |
| tpm_attestation | `0x00433ba0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8430 | none within 0x2000 of any producer | 0x433bfd  mov [edi+0x1c], 0x433ba0         ; vtbl: stub (ret 0xa0002) |
| tpm_attestation | `0x00433bb0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8440 | none within 0x2000 of any producer | ## 2. TBS low-level provider (vtable factory at 0x433bb0) |
| tpm_attestation | `0x00433bb0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8440 | none within 0x2000 of any producer | the factory at `0x433bb0`; the code that *uses* the ctx structure does so |
| tpm_attestation | `0x00433bcd` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x845d | none within 0x2000 of any producer | 0x433bcd  mov [edi+4],  0xfbf2afa3         ; magic cookie word A |
| tpm_attestation | `0x00433bd4` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8464 | none within 0x2000 of any producer | 0x433bd4  mov [edi],    0x761e188a         ; magic cookie word B |
| tpm_attestation | `0x00433bda` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x846a | none within 0x2000 of any producer | 0x433bda  mov [edi+8],  2                  ; provider type (TPM 2.0) |
| tpm_attestation | `0x00433be1` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8471 | none within 0x2000 of any producer | 0x433be1  mov [edi+0xc], 0x433a30          ; vtbl: ? |
| tpm_attestation | `0x00433be8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8478 | none within 0x2000 of any producer | 0x433be8  mov [edi+0x10], 0x433a90         ; vtbl: submit_command |
| tpm_attestation | `0x00433bef` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x847f | none within 0x2000 of any producer | 0x433bef  mov [edi+0x14], 0x433b30         ; vtbl: context_close |
| tpm_attestation | `0x00433bf6` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8486 | none within 0x2000 of any producer | 0x433bf6  mov [edi+0x18], 0x433b80         ; vtbl: cancel_commands |
| tpm_attestation | `0x00433bfd` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x848d | none within 0x2000 of any producer | 0x433bfd  mov [edi+0x1c], 0x433ba0         ; vtbl: stub (ret 0xa0002) |
| tpm_attestation | `0x00433c04` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8494 | none within 0x2000 of any producer | 0x433c04  mov [edi+0x20], 0x433ba0         ; vtbl: stub |
| tpm_attestation | `0x00433c0b` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x849b | none within 0x2000 of any producer | 0x433c0b  mov [edi+0x28], 0x433ba0         ; vtbl: stub |
| tpm_attestation | `0x00433c26` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84b6 | none within 0x2000 of any producer | 0x433c26  mov dword ptr [esp+0x14], 4      ; includeTpm20=1 (bit 2) |
| tpm_attestation | `0x00433c2e` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84be | none within 0x2000 of any producer | 0x433c2e  mov dword ptr [esp+0x10], 2      ; TBS_CONTEXT_PARAMS version = 2 |
| tpm_attestation | `0x00433c3f` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84cf | none within 0x2000 of any producer | 0x433c3f  call Tbsi_Context_Create(&params, &hCtx) |
| tpm_attestation | `0x00433c3f` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84cf | none within 0x2000 of any producer | 3 / Tbsi_Context_Create(ver=2,flags=4)` → TPM 2.0 / 0x433c3f |
| tpm_attestation | `0x00433c52` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84e2 | none within 0x2000 of any producer | 0x433c52  call Tbsi_GetDeviceInfo(0x10, &devInfo) |
| tpm_attestation | `0x00433c52` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84e2 | none within 0x2000 of any producer | 4 / Tbsi_GetDeviceInfo` + TPM-2.0 gate / 0x433c52`,`0x433c5b |
| tpm_attestation | `0x00433c5b` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84eb | none within 0x2000 of any producer | 0x433c5b  cmp dword ptr [esp+4], 2         ; require TPM 2.0 |
| tpm_attestation | `0x00433c5b` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84eb | none within 0x2000 of any producer | 4 / Tbsi_GetDeviceInfo` + TPM-2.0 gate / 0x433c52`,`0x433c5b |
| tpm_attestation | `0x00433c62` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84f2 | none within 0x2000 of any producer | 0x433c62  push 0x1000                      ; alloc 4KiB command/response buf |
| tpm_attestation | `0x00433c67` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84f7 | none within 0x2000 of any producer | 0x433c67  call 0x49b3e0                    ; malloc |
| tpm_attestation | `0x00433cc0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8550 | none within 0x2000 of any producer | 0x433cc0 / TPM2_finalize_header` — fixes up tag (`0x8002` / TPM_ST_SESSIONS), command size at `[buf+2]` (bswap), and PCR |
| tpm_attestation | `0x00433cc0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8550 | none within 0x2000 of any producer | by hand. The `0x433cc0` SIMD-accumulator loop IS wired to a PCR-select |
| tpm_attestation | `0x00433d27` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x85b7 | none within 0x2000 of any producer | 7 / Final tag flip to `TPM_ST_SESSIONS = 0x8002 / 0x433d27 |
| tpm_attestation | `0x004341a0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8a30 | none within 0x2000 of any producer | 0x4341a0 / TPM2_parse_response` — enforces `[buf+0x16] == 0x8002`, walks sessions list. |
| tpm_attestation | `0x00434310` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8ba0 | none within 0x2000 of any producer | 0x434310 / TPM2_write_handle_triplet` — writes TPML_HA / handle list. |
| tpm_attestation | `0x00434380` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8c10 | none within 0x2000 of any producer | 0x434380 / TPM2_append_auth_area` — writes TPMS_AUTH_COMMAND (session handle + nonce + attrs + hmac). |
| window_mutex_blacklist | `0x0043eab3` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x13343 | none within 0x2000 of any producer | 140060246  mov   rax, qword ptr [rip + 0x43eab3]   ; __security_cookie |
| module_sig_verify | `0x00441be9` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x16479 | none within 0x2000 of any producer | - `"sha256//"` appears at 3 offsets (`file 0x441be9`, `0x441bf8`, `0x444e3b`), but all |
| module_sig_verify | `0x00441bf8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x16488 | none within 0x2000 of any producer | - `"sha256//"` appears at 3 offsets (`file 0x441be9`, `0x441bf8`, `0x444e3b`), but all |
| module_sig_verify | `0x00444e3b` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x196cb | none within 0x2000 of any producer | - `"sha256//"` appears at 3 offsets (`file 0x441be9`, `0x441bf8`, `0x444e3b`), but all |
| file_path_blacklist | `0x00447f18` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x1c7a8 | none within 0x2000 of any producer | XInput1_4.dll / 0x447f18 / 0x140448b18 / LEA `rcx` at `0x140216400`, then `LoadLibraryExW` thunk — **SDL XInput load fal |
| file_path_blacklist | `0x00447f38` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x1c7c8 | none within 0x2000 of any producer | bin\XInput1_3.dll / 0x447f38 / 0x140448b38 / same chain |
| file_path_blacklist | `0x00447fb8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x1c848 | none within 0x2000 of any producer | XInput9_1_0.dll / 0x447fb8 / 0x140448bb8 / same chain |
| registry_watchlist | `0x004498b0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x1e140 | none within 0x2000 of any producer | L2 / 0x4498b0 / 0x14044a4b0 / System\CurrentControlSet\Control\MediaCategories\{%02X%02X%02X%02X-%02X%02X-%02X%02X-%02X% |
| hardware_fingerprint | `0x00450663` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x24ef3 | none within 0x2000 of any producer | 0x14001abdf: call [rip+0x450663]           ; RegOpenKeyExW |
| module_sig_verify | `0x004695bb` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x3de4b | none within 0x2000 of any producer | 0x1400455a6   mov   rcx, qword [rip+0x4695bb] ; global logger obj |
| module_sig_verify | `0x00469db8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x3e648 | none within 0x2000 of any producer | import directory at RVA `0x469db8`). |
| hardware_fingerprint | `0x0046a159` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x3e9e9 | none within 0x2000 of any producer | Additional sites at `0x46a159, 0x46a194, 0x46a200, 0x46a23c, 0x46a267`. |
| hardware_fingerprint | `0x0046a194` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x3ea24 | none within 0x2000 of any producer | Additional sites at `0x46a159, 0x46a194, 0x46a200, 0x46a23c, 0x46a267`. |
| hardware_fingerprint | `0x0046a200` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x3ea90 | none within 0x2000 of any producer | Additional sites at `0x46a159, 0x46a194, 0x46a200, 0x46a23c, 0x46a267`. |
| hardware_fingerprint | `0x0046a23c` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x3eacc | none within 0x2000 of any producer | Additional sites at `0x46a159, 0x46a194, 0x46a200, 0x46a23c, 0x46a267`. |
| hardware_fingerprint | `0x0046a267` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x3eaf7 | none within 0x2000 of any producer | Additional sites at `0x46a159, 0x46a194, 0x46a200, 0x46a23c, 0x46a267`. |
| module_sig_verify | `0x0046bcd6` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x40566 | none within 0x2000 of any producer | file 0x46bcd6  "CertCreateCertificateChainEngine"  (IAT name hint) |
| module_sig_verify | `0x0046bcd6` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x40566 | none within 0x2000 of any producer | Windows chain: WinVerifyTrust + CertGetCertificateChain + WTHelper* / file 0x414170, 0x46bcd6 / IAT hint names and in-co |
| tpm_attestation | `0x0049b3e0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x6fc70 | none within 0x2000 of any producer | 0x433c67  call 0x49b3e0                    ; malloc |
| module_sig_verify | `0x0049c400` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x70c90 | none within 0x2000 of any producer | .data / 0x49d000 / 0x11bd8 / 0x49c400 / 0x9c00 |
| module_sig_verify | `0x0049d000` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x71890 | none within 0x2000 of any producer | .data / 0x49d000 / 0x11bd8 / 0x49c400 / 0x9c00 |
| module_sig_verify | `0x004a6000` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x7a890 | none within 0x2000 of any producer | .pdata / 0x4af000 / 0x26124 / 0x4a6000 / 0x26200 |
| module_sig_verify | `0x004af000` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x83890 | none within 0x2000 of any producer | .pdata / 0x4af000 / 0x26124 / 0x4a6000 / 0x26200 |
| tpm_attestation | `0x004afdf0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84680 | none within 0x2000 of any producer | Thunks at `0x4afdf0..0x4afe56` (all `jmp dword ptr [imm32]`): |
| tpm_attestation | `0x004afdf0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84680 | none within 0x2000 of any producer | for ins in md.disasm(d[0x4afdf0-ib:0x4afe5c-ib], 0x4afdf0): |
| tpm_attestation | `0x004afdf0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84680 | none within 0x2000 of any producer | 2 / ncrypt.dll` imports (4) / thunks `0x4afdf0..02 |
| tpm_attestation | `0x004afdf6` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84686 | none within 0x2000 of any producer | 0x4afdf6 / 0x4cc240 / ncrypt!NCryptImportKey |
| tpm_attestation | `0x004afdfc` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x8468c | none within 0x2000 of any producer | 0x4afdfc / 0x4cc23c / ncrypt!NCryptFreeObject |
| tpm_attestation | `0x004afe02` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84692 | none within 0x2000 of any producer | 0x4afe02 / 0x4cc238 / ncrypt!NCryptExportKey |
| tpm_attestation | `0x004afe3e` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x846ce | none within 0x2000 of any producer | 0x4afe3e / 0x4cc31c / tbs!Tbsip_Submit_Command |
| tpm_attestation | `0x004afe3e` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x846ce | none within 0x2000 of any producer | 1 / tbs.dll` imports (5) / thunks `0x4afe3e..56 |
| tpm_attestation | `0x004afe44` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x846d4 | none within 0x2000 of any producer | 0x4afe44 / 0x4cc318 / tbs!Tbsip_Context_Close |
| tpm_attestation | `0x004afe4a` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x846da | none within 0x2000 of any producer | 0x4afe4a / 0x4cc314 / tbs!Tbsip_Cancel_Commands |
| tpm_attestation | `0x004afe50` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x846e0 | none within 0x2000 of any producer | 0x4afe50 / 0x4cc30c / tbs!Tbsi_Context_Create |
| tpm_attestation | `0x004afe56` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x846e6 | none within 0x2000 of any producer | Thunks at `0x4afdf0..0x4afe56` (all `jmp dword ptr [imm32]`): |
| tpm_attestation | `0x004afe5c` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x846ec | none within 0x2000 of any producer | for ins in md.disasm(d[0x4afdf0-ib:0x4afe5c-ib], 0x4afdf0): |
| file_path_blacklist | `0x004b0694` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x84f24 | none within 0x2000 of any producer | - `\Device\` @ `0x4b0694` — present in .rdata, no imm32 xref. |
| registry_watchlist | `0x004b0994` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x85224 | none within 0x2000 of any producer | S1 / 0xafd94 / 0x4b0994 / SOFTWARE\Microsoft\Windows NT\CurrentVersion / 0x4127d7: movups xmm0, xmmword ptr [0x4b0994] |
| registry_watchlist | `0x004b1608` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x85e98 | none within 0x2000 of any producer | S2 / 0xb0a08 / 0x4b1608 / SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys / 0x41f421: movups xmm0, xmmword ptr [ |
| tpm_attestation | `0x004b1608` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x85e98 | none within 0x2000 of any producer | `0x4b1608`  `"SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys"` |
| tpm_attestation | `0x004b1678` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x85f08 | none within 0x2000 of any producer | `0x4b1678`  `"EacQuoteKey"` |
| tpm_attestation | `0x004b1678` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x85f08 | none within 0x2000 of any producer | 20 / Value name `EacQuoteKey / 0x4b1678 |
| hardware_fingerprint | `0x004b17a2` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86032 | none within 0x2000 of any producer | - `0x4b17a2` "Tbsi_…" |
| tpm_attestation | `0x004b17b6` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86046 | none within 0x2000 of any producer | 0x42406f  mov [ebp-0x34..],  wide"TpmCoreProvisioning.dll"   ; literal at 0x4b17b6 |
| tpm_attestation | `0x004b17b6` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86046 | none within 0x2000 of any producer | `0x4b17b6`  `"TpmCoreProvisioning.dll"` (WIDE, LoadLibraryW target) |
| tpm_attestation | `0x004b17e6` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86076 | none within 0x2000 of any producer | 0x424096  mov [ebp-0x4b..], ascii"TpmRetrieveEkCertificate"  ; literal at 0x4b17e6 |
| tpm_attestation | `0x004b17e6` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86076 | none within 0x2000 of any producer | `0x4b17e6`  `"TpmRetrieveEkCertificate"` (ASCII, GetProcAddress target) |
| registry_watchlist | `0x004b1800` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86090 | none within 0x2000 of any producer | S3 / 0xb0c00 / 0x4b1800 / SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation / 0x428b8f: movups xmm0, xmmwo |
| tpm_attestation | `0x004b1800` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86090 | none within 0x2000 of any producer | `0x4b1800`  `"SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation"` |
| tpm_attestation | `0x004b1844` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x860d4 | none within 0x2000 of any producer | `0x4b1844`  `"SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation"` |
| registry_watchlist | `0x004b1880` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86110 | none within 0x2000 of any producer | S4 / 0xb0c80 / 0x4b1880 / SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys` (dup) / 0x425292: movups xmm0, xmmwor |
| tpm_attestation | `0x004b1908` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86198 | none within 0x2000 of any producer | `0x4b1908`  `"LastBuildId"` |
| registry_watchlist | `0x004b1af2` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86382 | none within 0x2000 of any producer | S5 / 0xb0ef2 / 0x4b1af2 / SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation` (dup) / 0x432bc5: movups xmm0 |
| tpm_attestation | `0x004b1b72` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x86402 | none within 0x2000 of any producer | `0x4b1b72`  `"AttestationKey"` |
| tpm_attestation | `0x004b4d60` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x895f0 | none within 0x2000 of any producer | library table) sits in `.rdata` at `0x4b4d60`; no code path reaches any entry |
| tpm_attestation | `0x004b4d60` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x895f0 | none within 0x2000 of any producer | 115 entries, 12 bytes each, at `0x4b4d60..0x4b52c4` (sentinel = `(0,-1,-1)`). |
| tpm_attestation | `0x004b4d60` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x895f0 | none within 0x2000 of any producer | Hits are present only as entries inside the `0x4b4d60` lookup table and as |
| tpm_attestation | `0x004b4d60` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x895f0 | none within 0x2000 of any producer | # 3. TPM_CC lookup table at 0x4b4d60 |
| tpm_attestation | `0x004b4d60` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x895f0 | none within 0x2000 of any producer | 9 / 115-entry TPM_CC → nhandles table / 0x4b4d60..0x4b52c4 |
| tpm_attestation | `0x004b52c4` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x89b54 | none within 0x2000 of any producer | 115 entries, 12 bytes each, at `0x4b4d60..0x4b52c4` (sentinel = `(0,-1,-1)`). |
| tpm_attestation | `0x004b52c4` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x89b54 | none within 0x2000 of any producer | 9 / 115-entry TPM_CC → nhandles table / 0x4b4d60..0x4b52c4 |
| hardware_fingerprint | `0x004bbd65` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x905f5 | none within 0x2000 of any producer | 0x43202b: push 0x4bbd65              ; "NtQuerySystemInformation" |
| file_path_blacklist | `0x004bc83d` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x910cd | none within 0x2000 of any producer | `0xbbc3d` (VA `0x4bc83d`) — and it is part of the service's own |
| file_path_blacklist | `0x004bd220` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x91ab0 | none within 0x2000 of any producer | EasyAntiCheat_EOS.sys / 0xbc620 / 0x4bd220 / 0x431cd0  mov dword ptr [esp+8], 0x4bd220`  (+ `0x431d47  add eax, 0x4bd220 |
| tpm_attestation | `0x004bd276` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x91b06 | none within 0x2000 of any producer | `0x4bd276`  `"QuoteKeyStatus"`  (used as `pValueName` push imm at `0x428bf8`) |
| tpm_attestation | `0x004bd3aa` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x91c3a | none within 0x2000 of any producer | 0x42510d  push 0x4bd3aa  ("Microsoft Platform Crypto Provider", WIDE) |
| file_path_blacklist | `0x004bd3f0` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x91c80 | none within 0x2000 of any producer | EasyAntiCheat_Setup.exe.tmp / 0xbc7f0 / 0x4bd3f0 / 0x41f602  mov dword ptr [esp+8], 0x4bd3f0 |
| hardware_fingerprint | `0x004bd528` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x91db8 | none within 0x2000 of any producer | 0x432004: push 0x4bd528              ; L"ntdll.dll" |
| file_path_blacklist | `0x004bdbfc` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x9248c | none within 0x2000 of any producer | - `service.log` @ `0x4bdbfc` — 4-byte pointer found in `.data` at |
| file_path_blacklist | `0x004bdcce` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x9255e | none within 0x2000 of any producer | EasyAntiCheat_EOS.exe / 0xbd0ce / 0x4bdcce / 0x431c81  mov dword ptr [esp+8], 0x4bdcce`  (+ `0x431d17  add eax, 0x4bdcce |
| tpm_attestation | `0x004bdec2` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x92752 | none within 0x2000 of any producer | `0x4bdec2`  `"QuoteKeyStatusCode"`  (push imm at `0x428c0f`) |
| tpm_attestation | `0x004be094` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x92924 | none within 0x2000 of any producer | 0x42516e  push 0x4be094  ("PcpTpmPersistentKeyBlob", WIDE) |
| tpm_attestation | `0x004be0c4` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x92954 | none within 0x2000 of any producer | 0x4251aa  push 0x4be0c4  ("OpaqueKeyBlob", WIDE) |
| registry_watchlist | `0x004be13a` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x929ca | none within 0x2000 of any producer | S6 / 0xbd53a / 0x4be13a / Software\EasyAntiCheat_EOS / 0x407aea: push 0x4be13a`, `0x42c766: mov dword ptr [esp+4], 0x4be |
| tpm_attestation | `0x004cb9d8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0268 | none within 0x2000 of any producer | 0x424043  call GetCurrentThreadId? / Tbsi_GetDeviceInfo helper @ [0x4cb9d8] |
| hardware_fingerprint | `0x004cc020` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa08b0 | none within 0x2000 of any producer | 0x432009: call [0x4cc020]            ; GetModuleHandleW |
| hardware_fingerprint | `0x004cc028` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa08b8 | none within 0x2000 of any producer | 0x432025: mov  ebx, [0x4cc028]       ; ebx = GetProcAddress |
| tpm_attestation | `0x004cc028` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa08b8 | none within 0x2000 of any producer | 0x4240ad  call GetProcAddress @ [0x4cc028] |
| tpm_attestation | `0x004cc0b8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0948 | none within 0x2000 of any producer | 0x42408a  call LoadLibraryW  @ [0x4cc0b8] |
| registry_watchlist | `0x004cc1f8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0a88 | none within 0x2000 of any producer | RegCloseKey / 0x4cc1f8 |
| tpm_attestation | `0x004cc1f8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0a88 | none within 0x2000 of any producer | 0x41f47f  call RegCloseKey @ [0x4cc1f8] |
| registry_watchlist | `0x004cc1fc` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0a8c | none within 0x2000 of any producer | RegCreateKeyExW / 0x4cc1fc |
| registry_watchlist | `0x004cc200` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0a90 | none within 0x2000 of any producer | RegDeleteKeyW / 0x4cc200 |
| registry_watchlist | `0x004cc204` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0a94 | none within 0x2000 of any producer | RegDeleteValueW / 0x4cc204 |
| tpm_attestation | `0x004cc204` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0a94 | none within 0x2000 of any producer | 0x41f476  call RegQueryValueExW @ [0x4cc204] ; value name "EacQuoteKey" |
| registry_watchlist | `0x004cc208` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0a98 | none within 0x2000 of any producer | RegGetValueW / 0x4cc208 |
| registry_watchlist | `0x004cc20c` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0a9c | none within 0x2000 of any producer | RegOpenKeyExW / 0x4cc20c |
| tpm_attestation | `0x004cc20c` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0a9c | none within 0x2000 of any producer | 0x41f465  call RegOpenKeyExW @ [0x4cc20c]  ; HKLM\SYSTEM\...\Tpm\PlatformQuoteKeys |
| tpm_attestation | `0x004cc20c` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0a9c | none within 0x2000 of any producer | 0x4252d6  call RegOpenKeyExW @ [0x4cc20c]   ; HKLM\...\EasyAntiCheat_EOS\Attestation |
| registry_watchlist | `0x004cc210` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0aa0 | none within 0x2000 of any producer | RegQueryValueExW / 0x4cc210 |
| registry_watchlist | `0x004cc214` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0aa4 | none within 0x2000 of any producer | RegSetValueExW / 0x4cc214 |
| tpm_attestation | `0x004cc214` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0aa4 | none within 0x2000 of any producer | 0x425300  call RegSetValueExW @ [0x4cc214]  ; name=AttestationKey  type=3 (REG_BINARY) |
| tpm_attestation | `0x004cc238` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0ac8 | none within 0x2000 of any producer | 0x4afe02 / 0x4cc238 / ncrypt!NCryptExportKey |
| tpm_attestation | `0x004cc23c` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0acc | none within 0x2000 of any producer | 0x4afdfc / 0x4cc23c / ncrypt!NCryptFreeObject |
| tpm_attestation | `0x004cc240` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0ad0 | none within 0x2000 of any producer | 0x4afdf6 / 0x4cc240 / ncrypt!NCryptImportKey |
| tpm_attestation | `0x004cc244` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0ad4 | none within 0x2000 of any producer | 0x4afdf0 / 0x4cc244 / ncrypt!NCryptOpenStorageProvider |
| tpm_attestation | `0x004cc30c` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0b9c | none within 0x2000 of any producer | 0x4afe50 / 0x4cc30c / tbs!Tbsi_Context_Create |
| hardware_fingerprint | `0x004cc310` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0ba0 | none within 0x2000 of any producer | - IAT `0x4cc310` = **tbs.dll!Tbsi_GetDeviceInfo** |
| tpm_attestation | `0x004cc310` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0ba0 | none within 0x2000 of any producer | 0x4afe56 / 0x4cc310 / tbs!Tbsi_GetDeviceInfo |
| tpm_attestation | `0x004cc314` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0ba4 | none within 0x2000 of any producer | 0x4afe4a / 0x4cc314 / tbs!Tbsip_Cancel_Commands |
| tpm_attestation | `0x004cc318` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0ba8 | none within 0x2000 of any producer | 0x4afe44 / 0x4cc318 / tbs!Tbsip_Context_Close |
| tpm_attestation | `0x004cc31c` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa0bac | none within 0x2000 of any producer | 0x4afe3e / 0x4cc31c / tbs!Tbsip_Submit_Command |
| tpm_attestation | `0x004cd1e4` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa1a74 | none within 0x2000 of any producer | `0x4cd1e4..0x4cd496`. |
| hardware_fingerprint | `0x004cd43c` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa1ccc | none within 0x2000 of any producer | - `0x4cd43c` / `0x4cd452` "Tbsi_…" |
| hardware_fingerprint | `0x004cd452` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa1ce2 | none within 0x2000 of any producer | - `0x4cd43c` / `0x4cd452` "Tbsi_…" |
| tpm_attestation | `0x004cd496` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa1d26 | none within 0x2000 of any producer | `0x4cd1e4..0x4cd496`. |
| hardware_fingerprint | `0x004cd50a` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa1d9a | none within 0x2000 of any producer | - `0x4cd50a` "tbs.dll" |
| file_path_blacklist | `0x004d21b8` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xa6a48 | none within 0x2000 of any producer | file offset `0xd07b8` (VA `0x4d21b8`); referenced indirectly via |
| module_sig_verify | `0x004f5e7f` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xca70f | none within 0x2000 of any producer | - The 1,140-byte base.cer DER itself (middle-32-byte probe and 16-byte probes) — **0 hits** apart from a single 16-byte  |
| registry_watchlist | `0x180000000` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x17fbd4890 | none within 0x2000 of any producer | `0x180000000`; svc / svc_inst `0x400000` (32-bit I386). |
| registry_watchlist | `0x004127d7` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xc69 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | S1 / 0xafd94 / 0x4b0994 / SOFTWARE\Microsoft\Windows NT\CurrentVersion / 0x4127d7: movups xmm0, xmmword ptr [0x4b0994] |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413779 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413701 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413636 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413664 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413765 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413497 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x004136b1 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x0041359d / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x0041356b / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413718 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x004137b7 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x004134e6 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x0041364d / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413798 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x0041360e / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x0041369a / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x004136c8 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413751 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x004135da / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x0041372f / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x004136ea / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413523 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x004137cb / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413683 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413440` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | ### producer `0x00413440` → events: `AbnormalShutdown`, `BadOSVersion`, `Bugcheck`, `BugcheckDetailed`, `ChunkFailure`,  |
| trigger_to_event_xref | `0x00413497` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x57 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413497 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x004134e6` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xa6 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x004134e6 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x00413523` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xe3 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x00413523 / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x0041356b` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x12b | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x0041356b / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x0041359d` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x15d | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x0041359d / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x004135da` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x19a | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x004135da / movups xmm0, [imm32] / .text / 0x00413440 |
| trigger_to_event_xref | `0x0041360e` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x1ce | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x0041360e / movups xmm0, [imm32] / .text / 0x00413440 |
| module_sig_verify | `0x00413fbc` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xb7c | unresolved (hashed-id -> event mapping lives in IOCTL recv) | - The CDN URL templates are in `.rdata` at `file 0x413fbc..` and `file 0x41401f..`: |
| module_sig_verify | `0x0041401f` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xbdf | unresolved (hashed-id -> event mapping lives in IOCTL recv) | - The CDN URL templates are in `.rdata` at `file 0x413fbc..` and `file 0x41401f..`: |
| module_sig_verify | `0x00414144` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xd04 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | file 0x414144  "CertFreeCertificateContext" |
| module_sig_verify | `0x00414170` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xd30 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | file 0x414170  "WinVerifyTrust" |
| module_sig_verify | `0x00414170` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0xd30 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | Windows chain: WinVerifyTrust + CertGetCertificateChain + WTHelper* / file 0x414170, 0x46bcd6 / IAT hint names and in-co |
| module_sig_verify | `0x0041460d` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x11cd | unresolved (hashed-id -> event mapping lives in IOCTL recv) | file 0x41460d  "WTHelperGetProvCertFromChain" |
| module_sig_verify | `0x004149eb` | svc | `0x00413440` (dispatcher fn (per-event movups emitter)) | 0x15ab | unresolved (hashed-id -> event mapping lives in IOCTL recv) | file 0x4149eb  "CryptMsgClose" |
| tpm_attestation | `0x00424040` | svc | `0x00425570` (dispatcher wrapper fn) | 0x1530 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | ## 6. Dynamic TpmCoreProvisioning.dll resolution (0x424040) |
| tpm_attestation | `0x00424043` | svc | `0x00425570` (dispatcher wrapper fn) | 0x152d | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x424043  call GetCurrentThreadId? / Tbsi_GetDeviceInfo helper @ [0x4cb9d8] |
| tpm_attestation | `0x00424054` | svc | `0x00425570` (dispatcher wrapper fn) | 0x151c | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x424054  push 0x10 ; buf size |
| tpm_attestation | `0x00424056` | svc | `0x00425570` (dispatcher wrapper fn) | 0x151a | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x424056  call ecx                    ; Tbsi_GetDeviceInfo via earlier trampoline |
| tpm_attestation | `0x00424062` | svc | `0x00425570` (dispatcher wrapper fn) | 0x150e | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x424062  cmp [ebp-0x60], 2           ; require TPM 2.0 generation |
| tpm_attestation | `0x0042406f` | svc | `0x00425570` (dispatcher wrapper fn) | 0x1501 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x42406f  mov [ebp-0x34..],  wide"TpmCoreProvisioning.dll"   ; literal at 0x4b17b6 |
| tpm_attestation | `0x0042408a` | svc | `0x00425570` (dispatcher wrapper fn) | 0x14e6 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x42408a  call LoadLibraryW  @ [0x4cc0b8] |
| tpm_attestation | `0x0042408a` | svc | `0x00425570` (dispatcher wrapper fn) | 0x14e6 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 17 / LoadLibraryW("TpmCoreProvisioning.dll") / 0x42408a |
| tpm_attestation | `0x00424096` | svc | `0x00425570` (dispatcher wrapper fn) | 0x14da | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x424096  mov [ebp-0x4b..], ascii"TpmRetrieveEkCertificate"  ; literal at 0x4b17e6 |
| tpm_attestation | `0x004240ad` | svc | `0x00425570` (dispatcher wrapper fn) | 0x14c3 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x4240ad  call GetProcAddress @ [0x4cc028] |
| tpm_attestation | `0x004240ad` | svc | `0x00425570` (dispatcher wrapper fn) | 0x14c3 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 18 / GetProcAddress("TpmRetrieveEkCertificate") / 0x4240ad |
| tpm_attestation | `0x004240d1` | svc | `0x00425570` (dispatcher wrapper fn) | 0x149f | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x4240d1  call eax                    ; -> TpmRetrieveEkCertificate(…) |
| tpm_attestation | `0x004250a0` | svc | `0x00425570` (dispatcher wrapper fn) | 0x4d0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | ## 5. NCrypt flow (0x4250a0) — AIK storage import/export |
| tpm_attestation | `0x004250de` | svc | `0x00425570` (dispatcher wrapper fn) | 0x492 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x4250de  call 0x432b60              ; read HKLM\...\Attestation\AttestationKey |
| tpm_attestation | `0x004250e8` | svc | `0x00425570` (dispatcher wrapper fn) | 0x488 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x4250e8  je  (no blob yet) -> status 2 |
| tpm_attestation | `0x00425108` | svc | `0x00425570` (dispatcher wrapper fn) | 0x468 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x425108  lea ebx,  [ebp-0x4c]        ; &hProv |
| tpm_attestation | `0x0042510d` | svc | `0x00425570` (dispatcher wrapper fn) | 0x463 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x42510d  push 0 |
| tpm_attestation | `0x00425113` | svc | `0x00425570` (dispatcher wrapper fn) | 0x45d | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x425113  call NCryptOpenStorageProvider |
| tpm_attestation | `0x00425113` | svc | `0x00425570` (dispatcher wrapper fn) | 0x45d | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 12 / NCryptOpenStorageProvider("Microsoft Platform Crypto Provider") / 0x425113 |
| tpm_attestation | `0x0042513c` | svc | `0x00425570` (dispatcher wrapper fn) | 0x434 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x42513c  mov [ebp-0xbc], 0x4d54504b   ; magic "KPTM" (EAC-specific marker) |
| tpm_attestation | `0x0042513c` | svc | `0x00425570` (dispatcher wrapper fn) | 0x434 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 15 / EAC PCP marker magic `0x4d54504b` ("KPTM") / 0x42513c |
| tpm_attestation | `0x00425146` | svc | `0x00425570` (dispatcher wrapper fn) | 0x42a | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x425146  mov [ebp-0xb4], esi          ; esi = size of registry blob |
| tpm_attestation | `0x0042514c` | svc | `0x00425570` (dispatcher wrapper fn) | 0x424 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x42514c  mov [ebp-0xb8], 0xc          ; header/record size = 12 |
| tpm_attestation | `0x00425166` | svc | `0x00425570` (dispatcher wrapper fn) | 0x40a | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x425166  push 0 |
| tpm_attestation | `0x00425168` | svc | `0x00425570` (dispatcher wrapper fn) | 0x408 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x425168  push 0xc                     ; cbData = 12 |
| tpm_attestation | `0x0042516a` | svc | `0x00425570` (dispatcher wrapper fn) | 0x406 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x42516a  push eax                     ; pbData  = &header |
| tpm_attestation | `0x0042516b` | svc | `0x00425570` (dispatcher wrapper fn) | 0x405 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x42516b  push ecx                     ; phKey |
| tpm_attestation | `0x0042516e` | svc | `0x00425570` (dispatcher wrapper fn) | 0x402 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x42516e  push 0x4be094  ("PcpTpmPersistentKeyBlob", WIDE) |
| tpm_attestation | `0x00425173` | svc | `0x00425570` (dispatcher wrapper fn) | 0x3fd | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x425173  push 0 |
| tpm_attestation | `0x00425175` | svc | `0x00425570` (dispatcher wrapper fn) | 0x3fb | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x425175  push [ebp-0x4c]              ; hProv |
| tpm_attestation | `0x00425178` | svc | `0x00425570` (dispatcher wrapper fn) | 0x3f8 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x425178  call NCryptImportKey |
| tpm_attestation | `0x00425178` | svc | `0x00425570` (dispatcher wrapper fn) | 0x3f8 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 13 / NCryptImportKey blob = `PcpTpmPersistentKeyBlob`, cbData=12 / 0x425178 |
| tpm_attestation | `0x004251aa` | svc | `0x00425570` (dispatcher wrapper fn) | 0x3c6 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x4251aa  push 0x4be0c4  ("OpaqueKeyBlob", WIDE) |
| tpm_attestation | `0x004251b4` | svc | `0x00425570` (dispatcher wrapper fn) | 0x3bc | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x4251b4  call NCryptExportKey        ; first call = get required size |
| tpm_attestation | `0x004251b4` | svc | `0x00425570` (dispatcher wrapper fn) | 0x3bc | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 14 / NCryptExportKey blob = `OpaqueKeyBlob / 0x4251b4`,`0x42520d |
| tpm_attestation | `0x0042520d` | svc | `0x00425570` (dispatcher wrapper fn) | 0x363 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x42520d  call NCryptExportKey        ; second call = fill buffer |
| tpm_attestation | `0x0042520d` | svc | `0x00425570` (dispatcher wrapper fn) | 0x363 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 14 / NCryptExportKey blob = `OpaqueKeyBlob / 0x4251b4`,`0x42520d |
| tpm_attestation | `0x00425225` | svc | `0x00425570` (dispatcher wrapper fn) | 0x34b | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x425225  call NCryptFreeObject (hKey) |
| tpm_attestation | `0x0042522d` | svc | `0x00425570` (dispatcher wrapper fn) | 0x343 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x42522d  call NCryptFreeObject (hProv) |
| registry_watchlist | `0x00425292` | svc | `0x00425570` (dispatcher wrapper fn) | 0x2de | unresolved (hashed-id -> event mapping lives in IOCTL recv) | S4 / 0xb0c80 / 0x4b1880 / SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys` (dup) / 0x425292: movups xmm0, xmmwor |
| tpm_attestation | `0x004252d6` | svc | `0x00425570` (dispatcher wrapper fn) | 0x29a | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x4252d6  call RegOpenKeyExW @ [0x4cc20c]   ; HKLM\...\EasyAntiCheat_EOS\Attestation |
| tpm_attestation | `0x004252d6` | svc | `0x00425570` (dispatcher wrapper fn) | 0x29a | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 21 / RegOpenKeyExW `HKLM\...\EasyAntiCheat_EOS\Attestation / 0x4252d6`,`0x432c07 |
| tpm_attestation | `0x00425300` | svc | `0x00425570` (dispatcher wrapper fn) | 0x270 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 0x425300  call RegSetValueExW @ [0x4cc214]  ; name=AttestationKey  type=3 (REG_BINARY) |
| tpm_attestation | `0x00425300` | svc | `0x00425570` (dispatcher wrapper fn) | 0x270 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | 22 / RegSetValueExW `AttestationKey` (REG_BINARY) / 0x425300 |
| trigger_to_event_xref | `0x00425570` | svc | `0x00425570` (dispatcher wrapper fn) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | - `0x004267a8` is inside fn `0x00425570` |
| trigger_to_event_xref | `0x004267a8` | svc | `0x004267a8` (dispatcher caller (inside wrapper)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | - **direct callers** (1): `0x004267a8` |
| module_sig_verify | `0x00429958` | svc | `0x0042b650` (vtable writer) | 0x1cf8 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | OpenSSL / 0x333c90, 0x41e538, 0x429958, 0x429970, 0x429990, 0x4299b0 / 15 total refs |
| module_sig_verify | `0x00429970` | svc | `0x0042b650` (vtable writer) | 0x1ce0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | OpenSSL / 0x333c90, 0x41e538, 0x429958, 0x429970, 0x429990, 0x4299b0 / 15 total refs |
| module_sig_verify | `0x00429990` | svc | `0x0042b650` (vtable writer) | 0x1cc0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | OpenSSL / 0x333c90, 0x41e538, 0x429958, 0x429970, 0x429990, 0x4299b0 / 15 total refs |
| module_sig_verify | `0x004299b0` | svc | `0x0042b650` (vtable writer) | 0x1ca0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | OpenSSL / 0x333c90, 0x41e538, 0x429958, 0x429970, 0x429990, 0x4299b0 / 15 total refs |
| trigger_to_event_xref | `0x0042b770` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x0 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | - grand-callers (1): `0x0042b770` |
| registry_watchlist | `0x0042c766` | svc | `0x0042b770` (wrapper caller (public entry)) | 0xff6 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | S6 / 0xbd53a / 0x4be13a / Software\EasyAntiCheat_EOS / 0x407aea: push 0x4be13a`, `0x42c766: mov dword ptr [esp+4], 0x4be |
| registry_watchlist | `0x0042d565` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x1df5 | unresolved (hashed-id -> event mapping lives in IOCTL recv) | S6 / 0xbd53a / 0x4be13a / Software\EasyAntiCheat_EOS / 0x407aea: push 0x4be13a`, `0x42c766: mov dword ptr [esp+4], 0x4be |
| registry_watchlist | `0x0042d61d` | svc | `0x0042b770` (wrapper caller (public entry)) | 0x1ead | unresolved (hashed-id -> event mapping lives in IOCTL recv) | S6 / 0xbd53a / 0x4be13a / Software\EasyAntiCheat_EOS / 0x407aea: push 0x4be13a`, `0x42c766: mov dword ptr [esp+4], 0x4be |

## Cross-binary detections (driver / bdll / adll / launcher / eossdk)

These cannot be statically bound to an `AntiCheat.*` event name
without the IOCTL-receive-handler carve described above.  Listed
here for completeness as the universe the IOCTL carve will later
resolve.

| category | detection_va | binary | section | primitive |
|---|---|---|---|---|
| driver_blacklist | `0x180000000` | adll | 1. adll — full blacklist table (28 entries, all  | ImageBase `0x180000000`.  All strings live in `.rdata`. |
| driver_blacklist | `0x180092c72` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_driver_handle / 0x1800fecd7 / 0x180092c72 |
| driver_blacklist | `0x180092fd2` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_kernel_dse / 0x1800fec3a / 0x180092fd2 |
| driver_blacklist | `0x180093159` | adll | 1. adll — full blacklist table (28 entries, all  | Secure Boot / 0xfe5fd / 0x1800fe5fd / 0x180093159 / security feature check |
| driver_blacklist | `0x180093597` | adll | 1. adll — full blacklist table (28 entries, all  | 13 / BattlEye / other_ac / 0xfd5ed / 0x1800febed / 0x180093597 / lea rdx, [rip+0x6b64f] |
| driver_blacklist | `0x18009370d` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_incompatible_driver_version / 0x1800fe99c / 0x18009370d |
| driver_blacklist | `0x180093bc7` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_driver_verifier_enabled / 0x1800fedf1 / 0x180093bc7 |
| driver_blacklist | `0x180093d78` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_kernel_debug / 0x1800feb16 / 0x180093d78 |
| driver_blacklist | `0x180094058` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_dtrace_enabled / 0x1800fee1e / 0x180094058 |
| driver_blacklist | `0x180094705` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_deleted_driver / 0x1800fe7dc / 0x180094705 |
| driver_blacklist | `0x18009494a` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_unsigned_driver / 0x1800fe800 / 0x18009494a |
| driver_blacklist | `0x180094b39` | adll | 1. adll — full blacklist table (28 entries, all  | 17 / IOMMU / feature / 0xfd94c / 0x1800fef4c / 0x180094b39 / lea rdx, [rip+0x6a40c] |
| driver_blacklist | `0x180094dfe` | adll | 1. adll — full blacklist table (28 entries, all  | 25 / PCHunter64 / tool / 0xfdce1 / 0x1800ff2e1 / 0x180094dfe / lea rdx, [rip+0x6a4dc] |
| driver_blacklist | `0x180094e63` | adll | 1. adll — full blacklist table (28 entries, all  | 22 / LiveKD / tool / 0xfd9d2 / 0x1800fefd2 / 0x180094e63 / lea rdx, [rip+0x6a168] |
| driver_blacklist | `0x180094ec8` | adll | 1. adll — full blacklist table (28 entries, all  | 11 / Global Hack / tool / 0xfd492 / 0x1800fea92 / 0x180094ec8 / lea rdx, [rip+0x69bc3] |
| driver_blacklist | `0x180094f12` | adll | 1. adll — full blacklist table (28 entries, all  | TPM / 0xfef7a / 0x1800fef7a / 0x180094f12 / security feature check |
| driver_blacklist | `0x180094f1b` | adll | 1. adll — full blacklist table (28 entries, all  | 20 / HVCI / feature / 0xfd97e / 0x1800fef7e / 0x180094f1b / lea rdx, [rip+0x6a05c] |
| driver_blacklist | `0x1800953fe` | adll | 1. adll — full blacklist table (28 entries, all  | 21 / ACE-BASE / other_ac / 0xfd9c3 / 0x1800fefc3 / 0x1800953fe / lea rdx, [rip+0x69bbe] |
| driver_blacklist | `0x18009545a` | adll | 1. adll — full blacklist table (28 entries, all  | 7 / Xenos Injector / tool / 0xfd172 / 0x1800fe772 / 0x18009545a / lea rdx, [rip+0x69311] |
| driver_blacklist | `0x1800954b6` | adll | 1. adll — full blacklist table (28 entries, all  | SMEP Bypass (C) / 0xff5a6 / 0x1800ff5a6 / 0x1800954b6 / exploit category |
| driver_blacklist | `0x180095565` | adll | 1. adll — full blacklist table (28 entries, all  | 12 / WinDbg / debugger / 0xfd5e3 / 0x1800febe3 / 0x180095565 / lea rdx, [rip+0x69677] |
| driver_blacklist | `0x1800955b8` | adll | 1. adll — full blacklist table (28 entries, all  | 6 / VirtualHardwares / tool / 0xfd132 / 0x1800fe732 / 0x1800955b8 / lea rdx, [rip+0x69173] |
| driver_blacklist | `0x18009560b` | adll | 1. adll — full blacklist table (28 entries, all  | 8 / Windows Kernel Explorer / tool / 0xfd225 / 0x1800fe825 / 0x18009560b / lea rdx, [rip+0x69213] |
| driver_blacklist | `0x18009565e` | adll | 1. adll — full blacklist table (28 entries, all  | 24 / EchoAC / other_ac / 0xfd9f2 / 0x1800feff2 / 0x18009565e / lea rdx, [rip+0x6998d] |
| driver_blacklist | `0x180095a28` | adll | 1. adll — full blacklist table (28 entries, all  | 18 / WIN64AST / tool / 0xfd952 / 0x1800fef52 / 0x180095a28 / lea rdx, [rip+0x69523] |
| driver_blacklist | `0x180095a69` | adll | 1. adll — full blacklist table (28 entries, all  | 14 / Moonlight Engine / tool / 0xfd687 / 0x1800fec87 / 0x180095a69 / lea rdx, [rip+0x69217] |
| driver_blacklist | `0x180095aaa` | adll | 1. adll — full blacklist table (28 entries, all  | 5 / Iuebesks / tool / 0xfd129 / 0x1800fe729 / 0x180095aaa / lea rdx, [rip+0x68c78] |
| driver_blacklist | `0x180095aeb` | adll | 1. adll — full blacklist table (28 entries, all  | 15 / Cheat Engine / tool / 0xfd698 / 0x1800fec98 / 0x180095aeb / lea rdx, [rip+0x691a6] |
| driver_blacklist | `0x180095b2c` | adll | 1. adll — full blacklist table (28 entries, all  | 9 / Process Hacker / tool / 0xfd23d / 0x1800fe83d / 0x180095b2c / lea rdx, [rip+0x68d0a] |
| driver_blacklist | `0x180095b6d` | adll | 1. adll — full blacklist table (28 entries, all  | 26 / PowerTool X64 / tool / 0xfdd32 / 0x1800ff332 / 0x180095b6d / lea rdx, [rip+0x697be] |
| driver_blacklist | `0x180095bef` | adll | 1. adll — full blacklist table (28 entries, all  | 27 / WinD64 / tool / 0xfdd46 / 0x1800ff346 / 0x180095bef / lea rdx, [rip+0x69750] |
| driver_blacklist | `0x180095c43` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_forbidden_driver / 0x1800fe781 / 0x180095c43 |
| driver_blacklist | `0x180095c6c` | adll | 1. adll — full blacklist table (28 entries, all  | Message template `"Please unload {0} before starting the game" / 0x1800f7b80 / 0x180095c6c |
| driver_blacklist | `0x180095db7` | adll | 1. adll — full blacklist table (28 entries, all  | 4 / VirtualBox Exploit / tool / 0xfd01c / 0x1800fe61c / 0x180095db7 / lea rdx, [rip+0x6885e] |
| driver_blacklist | `0x180095df8` | adll | 1. adll — full blacklist table (28 entries, all  | 1 / HideToolz / tool / 0xfcea7 / 0x1800fe4a7 / 0x180095df8 / lea rdx, [rip+0x686a8] |
| driver_blacklist | `0x180095e39` | adll | 1. adll — full blacklist table (28 entries, all  | SMEP Bypass (B) / 0xff5b6 / 0x1800ff5b6 / 0x180095e39 / exploit category |
| driver_blacklist | `0x180095e7a` | adll | 1. adll — full blacklist table (28 entries, all  | 16 / CPU-Z / tool / 0xfd90b / 0x1800fef0b / 0x180095e7a / lea rdx, [rip+0x6908a] |
| driver_blacklist | `0x180096383` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_unrecognized_blacklisted_driver / 0x1800fe7a7 / 0x180096383 |
| driver_blacklist | `0x1800f7b80` | adll | 1. adll — full blacklist table (28 entries, all  | Message template `"Please unload {0} before starting the game" / 0x1800f7b80 / 0x180095c6c |
| driver_blacklist | `0x1800fd867` | adll | 1. adll — full blacklist table (28 entries, all  | launcher_error.error_kernel_modified / 0x1800fd867?` (near, see note) / — |
| file_path_blacklist | `0x180000000` | adll | 2. adll (`EasyAntiCheat.packed (1).dll`) — AV/ED | Base `0x180000000`. UTF-16 strings in `.rdata`. |
| file_path_blacklist | `0x180009260` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | SysWOW64` (UTF-16) / 0x1801003ac / 0x180009260  lea rbp |
| file_path_blacklist | `0x18001d460` | adll | 2.1 AV/EDR service process-name probe cluster | Function at `0x18001d460`. Three consecutive calls, each loading a |
| file_path_blacklist | `0x18001d471` | adll | 2.1 AV/EDR service process-name probe cluster | MsMpeng.exe / 0xfe7f6 / 0x1800ffdf6 / 0x18001d471  lea r9, [rip+0xe297e] / Microsoft Defender |
| file_path_blacklist | `0x18001d478` | adll | 2.1 AV/EDR service process-name probe cluster | 0x18001d478  ff 94 24 60 03 00 00    call qword ptr [rsp+0x360] |
| file_path_blacklist | `0x18001d47f` | adll | 2.1 AV/EDR service process-name probe cluster | 0x18001d47f  85 c0                    test eax, eax |
| file_path_blacklist | `0x18001d481` | adll | 2.1 AV/EDR service process-name probe cluster | 0x18001d481  0f 84 c5 00 00 00        je   skip1 |
| file_path_blacklist | `0x18001d49a` | adll | 2.1 AV/EDR service process-name probe cluster | McSvHost.exe / 0xfe7a4 / 0x1800ffda4 / 0x18001d49a  lea r9, [rip+0xe2903] / McAfee |
| file_path_blacklist | `0x18001d4a1` | adll | 2.1 AV/EDR service process-name probe cluster | 0x18001d4a1  ff 94 24 40 03 00 00    call qword ptr [rsp+0x340] |
| file_path_blacklist | `0x18001d4c3` | adll | 2.1 AV/EDR service process-name probe cluster | CSFalconService.exe / 0xfe80e / 0x1800ffe0e / 0x18001d4c3  lea r9, [rip+0xe2944] / CrowdStrike Falco |
| file_path_blacklist | `0x18001d4ca` | adll | 2.1 AV/EDR service process-name probe cluster | 0x18001d4ca  ff 94 24 10 03 00 00    call qword ptr [rsp+0x310] |
| file_path_blacklist | `0x18008f622` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | gdi32.dll / 0x1800ffbec / 0x18008f622  lea rcx |
| file_path_blacklist | `0x180090ba6` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | kernelbase.dll / 0x1800ffb88 / 0x180090ba6  lea rdx |
| file_path_blacklist | `0x180090c9a` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | ntdll.dll / 0x1800ffb5e / 0x180090c9a  lea rcx |
| file_path_blacklist | `0x1800964aa` | adll | 2.2 Own install / self-reference paths | EasyAntiCheat_EOS_Setup.exe / 0xfe7be / 0x1800ffdbe / 0x1800964aa  lea r9, [rip+0x6990d] |
| file_path_blacklist | `0x18009a41b` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | shell32.dll / 0x1800ffbbc / 0x18009a41b  lea rdx |
| file_path_blacklist | `0x18009b852` | adll | 2.2 Own install / self-reference paths | EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys / 0xfe314 / 0x1800ff914 / 0x18009b852  lea r9, [rip+0x640bb] |
| file_path_blacklist | `0x1800b9425` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | ws2_32.dll / 0x1800ffc00 / 0x1800b9425  lea rdx |
| file_path_blacklist | `0x1800b9459` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | dnsapi.dll / 0x1800ffb72 / 0x1800b9459  lea rdx |
| file_path_blacklist | `0x1800ff914` | adll | 2.2 Own install / self-reference paths | EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys / 0xfe314 / 0x1800ff914 / 0x18009b852  lea r9, [rip+0x640bb] |
| file_path_blacklist | `0x1800ffb5e` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | ntdll.dll / 0x1800ffb5e / 0x180090c9a  lea rcx |
| file_path_blacklist | `0x1800ffb72` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | dnsapi.dll / 0x1800ffb72 / 0x1800b9459  lea rdx |
| file_path_blacklist | `0x1800ffb88` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | kernelbase.dll / 0x1800ffb88 / 0x180090ba6  lea rdx |
| file_path_blacklist | `0x1800ffba6` | adll | 2.4 adll residue (string present, no simple xref | - `user32.dll`     @ `0x1800ffba6` |
| file_path_blacklist | `0x1800ffbbc` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | shell32.dll / 0x1800ffbbc / 0x18009a41b  lea rdx |
| file_path_blacklist | `0x1800ffbd4` | adll | 2.4 adll residue (string present, no simple xref | - `Shell32.dll`    @ `0x1800ffbd4` (capitalized duplicate) |
| file_path_blacklist | `0x1800ffbec` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | gdi32.dll / 0x1800ffbec / 0x18008f622  lea rcx |
| file_path_blacklist | `0x1800ffc00` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | ws2_32.dll / 0x1800ffc00 / 0x1800b9425  lea rdx |
| file_path_blacklist | `0x1800ffc16` | adll | 2.4 adll residue (string present, no simple xref | - `riched20.dll`   @ `0x1800ffc16` |
| file_path_blacklist | `0x1800ffda4` | adll | 2.1 AV/EDR service process-name probe cluster | McSvHost.exe / 0xfe7a4 / 0x1800ffda4 / 0x18001d49a  lea r9, [rip+0xe2903] / McAfee |
| file_path_blacklist | `0x1800ffdbe` | adll | 2.2 Own install / self-reference paths | EasyAntiCheat_EOS_Setup.exe / 0xfe7be / 0x1800ffdbe / 0x1800964aa  lea r9, [rip+0x6990d] |
| file_path_blacklist | `0x1800ffdf6` | adll | 2.1 AV/EDR service process-name probe cluster | MsMpeng.exe / 0xfe7f6 / 0x1800ffdf6 / 0x18001d471  lea r9, [rip+0xe297e] / Microsoft Defender |
| file_path_blacklist | `0x1800ffe0e` | adll | 2.1 AV/EDR service process-name probe cluster | CSFalconService.exe / 0xfe80e / 0x1800ffe0e / 0x18001d4c3  lea r9, [rip+0xe2944] / CrowdStrike Falco |
| file_path_blacklist | `0x1800ffe36` | adll | 2.2 Own install / self-reference paths | sc.exe / 0xfe836 / 0x1800ffe36 / *residue* — no simple xref |
| file_path_blacklist | `0x1800ffe36` | adll | 2.4 adll residue (string present, no simple xref | - `sc.exe`         @ `0x1800ffe36` |
| file_path_blacklist | `0x1801003ac` | adll | 2.3 Runtime DLL loader targets (dynamic GetModul | SysWOW64` (UTF-16) / 0x1801003ac / 0x180009260  lea rbp |
| file_path_blacklist | `0x180100444` | adll | 2.4 adll residue (string present, no simple xref | - `System32`       @ `0x180100444` |
| file_path_blacklist | `0x180000000` | bdll | 3. bdll (`EasyAntiCheat_EOS.dll`, manual-mapped) | Base `0x180000000`. UTF-16 strings in `.rdata`. |
| file_path_blacklist | `0x1800160c4` | bdll | 3.2 Runtime DLL loader targets (all are LoadLibr | ws2_32.dll / 0x180304666 / 0x1800160c4  lea rcx, [rip+0x2ee59b]` + `0x1801d0c75  lea r9 |
| file_path_blacklist | `0x1800160ea` | bdll | 3.2 Runtime DLL loader targets (all are LoadLibr | dnsapi.dll / 0x18030460c / 0x1800160ea  lea rcx, [rip+0x2ee51b] |
| hardware_fingerprint | `0x180057014` | adll | 1.3 adll — same-class CPUID collectors | - VA `0x180057014` leaf 1 |
| hardware_fingerprint | `0x1800c88b8` | adll | 1.3 adll — same-class CPUID collectors | - VA `0x1800c88b8` leaf 0 / `0x1800c88da` leaf 1 / `0x1800c8981` leaf 7 / |
| hardware_fingerprint | `0x1800c88da` | adll | 1.3 adll — same-class CPUID collectors | - VA `0x1800c88b8` leaf 0 / `0x1800c88da` leaf 1 / `0x1800c8981` leaf 7 / |
| hardware_fingerprint | `0x1800c8981` | adll | 1.3 adll — same-class CPUID collectors | - VA `0x1800c88b8` leaf 0 / `0x1800c88da` leaf 1 / `0x1800c8981` leaf 7 / |
| hardware_fingerprint | `0x1800deb09` | adll | 1.3 adll — same-class CPUID collectors | - VA `0x1800deb09`/`0x1800deb60`/`0x1800dec55` duplicate instance |
| hardware_fingerprint | `0x1800deb60` | adll | 1.3 adll — same-class CPUID collectors | - VA `0x1800deb09`/`0x1800deb60`/`0x1800dec55` duplicate instance |
| hardware_fingerprint | `0x1800dec55` | adll | 1.3 adll — same-class CPUID collectors | - VA `0x1800deb09`/`0x1800deb60`/`0x1800dec55` duplicate instance |
| hardware_fingerprint | `0x180000000` | bdll | EAC Hardware-Fingerprint Probes — Byte-Verified  | - bdll     `EasyAntiCheat_EOS.dll`    ImageBase `0x180000000` |
| hardware_fingerprint | `0x1800c8991` | bdll | 1.3 adll — same-class CPUID collectors | `0x1800c8991` leaf 0x24 — same 4-leaf fingerprint block as bdll |
| hardware_fingerprint | `0x18022b980` | bdll | 1.2 bdll — primary CPUID fingerprint function | VA `0x18022b980` (file offset `0x22ad80`) — XOR-obfuscated vendor check: |
| hardware_fingerprint | `0x18022b994` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b994: xor  eax, eax |
| hardware_fingerprint | `0x18022b996` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b996: xor  ecx, ecx |
| hardware_fingerprint | `0x18022b998` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b998: cpuid                     ; LEAF 0 |
| hardware_fingerprint | `0x18022b99a` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b99a: xor  ecx, 0x6c65746e      ; XOR "ntel" → 0 if GenuineIntel |
| hardware_fingerprint | `0x18022b9a0` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9a0: xor  edx, 0x49656e69      ; XOR "ineI" |
| hardware_fingerprint | `0x18022b9a6` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9a6: or   edx, ecx |
| hardware_fingerprint | `0x18022b9a8` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9a8: mov  ebp, eax             ; save max leaf |
| hardware_fingerprint | `0x18022b9aa` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9aa: mov  eax, 1 |
| hardware_fingerprint | `0x18022b9af` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9af: xor  ebx, 0x756e6547      ; XOR "Genu" |
| hardware_fingerprint | `0x18022b9b5` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9b5: or   edx, ebx |
| hardware_fingerprint | `0x18022b9b7` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9b7: lea  ecx, [rax-1] |
| hardware_fingerprint | `0x18022b9ba` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9ba: cpuid                     ; LEAF 1 (feature flags) |
| hardware_fingerprint | `0x18022b9bc` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9bc: mov  edi, ecx |
| hardware_fingerprint | `0x18022b9c0` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9c0: and  eax, 0xfff3ff0       ; mask stepping/family/model/type |
| hardware_fingerprint | `0x18022b9c5` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022b9c5: mov  [rip+0xde650], 0x8000 |
| hardware_fingerprint | `0x18022ba3a` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba3a: xor  ecx, ecx |
| hardware_fingerprint | `0x18022ba3c` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba3c: cpuid                     ; LEAF 7 subleaf 0 |
| hardware_fingerprint | `0x18022ba3e` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba3e: mov  esi, edx |
| hardware_fingerprint | `0x18022ba40` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba40: mov  r9d, ebx |
| hardware_fingerprint | `0x18022ba43` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba43: bt   ebx, 9               ; test feature bit 9 (ERMS?) |
| hardware_fingerprint | `0x18022ba47` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba47: jae  ... |
| hardware_fingerprint | `0x18022ba59` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba59: mov  eax, 7 |
| hardware_fingerprint | `0x18022ba5e` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba5e: lea  ecx, [rax-6]         ; ecx = 1 |
| hardware_fingerprint | `0x18022ba61` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba61: cpuid                     ; LEAF 7 subleaf 1 (AVX512_BF16, …) |
| hardware_fingerprint | `0x18022ba66` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba66: mov  eax, 0x24 |
| hardware_fingerprint | `0x18022ba71` | bdll | 1.2 bdll — primary CPUID fingerprint function | 0x18022ba71: cpuid                     ; LEAF 0x24 (AVX10 / APX features) |
| hardware_fingerprint | `0x1802339d5` | bdll | 1.2 bdll — primary CPUID fingerprint function | - `0x1802339d5, 0x180233a0f, 0x180233a2e` (file 0x232dd5+) |
| hardware_fingerprint | `0x180233a0f` | bdll | 1.2 bdll — primary CPUID fingerprint function | - `0x1802339d5, 0x180233a0f, 0x180233a2e` (file 0x232dd5+) |
| hardware_fingerprint | `0x180233a2e` | bdll | 1.2 bdll — primary CPUID fingerprint function | - `0x1802339d5, 0x180233a0f, 0x180233a2e` (file 0x232dd5+) |
| hardware_fingerprint | `0x18023a0f1` | bdll | 1.2 bdll — primary CPUID fingerprint function | - `0x18023a0f1, 0x18023a0fd, 0x18023a159` (file 0x2394f1+) |
| injection_prevention | `0x140000000` | driver | EAC — Injection-Prevention / Kernel-Callback Reg | ImageBase: `0x140000000` |
| injection_prevention | `0x140000000` | driver | 5. Reproducibility | base = pe.OPTIONAL_HEADER.ImageBase  # 0x140000000 |
| injection_prevention | `0x140058b45` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | #1 / 1 / 0x58b45 / 0x140058b45 / 0x2f3fb2 |
| injection_prevention | `0x140058b46` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | 0x140058b46: mov    dh, 0x18 |
| injection_prevention | `0x140058b48` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | 0x140058b48: imul   rax, rbx |
| injection_prevention | `0x140058b4c` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | 0x140058b4c: mov    rdx, qword ptr [rip + 0x2c0ad5]   ; abs = 0x140319628 |
| injection_prevention | `0x140058b53` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | 0x140058b53: neg    rax |
| injection_prevention | `0x140058b56` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | 0x140058b56: mov    rdx, qword ptr [rdx + rax] |
| injection_prevention | `0x140058b5a` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | 0x140058b5a: movabs rax, 0xab06b75308782555 |
| injection_prevention | `0x140058b64` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | 0x140058b64: imul   rax, rbx |
| injection_prevention | `0x140058b68` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | 0x140058b68: movabs r8,  0x2abd454eaa3e9d6d |
| injection_prevention | `0x140058b72` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | 0x140058b72: xor    r8,  qword ptr [rsp + 0x48] |
| injection_prevention | `0x140058b77` | driver | 2.7 KeBugCheckReasonCallback ×2 (not injection-r | 0x140058b77: xor    r8,  rax |
| injection_prevention | `0x14006787c` | driver | 2.1 PsSetCreateProcessNotifyRoutineEx — slot 9 | Callback RVA / 0x6787c` → VA `0x14006787c |
| injection_prevention | `0x14006787c` | driver | 4. Summary table — injection-surface callbacks | PsSetCreateProcessNotifyRoutineEx / **yes** / 0x14006787c / slot 9, ctx=2 (Ex marker) |
| injection_prevention | `0x140067881` | driver | 2.1 PsSetCreateProcessNotifyRoutineEx — slot 9 | 0x140067881: test rdx, rdx |
| injection_prevention | `0x140067884` | driver | 2.1 PsSetCreateProcessNotifyRoutineEx — slot 9 | 0x140067884: je   0x140067900 |
| injection_prevention | `0x140067886` | driver | 2.1 PsSetCreateProcessNotifyRoutineEx — slot 9 | 0x140067886: mov  rsi, rdx |
| injection_prevention | `0x140067889` | driver | 2.1 PsSetCreateProcessNotifyRoutineEx — slot 9 | 0x140067889: mov  rdx, qword ptr [rdx + 8] |
| injection_prevention | `0x14006788d` | driver | 2.1 PsSetCreateProcessNotifyRoutineEx — slot 9 | 0x14006788d: test rdx, rdx |
| injection_prevention | `0x140067890` | driver | 2.1 PsSetCreateProcessNotifyRoutineEx — slot 9 | 0x140067890: je   0x140067900 |
| injection_prevention | `0x140067892` | driver | 2.1 PsSetCreateProcessNotifyRoutineEx — slot 9 | 0x140067892: xor  rdi, r9             ; <-- fmix-style arithmetic begins |
| injection_prevention | `0x140067900` | driver | 2.1 PsSetCreateProcessNotifyRoutineEx — slot 9 | 0x140067884: je   0x140067900 |
| injection_prevention | `0x140067f68` | driver | 2.2 PsSetCreateThreadNotifyRoutine — slot 2 | Callback RVA / 0x67f68` → VA `0x140067f68 |
| injection_prevention | `0x140067f68` | driver | 4. Summary table — injection-surface callbacks | PsSetCreateThreadNotifyRoutine / **yes** / 0x140067f68 / slot 2, maintains per-thread shadow (`+0x4e |
| injection_prevention | `0x140067f6a` | driver | 2.2 PsSetCreateThreadNotifyRoutine — slot 2 | 0x140067f6a: call r9 |
| injection_prevention | `0x140067f6d` | driver | 2.2 PsSetCreateThreadNotifyRoutine — slot 2 | 0x140067f6d: test al, al |
| injection_prevention | `0x140067f6f` | driver | 2.2 PsSetCreateThreadNotifyRoutine — slot 2 | 0x140067f6f: je   0x140068229 |
| injection_prevention | `0x140067f75` | driver | 2.2 PsSetCreateThreadNotifyRoutine — slot 2 | 0x140067f75: movzx r12d, word ptr [rsp + 0x30] |
| injection_prevention | `0x140067f7b` | driver | 2.2 PsSetCreateThreadNotifyRoutine — slot 2 | 0x140067f7b: imul ecx, r15d, -0x55 |
| injection_prevention | `0x140067f7f` | driver | 2.2 PsSetCreateThreadNotifyRoutine — slot 2 | 0x140067f7f: xor  cl, 0x75 |
| injection_prevention | `0x140068229` | driver | 2.2 PsSetCreateThreadNotifyRoutine — slot 2 | 0x140067f6f: je   0x140068229 |
| injection_prevention | `0x1400684c6` | driver | 2.3 PsSetLoadImageNotifyRoutine — slot 1 | Callback RVA / 0x684c6` → VA `0x1400684c6 |
| injection_prevention | `0x1400684c6` | driver | 4. Summary table — injection-surface callbacks | PsSetLoadImageNotifyRoutine / **yes** / 0x1400684c6 / slot 1, exclude `\drivers\` + 5 GPU DLLs |
| injection_prevention | `0x1400684c9` | driver | 2.3 PsSetLoadImageNotifyRoutine — slot 1 | 0x1400684c9: imul r10, r11 |
| injection_prevention | `0x1400684cd` | driver | 2.3 PsSetLoadImageNotifyRoutine — slot 1 | 0x1400684cd: xor  r10, rax |
| injection_prevention | `0x1400684d0` | driver | 2.3 PsSetLoadImageNotifyRoutine — slot 1 | 0x1400684d0: test r8, r8 |
| injection_prevention | `0x1400684d3` | driver | 2.3 PsSetLoadImageNotifyRoutine — slot 1 | 0x1400684d3: je   0x1400684f8 |
| injection_prevention | `0x1400684d5` | driver | 2.3 PsSetLoadImageNotifyRoutine — slot 1 | 0x1400684d5: mov  r9, r8 |
| injection_prevention | `0x1400684d8` | driver | 2.3 PsSetLoadImageNotifyRoutine — slot 1 | 0x1400684d8: mov  ecx, r10d |
| ioctl_semantics | `0x140000000` | driver | DETECTION — IOCTL semantics (15 driver IOCTLs) | ImageBase `0x140000000`, SizeOfImage `0x2c57000`, 1 import (`FLTMGR!FltRegisterFilter`). |
| ioctl_semantics | `0x140000000` | driver | 3. Fifteen handler VAs — byte verification | File-offset = VA − `0x140000000` + section delta. All are inside section #8 (unnamed R-X VMP section |
| ioctl_semantics | `0x140001000` | driver | 3. Fifteen handler VAs — byte verification | File-offset = VA − `0x140000000` + section delta. All are inside section #8 (unnamed R-X VMP section |
| ioctl_semantics | `0x1400576e6` | driver | 3. Fifteen handler VAs — byte verification | 0x22E04B / 0x1400576E6 / 0x56AE6 / 33 00 49 8B 04 24 48 B9 16 FB 9E 5B 96 24 4A 86 |
| ioctl_semantics | `0x1400576e6` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | ### 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, NOT native** |
| ioctl_semantics | `0x1400576e6` | driver | 7. Reproduce | for va in [0x1400877c5, 0x1400cc729, 0x1400576e6, 0x1400ce12d]: |
| ioctl_semantics | `0x1400576e8` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x1400576E8: mov  rax, [r12]                      ; VIP |
| ioctl_semantics | `0x1400576ec` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x1400576EC: movabs rcx, 0x864A24965B9EFB16 |
| ioctl_semantics | `0x1400576f6` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x1400576F6: add  rcx, rax |
| ioctl_semantics | `0x1400576f9` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x1400576F9: mov  [r12], rcx                      ; new VIP |
| ioctl_semantics | `0x1400576fd` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x1400576FD: movabs rdx, 0x58217A2608B1D9B4 |
| ioctl_semantics | `0x140057707` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x140057707: add  rdx, rax |
| ioctl_semantics | `0x14005770a` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x14005770A: mov  [r12+0x198], rdx                ; mirror to context slot 0x198 |
| ioctl_semantics | `0x140057712` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x140057712: add  rcx, [r12+0xC0]                 ; + dispatcher_base |
| ioctl_semantics | `0x14005771a` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x14005771A: movabs rax, 0x7D138C06E585A82F       ; KEY3 |
| ioctl_semantics | `0x140057724` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x140057724: add  rax, rcx |
| ioctl_semantics | `0x140057727` | driver | 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, N | 0x140057727: jmp  rax                              ; chained dispatch |
| ioctl_semantics | `0x1400877c5` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | Candidate VA: `0x1400877c5` (file offset `0x86BC5`). Byte-verified prologue: |
| ioctl_semantics | `0x1400877c5` | driver | 7. Reproduce | for va in [0x1400877c5, 0x1400cc729, 0x1400576e6, 0x1400ce12d]: |
| ioctl_semantics | `0x1400877c6` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877C6: push r15 |
| ioctl_semantics | `0x1400877c8` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877C8: push r14 |
| ioctl_semantics | `0x1400877ca` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877CA: push rsi |
| ioctl_semantics | `0x1400877cb` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877CB: push rdi |
| ioctl_semantics | `0x1400877cc` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877CC: push rbx |
| ioctl_semantics | `0x1400877cd` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877CD: sub  rsp, 0x158 |
| ioctl_semantics | `0x1400877d4` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877D4: lea  rbp, [rsp+0x80] |
| ioctl_semantics | `0x1400877dc` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877DC: mov  rsi, rdx                    ; rdx = PIRP (2nd arg) |
| ioctl_semantics | `0x1400877df` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877DF: shl  rsi, 0x1C |
| ioctl_semantics | `0x1400877e3` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877E3: or   rsi, rcx                    ; rcx = PDEVICE_OBJECT (1st arg) |
| ioctl_semantics | `0x1400877e6` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877E6: movabs rdx, 0xFF51AFD7ED558CCD   ; MurmurHash3 fmix64 constant |
| ioctl_semantics | `0x1400877f0` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877F0: mov  r8, rsi |
| ioctl_semantics | `0x1400877f3` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877F3: imul r8, rdx |
| ioctl_semantics | `0x1400877f7` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877F7: mov  rax, r8 |
| ioctl_semantics | `0x1400877fa` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877FA: shr  rax, 0x20 |
| ioctl_semantics | `0x1400877fe` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x1400877FE: mov  rcx, r8 |
| ioctl_semantics | `0x140087801` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x140087801: shr  rcx, 0x3C |
| ioctl_semantics | `0x140087805` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x140087805: shr  rax, cl |
| ioctl_semantics | `0x140087808` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x140087808: xor  rax, r8 |
| ioctl_semantics | `0x14008780b` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x14008780B: imul rax, rdx                    ; …fmix64 second mul |
| ioctl_semantics | `0x14008780f` | driver | 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher | 0x14008780F: xor  rax, rsi |
| memory_scan_targets | `0x140000000` | driver | DETECTION — memory_scan_targets | VAs assume driver `ImageBase = 0x140000000`. Capstone x86-64 was used for |
| memory_scan_targets | `0x1400542cc` | driver | 2.3 `.NtBuildNumber` (offset 0x260) — 4 code sit | Verified `movabs` sites: `0x1400542cc`, `0x1401d1a48`, `0x1418d420d`, |
| memory_scan_targets | `0x1400542cc` | driver | 6. What the hashing covers (summary, byte-eviden | KUSER_SHARED_DATA.NtBuildNumber / 4 `movabs` sites / VAs 0x1400542cc, 0x1401d1a48, 0x1418d420d, 0x14 |
| memory_scan_targets | `0x1400ad4e1` | driver | 2.1 `.SystemCall` (offset 0x320) — 4 code sites | 1 / 0x1400ad4e1 / movabs rax, 0xfffff78000000320` → `mov rax, [rax]` → feeds `imul rax, r12` chain |
| memory_scan_targets | `0x1400ad4e1` | driver | 6. What the hashing covers (summary, byte-eviden | KUSER_SHARED_DATA.SystemCall / 4 `movabs` sites in `.text / VAs 0x1400ad4e1, 0x1400cc95c, 0x140145ec |
| memory_scan_targets | `0x1400cc95c` | driver | 2.1 `.SystemCall` (offset 0x320) — 4 code sites | 2 / 0x1400cc95c / movabs rcx, 0xfffff78000000320` → `mov rbx, [rcx]` → feeds `imul rcx, rdi` chain |
| memory_scan_targets | `0x1400cc95c` | driver | 6. What the hashing covers (summary, byte-eviden | KUSER_SHARED_DATA.SystemCall / 4 `movabs` sites in `.text / VAs 0x1400ad4e1, 0x1400cc95c, 0x140145ec |
| memory_scan_targets | `0x1400cca5b` | driver | 2.2 `.SystemTime` (offset 0x014) — 8 code sites | `0x1400cca5b`, `0x1400f794b`, `0x14133126f`, `0x1415a9d1a`, |
| memory_scan_targets | `0x1400f794b` | driver | 2.2 `.SystemTime` (offset 0x014) — 8 code sites | `0x1400cca5b`, `0x1400f794b`, `0x14133126f`, `0x1415a9d1a`, |
| memory_scan_targets | `0x140145ec8` | driver | 2.1 `.SystemCall` (offset 0x320) — 4 code sites | 3 / 0x140145ec8 / movabs r8,  0xfffff78000000320` → `mov r9,  [r8]`  (one of 3 KUSER reads interleav |
| memory_scan_targets | `0x140145ec8` | driver | 6. What the hashing covers (summary, byte-eviden | KUSER_SHARED_DATA.SystemCall / 4 `movabs` sites in `.text / VAs 0x1400ad4e1, 0x1400cc95c, 0x140145ec |
| memory_scan_targets | `0x1401c0ad5` | driver | 2.1 `.SystemCall` (offset 0x320) — 4 code sites | 4 / 0x1401c0ad5 / movabs rax, 0xfffff78000000320` → `mov rdi, [rax]` → add stack slot, store to [rbx |
| memory_scan_targets | `0x1401c0ad5` | driver | 6. What the hashing covers (summary, byte-eviden | KUSER_SHARED_DATA.SystemCall / 4 `movabs` sites in `.text / VAs 0x1400ad4e1, 0x1400cc95c, 0x140145ec |
| memory_scan_targets | `0x1401d1a48` | driver | 2.3 `.NtBuildNumber` (offset 0x260) — 4 code sit | Verified `movabs` sites: `0x1400542cc`, `0x1401d1a48`, `0x1418d420d`, |
| memory_scan_targets | `0x1401d1a48` | driver | 6. What the hashing covers (summary, byte-eviden | KUSER_SHARED_DATA.NtBuildNumber / 4 `movabs` sites / VAs 0x1400542cc, 0x1401d1a48, 0x1418d420d, 0x14 |
| memory_scan_targets | `0x1402dd020` | driver | Headline | Range: `.rdata` `0x1402dd020 .. 0x140312850` (~210 KB region). |
| memory_scan_targets | `0x1402dd020` | driver | 1. Embedded signature database — `.text` byte-pa | record addresses `0x1402dd020 .. 0x1402e0000` returned 0 hits — the DB |
| memory_scan_targets | `0x1402de620` | driver | 1. Embedded signature database — `.text` byte-pa | (VA `0x1402de620..0x140312850`). |
| memory_scan_targets | `0x1402e0000` | driver | 1. Embedded signature database — `.text` byte-pa | record addresses `0x1402dd020 .. 0x1402e0000` returned 0 hits — the DB |
| memory_scan_targets | `0x140312850` | driver | Headline | Range: `.rdata` `0x1402dd020 .. 0x140312850` (~210 KB region). |
| memory_scan_targets | `0x140312850` | driver | 1. Embedded signature database — `.text` byte-pa | (VA `0x1402de620..0x140312850`). |
| memory_scan_targets | `0x14031cfcc` | driver | 3. Kernel-image path strings (DRIVER, plaintext  | foff 0x31b9cc  VA 0x14031cfcc  "\SystemRoot\System32\ntoskrnl.exe" |
| memory_scan_targets | `0x14031cfee` | driver | 3. Kernel-image path strings (DRIVER, plaintext  | foff 0x31b9ee  VA 0x14031cfee  "\SystemRoot\System32\securekernel.exe" |
| memory_scan_targets | `0x14031d014` | driver | 3. Kernel-image path strings (DRIVER, plaintext  | foff 0x31ba14  VA 0x14031d014  "\SystemRoot\System32\hvix64.exe" |
| memory_scan_targets | `0x14031d034` | driver | 3. Kernel-image path strings (DRIVER, plaintext  | foff 0x31ba34  VA 0x14031d034  "\SystemRoot\System32\hvax64.exe" |
| memory_scan_targets | `0x14133126f` | driver | 2.2 `.SystemTime` (offset 0x014) — 8 code sites | `0x1400cca5b`, `0x1400f794b`, `0x14133126f`, `0x1415a9d1a`, |
| memory_scan_targets | `0x1415a9d1a` | driver | 2.2 `.SystemTime` (offset 0x014) — 8 code sites | `0x1400cca5b`, `0x1400f794b`, `0x14133126f`, `0x1415a9d1a`, |
| memory_scan_targets | `0x1418d420d` | driver | 2.3 `.NtBuildNumber` (offset 0x260) — 4 code sit | Verified `movabs` sites: `0x1400542cc`, `0x1401d1a48`, `0x1418d420d`, |
| memory_scan_targets | `0x1418d420d` | driver | 6. What the hashing covers (summary, byte-eviden | KUSER_SHARED_DATA.NtBuildNumber / 4 `movabs` sites / VAs 0x1400542cc, 0x1401d1a48, 0x1418d420d, 0x14 |
| memory_scan_targets | `0x141ee86f8` | driver | 2.2 `.SystemTime` (offset 0x014) — 8 code sites | `0x141ee86f8`, `0x141f85742`, plus 2 further hits inside .rdata data |
| memory_scan_targets | `0x141f85742` | driver | 2.2 `.SystemTime` (offset 0x014) — 8 code sites | `0x141ee86f8`, `0x141f85742`, plus 2 further hits inside .rdata data |
| memory_scan_targets | `0x14234ddd5` | driver | 2.3 `.NtBuildNumber` (offset 0x260) — 4 code sit | `0x14234ddd5`. Mixing the OS build number into the hash makes the |
| memory_scan_targets | `0x14234ddd5` | driver | 6. What the hashing covers (summary, byte-eviden | KUSER_SHARED_DATA.NtBuildNumber / 4 `movabs` sites / VAs 0x1400542cc, 0x1401d1a48, 0x1418d420d, 0x14 |
| memory_scan_targets | `0x180090bcf` | driver | 5. Negative results (what was searched and NOT f | 0x180090bcf: lea rsi, [rip + 0x683ba]     ; RVA → some name string |
| memory_scan_targets | `0x180090be0` | driver | 5. Negative results (what was searched and NOT f | foff 0xfd451  "ntdll.dll"                   — 1 lea xref  (0x180090be0) |
| memory_scan_targets | `0x180090cbd` | driver | 5. Negative results (what was searched and NOT f | foff 0xfd0e1  "NtCreateUserProcess"         — 2 lea xrefs (0x180090cbd, 0x180090f0a) |
| memory_scan_targets | `0x180090f0a` | driver | 5. Negative results (what was searched and NOT f | foff 0xfd0e1  "NtCreateUserProcess"         — 2 lea xrefs (0x180090cbd, 0x180090f0a) |
| module_sig_verify | `0x140000000` | driver | DETECTION_module_sig_verify.md | (5,210,040 bytes · PE32+/x64 · ImageBase `0x140000000`) |
| module_sig_verify | `0x140021610` | driver | 1. Hard evidence — the override format string an | 0x1400455d8  E8 33 C0 FD FF         call 0x140021610         ; log(logger, 2, tag, fmt, path) |
| module_sig_verify | `0x140021610` | driver | 2. Where the branch sits — the parent function | 0x1400455d8   call  0x140021610               ; logger |
| module_sig_verify | `0x140042be0` | driver | 2. Where the branch sits — the parent function | 0x140045572   call 0x140042be0          ; <-- runs the actual signature verification |
| module_sig_verify | `0x140042be0` | driver | 4. The actual CMS/X509 verification path (static | The parent function in §2 calls into `0x140042be0` (`.pdata` says VA range |
| module_sig_verify | `0x1400434b0` | driver | 4. The actual CMS/X509 verification path (static | `0x140042be0–0x1400434b0`, 56 call/jmp instructions). That function in turn calls a |
| module_sig_verify | `0x140043660` | driver | 2. Where the branch sits — the parent function | 0x14004559f   call  0x140043660               ; <-- OVERRIDE CHECK (fills string, returns bool in AL |
| module_sig_verify | `0x140043660` | driver | 3. The override key — NOT an env var, it's a Win | The function at `0x140043660` is the override probe. Byte-verified, it: |
| module_sig_verify | `0x1400436d8` | driver | 3.1 Reads HOME from one of three env vars (in or | 1st / 0x1400436d8 / rip+0x3d4b07 → 0x1404181e6 / 0x4175e6 / WINEHOMEDIR |
| module_sig_verify | `0x140043749` | driver | 3.1 Reads HOME from one of three env vars (in or | 2nd / 0x140043749 / rip+0x3d4aae → 0x1404181fe / 0x4175fe / WINE_HOST_HOME |
| module_sig_verify | `0x14004381e` | driver | 3.1 Reads HOME from one of three env vars (in or | 3rd / 0x14004381e / rip+0x3d49ed → 0x140418212 / 0x417612 / HOME |
| module_sig_verify | `0x14004387c` | driver | 3.2 Path construction — `$HOME\.cache\com.epicga | 0x14004387c  movabs rcx, 0x5c003f003f005c   ; UTF-16 "\??\"  (bytes 5C 00 3F 00 3F 00 5C 00) |
| module_sig_verify | `0x140043b18` | driver | 3.2 Path construction — `$HOME\.cache\com.epicga | 0x140043b18  movups xmm0, [rip+0x3d45b5]   ; -> VA 0x1404180d4 / file 0x4174d4 |
| module_sig_verify | `0x140043b24` | driver | 3.2 Path construction — `$HOME\.cache\com.epicga | 0x140043b24  movups xmm0, [rip+0x3d4599]   ; -> VA 0x1404180c4 / file 0x4174c4 |
| module_sig_verify | `0x140043b30` | driver | 3.2 Path construction — `$HOME\.cache\com.epicga | 0x140043b30  movups xmm0, [rip+0x3d457d]   ; -> VA 0x1404180b4 / file 0x4174b4 |
| module_sig_verify | `0x140043b3c` | driver | 3.2 Path construction — `$HOME\.cache\com.epicga | 0x140043b3c  movups xmm0, [rip+0x3d4561]   ; -> VA 0x1404180a4 / file 0x4174a4 |
| module_sig_verify | `0x140043b48` | driver | 3.2 Path construction — `$HOME\.cache\com.epicga | 0x140043b48  movups xmm0, [rip+0x3d4545]   ; -> VA 0x140418094 / file 0x417494 |
| module_sig_verify | `0x140043b54` | driver | 3.2 Path construction — `$HOME\.cache\com.epicga | 0x140043b54  movups xmm0, [rip+0x3d4529]   ; -> VA 0x140418084 / file 0x417484 |
| module_sig_verify | `0x140043b60` | driver | 3.2 Path construction — `$HOME\.cache\com.epicga | 0x140043b60  movups xmm0, [rip+0x3d450d]   ; -> VA 0x140418074 / file 0x417474 |
| module_sig_verify | `0x140043bc8` | driver | 3.3 Existence probe — CreateFileW + ReadFile 1 b | IAT 0x14046acc0 = KERNEL32!CreateFileW          (called at 0x140043bc8) |
| module_sig_verify | `0x140043bf8` | driver | 3.3 Existence probe — CreateFileW + ReadFile 1 b | IAT 0x14046ae68 = KERNEL32!GetFileInformationByHandle (called at 0x140043bf8) |
| module_sig_verify | `0x140043c0e` | driver | 3.3 Existence probe — CreateFileW + ReadFile 1 b | IAT 0x14046ac80 = KERNEL32!ReadFile / CloseHandle   (called at 0x140043c0e / 0x140043c59) |
| module_sig_verify | `0x140043c59` | driver | 3.3 Existence probe — CreateFileW + ReadFile 1 b | IAT 0x14046ac80 = KERNEL32!ReadFile / CloseHandle   (called at 0x140043c0e / 0x140043c59) |
| module_sig_verify | `0x140043d53` | driver | 3.3 Existence probe — CreateFileW + ReadFile 1 b | caller's SSO string (code at `0x140043d53-0x140043d76`), which then becomes the `%s` |
| module_sig_verify | `0x140043d76` | driver | 3.3 Existence probe — CreateFileW + ReadFile 1 b | caller's SSO string (code at `0x140043d53-0x140043d76`), which then becomes the `%s` |
| module_sig_verify | `0x140045470` | driver | 2. Where the branch sits — the parent function | `FUNCTION_BEGIN = 0x140045470` (from `.pdata`: start=0x45470, end=0x468f7) |
| module_sig_verify | `0x140045557` | driver | 3.2 Path construction — `$HOME\.cache\com.epicga | A `\??\` NT-path prefix is prepended at `0x140045557`/etc. via: |
| module_sig_verify | `0x140045572` | driver | 2. Where the branch sits — the parent function | 0x140045572   call 0x140042be0          ; <-- runs the actual signature verification |
| module_sig_verify | `0x140045572` | driver | 4. The actual CMS/X509 verification path (static | `ERR_load_*_strings` function is linked); the call from `0x140045572` into |
| module_sig_verify | `0x140045577` | driver | 2. Where the branch sits — the parent function | 0x140045577   test al, al |
| module_sig_verify | `0x140045579` | driver | 2. Where the branch sits — the parent function | 0x140045579   jne  0x1400457c5          ; AL != 0  -> signature OK, proceed to module load |
| module_sig_verify | `0x14004557f` | driver | 2. Where the branch sits — the parent function | 0x14004557f   pxor  xmm0, xmm0 |
| module_sig_verify | `0x140045583` | driver | 2. Where the branch sits — the parent function | 0x140045583   movdqa xmmword [rbp-0x30], xmm0 |
| module_sig_verify | `0x140045588` | driver | 2. Where the branch sits — the parent function | 0x140045588   mov   qword [rbp-0x20], 0 |
| module_sig_verify | `0x140045590` | driver | 2. Where the branch sits — the parent function | 0x140045590   mov   qword [rbp-0x18], 0xf     ; empty SSO string, capacity=15 |
| module_sig_verify | `0x140045598` | driver | 2. Where the branch sits — the parent function | 0x140045598   lea   r14, [rbp-0x30] |
| module_sig_verify | `0x14004559c` | driver | 2. Where the branch sits — the parent function | 0x14004559c   mov   rcx, r14 |
| module_sig_verify | `0x14004559f` | driver | 2. Where the branch sits — the parent function | 0x14004559f   call  0x140043660               ; <-- OVERRIDE CHECK (fills string, returns bool in AL |
| module_sig_verify | `0x1400455a4` | driver | 2. Where the branch sits — the parent function | 0x1400455a4   mov   ebx, eax |
| module_sig_verify | `0x1400455a6` | driver | 2. Where the branch sits — the parent function | 0x1400455a6   mov   rcx, qword [rip+0x4695bb] ; global logger obj |
| process_blacklist | `0x140000000` | adll | 5. Methodology (reproducible) | (ImageBase: adll `0x180000000`, launcher `0x140000000`). Disassembly done |
| process_blacklist | `0x1402e4c80` | adll | 5. Methodology (reproducible) | `0x1402e4c80 / 0x1402e4c90 / 0x1402e4ca0` were walked to their indirect |
| process_blacklist | `0x1402e4c90` | adll | 5. Methodology (reproducible) | `0x1402e4c80 / 0x1402e4c90 / 0x1402e4ca0` were walked to their indirect |
| process_blacklist | `0x1402e4ca0` | adll | 5. Methodology (reproducible) | `0x1402e4c80 / 0x1402e4c90 / 0x1402e4ca0` were walked to their indirect |
| process_blacklist | `0x180000000` | adll | 1. adll — process / tool name blacklist (17 entr | ImageBase `0x180000000`. All strings live in `.rdata` within the window |
| process_blacklist | `0x180000000` | adll | 5. Methodology (reproducible) | (ImageBase: adll `0x180000000`, launcher `0x140000000`). Disassembly done |
| process_blacklist | `0x18001d471` | adll | 4. AV / EDR awareness in adll (NOT a cheat black | L"MsMpeng.exe" / 0xfe7f6 / 0x1800ffdf6 / 0x18001d471 / Windows Defender MP |
| process_blacklist | `0x18001d49a` | adll | 4. AV / EDR awareness in adll (NOT a cheat black | L"McSvHost.exe" / 0xfe7a4 / 0x1800ffda4 / 0x18001d49a / McAfee Service Host |
| process_blacklist | `0x18001d4c3` | adll | 4. AV / EDR awareness in adll (NOT a cheat black | L"CSFalconService.exe" / 0xfe80e / 0x1800ffe0e / 0x18001d4c3 / CrowdStrike Falcon EDR |
| process_blacklist | `0x180094000` | adll | TL;DR | **adll** (preflight loader) / **17** (tool/process-name class) / Passive string table — strings fed  |
| process_blacklist | `0x180094000` | adll | 1. adll — process / tool name blacklist (17 entr | `0x180094000 – 0x180096400`. |
| process_blacklist | `0x180094dfe` | adll | 1. adll — process / tool name blacklist (17 entr | 15 / PCHunter64 / kernel toolkit / 0xfdce1 / 0x1800ff2e1 / 0x180094dfe / lea rdx, [rip+0x6a4dc] |
| process_blacklist | `0x180094e63` | adll | 1. adll — process / tool name blacklist (17 entr | 14 / LiveKD / kernel debugger / 0xfd9d2 / 0x1800fefd2 / 0x180094e63 / lea rdx, [rip+0x6a168] |
| process_blacklist | `0x180094ec8` | adll | 1. adll — process / tool name blacklist (17 entr | 8 / Global Hack / multipurpose / 0xfd492 / 0x1800fea92 / 0x180094ec8 / lea rdx, [rip+0x69bc3] |
| process_blacklist | `0x18009545a` | adll | 1. adll — process / tool name blacklist (17 entr | 5 / Xenos Injector / DLL injector / 0xfd172 / 0x1800fe772 / 0x18009545a / lea rdx, [rip+0x69311] |
| process_blacklist | `0x180095565` | adll | 1. adll — process / tool name blacklist (17 entr | 9 / WinDbg / kernel debugger / 0xfd5e3 / 0x1800febe3 / 0x180095565 / lea rdx, [rip+0x69677] |
| process_blacklist | `0x1800955b8` | adll | 1. adll — process / tool name blacklist (17 entr | 4 / VirtualHardwares / tool / 0xfd132 / 0x1800fe732 / 0x1800955b8 / lea rdx, [rip+0x69173] |
| process_blacklist | `0x18009560b` | adll | 1. adll — process / tool name blacklist (17 entr | 6 / Windows Kernel Explorer / kernel ins. / 0xfd225 / 0x1800fe825 / 0x18009560b / lea rdx, [rip+0x69 |
| process_blacklist | `0x180095a28` | adll | 1. adll — process / tool name blacklist (17 entr | 13 / WIN64AST / kernel toolkit / 0xfd952 / 0x1800fef52 / 0x180095a28 / lea rdx, [rip+0x69523] |
| process_blacklist | `0x180095a69` | adll | 1. adll — process / tool name blacklist (17 entr | 10 / Moonlight Engine / internal cheat / 0xfd687 / 0x1800fec87 / 0x180095a69 / lea rdx, [rip+0x69217 |
| process_blacklist | `0x180095aaa` | adll | 1. adll — process / tool name blacklist (17 entr | 3 / Iuebesks / tool / 0xfd129 / 0x1800fe729 / 0x180095aaa / lea rdx, [rip+0x68c78] |
| process_blacklist | `0x180095aeb` | adll | 1. adll — process / tool name blacklist (17 entr | 11 / Cheat Engine / memory editor / 0xfd698 / 0x1800fec98 / 0x180095aeb / lea rdx, [rip+0x691a6] |
| process_blacklist | `0x180095b2c` | adll | 1. adll — process / tool name blacklist (17 entr | 7 / Process Hacker / process hacker / 0xfd23d / 0x1800fe83d / 0x180095b2c / lea rdx, [rip+0x68d0a] |
| process_blacklist | `0x180095b6d` | adll | 1. adll — process / tool name blacklist (17 entr | 16 / PowerTool X64 / kernel toolkit / 0xfdd32 / 0x1800ff332 / 0x180095b6d / lea rdx, [rip+0x697be] |
| process_blacklist | `0x180095bef` | adll | 1. adll — process / tool name blacklist (17 entr | 17 / WinD64 / debugger family / 0xfdd46 / 0x1800ff346 / 0x180095bef / lea rdx, [rip+0x69750] |
| process_blacklist | `0x180095c6c` | adll | 1. adll — process / tool name blacklist (17 entr | xref @ .text:0x180095c6c  (lea rdx) |
| process_blacklist | `0x180095db7` | adll | 1. adll — process / tool name blacklist (17 entr | 2 / VirtualBox Exploit / VM-exploit tool / 0xfd01c / 0x1800fe61c / 0x180095db7 / lea rdx, [rip+0x688 |
| process_blacklist | `0x180095df8` | adll | 1. adll — process / tool name blacklist (17 entr | 1 / HideToolz / process hider / 0xfcea7 / 0x1800fe4a7 / 0x180095df8 / lea rdx, [rip+0x686a8] |
| process_blacklist | `0x180095e7a` | adll | 1. adll — process / tool name blacklist (17 entr | 12 / CPU-Z / hardware ID / 0xfd90b / 0x1800fef0b / 0x180095e7a / lea rdx, [rip+0x6908a] |
| process_blacklist | `0x180096400` | adll | TL;DR | **adll** (preflight loader) / **17** (tool/process-name class) / Passive string table — strings fed  |
| process_blacklist | `0x180096400` | adll | 1. adll — process / tool name blacklist (17 entr | `0x180094000 – 0x180096400`. |
| process_blacklist | `0x1800964aa` | adll | 4. AV / EDR awareness in adll (NOT a cheat black | L"EasyAntiCheat_EOS_Setup.exe" / 0xfe7be / 0x1800ffdbe / 0x1800964aa / self (installer) |
| process_blacklist | `0x1800e88a0` | adll | 4. AV / EDR awareness in adll (NOT a cheat black | immediately before an `0x1800e88a0` call (common cleanup helper). This is |
| process_blacklist | `0x1800f7b80` | adll | 1. adll — process / tool name blacklist (17 entr | .rdata:0x1800f7b80   "Please unload {0} before starting the game" |
| process_blacklist | `0x1800fe400` | adll | 1. adll — process / tool name blacklist (17 entr | `0x1800fe400 – 0x1800ff400`. All xrefs are `lea rdx, [rip+disp32]` in `.text` |
| process_blacklist | `0x1800fe4a7` | adll | 1. adll — process / tool name blacklist (17 entr | 1 / HideToolz / process hider / 0xfcea7 / 0x1800fe4a7 / 0x180095df8 / lea rdx, [rip+0x686a8] |
| process_blacklist | `0x1800fe61c` | adll | 1. adll — process / tool name blacklist (17 entr | 2 / VirtualBox Exploit / VM-exploit tool / 0xfd01c / 0x1800fe61c / 0x180095db7 / lea rdx, [rip+0x688 |
| process_blacklist | `0x1800fe729` | adll | 1. adll — process / tool name blacklist (17 entr | 3 / Iuebesks / tool / 0xfd129 / 0x1800fe729 / 0x180095aaa / lea rdx, [rip+0x68c78] |
| process_blacklist | `0x1800fe732` | adll | 1. adll — process / tool name blacklist (17 entr | 4 / VirtualHardwares / tool / 0xfd132 / 0x1800fe732 / 0x1800955b8 / lea rdx, [rip+0x69173] |
| process_blacklist | `0x1800fe772` | adll | 1. adll — process / tool name blacklist (17 entr | 5 / Xenos Injector / DLL injector / 0xfd172 / 0x1800fe772 / 0x18009545a / lea rdx, [rip+0x69311] |
| registry_watchlist | `0x18007ee77` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007ee77: mov   r10, qword ptr [rip + 0x7ca12]     ; encrypted fn ptr |
| registry_watchlist | `0x18007ee7e` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007ee7e: sub   r10, rax                           ; decrypt |
| registry_watchlist | `0x18007ee81` | adll | 3.1 adll opened registry key (`.rdata`) | xref / 0x18007ee81: lea rcx, [rip + 0x813d0]` → `0x180100258` **(OK)** |
| registry_watchlist | `0x18007ee81` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007ee81: lea   rcx, [rip + 0x813d0]               ; rcx = L"Software\Wow6432Node\EasyAntiCheat_E |
| registry_watchlist | `0x18007ee88` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007ee88: lea   rdx, [rsp + 0x920]                 ; rdx = phkResult |
| registry_watchlist | `0x18007ee98` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007ee98: call  r10                                ; -> RegOpenKeyExW(HKLM, rcx, 0, KEY_*, &handl |
| registry_watchlist | `0x18007ee9b` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007ee9b: test  eax, eax |
| registry_watchlist | `0x18007eea2` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007eea2: jne   0x18007f605                        ; error path |
| registry_watchlist | `0x18007ef05` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007ef05: lea   rdx, [rsp + 0x5d0]                 ; rdx = lpData (value buffer) |
| registry_watchlist | `0x18007ef0c` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007ef0c: lea   r8,  [rip + 0x80f53]               ; r8  = L"ErrRpt_ServiceState" |
| registry_watchlist | `0x18007ef13` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007ef13: mov   rdx, r12 |
| registry_watchlist | `0x18007ef19` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007ef19: call  rax                                ; -> RegQueryValueExW |
| registry_watchlist | `0x18007f605` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18007eea2: jne   0x18007f605                        ; error path |
| registry_watchlist | `0x1800ffe44` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1800ffe44  ErrRpt_GameState |
| registry_watchlist | `0x1800ffe66` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | Target of second `lea` resolves to `0x1800ffe66 = L"ErrRpt_ServiceState"` |
| registry_watchlist | `0x1800ffe8e` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1800ffe8e  ErrRpt_GameCrashExitTime |
| registry_watchlist | `0x1800ffec0` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1800ffec0  ErrRpt_LastInitTime |
| registry_watchlist | `0x1800ffee8` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1800ffee8  ErrRpt_GameCrashCreateTime |
| registry_watchlist | `0x180100022` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x180100022  No localization directory specified |
| registry_watchlist | `0x18010006a` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18010006a  ErrRpt_LastInitSandboxId |
| registry_watchlist | `0x18010009c` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18010009c  ErrRpt_LastInitDeploymentId |
| registry_watchlist | `0x1801000d4` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1801000d4  ErrRpt_LastProductId |
| registry_watchlist | `0x1801000fe` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1801000fe  ErrRpt_LastInitProductId |
| registry_watchlist | `0x180100130` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x180100130  ErrRpt_GameCrashProductId |
| registry_watchlist | `0x180100164` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x180100164  ErrRpt_LastInitBuildId |
| registry_watchlist | `0x180100258` | adll | 3.1 adll opened registry key (`.rdata`) | VA / 0x180100258 |
| registry_watchlist | `0x1801002a6` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1801002a6  U82W_ERROR  (not a reg value — just nearby) |
| registry_watchlist | `0x1801002bc` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1801002bc  ErrRpt_GameCrashPID |
| registry_watchlist | `0x180100322` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x180100322  ErrRpt_GameCrashInfo09 |
| registry_watchlist | `0x180100350` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x180100350  ErrRpt_GameCrashInfo08 |
| registry_watchlist | `0x18010037e` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18010037e  ErrRpt_GameCrashInfo07 |
| registry_watchlist | `0x1801003be` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1801003be  ErrRpt_GameCrashInfo14 |
| registry_watchlist | `0x1801003ec` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1801003ec  ErrRpt_GameCrashInfo13 |
| registry_watchlist | `0x18010041a` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x18010041a  ErrRpt_LastInitInfo2 |
| registry_watchlist | `0x180100456` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x180100456  ErrRpt_GameCrashInfo12 |
| registry_watchlist | `0x180100484` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x180100484  ErrRpt_LastInitInfo1 |
| registry_watchlist | `0x1801004ae` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1801004ae  ErrRpt_GameCrashInfo11 |
| registry_watchlist | `0x1801004dc` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x1801004dc  ErrRpt_GameCrashInfo01 |
| registry_watchlist | `0x180100514` | adll | 3.2 Disassembled call site (RegOpenKey + RegQuer | 0x180100514  ErrRpt_GameCrashInfo10 |
| registry_watchlist | `0x140000000` | driver | DETECTION_registry_watchlist — byte-verified reg | Image bases: driver / launcher `0x140000000`; bdll / adll / eossdk |
| syscall_resolution | `0x180000000` | bdll | Headline findings | - Binary: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll` (24,245,760 bytes, Win64 PE, ImageBas |
| syscall_resolution | `0x180001000` | bdll | Headline findings | - **106** in named section `.text` (VA `0x180001000` -- `0x180292C00`). |
| syscall_resolution | `0x18001916b` | bdll | Full 237-site catalog | 0x18001916b / .text /  / (no-disasm; VMP-mutated) |
| syscall_resolution | `0x18002701c` | bdll | Enclosing function (contains syscall `0x18002741 | `.pdata` RUNTIME_FUNCTION: begin=`0x18002701C`, end=`0x180027588` (3 syscall sites: `0x1800272F7`, ` |
| syscall_resolution | `0x18002701c` | bdll | What b.dll does syscall --- known-with-high-conf | - **Group C** (2 sites `0x180027410`/`0x180027578`): function `0x18002701C..0x180027588` wraps 3 sys |
| syscall_resolution | `0x180027028` | bdll | Enclosing function (contains syscall `0x18002741 | 0x180027028: sub   rsp, 0x78 |
| syscall_resolution | `0x18002702c` | bdll | Enclosing function (contains syscall `0x18002741 | 0x18002702c: mov   r14, r9 |
| syscall_resolution | `0x18002702f` | bdll | Enclosing function (contains syscall `0x18002741 | 0x18002702f: mov   r12, r8 |
| syscall_resolution | `0x180027032` | bdll | Enclosing function (contains syscall `0x18002741 | 0x180027032: mov   r15, rcx |
| syscall_resolution | `0x180027035` | bdll | Enclosing function (contains syscall `0x18002741 | 0x180027035: movabs rbx, 0xe0211ee3e2069580   ; per-function salt (1 occurrence file-wide) |
| syscall_resolution | `0x18002703f` | bdll | Enclosing function (contains syscall `0x18002741 | 0x18002703f: movabs rax, 0x94d049bb133111eb   ; WYHASH multiplier (1973 occurrences) |
| syscall_resolution | `0x180027049` | bdll | Enclosing function (contains syscall `0x18002741 | 0x180027049: mov   r8,  rdx |
| syscall_resolution | `0x18002704c` | bdll | Enclosing function (contains syscall `0x18002741 | 0x18002704c: imul  r8,  rax                    ; wy_mix1 |
| syscall_resolution | `0x180027050` | bdll | Enclosing function (contains syscall `0x18002741 | 0x180027050: mov   rsi, r8 |
| syscall_resolution | `0x180027053` | bdll | Enclosing function (contains syscall `0x18002741 | 0x180027053: shr   rsi, 0x20 |
| syscall_resolution | `0x180027057` | bdll | Enclosing function (contains syscall `0x18002741 | 0x180027057: mov   rcx, r8 |
| syscall_resolution | `0x18002705a` | bdll | Enclosing function (contains syscall `0x18002741 | 0x18002705a: shr   rcx, 0x3c |
| syscall_resolution | `0x18002705e` | bdll | Enclosing function (contains syscall `0x18002741 | 0x18002705e: shr   rsi, cl                     ; variable shift by top 4 bits (Wyhash) |
| syscall_resolution | `0x180027061` | bdll | Enclosing function (contains syscall `0x18002741 | 0x180027061: xor   rsi, r8 |
| syscall_resolution | `0x180027064` | bdll | Enclosing function (contains syscall `0x18002741 | 0x180027064: imul  rsi, rax                    ; wy_mix2 |
| syscall_resolution | `0x180027068` | bdll | Enclosing function (contains syscall `0x18002741 | 0x180027068: xor   rsi, rdx                    ; rsi = Wyhash(arg2) |
| syscall_resolution | `0x1800272f7` | bdll | Enclosing function (contains syscall `0x18002741 | `.pdata` RUNTIME_FUNCTION: begin=`0x18002701C`, end=`0x180027588` (3 syscall sites: `0x1800272F7`, ` |
| syscall_resolution | `0x1800272f7` | bdll | Taxonomy of 237 sites | **B** -- stack-slot constants / 7 / imul reg, [rsp+N]; xor reg, [rsp+N]`. Slots are written earlier  |
| syscall_resolution | `0x1800272f7` | bdll | Full 237-site catalog | 0x1800272f7 / .text /  / imul ebp, dword ptr [rsp + 0x38]; xor ebp, dword ptr [rsp + 0x34]; xor edx, |
| syscall_resolution | `0x1800273c0` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273c0: mov    rax, qword ptr [rip + 0x2cf509]   ; load encrypted ptr from rdata @ 0x1802F68D0 |
| syscall_resolution | `0x1800273c7` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273c7: sub    rax, qword ptr [rsp + 0x50]       ; rax -= stack cookie --> true FN_A target |
| syscall_resolution | `0x1800273cc` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273cc: mov    r8,  qword ptr [rsp + 0x40] |
| syscall_resolution | `0x1800273d1` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273d1: call   rax                                ; FN_A(rcx=r14, rdx=[rsp+0x48], r8=[rsp+0x40] |
| syscall_resolution | `0x1800273d3` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273d3: mov    ebx, eax                           ; K = FN_A return |
| syscall_resolution | `0x1800273d5` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273d5: mov    rax, qword ptr [rip + 0x2cf4fc]   ; second encrypted ptr |
| syscall_resolution | `0x1800273dc` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273dc: sub    rax, qword ptr [rsp + 0x60] |
| syscall_resolution | `0x1800273e1` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273e1: mov    rcx, r14 |
| syscall_resolution | `0x1800273e4` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273e4: mov    rdx, qword ptr [rsp + 0x48] |
| syscall_resolution | `0x1800273e9` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273e9: call   rax                                ; FN_B (return discarded by subsequent imul e |
| syscall_resolution | `0x1800273eb` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273eb: imul   ecx, esi, 0xc2957e66               ; SSN arithmetic: V = esi |
| syscall_resolution | `0x1800273f1` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273f1: xor    ecx, 0xc183ecff |
| syscall_resolution | `0x1800273f7` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273f7: imul   ecx, ebx                           ; K mixed in |
| syscall_resolution | `0x1800273fa` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x1800273fa: imul   eax, esi, 0x978a3752 |
| syscall_resolution | `0x180027400` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x180027400: xor    eax, ecx |
| syscall_resolution | `0x180027402` | bdll | Site 0x180027410 --- full byte-verified prologue | 0x180027402: xor    eax, 0xc13e8e7d                   ; eax = SSN |
| window_mutex_blacklist | `0x18000ff68` | adll | Evidence 4 — adll "Cheat Engine" string is a use | 180095b06  call 0x18000ff68         ; formatter (GUID/UUID-style, uses magic 0x94d049bb133111eb) |
| window_mutex_blacklist | `0x180092117` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | CreateEventW / 0x180092117 |
| window_mutex_blacklist | `0x180095aeb` | adll | Evidence 4 — adll "Cheat Engine" string is a use | One RIP-relative LEA xref: **VA 0x180095aeb** `lea rdx, [rip + 0x691a6]`. |
| window_mutex_blacklist | `0x18009bceb` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | produced by this idiom (excerpt from 0x18009bceb..0x18009bd0a): |
| window_mutex_blacklist | `0x18009bd0a` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | produced by this idiom (excerpt from 0x18009bceb..0x18009bd0a): |
| window_mutex_blacklist | `0x18009bd6d` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | OpenEventW / 0x18009bd6d, 0x18009bd89, 0x18009bdc0 |
| window_mutex_blacklist | `0x18009bd6d` | adll | Summary | - The only probe-shaped site anywhere is adll @ 0x18009bd6d..0x18009bea2: |
| window_mutex_blacklist | `0x18009bd89` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | OpenEventW / 0x18009bd6d, 0x18009bd89, 0x18009bdc0 |
| window_mutex_blacklist | `0x18009bdc0` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | OpenEventW / 0x18009bd6d, 0x18009bd89, 0x18009bdc0 |
| window_mutex_blacklist | `0x18009bdcb` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | `qword ptr [rcx+0xd8]` (0x18009bdcb, 0x18009bead) — two slots on the |
| window_mutex_blacklist | `0x18009bea2` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | OpenFileMappingW / 0x18009bea2 |
| window_mutex_blacklist | `0x18009bea2` | adll | Summary | - The only probe-shaped site anywhere is adll @ 0x18009bd6d..0x18009bea2: |
| window_mutex_blacklist | `0x18009bead` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | `qword ptr [rcx+0xd8]` (0x18009bdcb, 0x18009bead) — two slots on the |
| window_mutex_blacklist | `0x1800fec98` | adll | Evidence 4 — adll "Cheat Engine" string is a use | Found at raw 0xfd698 = VA 0x1800fec98 in adll `.rdata`: |
| window_mutex_blacklist | `0x180100ab0` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | kernel32!CreateEventW       IAT=0x180100ab0 |
| window_mutex_blacklist | `0x180100b20` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | kernel32!OpenEventW         IAT=0x180100b20 |
| window_mutex_blacklist | `0x180100b28` | adll | Evidence 3 — adll: 3× OpenEventW + 1× OpenFileMa | kernel32!OpenFileMappingW   IAT=0x180100b28 |
| window_mutex_blacklist | `0x180095aeb` | driver | Summary | @ 0x1800fec98, xref 0x180095aeb) as a display string — the category |
| window_mutex_blacklist | `0x1800fec98` | driver | Summary | @ 0x1800fec98, xref 0x180095aeb) as a display string — the category |
| window_mutex_blacklist | `0x140060240` | launcher | EnumWindows call-site and its callback | 140065832  lea   rcx, [rip - 0x55f9]        ; rcx = callback = 0x140060240 |
| window_mutex_blacklist | `0x140060240` | launcher | Summary | - launcher's EnumWindows path (callback @ 0x140060240) filters by PID + |
| window_mutex_blacklist | `0x14006026d` | launcher | Evidence 1 — launcher: EnumWindows + GetWindowTh | - `GetWindowThreadProcessId`: 0x14006026d |
| window_mutex_blacklist | `0x140060287` | launcher | Evidence 1 — launcher: EnumWindows + GetWindowTh | - `IsWindowVisible`   : 0x140060287, 0x1400b6335 |
| window_mutex_blacklist | `0x14006029c` | launcher | EnumWindows call-site and its callback | 140060258  je    0x14006029c |
| window_mutex_blacklist | `0x14006029e` | launcher | EnumWindows call-site and its callback | 14006027e  je    0x14006029e |
| window_mutex_blacklist | `0x140065832` | launcher | EnumWindows call-site and its callback | VA 0x140065832..0x140065844: |
| window_mutex_blacklist | `0x14006583e` | launcher | Evidence 1 — launcher: EnumWindows + GetWindowTh | - `EnumWindows`       : 0x14006583e (sole xref) |
| window_mutex_blacklist | `0x140065844` | launcher | EnumWindows call-site and its callback | VA 0x140065832..0x140065844: |
| window_mutex_blacklist | `0x1400b6335` | launcher | Evidence 1 — launcher: EnumWindows + GetWindowTh | - `IsWindowVisible`   : 0x140060287, 0x1400b6335 |
| window_mutex_blacklist | `0x1400e59e0` | launcher | EnumWindows call-site and its callback | call 0x1400e59e0) — again standard string handling of its own window |
| window_mutex_blacklist | `0x140197419` | launcher | Evidence 1 — launcher: EnumWindows + GetWindowTh | - `GetWindowTextLengthW`: 0x140197419 |
| window_mutex_blacklist | `0x140197419` | launcher | EnumWindows call-site and its callback | The two other window-text calls (`GetWindowTextLengthW` @0x140197419, |
| window_mutex_blacklist | `0x140197471` | launcher | Evidence 1 — launcher: EnumWindows + GetWindowTh | - `GetWindowTextW`    : 0x140197471 |
| window_mutex_blacklist | `0x140197471` | launcher | EnumWindows call-site and its callback | `GetWindowTextW` @0x140197471, back-to-back) read a window's title into a |

_(971 further cross-binary rows elided; capped at 40 per category.)_

## What this bridge resolves vs. what remains

**Resolved now (static, byte-level):**

- All svc detection VAs in the dispatcher range `[0x00413440, 0x004137e0)` are bound to a specific Stage-1b
  `case_id` and therefore to a specific `AntiCheat.*` event.
- All svc detection VAs within `0x2000` of one of the 5 known
  producer sites are flagged as 'likely emits via that path' but
  without a specific event id (the id argument is non-immediate at
  wrapper caller `0x0042b770`, so it cannot be statically resolved).
- svc detection VAs that fall inside the event-string `.rdata`
  window are callouts into the event-name table itself.

**Not yet resolved (requires IOCTL-receive-handler carve):**

- Every detection VA in `driver`, `bdll`, `adll`, `launcher`, and
  `eossdk` emits a hashed numeric event-id over an in-process or
  cross-process channel.  The receive side in `svc.exe`
  dehashes/decodes that id into the per-case switch at
  `0x00413440`.  That decode step has not yet been carved; until
  it is, the numeric ids produced on the detection side cannot be
  mapped to concrete event names.
- Carving the receive handler requires: (a) locate the IOCTL
  reply reader in svc's main service loop, (b) walk from the
  reader to the `0x00413440` dispatcher through the hash decoder,
  (c) record the hash constant used to map numeric -> case_id.
  Once (c) is byte-verified, every driver/bdll numeric constant
  that feeds the IPC can be hashed statically and matched to a
  case_id and therefore to an `AntiCheat.*` event name.
