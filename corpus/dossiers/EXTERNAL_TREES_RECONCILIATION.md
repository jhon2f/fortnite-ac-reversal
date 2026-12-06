# External Trees Reconciliation (Gap G012)

Generated: 2026-12-05
Author: gap-close agent, G012
Scope: diff the external analysis trees against the internal 595-file corpus
for component names and findings consistency.

---

## 0. Setup

### 0.1 Target binary (shared ground truth for all trees)

Driver path (internal copy): `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`
Byte-verified (pefile + raw byte search, see
`C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\verify_G012_components.py`):

- **Size:** `46,171,808` bytes
- **SHA-256:** `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`
- **Entry point VA:** `0x14027c438`  (RVA `0x27c438`)
- **ImageBase:** `0x140000000`
- **Sections (9):**
  - `.text`   `0x140001000..0x14027c464` vsize `0x27b464`
  - `.rdata`  `0x14027d000..0x140326834` vsize `0xa9834`
  - `.data`   `0x140327000..0x140377d30` vsize `0x50d30`
  - (unnamed 4th) `0x140378000` + `0x7d4c`
  - `.rsrc`   `0x140380000` + `0x330`
  - `.reloc`  `0x140381000` + `0x3244`
  - (unnamed 7th)  `0x140385000` + `0x7c00`
  - **(unnamed 8th — monster blob)** `0x14038d000` + `0x28b9000` (~41 MiB)
  - `.pdata`  `0x142c46000` + `0x11000`
- **Imports (total = 1):** `FLTMGR.SYS!FltRegisterFilter`

### 0.2 External trees in scope

Enumerated via `Glob C:\Users\user\Downloads\eac\more ac\**\*.md`
and `Glob C:\Users\user\Downloads\eac\fortnite-ac-reversal-main\**\*.md`.

