# BINARIES_PIN_MANIFEST

Hash-pinned authoritative copies of the EAC-EOS launch chain binaries
referenced throughout the dossier. Drift defense: every future "the
launcher does X" / "EOSSDK exports Y" claim in this repo is verifiable
against the exact bytes pinned here.

- **Pin root:** `C:\Users\user\Downloads\eac\binaries\`
- **Captured:** 2026-12-05
- **Gaps closed:** G003 (EOSSDK + launcher pinning). G001 handoff
  (`eac_usermode_stub.dll`) co-landed in the same directory and is
  included below for completeness.
- **Hash algorithm:** SHA-256 (via `certutil -hashfile <path> SHA256`).
- **Byte equivalence:** post-copy re-hash of each pin matched the
  source hash exactly (0 bytes drift).

---

## Summary table

| # | Component                                   | Source path                                                                                                       | Pin path                                                                              | Size (bytes) | SHA-256                                                              | Source mtime (UTC)       | Pinned at (UTC)          | Gap  |
|---|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|--------------|----------------------------------------------------------------------|--------------------------|--------------------------|------|
| 1 | EOSSDK-Win64-Shipping.dll                   | `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`                      | `C:\Users\user\Downloads\eac\binaries\EOSSDK-Win64-Shipping.dll`                     | 47,839,632   | `7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2`   | 2026-11-25T08:07:49Z     | 2026-12-05T18:47:43Z     | G003 |
| 2 | FortniteClient-Win64-Shipping_EAC_EOS.exe   | `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe`      | `C:\Users\user\Downloads\eac\binaries\FortniteClient-Win64-Shipping_EAC_EOS.exe`     | 5,210,040    | `ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b`   | 2026-11-25T08:07:54Z     | 2026-12-05T18:47:43Z     | G003 |
| 3 | eac_usermode_stub.dll (rotating, aliased)   | `C:\Windows\System32\eac_usermode_5382141413745.dll` *(rotating basename at capture)*                             | `C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll`                         | 21,432       | `052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112`   | 2026-12-03T08:34:46Z     | 2026-12-05T18:47:07Z     | G001 |

---

## 1. EOSSDK-Win64-Shipping.dll

Epic Online Services SDK, the game-side half of the EOS AntiCheat
IPC contract that `EAC_EOS.sys` + `EasyAntiCheat_EOS.dll` talk to.
The dossier's 67 `EOS_AntiCheat_*` API enumeration is sourced from
this exact binary.

- **Source path:** `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- **Pin path:** `C:\Users\user\Downloads\eac\binaries\EOSSDK-Win64-Shipping.dll`
- **Size on disk:** `47,839,632` bytes (45.62 MiB)
- **SHA-256:** `7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2`
- **Source mtime (UTC):** `2026-11-25T08:07:49Z`
- **Pin mtime  (UTC):** `2026-12-05T18:47:43Z`
- **PE identity:**
  - `IMAGE_FILE_HEADER.Machine` = `0x8664` (AMD64)
  - `IMAGE_FILE_HEADER.TimeDateStamp` = `1792779917` → `2026-10-23T18:25:17Z`
  - `IMAGE_FILE_HEADER.NumberOfSections` = `10`
  - `IMAGE_OPTIONAL_HEADER.Subsystem` = `3` (WINDOWS_CUI)
  - `IMAGE_OPTIONAL_HEADER.SizeOfImage` = `48,832,512` (0x2E95000)
  - `IMAGE_OPTIONAL_HEADER.AddressOfEntryPoint` = `0x1a6d9f0`
  - `DataDirectory[IMAGE_DIRECTORY_ENTRY_SECURITY]` = `RVA 0x2d9a600` size `21,392` (Authenticode present)
  - Export directory `Name` = `EOSSDK-Win64-Shipping.dll`, `NumberOfFunctions` = `1086`
  - Delay-import descriptor count = `6`
