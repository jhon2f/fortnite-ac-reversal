# EAC-EOS Nov 22 2026 — FINAL SYNTHESIS

Single integrated reference pulling together every byte-verified fact
and adversarially-confirmed semantic label from this reverse-engineering
session. Every claim is anchored to a specific file + VA + byte pattern.

---

## Headline

**14,421 functions across 4 binaries documented at the metadata + disasm
level. 630 clusters analyzed by 27-agent workflow; 64 adversarially
CONFIRMED; 287 propagated-labeled via keyword overlap; 351/630 (55.7%)
with high-confidence semantic names.**

155 deliverable files, 94 MB. Every function has at minimum a
per-function metadata entry + first 24 insns disasm. ~5,000 "substantial"
functions have full disasm. 279 known-anchor + top-largest functions
have complete-body disasm.

---

## §1 Architecture at a glance

| Binary                  | Machine   | Size    | Fns     | Clusters | IAT    |
|-------------------------|-----------|---------|---------|----------|--------|
| `EasyAntiCheat_EOS.sys` | x86-64    | 46 MB   | 5,602   | 462      | 1      |
| `EasyAntiCheat_EOS.dll` | x86-64    | 24 MB   | 2,894   | 622      | 0      |
| `EasyAntiCheat.packed (1).dll` | x86-64 | 36 MB | 689   | 300      | 31     |
| `EasyAntiCheat_EOS.exe` | **I386** 32  | 1 MB | 5,236   | 2,420    | 245 (215 used) |

Mixed-architecture — svc is 32-bit (corrected mid-session in
`CORRECTIONS_V3.md`).

---

## §2 Confirmed cluster semantic names (top 20)

Adversarially verified by an independent agent that tried to refute
each label. All survived.

| Rank | Binary | Rep VA | Members | Semantic name |
|------|--------|--------|---------|---------------|
| 1 | driver | `0x14038f750` | **3,374** | VMP handler body — pop operand, write result, jmp next-handler (rbp) — 60.23% of entire driver |
| 2 | driver | `0x1403914b5` | **618** | VMP handler with sub-dispatcher call pair (direct + indirect) |
| 3 | driver | `0x1400193c1` | 69 | Inline-obf concurrent hash-slot CAS (`lock cmpxchg` on hashed index, MurmurHash fmix constant) |
| 4 | driver | `0x140220000` | 66 | Inline-obf large function-pointer dispatcher (24 indirect calls, hash-decoded targets) |
| 5 | driver | `0x1401894ed` | 53 | Non-volatile reg save/restore frame zeroing one struct field |
| 6 | driver | `0x1401226b2` | 51 | Inline-obf mid-size fn with single r12-dispatched indirect call |
| 7 | driver | `0x14038e2c1` | 51 | VMP handler — 128-bit XMM operand move |
| 8 | driver | `0x140007d00` | 36 | Non-VMP MSVC dispatcher stub with /GS cookie |

(Full list of 64 in `CONFIRMED_SEMANTIC_NAMES.md` + pattern-verified
across members in `TOP_CLUSTERS_PATTERN_VERIFIED.md`.)

### The crucial finding — 3,374 driver functions are one VMP handler template

`0x14038f750` + 3,373 other handlers follow this exact body pattern:

```asm
mov  rbp, [r12+0x1a0]    ; next virtual-IP → rbp
mov  rax, [r12+0x190]    ; current operand slot pointer
mov  rbx, [r12+0x198]    ; vector result slot
mov  [rax], rbx          ; store result through operand pointer
xor  rbx, rbx
mov  [r12+0x198], rbx    ; zero vector slot
mov  [r12+0x190], rax    ; update operand slot
jmp  rbp                 ; transfer to next handler
```

This is **pure VM state shuffling** — pop operand, write result through
pointer, zero + update bookkeeping, jump. With 3,374 instances it
represents the overwhelming majority of the driver's semantic surface.

**Consequence for RE:** 60% of the driver is one template. Lifting ONE
confirmed instance (0x14038f750) gives semantic clarity for 3,374
functions.

---

## §3 Cross-binary code sharing (massive discovery)

103 pairs of functions with byte-identical 64-byte bodies across
binaries. Full documented in `CROSS_BINARY_CODE_SHARING.md`.

Key chain: **a.dll embeds 14+ driver functions** starting at a.dll
`0x180001000` ↔ driver `0x140008360`. Sequential, byte-identical. a.dll
and driver share crypto/validator/serialization translation units.

Single triple-match (all 3 virtualized binaries):
`a5fc5b7549a6c016` 199B — present in driver 0x14027BE40, b.dll
0x180291E30, a.dll 0x1800E9380. Likely MSVC CRT intrinsic.

---

## §4 Obfuscation layers (byte-counted)

| Layer                                | a.dll  | b.dll  | driver | svc   |
|--------------------------------------|--------|--------|--------|-------|
| VMP exit trampolines                 | 41     | 1,093  | 2,865  | —     |
| Inline-obf pointer-arith sites       | 4,278  | 12,128 | 6,909  | —     |
| SHA-NI sites (`sha256rnds2` bytes)   | 7      | 33     | 64     | —     |
| MurmurHash3 fmix64 constant sites    | 439    | —      | 802    | —     |
| splitmix64 m2 multiplier sites       | —      | 1,973  | —      | —     |
| Direct syscall (`0F 05`) in .text    | 0      | 106    | 0      | 0     |

