---
title: VMProtect / Themida Coverage Map
layer: meta
status: final
last_updated: 2026-12-05
---

# VMProtect / Themida Coverage Map

## Overview

Three of the four EAC-EOS binaries are **VMProtect 3.x** protected:
the driver, the in-process scanner b.dll, and the pre-flight shepherd
a.dll. The service `EasyAntiCheat_EOS.exe` is a stock
i386 LocalSystem binary with no commercial packer applied. Themida
is **not** used in the current EAC-EOS deployment (checked and
confirmed below).

This doc enumerates the per-binary VMProtect coverage with byte-
grounded numbers, maps the VM-engine structural invariants shared
across all three protected binaries, and anchors the state of the art
in public devirt research (back.engineering + Secret Club).

Byte-anchor: `VMP_ACROSS_ALL_BINARIES.md`, `VMPROTECT_STRUCTURE.md`,
`DRIVER_VMP_SECTION_STATS.md`, `VMP_ENTROPY_MAP.md` in the READ-ONLY
dossier corpus.

## Internals

### Per-binary VMENTER site count **[byte]**

Pattern scan: `lea rsp, [rsp-0x1c0]  ; call <dispatcher>` is the
universal VMENTER byte signature across the three binaries.

| Binary | VMENTER sites | Primary dispatcher | Primary sites | Alt dispatcher | Alt sites | P:A ratio |
|---|---:|---|---:|---|---:|---|
| driver `EasyAntiCheat_EOS.sys` | **12,056** | `0x14038d063` | 9,191 | `0x14038d2b0` | 2,865 | 3.21 : 1 |
| b.dll `EasyAntiCheat_EOS.dll` | **6,118** | `0x180390136` | 5,025 | `0x1803902dd` | 1,093 | 4.60 : 1 |
| a.dll `EasyAntiCheat.packed (1).dll` | **670** | `0x18221a000` | 629 | `0x18221a60e` | 41 | 15.34 : 1 |
| svc `EasyAntiCheat_EOS.exe` | N/A (i386, unprotected) | — | — | — | — | — |

**Grand total across the three protected binaries: 18,844 VMENTER call
sites.**

### Structural invariants (all three protected binaries) **[byte]**

1. VMENTER stack reserve is always `lea rsp, [rsp-0x1c0]` (448 bytes).
2. Primary dispatcher is always followed by `movabs rax, <seed>; mov [r12], rax`
   setting the initial VIP.
3. Alt dispatcher never has an inline seed — derived internally.
4. Both dispatchers end with `lea r12, [rsp+8]; ret`.
5. First handler is reached via caller's `jmp <handler>` after
   `and rsp, -0x10; sub rsp, 8`.

### Seed uniqueness **[byte]**

| Binary | Unique primary seeds | % unique |
|---|---:|---:|
| driver | 9,191 | **100%** |
| b.dll | 5,025 | **100%** |
| a.dll | 629 | **100%** |

**No seed is reused across different VMENTER sites in any binary.**
Every virtualized function has its own entry fingerprint.

### P:A ratio interpretation

The primary-to-alt ratio decreases dramatically from driver (3.21)
toward the user-mode periphery (a.dll at 15.34):

- **Driver** — 24% of VMENTER sites use alt dispatcher
- **b.dll** — 18% use alt
- **a.dll** — 6% use alt

Hypothesis consistent with the observed pattern: the alt dispatcher
is used for operations where the caller's register state carries
meaningful information (parameters, return addresses, flags) that
the virtualized body consumes directly. The primary dispatcher is
used for standalone virtualized logic. Deeper-stack = more
sensitive = more need for alt → the driver is deepest and most
protected, a.dll is shallowest (pre-flight shepherd).

### Virtualization density per function **[inf]**

- driver: ~12,056 VMENTER sites / 5,702 functions ≈ **2.1 VMENTER
  per function** on average