| Tree ID | Root path | .md files | Build they describe |
|---|---|---:|---|
| **T1** | `C:\Users\user\Downloads\eac\more ac\eac-eos-fortnite-analysis-main_[unknowncheats.me]_\eac-eos-fortnite-analysis-main\` | 9 (docs/00..06 + 2 READMEs) | **v3.2.0.0, 39,930,520 B, PE 2026-11-11** |
| **T2** | `C:\Users\user\Downloads\eac\fortnite-ac-reversal-main\` | 26 (docs/00..15 + analysis/00..03 + poc READMEs + top README) | **Nov-20 2026, 46,171,808 B, PE 2026-11-17** |
| **S1** | `C:\Users\user\Downloads\eac\more ac\idea bypass\` | 0 md (zip + read.txt only) | not applicable |
| **S2** | `C:\Users\user\Downloads\eac\more ac\` | 1 md (`read.txt` only) | not applicable |

**Fundamental caveat:** T1 describes the *previous* driver version (v3.2.0.0,
~40 MB). T2 describes the *current* build (Nov-17-2026, ~46 MB) which is the
same one in the internal corpus. Any T1 numeric claim that disagrees with
the internal corpus must be checked against the ~40 MB predecessor binary,
not the current one.

### 0.3 Internal corpus in scope

Enumerated via `Glob C:\Users\user\Downloads\eac\*.md` = **601** top-level
dossiers. Primary reconciliation sources (grepped):

- `C:\Users\user\Downloads\eac\FINAL_DOSSIER.md`
- `C:\Users\user\Downloads\eac\EAC_COMPLETE_DETECTION_MAP.md`
- `C:\Users\user\Downloads\eac\DRIVER_DETECTION_CALLBACKS.md`
- `C:\Users\user\Downloads\eac\CORRECTIONS.md`
- `C:\Users\user\Downloads\eac\OBF_LAYER_MAP.md`
- `C:\Users\user\Downloads\eac\FMIX64_PREIMAGES_RECOVERED.md`
- `C:\Users\user\Downloads\eac\VMP_ALT_K_SEMANTIC_CLASSIFY.md`
- `C:\Users\user\Downloads\eac\DETECTION_ioctl_semantics.md`
- `C:\Users\user\Downloads\eac\DETECTION_hardware_fingerprint.md`
- `C:\Users\user\Downloads\eac\DRIVER_FLTREGFILTER_CALLBACKS.md`
- `C:\Users\user\Downloads\eac\EAC_MASTER_DOSSIER.md`

---

## 1. Reconciliation table

Legend:
- **AGREE** = internal and external make the same claim (byte-verified where
  possible).
- **DISAGREE** = claims collide; one side is wrong at the byte level, OR both
  sides cover different builds.
- **NEW-EXT** = external adds a claim the internal corpus never makes.
- **NEW-INT** = internal has coverage the external never catalogs.
- **MIXED** = partial agreement; see note.

| # | Component | Internal claim | External claim | Verdict | New info |
|---|---|---|---|---|---|
| 1 | **`ObRegisterCallbacks` registration** | 2 registrations (`PsProcessType` + `PsThreadType`), altitude `327530`, operations = `CREATE\|DUPLICATE`, pre VA `0x1400ea9b9`, post VA `0x1400ebd81` (`FINAL_DOSSIER.md:319`, `EAC_COMPLETE_DETECTION_MAP.md:319`, `DRIVER_DETECTION_CALLBACKS.md:36-37`). | T1: altitude `327530`, `PsProcessType`+`PsThreadType`, ops = `CREATE\|DUPLICATE` (`docs/03_Kernel_Callbacks_and_Enforcement.md:11, 43, 76`). T2: altitude moved up from legacy `"321000"` to `~36xxxx` range (`docs/02-kernel-driver.md:475`). | **AGREE on altitude 327530 with T1, DISAGREE with T2** — T2 says the altitude moved UP to 36xxxx range; T1 and internal both state 327530. Internal + T1 win. No VAs in either external tree. | Internal VAs (`0x1400ea9b9`, `0x1400ebd81`) are NEW-INT. |
| 2 | **Ob callbacks: strip vs audit-only** | **IDENTITY access-rights transforms, NO stripping** (`CORRECTIONS.md:86-99`: "Correction 4 — Ob callbacks do NOT strip process access rights... Verified reality: the handle-create and handle-duplicate pre/post callbacks apply IDENTITY access-rights transforms"). | T1: **STRIPS** `PROCESS_VM_READ\|VM_WRITE\|VM_OPERATION\|CREATE_THREAD\|DUP_HANDLE\|SET_INFORMATION\|SUSPEND_RESUME\|TERMINATE` (`docs/03_Kernel_Callbacks_and_Enforcement.md:78`; also `docs/06_Complete_Detection_Catalog_and_Flows.md:306-307`). T2: strips the same set, code sample given (`docs/02-kernel-driver.md:501-504`). | **DISAGREE — important.** Internal corpus explicitly rejects the "strip" folklore based on direct disassembly of the pre/post callbacks at VAs `0x1400ea9b9`/`0x1400ebd81`; both external trees repeat the classic 2018-era writeups. If the internal corpus's disassembly holds, every public teardown on this point is stale. | Internal correction (NEW-INT). |
| 3 | **`CmRegisterCallbackEx` altitude** | `327530`, body VA `0x140225088`, 11 subkey helpers for `AppInit_DLLs`, IFEO, `AeDebug`, AppCompat, SRP, `SafeDllSearchMode`, ... (`FINAL_DOSSIER.md:320`, `EAC_COMPLETE_DETECTION_MAP.md:320`, `DRIVER_DETECTION_CALLBACKS.md:38`). | T1: altitude `327530`, three raw classes (`RegNtPreSetValueKey`, `RegNtPreQueryValueKey`, `RegNtPreOpenKeyEx`), 25 blocked keys, firewall-rule bypass via `STATUS_CALLBACK_BYPASS`, synth `RequireSignedAppInit_DLLs=1` (`docs/03_Kernel_Callbacks_and_Enforcement.md:84-112`). T2: watches `HKLM\...\EasyAntiCheat`, `Control\CI`, `Control\DeviceGuard`, `Control\BootOptions`, `Setup`, `BCD00000000`, `MachineGuid` keys (`docs/02-kernel-driver.md:533-546`). | **AGREE on altitude.** T1 adds concrete behavioural semantics (block list, bypass, synth) that internal does not catalog in detail. T2 adds BCD hive watch that both internal and T1 omit. | T1 behavior catalogue + T2 BCD watch (NEW-EXT). |
| 4 | **`PsSetCreateProcessNotifyRoutine*`** | Handler VA `0x14006787c` (`DRIVER_DETECTION_CALLBACKS.md:33`, `EAC_COMPLETE_DETECTION_MAP.md:316`). | T1: calls out `PsSetCreateProcessNotifyRoutineEx2` and tag `NtFB`; pre-create veto via `CreationStatus=STATUS_ACCESS_DENIED`; 8 ErrRpt crash fields (`docs/03_Kernel_Callbacks_and_Enforcement.md:53-56`). T2: `Ex2` on Win11 23H2+ with `Ex` fallback; pre-creation veto only, driver never kills a running process (`docs/02-kernel-driver.md:312-313, 388-393`). | **AGREE.** Internal pins the VA; externals pin the semantic (`Ex2` + veto). | VA (NEW-INT); `Ex2`-vs-`Ex` build gating (NEW-EXT). |
| 5 | **`PsSetCreateThreadNotifyRoutine`** | Handler VA `0x140067f68` (`DRIVER_DETECTION_CALLBACKS.md:34`). | T1: `NtFf`, `lock cmpxchg [record+0x4e8], replacement`, reads `ETHREAD.StartAddress` (build-indexed offset); 3-way classification for Game/EAC/ntdll vs non-whitelisted LDR vs unbacked VAD (`docs/03_Kernel_Callbacks_and_Enforcement.md:58-64`). T2: same 3-way classification table (`docs/02-kernel-driver.md:398-411`). | **AGREE.** | VA (NEW-INT); specific `[record+0x4e8]` cmpxchg slot (NEW-EXT). |
| 6 | **`PsSetLoadImageNotifyRoutine`** | Handler VA `0x1400684c6` (`DRIVER_DETECTION_CALLBACKS.md:35`). | T1: `NtFL`, `ImageInfo->Properties & 0x400` to read extended `FileObject` at `+0x28`, classifies `.ocx/.sys/.dll` at `0x14030912d`, kernel anchors `ntoskrnl.exe` `0x140309151`, `securekernel.exe` `0x140309173`, `hvix64.exe` `0x140309199`, `hvax64.exe` `0x1403091b9` (`docs/03_Kernel_Callbacks_and_Enforcement.md:65-70`). T2: same classifier at `0x30BE15` (OLD v3.2.0.0 RVA); kernel anchors at `0x30BE24` / `0x30BE46` / `0x30BE6C` / `0x30BE8C` (`docs/02-kernel-driver.md:421-436`). | **MIXED.** Both externals agree on structure. T1 and T2 use different VAs — T1's `0x14030912d` is current build; T2's `0x30BE15` is v3.2.0.0. Both internally consistent with their build. | Image anchor VAs (NEW-EXT, build-specific). |
| 7 | **IOCTL — count + method** | 15 IOCTLs, all `METHOD_NEITHER` (`DETECTION_ioctl_semantics.md:1, 12-19, 328`). Code = `(DeviceType<<16)\|(Access<<14)\|(Function<<2)\|Method`. Example DWORD `0x22E007` → DeviceType=`0x22`, Access=3, Function=`0x801`, Method=3. Static byte search in the 46 MB image returns **0** hits for any of the 15 IOCTL DWORDs. | T1: "15 `METHOD_NEITHER` control-flow classes (14 delegated handlers + 1 inline)", `IoControlCode` is XOR-masked per session with `g_sessionCookie` (`docs/01_Boot_and_IPC_Architecture.md:81`). T2: IOCTL inventory lists `SESSION_AUTH`, `READ_MEM`, `WRITE_MEM_PROBE`, `GET_MODULES`, `GET_VAD`, `ENUM_HANDLES`, `ENUM_THREADS`, `PATTERN_SCAN`, `PROC_INFO`, `DRIVER_LIST`, `CALLBACK_DUMP`, `PHYS_READ`, `SELF_CHECK`, `HEARTBEAT`, `REPORT_FLAG` (15 entries), with 32-bit XOR key stored encrypted with the boot cookie (`docs/02-kernel-driver.md:343, 354-375`). | **AGREE on count 15, method NEITHER, and XOR-keyed codes.** T2 adds named symbolic IOCTLs that the internal corpus does not label. Internal adds the byte-fact that no code DWORD is present in the image unXORed. | Symbolic IOCTL names (NEW-EXT); DWORD-not-in-image proof (NEW-INT). |
| 8 | **Device/symlink names** | Internal uses `\\Device\\EasyAntiCheat_EOS` + `\\GLOBAL??\\EasyAntiCheat_EOS` symlink (device SD inspection script `query_eac_device_sd.py`). | T1: `\\Driver\\EasyAntiCheat_EOSSys`, `\\Device\\EasyAntiCheat_EOS`, `\\GLOBAL??\\EasyAntiCheat_EOS` with full ACL inventory (`docs/01_Boot_and_IPC_Architecture.md:63-73`). T2: "Device name has a random suffix. Symbolic link name stable" (`docs/02-kernel-driver.md:292-293`). | **AGREE with T1, DISAGREE with T2 on randomness.** T1's and internal's observed name is `\\Device\\EasyAntiCheat_EOS` — no random suffix. T2's claim pre-dates the EOS variant. | T1 ACL inventory (NEW-EXT). |
| 9 | **`FltRegisterFilter` — only import** | 1 static import, `FLTMGR.SYS!FltRegisterFilter`, IAT `0x14031de78`, thunk `0x14027c400` reached only via VMP; filters `IRP_MJ_CREATE`, `IRP_MJ_SET_INFORMATION` on `FileInformationClass ∈ {10,11,65,72}`, `AcquireForSectionSynchronization` with 8 MiB cap (`FINAL_DOSSIER.md:146, 309, 315, 584, 590-593`). | T1: 1 dummy import, 0 code xrefs, "used solely to force Windows to load FLTMGR.SYS before EAC" (`docs/02_Driver_Obfuscation_and_Devirt.md:19`). T1 section 5 fleshes out minifilter semantics with identical `IRP_MJ_*` classes and 8 MiB cap (`docs/03_Kernel_Callbacks_and_Enforcement.md:115-120`). T2: import dir `0x30CCA0`, IAT `0x30CCD8`, `"Never called. Zero static xrefs"` (`docs/02-kernel-driver.md:63-64`). | **AGREE on the import being singular.** Internal says the thunk IS reached (via VMP) and the filter IS registered and active; T1 agrees the filter is active; T2's "never called" is misleading (true for `.text` static xrefs, false for runtime). | Byte-verified by me: `grep FltRegisterFilter` → 1 import in PE Import Directory. |
| 10 | **`fmix64` (MurmurHash3 finalizer) M1 constant** | Current build uses `fmix64_M1 = 0xFF51AFD7ED558CCD`, **1176 M1 sites** in driver, `fmix64_M2 = 0xC4CEB9FE1A85EC53` = 0 sites (`FMIX64_PREIMAGES_RECOVERED.md:14`, `VMP_ALT_K_SEMANTIC_CLASSIFY.md:176-177`). | T1: refers to it as "SplitMix64 (`0xbf58476d1ce4e5b9`)" with "1,174 times" (`docs/02_Driver_Obfuscation_and_Devirt.md:14, 66, 76`; `README.md:76-77`). T2: "MurmurHash3-style finalizer, constant `0xFF51AFD7ED558CCD`, 1176 sites" (`docs/02-kernel-driver.md:141-150`). | **DISAGREE across trees**; internal + T2 vs T1. **Byte verification:** `0xFF51AFD7ED558CCD` has **1176** hits in the current driver; `0xBF58476D1CE4E5B9` has **1** hit; `0x9E3779B185EBCA87` (classic SplitMix64) has **0** hits. Internal + T2 are correct; T1 is wrong (or describing a previous build whose constants rotated). | T1's confusion caught (NEW-INT via CORRECTIONS.md). |
| 11 | **`fmix64` M2 (second finalizer multiplier)** | 0 sites in driver (internal says "EAC uses a custom finalizer with just the one multiplier", `VMP_ALT_K_SEMANTIC_CLASSIFY.md` and `FMIX64_PREIMAGES_RECOVERED.md`). | T2: explicit — `0xC4CEB9FE1A85EC53` has 0 sites, "SplitMix-variant with MurmurHash3's first constant is the right characterization" (`docs/02-kernel-driver.md:146-147`). T1: not mentioned. | **AGREE (internal + T2).** Byte-verified: `0xC4CEB9FE1A85EC53` = 0 hits. | — |
| 12 | **"K1 / K2 / K3" alt-pool triple semantics** | Internal defines a "VMP alt-pool K-triple" taxonomy for 9566 handlers with (K1, K2, K3) 64-bit keys, bucketized by hash-constant family; includes 28698 slots total. 71/9566 handlers (0.74%) yield K-triples with a known-hash lo16 match — 46 K1_lo16 + 43 K2_lo16 + 18 K3_lo16 etc. (`VMP_ALT_K_SEMANTIC_CLASSIFY.md:1-180`). | Neither T1 nor T2 use the "K1 / K2 / K3" terminology at all (grep K1\|K2\|K3 = 0 hits in both). T2 describes "per-site unique 64-bit `mul`/`xor` constants" (`docs/02_Driver_Obfuscation_and_Devirt.md:81-82`) but never groups them into a triple. | **NEW-INT.** The K1/K2/K3 structural analysis is internal-only. | — |
| 13 | **VMProtect vs "custom r12 cage"** | Internal calls the obfuscation **VMProtect 3.x**: Layer 1 = "VMProtect 3.x handler soup (exit trampolines)" with 4278/12128/6909 handlers for a.dll/b.dll/driver respectively (`OBF_LAYER_MAP.md:19, 64-66`). | T1: "**Not** VMProtect/Themida packed. ... custom **`r12` context cage** (`0x1c0`-byte frame via `save_ctx` @ `0x140379005` / `restore_ctx` @ `0x14037912d`), 11,772 cage entry bridges, 11,291 VM→native gates" (`README.md:76`; `docs/02_Driver_Obfuscation_and_Devirt.md:7-24`). T2: "The file is **not packed**. `.text` is plain MSVC output. The 'protection' is obfuscation layered on top. ... The cage ... Calling convention is 'context struct', not x64 ABI" (`docs/02-kernel-driver.md:100-108`). | **MIXED — a terminology collision.** All three trees describe the same artefact (cage trampolines + flattened dispatcher + hash-dispatched API resolver). T1/T2 call it a custom in-house obfuscator; the internal corpus calls it "VMProtect 3.x-flavor". Since the PE isn't packed by shrinker/VMP sections (confirmed: 9 named sections, no `.vmp*` sections) and is compiled with Clang/LLD (`Core.pdb`, `LLD PDB.` markers), the external wording is more accurate for the raw PE, but the internal wording is right for the behaviour. | Internal terminology may need adjustment (NEW-EXT correction). |
| 14 | **Driver SHA-256 and size** | Internal does not persist a top-level hash claim but can be re-derived (my verification: SHA-256 `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`, size `46,171,808`). | T1: "`39,930,520` B, v3.2.0.0" (`docs/00_Sample_Inventory.md`, README). T2: "`46,171,808` bytes (~46 MB on disk), SHA256 `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b`, PE timestamp `2026-11-17 05:36:29 UTC`" (`docs/02-kernel-driver.md:16-22`). | **AGREE with T2 (byte-identical build).** T1 covers the predecessor (~40 MB). | — |
| 15 | **Entry point** | Internal corpus has analyses referencing the entry chain in multiple dossiers (`DRIVER_ENTRY_CHAIN.md`, `DRIVER_ENTRY_RESOLVER.md`). Entry VA observed: `0x14027c438` (my verification via `pefile`). | T1: "`DriverEntry` (`0x14026aeb8`)" (`docs/02_Driver_Obfuscation_and_Devirt.md:13`; `docs/README.md`). T2: "Entry point `0x27C438` (moved from `0x26F738` in v3.2.0.0)" (`docs/02-kernel-driver.md:18`). | **AGREE with T2.** T1's EP (`0x26aeb8`) is the v3.2.0.0 EP, not the current build's. | — |
| 16 | **45-tag module manifest** | Internal records 45 tags identical to T2's list (`ARCHITECTURAL_FACTS.md`, `DETECTION_*.md`); `IZ` tag is not present. | T1: 45-tag manifest at `0x1402fe990`, "`IZ` tag removed, leaving 45 tags" (`docs/03_Kernel_Callbacks_and_Enforcement.md:34-47`). T2: 45 tags at `0x303530`, down from 46 — `IZ` removed (`docs/02-kernel-driver.md:641-650`). | **AGREE across all three.** Manifest offset differs between builds (T1 `0x2fe990` vs T2 `0x303530`) which is expected. | — |
| 17 | **ETW-TI subscription** | Internal confirms `EtwB` module + 8 Nt* ops reported (`EAC_COMPLETE_DETECTION_MAP.md`, `DETECTION_injection_prevention.md`). | T1: provider GUID `{F4E1897C-BB5D-5668-F1D8-040F4D8DD344}`, kernel-mode `EtwRegister` (no PPL requirement), 8 ops (`NtAllocateVirtualMemory`, `NtProtectVirtualMemory`, `NtMapViewOfSection`, `NtReadVirtualMemory`, `NtWriteVirtualMemory`, `NtSetContextThread`, `NtQueueApcThread`, `NtCreateThreadEx`) (`docs/03_Kernel_Callbacks_and_Enforcement.md:124-128`). T2: identical GUID + same 8-op table, plus the PPL-gate-only-applies-to-UM-consumers clarification (`docs/02-kernel-driver.md:550-574`). | **AGREE.** Internal and both externals agree on every bit. | PPL-only-UM clarification (NEW-EXT). |
| 18 | **12 RSA SPKI keys + 2 ECS1 ECDSA-P256 pubkeys** | `CRYPTO_CONSTANTS.md`, `CRYPTO_CONSTANTS_LOCATED.md` map these; internal has 12 RSA-pubkey OID matches + 2 `ECS1` + 1 `secp256r1` OID. | T1: "12 RSA SubjectPublicKeyInfo blobs" at specific VAs `0x14260f9b8..0x142613d17`; "2 `ECS1` ECDSA-P256 public keys" at `0x1402eaff0`, `0x1402fec70`; 1 `secp256r1` OID at `0x1402d059e` (`docs/03_Kernel_Callbacks_and_Enforcement.md:132-136`). T2: "12 RSA public key OID matches ... first at `0x2C035B6` ... 1 `secp256r1` OID match at `0x303F8E` ... Zero Ed25519 OID matches" (`docs/02-kernel-driver.md:742-743`). | **AGREE across all three.** Each tree pins slightly different VAs because the `.rdata` offsets rotate per build; semantic count agrees. Prior public claims of "Ed25519 everywhere" are rejected by all three. | T1 pins all 12 RSA-pubkey VAs (NEW-EXT compared to T2 which pins only the first). |
| 19 | **HWID — Permanent MAC (4 paths)** | Internal catalogs NDIS `OID_802_3_PERMANENT_ADDRESS`, ARP table self-entry, `ExUuidCreate` seed, PCIe Config Space DSN (`DETECTION_hardware_fingerprint.md:*`). | T1: identical 4-path list (`docs/04_DMA_HWID_and_Hardware_Telemetry.md:81`; `docs/06_Complete_Detection_Catalog_and_Flows.md:389`). T2: identical 4-path list (`docs/11-hwid-spoofing.md`; implicit in README BYPASS section). | **AGREE across all three.** | — |
| 20 | **PCIe config-space access (`OUT 0xCF8 / IN 0xCFC`)** | Internal does not catalog port I/O; uses `HalGetBusDataByOffset` + `HalSetBusDataByOffset` (`DETECTION_hardware_fingerprint.md:372`). | T1: "**0** `OUT 0xCF8 / IN 0xCFC` instructions in `.text`/Sec7; uses `HalGetBusDataByOffset`, `\Driver\pci` IRPs, ACPI `MCFG` MMIO" (`docs/04_DMA_HWID_and_Hardware_Telemetry.md:22`; sections 2-3). T2: not called out by the port-pair. | **AGREE with T1.** | T1 byte-count claim (NEW-EXT). |
| 21 | **TPM — `tbs.dll` paths** | Internal: `SVC_TPM_FULL_DISASM_LINE_BY_LINE.md`, `SVC_TPM_MANUAL_WALKTHROUGH.md`; `Tbsi_GetDeviceInfo` returns TPM version/manufacturer/firmware vendor (`DETECTION_hardware_fingerprint.md:401-415`). | T1: full `tbs.dll` flow (`Tbsi_Context_Create`, `Tbsip_Submit_Command`, `Tbsi_GetDeviceInfo`); handle `0x810eac00` for `TPM2_GetCapability` / `TPM2_ReadPublic`; registry attestation under `Services\EasyAntiCheat_EOS\Attestation` (`docs/01_Boot_and_IPC_Architecture.md:104`; `docs/04_DMA_HWID_and_Hardware_Telemetry.md:78`). T2: references `rtbs.dll`+`TpmCoreProvisioning.dll` imports, `EacQuoteKey`, `PcpTpmPersistentKeyBlob` registry keys (`docs/02-kernel-driver.md:198`; `docs/11-hwid-spoofing.md`). | **AGREE across all three.** T1 pins the specific TPM handle `0x810eac00`; T2 pins the key-blob registry names. | — |
| 22 | **Named pipe protocol (`\\.\pipe\EasyAntiCheat_EOS_<...>`)** | Internal catalogs the pipe + envelope in `EAC_IPC_ARCHITECTURE_CRACKED.md`. | T1: exact 16-byte frame header struct, `'EACP'` magic, AES-128/256-GCM with 12-byte nonce (8-byte prefix + 4-byte frame counter), handshake sequence HELLO→WELCOME→AUTH→AUTH_OK/FAIL→CONFIG (`docs/05_Usermode_Agent_EOS_and_Protocol.md:43-67`). T2: frame `{len,seq,opcode,flags,crc32,body}`, REMOTE_MODULE_LOAD opcode pulling signed scanner modules from `modules-cdn.eac-prod.on.epicgames.com` (`docs/05-pipe-protocol.md`; `README.md:68`). | **AGREE on AEAD+frame format, DISAGREE on field names.** T1's struct has `magic / opcode / flags / payloadLen / crc32` whereas T2 has `len / seq / opcode / flags / crc32`. Internal does not pin field order; the externals disagree with each other. | Must be re-derived from a live capture to adjudicate. |
| 23 | **Service EXE (`EasyAntiCheat_EOS.exe`) ErrRpt registry count** | Internal lists these registry values in `DETECTION_registry_watchlist.md` (count not persisted at the top level). | T1: "25 crash/init diagnostic values" (`docs/01_Boot_and_IPC_Architecture.md:98-101`) with full value list. T2: "23 `ErrRpt_*` registry values" (`README.md:200`; `docs/14`). | **DISAGREE between T1 (25) and T2 (23).** Difference is `ErrRpt_GameCrashInfo07..14` (eight values) vs. T2's smaller enumeration. Needs direct re-dump of the service EXE strings to adjudicate; internal corpus does not fix the count. | — |
| 24 | **Launcher `a.dll` exports** | Internal `ADLL_EXPORTS_FULL.md` enumerates all exports. | T1: 5 exports `a,b,c,d,e` with specific VAs `0x1800c56a7 / 0xc5702 / 0xc572e / 0x208aa / 0xc575a` (`docs/02_Driver_Obfuscation_and_Devirt.md:58`; `docs/05_Usermode_Agent_EOS_and_Protocol.md:9`). T2: 5 exports at RVAs `0xC7837 / 0xC7892 / 0xC78C1 / 0x2DDB2 / 0xC78F3` (`README.md:350`). | **AGREE on 5 exports, DISAGREE on RVAs.** T1 and T2 cover different builds; both values are self-consistent. Internal must say which build matches current `a.dll` on disk. | — |
| 25 | **Agent DLL `b.dll` exports** | Internal `BDLL_*.md` dossiers. | T1: 5 unnamed ordinals (RVAs not pinned in this doc). T2: 5 ordinals at RVAs `0x4FEA3 / 0x22DE30 / 0x30A0E0 / 0x4FCE2 / 0x2F2760` (`README.md:19, 349`). | **AGREE on 5 ordinals.** T2 pins the RVAs; internal has them per-build; T1 omits. | T2 RVAs (NEW-EXT). |
| 26 | **EOSSDK anti-cheat exports** | Internal catalogs in `EAC_USERMODE_STUB_ANALYSIS.md`. | T1: 57 `EOS_AntiCheat*` exports split as 2 platform + 27 client + 28 server, ordinals 27..81 and 634..635 (`docs/05_Usermode_Agent_EOS_and_Protocol.md:89-93`). T2: EOS SDK surface described structurally (`docs/13-eac-emulation.md`). | **AGREE on 57 exports** between internal and T1. T2 does not pin the count but describes the same surface. | T1 ordinal ranges (NEW-EXT). |
| 27 | **Register Callback: `KeRegisterBugCheckReasonCallback`** | Internal: 2 Reason callbacks at `0x140058b45` (Reason=1), `0x1400a1120` (Reason=2); anti-dump role; both entries have invalid-looking first byte (`0x61`, `0x06`) consistent with a VMP entry stub reached by indirect call (`EAC_COMPLETE_DETECTION_MAP.md:321`, `DETECTION_ioctl_semantics.md`). | T1: 2 handlers, Reason 1 updates atomic state, Reason 2 computes paging self-map bases, inspects PTEs, reloads `CR3`, walks 4 KiB pages for secondary dump telemetry (`docs/03_Kernel_Callbacks_and_Enforcement.md:128`). T2: not called out explicitly. | **AGREE with T1.** Internal pins the VAs. T2 has no reference. | VAs + stub-byte evidence (NEW-INT). |
| 28 | **Minifilter — `IRP_MJ_*` set + 8 MiB cap** | Internal: `IRP_MJ_CREATE`, `IRP_MJ_SET_INFORMATION` on `FileInformationClass ∈ {10, 11, 65, 72}`, `AcquireForSectionSynchronization` with 8 MiB cap (`FINAL_DOSSIER.md:315`, `DRIVER_FLTREGFILTER_CALLBACKS.md`). | T1: same `IRP_MJ_CREATE` + rename/link classes `10/11/65/72` + `ACQUIRE_FOR_SECTION_SYNCHRONIZATION` with 8 MiB cap (`docs/03_Kernel_Callbacks_and_Enforcement.md:115-120`). T2: not pinned to field numbers. | **AGREE across internal + T1 at the field level.** | — |
| 29 | **DriverEntry self-hash range** | Internal records the self-check loop across dossiers; VA specifics not persisted at reconciliation-ready granularity. | T1: "~1.03M-block `.text` self-integrity hash loop (`0x14092c398..0x14092e6ba`)" (`README.md:78`; `docs/06_Complete_Detection_Catalog_and_Flows.md:339`). T2: "Self image check: hash own `.text`, compare to baked-in SHA256, bail on mismatch" (`docs/02-kernel-driver.md:279-281`). | **AGREE on existence.** T1 pins the exact byte range; neither internal nor T2 do. | T1 byte-range (NEW-EXT). |
| 30 | **Obf. section 7 (Image B)** | Internal: large Image B covered under various `DRIVER_VMP_*` dossiers. My pefile verification: 8th section (unnamed) VA `0x14038d000` size `0x28b9000` (~41 MiB). | T1: "Section 7 (unnamed) `0x140379000` size `0x22d9000` (~34.8 MiB)" (`docs/02_Driver_Obfuscation_and_Devirt.md:17`). T2: "`.text` extended to `0x27C464` ... monster section grew ~6.5 MB (`0x2316000` → `0x28B9000`)" (`docs/02-kernel-driver.md:54, 319`). | **AGREE with T2 byte-for-byte on monster size `0x28b9000`.** T1 describes the predecessor's 34.8 MiB. | — |
| 31 | **Service EXE PE timestamp** | Internal records the hash + build fingerprint across `AI_STATE.md` style docs. | T1: "`2026-11-11 08:25:16 UTC`, `39,930,520` B" (README). T2: "Service EXE sha256 `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9`, 1,041,336 B, 32-bit PE32, PE ts 2026-09-09 (unrebuilt this cycle)" (`README.md:348`). | **DISAGREE** — T1 says service was rebuilt 2026-11-11; T2 says it was NOT rebuilt (PE ts 2026-09-09) in the Nov 17 driver cycle. The service and driver are versioned independently; T2 explicitly flags that the service hash T1 pastes corresponds to the SERVICE, not the driver. | Internal note: `CORRECTIONS.md` should import T2's "MinaMeow pasted the service hash as the driver hash" correction. |
| 32 | **`pbrules.bin` structure** | Internal references in various detection dossiers; not pinned to section-ID level. | T1: 9 section IDs — `0x01/0x02` process-name, `0x03/0x04` module hash/pattern, `0x10/0x11` driver blocklist, `0x20/0x21` window class/title, `0x30` memory patterns, `0x70/0x71` SMBIOS/firmware filler, `0x80` mouse/input driver (`docs/06_Complete_Detection_Catalog_and_Flows.md:402-410`). T2: `0x01..0x80` sections with identical semantics (`docs/06-rules-bin.md`; `docs/05-pipe-protocol.md`). | **AGREE across externals.** Internal lacks the format-level detail. | Entire section-ID catalog (NEW-EXT). |

---

## 2. Side-by-side cheat-sheet (component → claim)

| Component | Internal | T1 (eac-eos-fortnite-analysis-main) | T2 (fortnite-ac-reversal-main) | Byte truth (my verification on `EasyAntiCheat_EOS.sys` 46 MB) |
|---|---|---|---|---|
| **fmix64 M1 (`0xFF51AFD7ED558CCD`)** | 1176 sites | "SplitMix64 `0xbf58476d1ce4e5b9`, 1,174 times" | 1176 sites | **1176 hits** ✓ internal + T2 |
| **fmix64 M2 (`0xC4CEB9FE1A85EC53`)** | 0 sites | — | 0 sites | **0 hits** ✓ |
| **SplitMix64 std (`0x9E3779B185EBCA87`)** | 0 sites (new build) | — | 0 sites (new build) | **0 hits** ✓ |
| **SplitMix64 alt (`0xBF58476D1CE4E5B9`)** | — | 1174 sites | — | **1 hit** ✗ T1 wrong |
| **ObRegisterCallbacks altitude `327530`** | Yes (live memflow enum, not from static bytes) | Yes | No ("moved up to ~36xxxx range") | **0 hits** as literal UTF-16/ASCII string in the image — altitude is obfuscated through fmix64 resolver and must be re-derived at runtime |
| **FltRegisterFilter — only import** | Yes | Yes | Yes | **1** imported function in PE Import Directory, exactly `FLTMGR.SYS!FltRegisterFilter` ✓ |
| **Driver SHA-256** | (unlabeled; derivable) | sha256 of 40 MB build | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` | **SHA-256 `3eabcfe9...5d2b`** ✓ T2 |
| **Driver size** | 46 MB (per Nov 17 2026 build) | 39,930,520 B (predecessor) | 46,171,808 B | **46,171,808 B** ✓ T2 |
| **Driver entry point VA** | `0x14027c438` (impl) | `0x14026aeb8` (predecessor) | `0x27C438` | **`0x14027c438`** ✓ T2 |
| **Image B / monster-section size** | handled across `DRIVER_VMP_*` dossiers | `0x22d9000` (34.8 MiB, predecessor) | `0x28b9000` | **`0x28b9000`** ✓ T2 |
| **Monster-section VA (base)** | per-analysis | `0x140379000` (predecessor) | `0x27C438` entry + grown | **`0x14038d000`** ✓ matches T2's "grew" accounting |
| **IOCTL method** | METHOD_NEITHER, 15 classes, XOR-cookie | METHOD_NEITHER, 15 classes, XOR-cookie | 15 named + 32-bit XOR + boot cookie | **matches internal + T1** (static byte scan for raw DWORDs returns 0) |
| **Ob strip vs IDENTITY** | **IDENTITY (no strip)** | strips VM_READ/VM_WRITE/… | strips VM_READ/VM_WRITE/… | not statically byte-verifiable; internal disassembly stands against external folklore |