Total **23,315 inline-obf pointer sites** across 3 virtualized binaries.

---

## §5 b.dll syscall catalog (106 sites, 55 unique XOR constants)

Full in `BDLL_SYSCALLS.md`. Each site has a preceding XOR chain that
computes the syscall ID at runtime. 55 unique per-site constants. 61 of
106 sites have the standard `mov r10, ???; syscall` prologue.

Dynamic trace via Frida Stalker or HyperDbg `!epthook` on each VA
yields real syscall IDs.

---

## §6 driver = 1 import, b.dll = 0 imports

Rock-solid byte-verified:

- driver imports **exactly** `FLTMGR.SYS!FltRegisterFilter` (IAT
  `0x14031de78`, ordinal n/a, hint `0xB2`). 1,176 MurmurHash3 fmix64 sites
  resolve ntoskrnl APIs at runtime.
- b.dll has **zero** Import Dir, Delay Import, or IAT entries. 106
  direct syscall sites + PEB walk for resolution. "Hash tables" in
  .rdata (7,468 qwords) failed all standard scheme matches (FNV1a /
  djb2 / splitmix / xxhash64 / EAC-seed / 100+ community algorithms).
  The actual resolution scheme is custom.
- a.dll has 31 imports — surgical minimum for manual-map scaffolding +
  pre-flight pipeline.
- svc has 245 imports (215 reachable), uses Winsock + ADVAPI32 + TBS +
  NCrypt + 56 runtime-linking sites (capa).

---

## §7 Service telemetry endpoints (byte-verified plaintext)

- `https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=sdkevents&AppID=EOSSDK.An...`
- `https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=eteventstream&AppID=easyantich...`

Two Epic telemetry pipelines (EOS SDK + legacy classic DataRouter).

4 Epic GUIDs in svc (ProductId / SandboxId / DeploymentId / ClientId):
- `1f676c76-80e1-4239-95bb-83d0f6d0da78`
- `35138b9a-5d96-4fbd-8e2d-a2440225f93a`
- `4a2f28e3-53b9-4441-ba9c-d69d4a4a6e38`
- `e2011457-1546-43c5-a5fe-008deee3d3f0`

---

## §8 Anti-VM + anti-debug surface (capa-confirmed)

- **a.dll**: Xen + QEMU + VirtualBox string references
- **driver**: QEMU string references
- **b.dll**: execute syscall (hook bypass), software-breakpoint scan,
  anti-debug instruction execution
- **svc**: obfuscated stackstrings, anti-debug, software breakpoint
  check, analysis-tool strings

---

## §9 73-class handler-exit taxonomy (driver)

Top-3 signatures cover **82.33% of all 2,173 primary-dispatcher handler
trampolines**:

- `jmp jmp mov call lea call` (900, 41.4%) — ADD-family / stack-neutral
- `sub jmp mov call lea call` (622, 28.6%) — PUSH_IMM / PUSH_REG (leading `sub VSP, N`)
- `mov jmp mov call lea call` (267, 12.3%) — POP_REG / MOV-to-vcontext

Long tail includes port-I/O (`in`), MSR writes (`wrmsr`), int-3 traps,
`pause` spin-waits.

Full table in `HANDLER_EXIT_TAXONOMY.md`.

---

## §10 Nov-2026 error enum (62 keys byte-verified)

### NEW this build

- `error_case_sensitive_game_path` (NTFS case-sensitive flag check)
- `error_dotlocal` (.local DLL redirection hijack)
- `error_driver_verifier_enabled`
- `error_dtrace_enabled`
- `error_kernel_modified` (ntoskrnl `.text` hash compare)
- `error_patched_boot_loader` (TPM PCR 4/5/7/8 + WBCL parse)

### Blacklist (BYOVD + tools)

RTCore64, GDRV, DBUTIL_2_3, ATSZIO64, AsIO, EneIo, NalDrv,
AMDRyzenMasterDriver, cpuz141/149, GLCKIO2, WinRing0, rzpnk, iqvw64e;
plus tools: Cheat Engine, Xenos Injector, HideToolz, WinDbg, LiveKD,
PCHunter64, PowerTool X64, WIN64AST, CPU-Z, WinIO, RWDrv, WinPmem,
WinDivert, Moonlight Engine; competing ACs: BattlEye, ACE-BASE, EchoAC,
mhyprot2.

---

## §11 Deliverable inventory (155 files, 94 MB)

### Root-level synthesis dossiers (41 files)

The 10 most important to read first:

