# EAC-EOS — FINAL DOSSIER (authoritative synthesis)

**Compiled:** 2026-12-04, from the full documentation audit (`_AUDIT_REPORT.md`).
**Status:** this file supersedes `_THE_MASTER_FILE.md`, `FINAL_SYNTHESIS.md`, `EAC_FULL_ANALYSIS_FINAL.md`, and the session-tally documents **as the single current synthesis**. All corrections V1–V5 are applied; the dispatcher-base contradiction is resolved by byte-verification; confidence tiers are honest. Complete file navigation: `_MASTER_INDEX_FINAL.md`.

**What this is:** a synthesis of the Nov 22–25 2026 reverse-engineering sessions on the EAC-EOS sample set (Fortnite build, PE-timestamped Nov 17 2026). Every claim below is traceable to a cited dossier; evidence tiers are marked **[byte]** (verified against sample bytes), **[emu]** (verified by emulation/execution of sample code), **[dyn]** (observed by loading/probing a sample in a host process), **[inf]** (structural inference), **[ext]** (from public analysis of a *different* build — carries architectural weight only).

---

## 1. Sample set

| File | Role | Machine | Size | SHA-256 (first 16) |
|---|---|---|---:|---|
| `EasyAntiCheat_EOS.sys` | kernel driver | x64 | 46,171,808 | `3eabcfe97e8a2bde` |
| `EasyAntiCheat_EOS.dll` ("b.dll") | in-process scanner | x64 | 24,245,760 | `c4d06ee450c27705` |
| `EasyAntiCheat.packed (1).dll` ("a.dll") | pre-flight loader / manual-mapper | x64 | 36,403,128 | `28b0756d2be21386` |
| `EasyAntiCheat_EOS.exe` ("svc") | LocalSystem service broker | **I386 (32-bit)** | 1,041,336 | `0bbe6d48f45fc155` |

Full hashes: `audit/binary_hashes.json`. Game-side reference samples: `fortnite_side/` (launcher exe + settings JSONs). Mixed architecture is deliberate: the 32-bit svc brokers the 64-bit game-side pair and the kernel driver cross-architecture via named pipes + shared sections. **[byte]** (`CORRECTIONS_V3.md`)

## 2. Function census (verified against CSV row counts)

| Binary | Functions | Clusters | IAT imports | Resolution scheme |
|---|---:|---:|---:|---|
| driver | 5,602 | 462 | **1** (`FLTMGR!FltRegisterFilter`) | MurmurHash3-fmix64 hash-dispatch (1,176 sites, const `0xFF51AFD7ED558CCD`) + VMP |
| b.dll | 2,894 | 622 | **0** (no IAT at all) | 106 direct `syscall` insns (55 XOR constants) + PEB-walk hash resolution (splitmix64-m2 `0x94D049BB133111EB`, 1,973 sites) |
| a.dll | 689 | 300 | 31 | standard IAT scaffolding + VMP |
| svc | 5,236 | 2,420 | 245 (215 reachable) | standard IAT + 56 runtime-linking sites |
| **Total** | **14,421** | 3,804 | | |

**[byte]** — `MASTER_ALL_FUNCTIONS.csv` (14,421 rows) and per-binary CSVs re-counted at audit. svc caveat: the "1,341 functions, 100% coverage" milestone refers to the strict-boundary subset that got line-by-line disassembly — 25.6% of the 5,236 census (`_AUDIT_REPORT.md` §3).

## 3. Protection scheme

### 3.1 VM architecture (VMProtect-style, dual dispatcher)