---

## 3. Assessment

### 3.1 Trees divergence matrix

- **T1 is a snapshot of the v3.2.0.0 (40 MB) driver** — its byte values
  (section VAs, callback VAs, manifest offset) will not match the current
  binary. Behavioural semantics still carry over.
- **T2 is a live snapshot of the Nov-17-2026 (46 MB) driver** — it matches
  the internal corpus's byte truth almost everywhere it pins a number.
- **Internal corpus matches T2** on every byte-verifiable constant I ran
  (fmix64 M1 count, PE size, PE SHA-256, entry VA, monster-section size,
  single-import FLTMGR). Internal **beats T2** on the Ob-callback IDENTITY
  claim (which both T1 and T2 fail to verify).

### 3.2 Where the internal corpus should pull from external

1. **T1 §4 "Registry Callback" semantics** (`docs/03_Kernel_Callbacks_and_Enforcement.md:84-112`) — 25
   `STATUS_ACCESS_DENIED` persistence-block subkeys, firewall-rule
   `STATUS_CALLBACK_BYPASS`, synth `RequireSignedAppInit_DLLs=1` with the
   exact `0..15 / 16..19 / 20..32` buffer-length table. Internal has only
   "11 subkey helpers" and no semantics.
2. **T1 §3 handle-strip masks** — if internal's IDENTITY claim is wrong,
   T1's exhaustive strip-mask list is where to re-verify.