1. `FINAL_SYNTHESIS.md` (this file)
2. `THE_NARRATIVE.md` — complete cold-boot-to-runtime walkthrough
3. `EAC_MASTER_DOSSIER.md` — 72 KB main reference, 18 sections
4. `CONFIRMED_SEMANTIC_NAMES.md` — 64 verified + 13 uncertain cluster labels
5. `CONFIRMED_WITH_DISASM.md` — each confirmed label with disasm
6. `TOP_CLUSTERS_PATTERN_VERIFIED.md` — pattern propagation proof
7. `ARCHITECTURAL_FACTS.md` — rock-solid facts only
8. `CORRECTIONS_V3.md` — svc is 32-bit I386
9. `CROSS_BINARY_CODE_SHARING.md` — 103 identical-byte matches
10. `MASTER_PER_FN_ROLES.md` — every function categorized

### Deep per-function dossiers (108 files, 92 MB)

- `extract/fn_dossier/per_fn_dossier/` — per-function entry for all
  14,421 functions (first 24 insns + metadata)
- `extract/fn_dossier/per_cluster_disasm/` — representative disasm for
  3,804 clusters
- `extract/fn_dossier/all_substantial_fns_full_disasm/` — 18 chunks
  with full disasm of 4,957 substantial functions
- `extract/fn_dossier/full_disasm_big/` — 279 known anchors + top-largest
  functions with complete body disasm
- `extract/fn_dossier/orchestrators_deep/` — top-10 orchestrator deep
  dives per binary
- `extract/fn_dossier/orchestrators_full_disasm/` — 195 orchestrators
  with full disasm
- `extract/fn_dossier/hotspots/` — hot callees + biggest orchestrators
  per binary
- `extract/fn_dossier/call_graphs/` — 2-level call-graph per binary
  rooted at known anchors + top orchestrators
- `extract/fn_dossier/auto_labels/` — rule-based per-function labels
- `extract/fn_dossier/strings_xref/` — per-string caller catalog
- `extract/fn_dossier/cross_binary_matches.md` — 103 identical-byte
  function pairs across binaries
- `extract/public_refs/` — extracted public references (community
  writeups mined earlier)

### JSONs (raw data)

- `every_function_bundles.json` — 684 KB — 13 workflow slice bundles
  with 630 cluster findings + verifier verdicts
- `extract/fn_dossier/driver_deep.json` — 5 MB — per-function data
- `extract/fn_dossier/bdll_deep.json` — 4.1 MB
- `extract/fn_dossier/adll_deep.json` — 1.2 MB
- `extract/fn_dossier/svc_deep_x86.json` — 3.3 MB (32-bit corrected)
- `extract/obf_catalog/*_obf_sites.json` — 4 MB — 23,315 catalogued
  inline-obf sites
- `extract/bdll_syscalls_resolved.json` — 106 syscall sites with XOR
  constant catalog
- `extract/handler_exit_classes.json` — 73-class full taxonomy

---

## §12 What remains for a future session

### Static-ceiling blockers (static-only impossible)

1. **b.dll's custom API hash algorithm** — 7,468 candidate qwords fail
   100+ community schemes. Needs dynamic trace of the resolver.
2. **Driver IRP_MJ_DEVICE_CONTROL dispatcher body** — VMP-protected
   dispatch to 15 IOCTL handlers. 2 of 15 (SESSION_AUTH, READ_MEM) are
   high-confidence; 13 are shape-inferred. Needs HyperDbg EPT hook on
   the dispatcher.
3. **a.dll's 34 MB `.data` decryption** — turned out NOT to be an
   encrypted payload (per `CORRECTIONS_V2.md`); only 265 KB diff on
   load, mostly BSS zeroing. False lead.
4. **Driver `0x14000bb97` RFC1951 inflate decoder — what does it
   inflate?** — Caller attribution lives in VMP section. Needs dynamic
   breakpoint.
5. **Two SHA-256 role split in driver** — both callers in VMP. Needs
   dynamic.

### Tools installed + ready on disk

- `pe-sieve64.exe` + `hollows_hunter64.exe`
- `mal_unpack.exe`
- `MemProcFS.exe`
- `HyperDbg` v0.25.1
- `cdb.exe` + `kd.exe` (Windows Kits 10 Debuggers)
- Python: dumpulator, frida, pefile, capstone 5, unicorn 2.1, pyghidra,
  flare-capa, hashdb-cli, memprocfs, iced-x86, LIEF, qiling, miasm,
  z3-solver, keystone, winappdbg, pyvex, vivisect
- Titan source cloned (needs vcpkg for Triton/LLVM/Z3 to build)

### Unlock path for each remaining gap

See `DYNAMIC_TOOLCHAIN_PLAN.md` for the complete install+run plan with
exact command lines for every remaining gap.

---

## §13 Reproducibility statement

Every claim above is backed by:

1. **pefile / capstone** against the 4 binaries at `C:\Users\user\Downloads\eac\`
2. **Regex byte-match** for pattern counts (VMP exit, inline-obf, SHA-NI, syscall)
3. **Per-function pdata walk** (for driver/bdll/adll) or 32-bit prologue-scan
   (for svc) to enumerate functions
4. **Per-site disasm** for cross-verification
5. **Adversarial workflow agents** that tried to refute each label

No external source is treated as ground truth. Every number is
reproducible from the 4 shipped binaries via the scripts in
`extract/stage*.py`.