- Two context prologues / dispatchers in the driver: primary `0x14038d063` (9,191 VMENTER sites) and alt `0x14038d2b0` (2,865 sites); **12,056 total**. All 9,191 primary VIP seeds unique. **[byte]**
- **Both seed subs derive the same base `0x140003DC3`** — re-verified at audit against raw bytes: primary `mov rax, 0xFFC76CEC` (−0x389314) from retaddr `0x14038d0d7`; alt `mov rax, 0xFFC76AA2` (−0x38955E) from retaddr `0x14038d321`. The `0x14004dcc3` value in several Nov-24/25 docs is byte-refuted. Opcode is `48 C7 C0` (imm32 sign-extended), not movabs. (`audit/dispatcher_base_check.json`; `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md`)
- Uniform 65-byte primary handler template: `mov rax,[r12]` → `movabs rcx,K1` → `add rcx,rax` → `mov [r12],rcx` → `movabs rdx,K2` → … → `movabs rax,K3` → `add rax,rcx` → `jmp rax`. Dispatch formula: `next_handler = new_VIP + K3 + ctx[0xc0]`. **[byte]**
- **K3 = VM opcode identifier**: 27,192 per-handler key constants extracted; ~4,877 unique K3 (approximate — extraction JSON has 9,064 of 9,191 expected entries plus ≥1 known bad K3; `CORRECTION_V4`, `_AUDIT_REPORT.md` §3). 73 handler-exit signature classes; 77 VM-context slots (`r12+offset`), 39,332 accesses; primary operand/result slot `[r12+0x198]`. **[byte]**
- Open modeling question: how primary chains populate `[r12+0xc0]` (the primary sub's derived value lands in `[r12+0xc8]` and is clobbered by an xmm14 store). Unresolved; see V5. **[inf]**

### 3.2 Obfuscation layers (corrected counts, `CORRECTIONS.md` §6)

| Layer | a.dll | b.dll | driver |
|---|---:|---:|---:|
| VMP exit trampolines | 41 | 1,093 | 2,865 |
| Inline-obf pointer-arith sites | 4,278 | 12,128 | 6,909 |
| SHA-NI `sha256rnds2` sites | 7 | 33 | 64 |
| fmix64 hash-dispatch | 439 | — | 802 (+374 elsewhere = 1,176 total) |
| splitmix64-m2 sites | — | 1,973 | — |
| Direct syscalls | 0 | 106 | 0 |

Total inline-obf = **23,315**; ~997k unique 64-bit obf constants classified; 103 byte-identical function pairs across binaries and 4,769 shared obf constants between a.dll/b.dll (common-translation-unit evidence). **[byte]** (`OBF_LAYER_MAP.md` corrected, `CROSS_BINARY_CODE_SHARING.md`)

### 3.3 What the VM actually does

14,845 VMENTER chains executed end-to-end in emulation with per-instruction register-delta traces; 14,726 (99.2%) passed hash determinism + avalanche tests. Purpose classification: **99.86% MEM_HASH_SCAN** — read target memory, mix through per-chain-unique constants, write a 64-bit fingerprint to `[r12+0x198]`, return it to a native caller that compares against reference tables. **[emu]** for execution/traces; **[inf]** for the purpose labels (execution-profile + instruction-mix inference; only 500 chains manually interpreted). The design intent is clear: thousands of distinct hash variants defeat universal signatures. (`_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md`, `_ALL_14845_HASH_EMPIRICALLY_VERIFIED.md`)

DriverEntry itself was traced 1M instructions: 19 reachable handlers, 510 transitions, loop-dominated, hit step cap before natural VMEXIT. **[emu]** (`DRIVER_ENTRY_DYNAMIC_EXEC_FULL.md`)

## 4. Cold-boot → runtime flow

Condensed from `THE_NARRATIVE.md` (full version with per-section confidence there):

1. **Service install/start** — `SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS`; installer verbs `install/uninstall/verify-and-install/repair/qa-factory-reset`. **[byte: strings]**
2. **Driver delivery via shared memory** — named section `Global\EasyAntiCheat_EOSBin` (96 MiB), signed+compressed driver image at offset `0x1C`; three events `Driver`/`Game`/`Module` gate the handshake; a.dll consumer `sub_18009BCAE` verifies magic `*(DWORD*)mapped XOR r15d == 0x9B9BDCD5`. **[byte]** for the a.dll side; section size **[ext]**.
3. **Kernel callbacks** — process/thread/image notify, Ob×2 (altitude 327530), Cm, minifilter, bugcheck×2 (Reason=2 = anti-dump: zeroes driver pages in secondary dump data). **Confidence downgrade at audit:** the suite is strings + architecture inference; Stage 116's static registration-attribution scan matched **0/8** documented callback VAs (`DRIVER_DETECTION_CALLBACKS.md`). Exact RVAs from public writeups are from a different build. **[inf/ext]**
4. **Ob callbacks do NOT strip handle rights** — identity access transform; auditing/record-linking only. The widespread "EAC strips PROCESS_VM_READ" claim is false for this build. **[byte]** (`CORRECTIONS.md` §4)
5. **TPM 2.0 attestation (svc)** — tbs.dll + ncrypt.dll via runtime linking; TPM2_CC_Create `0x153`, Load `0x157`×3, Certify `0x148`; TBS call sequence manually walked. **[byte]** (`SVC_TPM_MANUAL_WALKTHROUGH.md`); persistent handle `0x810eac00` **[ext]**.
6. **Game loads a.dll** — PE entry `0x1800545aa` IS the VM dispatcher; pre-flight pipeline runs anti-VM (Xen/QEMU/VBox), driver/tool blacklists, debugger/DSE/kernel-modified/boot-integrity checks. **[byte]** for strings/structure; LoadLibraryW in a Python host succeeded **[dyn]** (`CORRECTIONS_V2`).
7. **a.dll manual-maps b.dll** — b.dll DllMain is a stub returning TRUE; no TLS; real init via a.dll-spawned thread (candidate `CreateThread` near `0x1800473A0`) — untraced. a.dll `.data` is **not** decrypted at load (0.8% runtime diff; the "34 MB encrypted payload" story is retracted). Exports: a/e take pointer args; b() inits an internal vtable (returns `0x133111EB`); c() status getter; d() = `c3 cc` trap + real body returning pre-flight status `0x9826446d` in non-game context. **[dyn]** (`CORRECTIONS_V2`)
8. **Scanning + IPC** — b.dll scans in-game state → svc (named pipe) → driver IOCTLs `\Device\EasyAntiCheat_EOS`. 15 handlers in `0x22E0xx` shape; only 2 high-confidence semantics: `0x22E04B` SESSION_AUTH, `0x22E00F` READ_MEM; authorization per-EPROCESS (`PsGetCurrentProcess() == session.AuthorizedEprocess`); IRP_MJ_CREATE stateless. Codes not present as plain immediates (VM-level dispatch). **[inf]**, 2/15 **[byte-shaped]** (`CORRECTIONS.md` §5, `REPO_READY_FACTS_ONLY.md` §C/D)
9. **Telemetry → Epic** — two plaintext endpoints in svc: `api.epicgames.dev/telemetry/data/datarouter/...` (EOS SDK events) and `datarouter.ol.epicgames.com/datarouter/...` (classic DataRouter); statically linked libcurl + Schannel, cert pinning; 24 `AntiCheat.*` event names. **[byte]** (`SVC_TELEMETRY_ENDPOINTS.md`, `SVC_STATICALLY_LINKED_LIBCURL.md`)
10. **Exit/crash** — 8 `ErrRpt_GameCrash*` registry values written on game exit, uploaded later. **[byte: strings]**, write path **[inf]**.

## 5. Detection surface (62 byte-verified launcher error keys)

Categories (full enumeration in `EAC_COMPLETE_DETECTION_MAP.md`, `DETECTION_*.md`, `FORTNITE_EAC_CERTS_AND_ERRORS_FULL.md`):

- **Forbidden drivers (BYOVD blacklist):** RTCore64, GDRV, DBUTIL, ATSZIO64, AsIO, EneIo, NalDrv, AMDRyzenMasterDriver, cpuz141/149, GLCKIO2, WinRing0, rzpnk, iqvw64e. **[byte: strings]**
- **Forbidden tools:** Cheat Engine, Xenos Injector, HideToolz, WinDbg, LiveKD, PCHunter64, PowerTool X64, WIN64AST, Windows Kernel Explorer, CPU-Z, WinIO, RWDrv, WinPmem, WinDivert, Moonlight Engine; conflicting ACs: BattlEye, ACE-BASE, EchoAC, mhyprot2. **[byte: strings]**
- **Environment/integrity:** debugger + kernel-debug (NtQueryInformationProcess, PEB BeingDebugged, KUSER_SHARED_DATA), DSE required, safe mode, UNC path, disk space, NTFS case-sensitive game path, `.local` DLL-redirection hijack, Driver Verifier, DTrace, ntoskrnl `.text` hash (`error_kernel_modified`), boot-loader integrity via TPM PCR 4/5/7/8 + WBCL (`error_patched_boot_loader`). **[byte: strings]**
- **Certificate validation:** WinVerifyTrust, DigiCert chain, pinned SHA256 thumbprint `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`; private "Anti-Cheat Integrity CA11" PKI, CA1 intermediate embedded byte-identical in a.dll (`0xf4d50`) and b.dll (`0x2f46c0`); scanner-owned CRL check. **[byte]**
- **VM detection:** Xen/QEMU/VBox strings in a.dll; QEMU in driver. **[byte: strings]**
- **Wine gate (svc):** single `wine_get_version` probe (`0x463a77` stub); under Wine a detection-feature flag is stored 0 (feature silently disabled, no abort); flag lives on a heap sub-object `[obj+0x46]`, readers not enumerable without type recovery. **[byte]** (`WINE_DETECTION_FLOW.md`)
- **Scanner-side (b.dll):** direct syscalls (hook bypass), int3 software-breakpoint scans, anti-debug instructions, PEB ldr walk, heap-flag checks. **[byte/capa]** (`CAPA_FINDINGS.md`)
- **Anti-dump:** bugcheck Reason=2 callback zeroes driver pages in secondary dump data. **[byte]** for registration intent; behavior **[ext]**.

## 6. Late-session additions (Nov 24–25, previously unindexed)

The final session extended coverage into the service's operational loop and the EOS SDK integration layer: svc main loop + 27 helpers, periodic worker `0x4253C0`, watchdog pattern, named events, SEH helpers, telemetry sender carve; EOSSDK notify-manager singleton, "real fire" hunt, platform interface tree, log implementation; driver primary/alt dispatcher deep carves; adll preflight depth-3 and OpenEvent consumers; Wine detection flow; WRMSR decode. See `_MASTER_INDEX_FINAL.md` §"Nov-25 session" for the full list. **Caution:** the alt-dispatcher deep carve and chain re-walk use the byte-refuted base `0x14004dcc3` — their walk results are suspect (`_AUDIT_REPORT.md` §4). Stage 116's callback attribution returned 0/8 (§4.3 above).

## 7. Corrections applied (summary)

All of `CORRECTIONS.md` (V1, 7 items), `CORRECTIONS_V2.md` (6 items), `CORRECTIONS_V3.md` (svc 32-bit), `CORRECTION_V4` (K3 integrity), `CORRECTION_V5` (unified base) are in force, plus this audit's resolutions:

| Topic | Retracted | Current |
|---|---|---|
| VM entries | "31 lifted VM entries" | native fns / call stubs; real dual dispatchers (§3.1) |
| Alt base | `0x14004dcc3` (and V5's −0x3895EE typo) | **0x140003DC3**, imm −0x38955E **[byte, audit]** |
| a.dll .data | "34 MB encrypted, decrypted at runtime" | not transformed at load; high-entropy stored content, nature open |
| export d | "1-byte ret decoy" | `c3 cc` trap + real body **[dyn]** |
| svc | x64, 2,730 fns, 0 strings | I386, 5,236 fns, 835 strings |
| Ob callbacks | "strip VM_READ" | identity transform, audit only **[byte]** |
| SHA-1 callers | "21 external callers" | neighbor-fn misattribution |
| inline-obf | 1,956/4,844/2,915 | 4,278/12,128/6,909 = 23,315 |
| IOCTLs | 15 named semantics | 2 high-conf / 13 shape-inferred |
| Corpus size | 240–302 dossiers / ~122 MB | 595 root .md / 2.6 GB; tree 172,529 files / 23 GB |

## 8. Honest coverage

| Unit | Claim | Reality |
|---|---|---|
| Function enumeration | 14,421 (100%) | census complete **[byte]**; semantic labels inherited by 6,076 (42.1%) via 104 confirmed clusters |
| VM handlers | "100% classified" (23,055) | structural + statistical operation-mix tagging; NOT per-handler manual semantics |
| VMENTER chains | "100% executed" (14,845) | emulation traces complete **[emu]**; purpose labels inference-based; 500 (3.4%) manually interpreted |
| Hash verification | 99.2% | determinism + avalanche tests **[emu]** |
| svc | "100%" (1,341) | strict subset only; 25.6% of the 5,236 census |
| Kernel callbacks | suite listed | registration sites NOT statically attributed (Stage 116: 0/8); rests on strings + [ext] |
| Per-binary label coverage | driver 74.9%, b.dll 30.4%, a.dll 11.0%, svc 17.6% | as of `_FINAL_STATUS.md` |

## 9. Open gaps (require dynamic RE — not pursued by this audit)

1. b.dll custom API-hash scheme (in VMP; no standard hash matches).
2. Runtime syscall IDs at 106 sites (55 XOR constants need session context).
3. 13/15 IOCTL semantics.
4. Full VM-opcode semantics (~4,877 K3 ops; needs symbolic lift — Titan build pending).
5. b.dll scanner init path (CreateThread candidate untraced).
6. Primary dispatcher `[r12+0xc0]` consumption mechanism.
7. Kernel-callback registration-site attribution (Stage 116 method failed).
8. Nature of a.dll .data high-entropy content.
9. K3 extraction re-run (127-key shortfall + V4 error).

Tooling for these is installed and documented in `DYNAMIC_TOOLCHAIN_PLAN.md`.

## 10. Navigation

- **Audit evidence & method:** `_AUDIT_REPORT.md`, `audit/`
- **Complete file index:** `_MASTER_INDEX_FINAL.md`
- **Long-form narrative:** `THE_NARRATIVE.md` (confidence table per section)
- **18-section reference:** `EAC_MASTER_DOSSIER.md` (+ FINAL / SUPPLEMENT)
- **Verified facts only:** `ARCHITECTURAL_FACTS.md`, `REPO_READY_FACTS_ONLY.md` (with audit banner)
- **Confirmed labels:** `ALL_CONFIRMED_SEMANTIC_NAMES_V3.md`
- **Per-function data:** `MASTER_ALL_FUNCTIONS.csv`, `extract/fn_dossier/`
- **Corrections:** `CORRECTIONS.md`, `CORRECTIONS_V2.md`, `CORRECTIONS_V3.md`, `CORRECTION_V4_K3_EXTRACTION_ERROR.md`, `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md`