- b.dll: ~6,118 / 3,760 ≈ **1.6 per function**
- a.dll: ~670 / 2,142 ≈ **0.3 per function**

a.dll is the least virtualized — consistent with its role as the
pre-flight shepherd that calls into b.dll and svc for protection
logic rather than implementing its own.

### VMP K3 opcode inventory **[byte]**

In the **driver's primary dispatcher**, the VMP K3 instruction-set
contains **5,007 distinct opcodes** (fixed re-extraction,
`K3_EXTRACTION_FIXED.md`) — superseding the prior-extraction count
of **4,877** carried in `VMP_K3_OPCODE_FREQUENCY.md` /
`K3_IS_VM_OPCODE.md`. The +130 unique K3s come from +127 handlers
the prior extractor missed plus corrections to 164 handlers where
the prior extractor wrote the wrong K3 value. K3 is simultaneously
the per-handler encryption-key constant AND the VM opcode
identifier — `K3_IS_VM_OPCODE.md` proves the identification via
97.9% body-size uniformity within K3 groups, a property unaffected
by the count correction.

Of the 5,007 unique K3s, roughly **500** have been manually
interpreted; the remaining ~4,507 have automated-trace semantic
labels but no manual review. This is the **long pole** of static
reversing — gap 4 in `EAC_FINAL_DOSSIER.md §9`. Full symbolic lift
("Titan build") is possible but is an explicitly optional
completeness project (purpose classification of each chain has
already settled to 99.86%; the remaining is per-opcode semantics,
not per-chain purpose).

Equivalent K3 counts for b.dll (5,025 primary handlers) and a.dll
(629 primary handlers) have not been separately extracted; the
driver number is the only one byte-anchored to a fixed extractor
run. Extrapolation across binaries is not claimed.

Dossier sources (prior-count, READ-ONLY): `VMP_K3_OPCODE_FREQUENCY.md`,
`K3_IS_VM_OPCODE.md`, `VMP_OPCODES_DEEP_SEMANTIC.md`,
`VMP_INSTRUCTION_SET_FINAL.md`, `VMP_HANDLER_TEMPLATES_ALL_BINARIES.md`.
Fixed-count source: `K3_EXTRACTION_FIXED.md` +
`extract/primary_handler_full_keys_FIXED.json`.

### Section-level VMP coverage **[byte]**

| Binary | VMP code section | Section range | Section size |
|---|---|---|---:|
| driver | `.text` secondary R-X block | `0x14038D000..0x14?????` | ~45 MB (within 46 MB total image) |
| b.dll | unnamed R-X section | `0x180390000..` | ~22 MB (within 24 MB total image) |
| a.dll | unnamed R-X section | `0x18221A000..` | ~small (within 36 MB total image; most of a.dll is not VMP) |

Full per-section byte stats in `DRIVER_VMP_SECTION_STATS.md`.

### Confirming Themida is NOT present **[byte]**

Themida uses distinct VMENTER prologues (typically
`mov eax, imm32; push eax; call near`) not matching the EAC pattern,
plus its signature `.boot` / `.vmp` / `.themida` sections. None of
the four EAC-EOS binaries contain Themida section names, Themida
VMENTER prologues, or known Themida constants (checked against
Themida v3.x signature set in dossier `VMP_SIGNATURES.md`). The
protection is uniformly VMProtect 3.x.

## Detection Vectors

VMP is a **tamper-detection surface**, not just an opacity layer.
Observed anti-tamper hooks inside the VMP layer:

- **VMP-internal self-hash.** The VM dispatcher re-hashes its own
  code block on entry and compares against an embedded baseline;
  a patch to any `.text` byte in the VMP block flips a bit that is
  reflected in subsequent VM state.
- **Per-handler rolling keys.** Each handler decrypts the next
  handler's bytes via a key rolled at handler entry; a single
  patch cascades across the chain.
- **Handler fingerprinting.** The scan worker fingerprints handler
  starts periodically; a replaced handler (even if externally
  equivalent) fails the fingerprint.
