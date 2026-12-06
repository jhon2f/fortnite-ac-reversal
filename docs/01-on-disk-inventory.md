# 01 — On-disk inventory

**Last audit:** 2026-12-05. Byte-verified against installed-Fortnite-on-reference-host corpus (cycles 1-3). Current Fortnite build anchor `++Fortnite+Release-43.11-CL-60803671`, driver `TimeDateStamp 0x6AFBE7DD` (2026-11-20 20:06:21 UTC), latest-signed `FortniteClient-Win64-Shipping_EAC_EOS.exe` 2026-11-26.

Everything that ships, where to find it, and how to pull it safely.

Default Fortnite install root (Epic Games Launcher default):

```
C:\Program Files\Epic Games\Fortnite\
```

Substitute your own if different. Paths below assume this root.

---

## Classic EAC bundle

Path: `FortniteGame\Binaries\Win64\EasyAntiCheat\`

| File | What it is |
|-|-|
| `EasyAntiCheat.exe` | Launcher / service-bridge. Starts the service, opens the pipe, spawns the game. |
| `EasyAntiCheat_launcher.exe` | Alternate launcher used by newer paths. |
| `EasyAntiCheat_x64.dll` | User-mode agent injected into the game. The big one — most of EAC's intelligence lives here. |
| `EasyAntiCheat.sys` | Legacy (non-EOS) kernel driver. Current live signing leaf is **"Epic Games Inc."** (THP `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`, serial `098C9339B51A60B6D52F36B70B5FAAA7`, NotBefore 2026-02-02, NotAfter 2029-02-01; chain Epic → DigiCert G4 CodeSigning CA1 → DigiCert Trusted Root G4). The legacy "EasyAntiCheat Oy" leaf only survives on `EasyAntiCheat_EOS_Setup.exe` (expired 2026-10-29, still validates via DigiCert Timestamp Responder 2026 1). Live-verified cycle 3. |
| `Settings.json` | Per-title config. On current build the EOS variant lives at `FortniteGame\Binaries\Win64\EasyAntiCheat\Settings.json` (not `%AppData%`): 352 B, 10 flat string keys, 4 of which are boolean-as-string. Live-verified cycle 3. |
| `pbrules.bin` | Encrypted rules blob — current name. (Historical: `rules.bin`.) Container decodes to 41 sub-patterns organized in 19 outer parent records / 26 section-tagged groups across `.text`, `PAGE`, `PAGEKD` tags — not the "24-rule" figure that circulated in older community notes. See [03 — sig DB](03-sig-db.md). Byte-verified cycle 1 (G004). |
| `SplashScreen.png` | Version marker. Shape changes at build boundaries. |
| `Certificates\` | Pinned certs bundle + signer intermediates. |
| `easyanticheat_<locale>.txt` | Localized error strings. Great xref anchor for error-code reversing. |

---

## EAC-EOS bundle

Path: `FortniteGame\Binaries\Win64\EasyAntiCheat_EOS\`

| File | What it is |
|-|-|
| `EasyAntiCheat_EOS.exe` | EOS launcher variant. |
| `EasyAntiCheat_EOS_x64.dll` | EOS user-mode agent. |
| `EasyAntiCheat_EOS.sys` | EOS kernel driver. 46,171,808 bytes in the current build (SHA256 `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`, `TimeDateStamp 0x6AFBE7DD` = 2026-11-20 20:06:21 UTC). `DllCharacteristics` 0x01E0 (HIGH_ENTROPY_VA + DYNAMIC_BASE + FORCE_INTEGRITY + NX_COMPAT); `GUARD_CF` and `WDM_DRIVER` not set. `LoadConfig.GuardFlags` = 0x100 (IMAGE_GUARD_RF_INSTRUMENTED), `GuardCFFunctionCount` = 0 — CFG target table absent, CFG not enforced. Only static import is `FLTMGR.SYS!FltRegisterFilter`; everything else resolves via a VMProtect unpack stub. Historically smaller than the classic driver; current build is substantially larger. Byte-verified cycle 3. |
| `Certificates\` | Pinned certs (shared with EOS SDK's set). |
| `SplashScreen.png` | Version marker. |

See [09 — EOS variant delta](09-eos-variant.md) for what's actually different.

---

## Game binaries

Path: `FortniteGame\Binaries\Win64\`

| File | What it is |
|-|-|
| `FortniteClient-Win64-Shipping.exe` | Plain UE5 client. Still exists; doesn't go through the EAC launcher. |
| `FortniteClient-Win64-Shipping_EAC.exe` | EAC-protected launcher wrapper. This is what runs by default. |
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` | EOS variant launcher wrapper. |
| `FortniteLauncher.exe` | Pre-launcher. Issues session tokens, spawns the EAC wrapper. |

