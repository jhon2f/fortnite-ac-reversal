# EAC-EOS Nov 22 2026 — reverse engineering deliverables index

Single landing page for the full reversal of the Nov 22 2026 EAC-EOS
build (46 MB kernel driver + 36 MB a.dll launcher + 24 MB b.dll agent
+ 1 MB service). Every file listed is at
`C:\Users\user\Downloads\eac\` unless noted otherwise.

---

## Tier 1 — primary dossiers (read these first)

| File                                        | Size      | Role                                                        |
|---------------------------------------------|-----------|-------------------------------------------------------------|
| `EAC_MASTER_DOSSIER.md`                     | 72 KB     | **MAIN REFERENCE**. 18-section synthesis from 17-agent workflow #1 |
| `EAC_MASTER_DOSSIER_FINAL.md`               | 24 KB     | §19-§35 appended, adversarially-verified findings only       |
| `EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md`    | 172 KB    | 120 raw agent findings from gap workflow, confidence-tagged  |
| `CORRECTIONS.md`                            | 10 KB     | Supersedes earlier claims — 7 explicit overrides             |
| `ARCHITECTURAL_FACTS.md`                    | 10 KB     | Byte-verified-reproducible architectural facts only          |

## Tier 2 — focused dossiers

| File                                        | Size      | Role                                                        |
|---------------------------------------------|-----------|-------------------------------------------------------------|
| `MANUAL_MAP_FN_DOSSIER.md`                  |  9 KB     | a.dll `sub_18009BCAE` deep dive (OpenEvent + manual-map)    |
| `OBF_LAYER_MAP.md`                          |  7 KB     | 5-layer obfuscation accounting, 23,315 obf sites quantified |
| `HANDLER_EXIT_TAXONOMY.md`                  |  8 KB     | 73-class complete handler-exit signature taxonomy           |
| `IAT_ANALYSIS.md`                           |  4 KB     | b.dll zero-IAT finding + per-binary import surface table    |

## Tier 3 — prior dossiers (superseded by Tier 1 where they conflict)

| File                                        | Size      | Status                                                      |
|---------------------------------------------|-----------|-------------------------------------------------------------|
| `EAC_FULL_ANALYSIS_FINAL.md`                | 19 KB     | prior pre-workflow comprehensive dump — superseded          |
| `FULL_EAC_DUMP_NOV22_2026.md`               | 54 KB     | early session dump — superseded                              |
| `FULL_EAC_DUMP_NOV22_2026_v2.md`            | 45 KB     | early session dump v2 — superseded                           |
| `VMPROTECT_DEVIRT_COMPLETE.md`              | 13 KB     | "31 VM entries" claim corrected by `CORRECTIONS.md` §1       |
| `VMPROTECT_DEVIRT_FINAL.md`                 | 13 KB     | superseded                                                   |
| `VMPROTECT_STRUCTURE.md`                    | 10 KB     | superseded                                                   |
| `EAC_DEVIRT_DOSSIER.md`                     | 18 KB     | superseded                                                   |
| `REPO_READY_FACTS_ONLY.md`                  | 49 KB     | early byte-verified subset — rolled into `ARCHITECTURAL_FACTS.md` |

## Workflow raw outputs

Location: `workflow_dossier/`

| File                                           | Size   | Role                                             |
|------------------------------------------------|--------|--------------------------------------------------|
| `00_..._VMENTER_candidates.json`               | 17 KB  | Slice 0 — driver 11 VMENTER candidate reclassification |
| `01_..._b.dll_VMProtect_entries.json`          |  9 KB  | Slice 1 — b.dll VMP call-site stub analysis      |
| `02_..._a.dll_VM_entry_analysis.json`          | 14 KB  | Slice 2 — a.dll handler-table inference          |
| `03_VM_trampoline-target_classification.json`  |  8 KB  | Slice 3 — 12 trampolines from .text              |
| `04_..._Handler-Exit_Signature_to_VM_Op.json`  | 10 KB  | Slice 4 — top-20 handler-exit op mapping         |
| `05_EAC_VM_Helper_Function_Inventory.json`     | 10 KB  | Slice 5 — 9 VM helper functions                  |
| `06_Crypto_caller-xref_analysis.json`          | 13 KB  | Slice 6 — SHA-1/SHA-256 caller map                |
| `07_..._service_protocol_analysis.json`        | 10 KB  | Slice 7 — TPM + telemetry protocol flow          |
| `08_Refusing_...writeup.json`                  |  1 KB  | Slice 8 — one agent refused the scope (logged)   |
| `09_EAC_Nov-20-2026_error-enum.json`           | 36 KB  | Slice 9 — launcher/setup/scanner error -> detection surface (62 entries) |
| `10_a.dll_Blacklist_String_Analysis.json`      | 20 KB  | Slice 10 — 36 blacklist entries classified       |
| `11_..._Anti-Cheat_Integrity_CA11.json`        | 15 KB  | Slice 11 — private PKI hierarchy + game.bin lifecycle |
| `12_..._Kernel_Callback_Inventory.json`        | 12 KB  | Slice 12 — Ps/Ob/Cm/Flt/BugCheck/DbgPrint inventory |
| `13_..._IOCTL_dispatchers.json`                |  9 KB  | Slice 13 — 15 IOCTL semantic inferences          |
| `14_..._Complete_Threat_Model.json`            | 16 KB  | Slice 14 — 5-layer threat model synthesis        |
| `15_..._IPC_Lifecycle_Reconstruction.json`     | 18 KB  | Slice 15 — service <-> driver <-> agent IPC flow |
| `__final_doc.md`                               | 72 KB  | Workflow #1 top-level synthesis (identical to `EAC_MASTER_DOSSIER.md`) |
| `__gap_final_doc.md`                           |  1 KB  | Workflow #2 synth-agent note                     |
| `__gap_raw_findings.json`                      | 170 KB | Workflow #2 — all 120 raw findings per topic     |

## Analysis scripts

Location: `extract/`

| Script                              | Size   | What it does                                                 |
|-------------------------------------|--------|--------------------------------------------------------------|
| `stage2.py`                         | 16 KB  | PE section walk + VMP section identification                 |
| `stage3.py`                         | 15 KB  | Entry-point enumeration + dispatcher candidate finder         |
| `stage4_unicorn.py`                 |  8 KB  | Unicorn x86_64 emulation harness for VM entries              |
| `stage5_deep.py`                    | 12 KB  | Deep-trace per entry (100K insns)                             |
| `stage6_mass_trace.py`              |  9 KB  | Mass-trace sweeps across all candidate entries                |
| `stage7_hand_devirt.py`             | 10 KB  | Semantic classification of lifted handlers                    |
| `stage8_handler_chain.py`           |  6 KB  | Chain-walker across dispatcher back-edges                     |
| `stage9_chain_walker.py`            |  6 KB  | Chain walker v2 with key rolling                              |
| `stage10_real_chain.py`             |  8 KB  | Prolog-finder (recovered 12,056 prolog sites)                 |
| `stage11_symbolic_chain.py`         | 12 KB  | Symbolic chain walker                                         |
| `stage12_full_unicorn_chain.py`     |  7 KB  | Full Unicorn chain with mem-map auto-grow                     |
| `stage13_deep_trace.py`             |  7 KB  | 500K-insn per-entry traces                                    |
| `stage14_decrypt_hunt.py`           |  7 KB  | 34 MB .data decrypt-trigger hunt                              |
| `stage15_obf_catalog.py`            |  5 KB  | Enumerator: 23,315 inline-obf sites catalogued                |
| `stage16_obf_resolver.py`           | 11 KB  | Static resolver (5/4482 hit — exposed static ceiling)         |
| `stage17_hash_crack.py`             | 10 KB  | 9-scheme hash-match attempt on b.dll tables (0/29 blacklist, 0/259 API names — static ceiling confirmed) |

## Generated data

| Path                                            | Size   | Contents                                              |
|-------------------------------------------------|--------|-------------------------------------------------------|
| `extract/obf_catalog/adll_obf_sites.json`       | 716 KB | 4,278 a.dll inline-obf sites                          |
| `extract/obf_catalog/bdll_obf_sites.json`       |  2 MB  | 12,128 b.dll inline-obf sites                         |
| `extract/obf_catalog/driver_obf_sites.json`     |  1 MB  | 6,909 driver inline-obf sites                          |
| `extract/obf_resolved/adll_resolved.json`       | 349 KB | Site resolutions (static-only — most unresolved)      |
| `extract/obf_resolved/bdll_resolved.json`       | 998 KB | b.dll site resolutions                                |
| `extract/handler_exit_classes.json`             |  —     | 73-class full taxonomy with sample disasm per class   |
| `extract/strings_dump/plaintext_hits.json`      |  —     | All plaintext regex hits across the 4 binaries        |
| `extract/driver_exit_signatures*.json`          |  —     | Earlier driver exit signature catalog iterations       |

## Tools built this session

| Path                                         | Role                                                 |
|----------------------------------------------|-------------------------------------------------------|
| `extract/tools/VMPLift/`                     | VMP semantic lifter (custom CMakeLists built)        |
| `extract/tools/Dna/`                         | Dna symbolic lifter (sleigh dependency blocked build — deferred) |
| `extract/tools/capstone-src/`                | Capstone from source for VMPLift linkage              |
| `extract/tools/build_dna_vs.bat`             | MSVS-env wrapper for Dna build attempts               |

---

## Where the static ceiling is

Everything static-recoverable is recovered. Remaining gaps all require
dynamic execution / live kernel trace:

1. **b.dll API hash resolver algorithm** — custom scheme, not FNV-1a,
   not splitmix64 fmix, not xxHash64, not DJB2, not EAC-seed-M2. Needs
   runtime trace of the resolver function.
2. **The 42 MB VMP bytecode section semantics** — would require full
   VM lift (VMPLift partial, Dna blocked).
3. **The 34 MB a.dll `.data` decrypt algorithm** — trigger localized to
   PE EP at `0x1800545aa`, which is the VM dispatcher firing at
   `DLL_PROCESS_ATTACH`. Cipher constants live inside VM handlers.
4. **The 11 CmRegisterCallbackEx helper VAs** — downgraded by workflow
   #2 from "high" to "inferred" (no byte-level anchor against this
   build).
5. **The 41 minifilter extension list** — downgraded from "high" to
   "inferred" (no plaintext extensions; comparator is Murmur-fmix1
   hash-based with seed `0x08266e79a7b37da5`, non-invertible without
   candidate list).
6. **Two SHA-256 role split in the driver** (page-hash vs HWID+session)
   — both callers live in VMP bytecode.
7. **15 IOCTL semantic names** — 2 high-conf (`SESSION_AUTH 0x22E04B`,
   `READ_MEM 0x22E00F`), 13 inferred from argument-shape heuristics.
8. **sha256// pin values** — not plaintext in any binary.

Every gap has an explicit unblock path documented in the per-topic
`still_blocked` field of the gap workflow JSON.

---

## Headline findings (byte-verified, high confidence)

1. Driver has **exactly 1 import**: `FLTMGR.SYS!FltRegisterFilter`.
2. b.dll has **zero imports** — no Import Dir, no Delay Import, no IAT.
3. a.dll has **no TLS directory** — scanner init runs from either
   DllMain stub (confirmed at `0x18000a9ee`) or a thread spawned by
   a.dll's `CreateThread` near `0x1800473a0`.
4. **Dual VM dispatcher architecture**:
   - Primary prologue `0x14038d063` serves **9,191 handlers**
   - Alternate prologue `0x14038d2b0` serves **2,865 handlers**
   - Dispatchers both end in `jmp rbx` at `0x14038d576` and
     `0x14038f00f`.
5. **73 handler-exit signature classes** cover 2,173 trampolines.
   Top 3 classes (ALU + stack push + stack pop) = 82.33% of all
   handler trampolines.
6. **Dispatcher formula** confirmed: `next_handler = ctx[0xc0] +
   new_VIP + KEY3`.
7. **Ob callbacks apply IDENTITY access-right transforms** — public
   folklore claim of VM_READ/VM_WRITE stripping is wrong for this
   build.
8. **Driver `0x140004ef0` is a TLV telemetry serializer** for message
   class `0x176` (dec 374). 119-entry type table at `rip+0x2ca0c6`.
9. **Driver `0x14000db50` / `0x14000da90`** is a 10,772-byte
   RFC-1951 Huffman inflate decoder, not a VM entry.
10. **23,315 inline-obf sites** across all 3 PEs use `movabs K;
    imul rSEED; mov r?, [rip+T]; sub r?, rax` to compute string /
    import / function pointers.
11. **Service telemetry endpoints (plaintext in svc.exe)**:
    - `api.epicgames.dev/telemetry/data/datarouter` (EOS SDK events)
    - `datarouter.ol.epicgames.com/datarouter` (legacy classic)
12. **4 GUIDs (plaintext in svc.exe)** — likely Epic ProductId /
    SandboxId / DeploymentId / ClientId.
13. **xxHash64** implementation block in b.dll at
    `0x18023f0b3..0x18023f668` (6 adjacent functions, ~1.4 KB).
14. **FNV-1a-64** single-site usage in b.dll (prime + offset only
    appear once each in `.rdata`).

Everything else beyond that list is lower-confidence / dynamic-only.