- **VERSIONINFO:**
  - `CompanyName`      = `Epic Games, Inc.`
  - `ProductName`      = `Epic Online Services SDK`
  - `InternalName`     = `Epic Online Services SDK`
  - `OriginalFilename` = `EOSSDK-Win64-Shipping.dll`
  - `ProductVersion`   = `1.20.4310.0-59613098@Fortnite`
- **Cross-ref:**
  - `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` §G003 — this file closes it.
  - `EOSSDK_DELAY_IMPORT_STUB_ANALYSIS.md` — delay-import plumbing on this binary.
  - `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` line 42 — "67 `EOS_AntiCheat_*` APIs enumerated" (anchored to this binary's export table).

## 2. FortniteClient-Win64-Shipping_EAC_EOS.exe

The EAC-EOS bootstrapper launcher. Spawned by Fortnite to stand up
`EAC_EOS.sys`, map `EasyAntiCheat_EOS.dll`, and pre-flight the game
process. DigiCert G4 PEM at file offset `0x35e42c` (per
`AUDIT_2026-12-05_MASTER_GAP_REPORT.md` line 41) sits inside this
exact binary.

- **Source path:** `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe`
- **Pin path:** `C:\Users\user\Downloads\eac\binaries\FortniteClient-Win64-Shipping_EAC_EOS.exe`
- **Size on disk:** `5,210,040` bytes (4.97 MiB)
- **SHA-256:** `ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b`
- **Source mtime (UTC):** `2026-11-25T08:07:54Z`
- **Pin mtime  (UTC):** `2026-12-05T18:47:43Z`
- **PE identity:**
  - `IMAGE_FILE_HEADER.Machine` = `0x8664` (AMD64)
  - `IMAGE_FILE_HEADER.TimeDateStamp` = `1793187194` → `2026-10-28T11:33:14Z`
  - `IMAGE_FILE_HEADER.NumberOfSections` = `9`
  - `IMAGE_OPTIONAL_HEADER.Subsystem` = `2` (WINDOWS_GUI)
  - `IMAGE_OPTIONAL_HEADER.SizeOfImage` = `5,251,072` (0x502000)
  - `IMAGE_OPTIONAL_HEADER.AddressOfEntryPoint` = `0x2a37c0`
  - `DataDirectory[IMAGE_DIRECTORY_ENTRY_SECURITY]` = `RVA 0x4f5600` size `10,680` (Authenticode present)
  - No export table (executable).
  - Delay-import descriptor count = `0`
- **VERSIONINFO:**
  - `CompanyName`    = `Epic Games, Inc.`
  - `ProductName`    = `Easy Anti-Cheat Bootstrapper (EOS)`
  - `InternalName`   = `Easy Anti-Cheat Bootstrapper (EOS)`
  - `ProductVersion` = `2.0.0`
- **Cross-ref:**
  - `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` §G003 — this file closes it.
  - `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` line 41 — "DigiCert G4 PEM embedded at file 0x35e42c" (file offset refers to this binary; 0x35e42c = 3,531,308 < 5,210,040 size, so offset is in-range).

## 3. eac_usermode_stub.dll (G001 handoff, rotating → stable alias)

Live user-mode stub DLL loaded into the game process by the EAC
service. The on-disk filename rotates between sessions (per the
dossier and per the current System32 listing — multiple
`eac_usermode_*.dll` basenames observed). This entry pins the
current session's byte image under the stable alias
`eac_usermode_stub.dll`, re-hashable forever regardless of future
rotation.

- **Source path (rotating basename at capture):** `C:\Windows\System32\eac_usermode_5382141413745.dll`
- **Pin path (stable alias):** `C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll`
- **Rotating basenames observed in System32 at pin time** (snapshot — set rotates):
  - `eac_usermode_5382141413745.dll`  *(this capture)*
  - `eac_usermode_2969293106727.dll`
  - `eac_usermode_359545614811.dll`
  - `eac_usermode_458736112379.dll`
  - `eac_usermode_487617582429.dll`
  - `eac_usermode_167843594496242.dll`
  - `eac_usermode_485212454814.dll`
- **Size on disk:** `21,432` bytes (20.93 KiB)
- **SHA-256:** `052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112`
- **Source mtime (UTC):** `2026-12-03T08:34:46Z`
- **Pin mtime  (UTC):** `2026-12-05T18:47:07Z`
- **PE identity:**
  - `IMAGE_FILE_HEADER.Machine` = `0x8664` (AMD64)
  - `IMAGE_FILE_HEADER.TimeDateStamp` = `1794893561` → `2026-11-17T05:32:41Z`
  - `IMAGE_FILE_HEADER.NumberOfSections` = `5`
  - `IMAGE_OPTIONAL_HEADER.Subsystem` = `2` (WINDOWS_GUI — but note the dossier records the stub as a user-mode DLL; subsystem on a DLL is informational only)
  - `IMAGE_OPTIONAL_HEADER.SizeOfImage` = `28,672` (0x7000)
  - `IMAGE_OPTIONAL_HEADER.AddressOfEntryPoint` = `0x1b28`
  - `DataDirectory[IMAGE_DIRECTORY_ENTRY_SECURITY]` = `RVA 0x2a00` size `10,680` (Authenticode present)
- **VERSIONINFO:**
  - `CompanyName`      = `EasyAntiCheat Oy`
  - `ProductName`      = `Easy Anti-Cheat (EOS)`
  - `InternalName`     = `eac_usermode.dll`
  - `OriginalFilename` = `eac_usermode.dll`
  - `FileVersion`      = `1, 0, 0, 0`
  - `ProductVersion`   = `1, 0, 0, 0`
- **Cross-ref:**
  - `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` §G001 — rotating-stub preservation (handoff binary landed; dossier `.md` deliverable still pending).
  - `EAC_USERMODE_STUB_ANALYSIS.md` — the per-session decode doc that this pin backs.
  - `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` line 43 — "8 ntdll Nt-virtual-memory hooks, log-and-arbitrate trampoline shape, filename rotation observed."

---

## Verification recipe (reproduce every row)

```bat
certutil -hashfile "C:\Users\user\Downloads\eac\binaries\EOSSDK-Win64-Shipping.dll" SHA256
certutil -hashfile "C:\Users\user\Downloads\eac\binaries\FortniteClient-Win64-Shipping_EAC_EOS.exe" SHA256
certutil -hashfile "C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll" SHA256
```

Expected output (any drift = a repo-level invariant violation,
escalate):

```
7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2
ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b
052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112
```

PE-identity re-verification (requires Python + pefile):

```
python C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\pe_meta.py
python C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\pe_identity.py
```

Both scripts live in the scratchpad; port into `extract/` before
reboot if you want them durable.

---

## Append protocol for future pins

1. `certutil -hashfile "<src>" SHA256`
2. Copy to `C:\Users\user\Downloads\eac\binaries\<name>`
3. `certutil -hashfile "<pin>" SHA256` — assert equals source hash.
4. Run the pefile metadata script, add a new section following the
   layout above (source path, pin path, size, SHA-256, mtimes, PE
   identity, VERSIONINFO, cross-ref).
5. Add a row to the summary table.
6. Never edit a prior row in place — if a binary is republished,
   add a new row; preserving prior hashes is the whole point.

---

## Scope note on `AI_STATE.md`

Per task rules (`C:\Users\user\Downloads\eac\CLAUDE.md`), shared
state files (`AI_STATE.md`, `AUDIT_2026-12-05_MASTER_GAP_REPORT.md`)
are owned by the consolidation phase. The three SHA-256 values above
are the canonical record of these binaries for this session; the
consolidation phase can lift them into `AI_STATE.md` verbatim.