The shipping EXE is ~200+ MB. The RPC boundary between EAC and the game, server-authoritative check logic, UE5 anti-cheat integration — all lives here.

---

## System-wide EAC install

The EAC installer puts a shared copy outside the Fortnite tree:

```
C:\Program Files (x86)\EasyAntiCheat\
C:\Program Files (x86)\Common Files\EasyAntiCheat\
```

The shared install exists so multiple EAC-protected games can reuse one driver. Service layout on the current EOS build (live-verified cycle 3):

- **User-mode service `EasyAntiCheat_EOS`** — WIN32_OWN_PROCESS, 32-bit host (`WOW64 = 0x14C`), `DEMAND_START`, runs as `LocalSystem`. `PROTECTION_LEVEL = NONE` (not PPL), `SERVICE_SID_TYPE = NONE`, empty `RequiredPrivileges`, empty `FailureActions`, default inherited security descriptor. One non-default ACE `(A;;RPWPRC;;;WD)` grants Everyone `SERVICE_START | SERVICE_STOP | READ_CONTROL`, which is why the Epic Launcher can start/stop it without a UAC prompt.
- **Kernel service `EasyAntiCheat_EOSSys`** — does **not** exist in the registry at rest. The EOS driver is loaded **transiently via `NtLoadDriver` at game launch** and unloaded on exit. Classic (non-EOS) builds still leave `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat` present as `SERVICE_DEMAND_START`.
- **Cross-reboot anchors** in `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS`:
  - `ErrRpt_LastInitInfo1` = `0xFFFFF80674450000` — last driver kernel base VA, survives reboot.
  - `ErrRpt_LastInitInfo2` = `0x02C57000` — loaded image size.
  - `Attestation\QuoteKeyStatus` = `0x2` (TPM AIK provisioned), `QuoteKeyStatusCode` = `0x0` (`TPM_RC_SUCCESS`).
- **AppCompatCache** (Win11 10ts format, 567 entries) is a passive SYSTEM-readable cross-reboot evidence surface EAC can mine on next launch.

---

## Runtime-dropped — the real user-mode scanner (current build)

**Not in the bundled files above.** On the current EAC-EOS build, a user-mode stub DLL is **dropped at runtime** to `system32` with a randomized name:

```
C:\Windows\System32\eac_usermode_<13-digit-random>.dll
```

Byte-verified attributes (cycle 1 G001 / G010 / G031, cycle 3 live):