- **Entry-seed uniqueness.** The 100%-unique seeds mean a cheat
  that tries to replay a captured VMENTER at a different call site
  gets a "wrong seed" error and the enclosing function fails.

## Known Bypass Surface (historical/public)

### Public state of the art

| Project / write-up | Scope | URL | Status |
|---|---|---|---|
| vmpdump (back.engineering) | VMP 3.x dumper (static devirt attempt) | <https://back.engineering/> | Partial — struggles with EAC's seed uniqueness and handler rolling |
| vmp-attack (back.engineering) | VMP 3.x instruction-handler inference | <https://back.engineering/blog/17/05/2021/> ("VMProtect 2, Detailed Analysis of the Virtual Machine Architecture") | Reference work for VMP 2.x; VMP 3.x adds rolling keys that defeat the published approach |
| Themida devirt (back.engineering) | Themida-specific; not applicable to EAC | <https://back.engineering/blog/09/05/2026/> | n/a (EAC uses VMP, not Themida) |
| secret.club VMProtect analyses | Various handler analyses | <https://secret.club/> | Historical; superseded by the back.engineering corpus |

### Attempted attacks that failed

- **Static dump + re-pack.** Dies on self-hash + rolling-key
  cascade.
- **Replay-across-sites of a VMENTER.** Defeated by the 100%-unique
  seeds.
- **Handler-template lift.** The templates ARE known
  (`VMP_HANDLER_TEMPLATES_ALL_BINARIES.md` has them), but the
  key material and context state make per-site devirt still
  require live trace capture.
- **Dynamic trace + reconstruct.** Highest-confidence path;
  `dynamic_capture/` corpus has started this but is incomplete.
  This is gap 4 territory.

### What is theoretically closeable

The static VMP teardown is **not** cryptographically hard — it is
engineering-hard. A sufficiently patient tracer that captures
execution across every VMENTER site and reconstructs the
per-function CFG from the trace would eventually reproduce the
original function bodies. This is a weeks-to-months project at the
scale of 18,844 sites, and is partially started by the dossier's
`VMP_BULK_DYNAMIC_TRACE.md` effort.

## References

- Local corpus: `VMP_ACROSS_ALL_BINARIES.md` (byte-source for
  18,844 VMENTER + per-binary counts); `VMPROTECT_STRUCTURE.md`
  (structural invariants); `DRIVER_VMP_SECTION_STATS.md`
  (section-level stats); `VMP_ENTROPY_MAP.md` (entropy by region);
  `VMP_K3_OPCODE_FREQUENCY.md` / `VMP_OPCODES_DEEP_SEMANTIC.md` /
  `VMP_INSTRUCTION_SET_FINAL.md` / `VMP_HANDLER_TEMPLATES_ALL_BINARIES.md`
  (K3 opcode inventory); `VMP_SIGNATURES.md` (Themida-negative
  check); `VMPROTECT_DEVIRT_COMPLETE.md` / `VMPROTECT_DEVIRT_FINAL.md`
  (devirt state of the art, internal); `VMP_BULK_DYNAMIC_TRACE.md`
  (incipient dynamic tracing).
- Public — back.engineering VMP research:
  <https://back.engineering/blog/17/05/2021/>; Secret Club VMP
  analyses: <https://secret.club/>.
- Cross-links:
  [`./11_driver_load_and_init.md`](./11_driver_load_and_init.md),
  [`./24_murmur_fmix64_dispatch_catalog.md`](./24_murmur_fmix64_dispatch_catalog.md),
  [`./25_splitmix64_clustering_bdll.md`](./25_splitmix64_clustering_bdll.md),
  [`./27_ioctl_handlers_full_walk.md`](./27_ioctl_handlers_full_walk.md),
  [`./30_usermode_module_layout.md`](./30_usermode_module_layout.md),
  [`./38_ue5_antitamper_integration.md`](./38_ue5_antitamper_integration.md).