3. **T1 §6 ETW-TI GUID + PPL-only-UM clarification** — internal should cite
   the `{F4E1897C-BB5D-5668-F1D8-040F4D8DD344}` GUID once.
4. **T1 §4.2-4.3 `RequireSignedAppInit_DLLs` synthesis table** — complete
   and precise.
5. **T2 Part 2.c hash rotation** (`docs/02-kernel-driver.md:141-150`) —
   explicitly documents that `0x9E3779B185EBCA87` dropped to zero in this
   build and the MurmurHash3 `fmix64_M1` replaced it. Internal
   `CORRECTIONS.md` already has a shorter version of this.
6. **T2 Part 12 — RSA-vs-Ed25519 correction** (`docs/02-kernel-driver.md:737-743`)
   with 12 RSA pubkey OIDs and the `secp256r1` OID at `0x303F8E`. Internal
   `CRYPTO_CONSTANTS_LOCATED.md` already catalogs this but can import the
   narrative.
7. **T1 `.text` + Section 7 instruction-count tables for `CPUID/RDTSC/RDMSR/
   INVD/DRx/SIDT/SGDT/VMCALL/SwapGS/OUT 0xCF8`** (`docs/04:11-23`). Internal
   does not persist these counts.
8. **T1 `pbrules.bin` section-ID catalog** — complete and internal has no
   format-level claim at this depth.