- **Size / hash:** 21,432 bytes, SHA256 `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`. Identical bytes across sessions; only the 13-digit filename component rotates.
- **Rotation cadence is service-driven, not timer-driven.** With the `EasyAntiCheat_EOS` service stopped, the drop stayed untouched for ≥127 s of live observation (cycle 3). The name rotates on service / session transitions, not on a background timer.
- **Signed** by `EasyAntiCheat Oy` via `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` — the legacy signer; the newer first-party Epic PE chain does not cover this stub.
- **Loaded by the game process** via the usual loader path — [unverified against current corpus — the "manual-map, no LDR entry" claim carried over from prior community notes has not been reproduced on the current build; the stub is a signed DLL whose entry is reachable by ordinary resolution].
- **Trampoline surface:** eight `Nt*VirtualMemory` hooks (`NtAllocateVM`, `NtReadVM`, `NtWriteVM`, `NtProtectVM`, `NtQueryVM`, `NtFreeVM`, `NtFlushVM`, `NtSetInformationVM`) at local trampoline VAs `0x1800020e3 / 0x180002207 / 0x1800022ff / 0x1800023f7 / 0x18000250e / 0x1800025ea / 0x1800026d9 / 0x1800027f6`.
- **IPC dispatcher** at VA `0x180002902`: opens `\\.\EasyAntiCheat_EOS` via `CreateFileW` on every call (no handle caching), issues IOCTL `0x22E043` (`FILE_DEVICE_UNKNOWN`, access `R/W`, function `0x810`, `METHOD_NEITHER`) passing a 40-byte record as *both* input and output, then async-closes the handle via `QueueUserWorkItem(NtClose)`.
- **Trampoline semantic is "log-and-arbitrate":** build the 40-byte record, submit via IOCTL `0x22E043`, inspect the returned status byte. If `al != 0` the driver has written an override at `[rsp+0x38] / [rsp+0x48]` and the real `ntdll` syscall is **never** executed; if `al == 0` the shim forwards to a cached real `ntdll` function pointer. The previous community claim that IOCTL `0x22E043` was an inline/constant-reply probe is refuted — it is the `Nt*VirtualMemory` arbitrate channel.
- **State globals:** one 32-bit in-flight counter at `0x18000406c` is shared across all 24 `lock inc` / `lock dec` sites — *not* per-API as earlier notes claimed. One global bypass byte at `0x180004068`.
- The on-disk `EasyAntiCheat_EOS_x64.dll` in the Fortnite bundle still boots the EOS agent path; the dropped stub is the Nt-VM arbitrate shim rather than a "forwarder for the real scanner."

**Implication for research:** the 21,432-byte stub is small enough to copy whole before service rotation. Pair it with a dump of the EOS user-mode agent from the live game process (see [04 user-mode agent](04-user-mode-agent.md)) for a complete picture — the stub handles the kernel-arbitrated VM-syscall surface; the agent carries the scanner logic. Historical community reference: UC thread 772331 (MichButChina + yardiuu, Sept 2026); the "manual-mapped, no-LDR, forwarder-only" framing from that thread predates the cycle-3 live binary and should be treated as unverified against the current drop.

---

## Historical — BattlEye (old Fortnite builds only)