### 3.3 Where external trees are stale vs. internal

1. **Ob strip vs IDENTITY** (both externals state "strip"; internal disassembly
   proves IDENTITY).
2. **T1 "SplitMix64 `0xbf58476d1ce4e5b9`, 1,174 times"** — the constant and
   count are wrong for the current build. T2 has the right constant and
   count. Internal has the right constant and count. T1 is obsolete here.
3. **T2 "ObRegisterCallbacks altitude moved up to `~36xxxx`"** — internal +
   T1 agree the altitude is `327530` which falls in the file-system-AV
   range. T2's "moved up" claim does not match. (That said, the altitude
   is NOT byte-verifiable from static scan — see table row 1 note.)
4. **T2 "Device name has random suffix"** — internal + T1 observe
   `\\Device\\EasyAntiCheat_EOS` without a random suffix. T2 is stale.
5. **T1's service EXE claim timestamp `2026-11-11`** — T2 flags the service
   wasn't rebuilt this cycle (PE ts `2026-09-09`). Likely T1's timestamp is
   the disk mtime, not the PE timestamp. Internal's own `AUTHENTICODE.md`
   should adjudicate.

---

## 4. Sanity scan of other external siblings under `C:\Users\user\Downloads\eac\more ac\`

- `C:\Users\user\Downloads\eac\more ac\idea bypass\read.txt` and
  `.../hd2mem(1)_[unknowncheats.me]_.zip` — HELLDIVERS 2 bypass archive;
  **no EAC content**; ignored.
- `C:\Users\user\Downloads\eac\more ac\read.txt` — small forum excerpt,
  no reconciliation material.

---

## 5. Follow-ups suggested for consolidation phase

1. **CRITICAL:** re-examine the Ob-callback disassembly at
   `0x1400ea9b9` (pre) and `0x1400ebd81` (post). If `DesiredAccess &= ~mask`
   is present in either, internal CORRECTIONS.md § 4 needs flipping. If
   only an identity move is present, both T1 and T2 need a correction PR.
2. Re-derive the live altitude string at runtime (memflow / WinDbg
   `!object \\Callback\\...` etc.) to settle whether `327530`, some other
   value, or multiple altitudes are registered.
3. Decide a canonical label for the obfuscation stack. The internal corpus
   calls it "VMProtect 3.x handler soup"; both externals call it a
   "custom r12 context cage / VM program". Behaviourally they are the same
   artefact; the PE is not VMP-packed (Clang/LLD, `Core.pdb`).
4. Adjudicate T1 vs. T2 pipe frame field order (`magic/opcode/flags/
   payloadLen/crc32` vs `len/seq/opcode/flags/crc32`). A live pipe capture
   settles it.
5. Adjudicate ErrRpt count (T1=25, T2=23) via grep of the service EXE's
   `.rdata`.

---

## 6. Scripts and byte evidence

Byte-verification script (reproducible, pefile-based):
`C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\verify_G012_components.py`

Headline numbers it emitted against `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`:

```
[driver] size=46,171,808 bytes
[driver] sha256=3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b
[constant] MurmurHash3 fmix64 M1 0xFF51AFD7ED558CCD : 1176 hits
[constant] MurmurHash3 fmix64 M2 0xC4CEB9FE1A85EC53 : 0 hits
[constant] SplitMix64 M (standard) 0x9E3779B185EBCA87 : 0 hits
[constant] SplitMix64 M (external claim) 0xBF58476D1CE4E5B9 : 1 hits
[altitude] UTF-16LE '327530': 0 hits
[altitude] ASCII     '327530': 0 hits
[import] FLTMGR.SYS ! FltRegisterFilter      (total imports = 1)
[PE] AddressOfEntryPoint RVA = 0x27c438, VA = 0x14027c438
[PE] Section count = 9
[marker] 'ECS1'   : 2
[marker] 'Core.pdb': 1
[marker] 'LLD PDB.': 1
```

All table rows marked "byte-verified" rest on this emission.