Path: `FortniteGame\Binaries\Win64\BattlEye\`

- `BEService.exe`, `BEClient_x64.dll`, `BEDaisy.sys`, `BEServer.dll`
- `Config\`, `Logs\`

Not shipping anymore. Only relevant if you're auditing a pre-2022 ban wave.

---

## Pulling files safely

Three rules.

**1. Stop the user-mode service first** so you don't race EAC's self-update. On the EOS build it's `EasyAntiCheat_EOS`; the legacy name `EasyAntiCheat` only applies to pre-EOS installs. Thanks to the non-default `(A;;RPWPRC;;;WD)` ACE on the SCM SDDL, no UAC elevation is required:

```powershell
sc stop EasyAntiCheat_EOS    # EOS build (current)
sc stop EasyAntiCheat        # legacy, if present
```

Then copy. Note that the kernel driver has no persistent service entry on the EOS build — it is loaded transiently via `NtLoadDriver` at game launch, so stopping the user-mode service is sufficient at rest.

**2. Hash everything before you touch it.**

```powershell
Get-ChildItem *.dll,*.sys,*.exe,*.bin | ForEach-Object { 
    "$($_.Name)  $((Get-FileHash $_.FullName -Algorithm SHA256).Hash)"
} | Out-File hashes.txt
```

Or with `certutil`:

```powershell
for %f in (*.dll *.sys *.exe *.bin) do @(
    certutil -hashfile "%f" SHA256 | findstr /v ":" >> hashes.txt && echo %f >> hashes.txt
)
```

**3. Keep two copies.** One you reverse. One you never touch. If EAC's service wakes up (or if you forget and launch Fortnite), the service will overwrite your working copies silently. The clean copy is your safety net.

---

## Sigcheck for version metadata

For each binary, grab the full metadata trail — signer, signing date, product version, file description:

```powershell
sigcheck -a -h EasyAntiCheat_x64.dll
```

Sign dates narrow the version window. Thumbprints identify which signing cert generation produced this build — current live leaf is `Epic Games Inc.` THP `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8` (serial `098C9339B51A60B6D52F36B70B5FAAA7`, NotBefore 2026-02-02, NotAfter 2029-02-01), chaining `DigiCert G4 CodeSigning CA1 → DigiCert Trusted Root G4`, timestamped by `DigiCert Timestamp Responder 2026 1` under CAB-F policy OID `2.23.140.1.3`. The legacy `EasyAntiCheat Oy` leaf only survives on `EasyAntiCheat_EOS_Setup.exe` and on the dropped `eac_usermode_<rand>.dll` — any other binary presenting it is either stale or spoofed. One HSM-backed EV code-signing key signs all six first-party Epic PEs. (Live-verified cycle 3.)

Build provenance per toolchain (cycle 2 META10, byte-verified):

- **`EOSSDK-Win64-Shipping.dll`** — MSVC `link.exe`. Leaks Perforce changelist `59613098@Fortnite` in `VERSIONINFO`. Latest signed 2026-11-09, SHA256 `35D96029…635B60`, 47,891,344 bytes.
- **Driver / service / launcher** — `lld-link`. ASCII `LLD PDB.` (`4C 4C 44 20 50 44 42 2E`) appears in the RSDS-GUID tail.
- **`bdll` / `adll`** — post-stripped, null RSDS GUID. `bdll` is unsigned and loaded from service ciphertext at runtime.
- **Launcher signing anomaly:** 20 d 18 h delay between `TimeDateStamp` and the signature's timestamp — flagged, cause unknown.
- **Section-name stripping:** zero VMProtect section-name hits across all seven first-party binaries. Section names are stripped everywhere, which makes `peview`-style section-based triage useless; rely on byte signatures of the VMP entry stubs instead.

---

## What to pull from the running system

Beyond on-disk files, three sources worth capturing at session start:

1. **Full registry dump** of the user-mode service `HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS` (and `…\EasyAntiCheat` on legacy installs): `ImagePath`, `Start`, `Type`, `FailureActions`, SCM SDDL. Also dump `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS` for the `ErrRpt_LastInitInfo1/2` and `Attestation\QuoteKey*` values. The EOS kernel service (`EasyAntiCheat_EOSSys`) only exists in the registry while Fortnite is running.

2. **Loaded driver list at a point in time:**

   ```powershell
   driverquery /v /fo csv > drivers.csv
   ```

   Useful to document the "what drivers were present during the session" baseline.

3. **Live network capture during launch → match → quit.** Wireshark + SSLKEYLOGFILE (works for your own browser; EAC pins its own cert so you need to patch the pin per [08 — protection stack](08-protection-stack.md) before mitmproxy can MITM EAC's traffic).

---

## Runtime-only fetches (module CDN)

EAC downloads auxiliary scanner modules at runtime via `REMOTE_MODULE_LOAD` pipe opcodes. These never appear in the installer. Capture them two ways:

- **Pipe tap.** Dump pipe frames from inside the game process; see [05 — pipe protocol](05-pipe-protocol.md).
- **CDN tap.** Fiddler/mitmproxy on `modules-cdn.eac-prod.on.epicgames.com` after patching EAC's pin check.

Both routes get you the signed module bytes; the pipe is lower effort if you're already inside the agent.

---

**Next:** [02 — Kernel driver](02-kernel-driver.md)
