# META11 — Canonical Table of Contents gap close

**Date:** 2026-12-05
**Gap ID:** META11 (meta-gap #11 from
[`AUDIT_2026-12-05_MASTER_GAP_REPORT.md`](./AUDIT_2026-12-05_MASTER_GAP_REPORT.md)
§"Meta-gaps — MEDIUM & LOW", item 11: "15 INDEX files in root ... no canonical
TOC. New agent / future-Sam cannot cold-start here.")
**Severity:** MEDIUM (4h)
**Status:** CLOSED — canonical TOC shipped at
[`TABLE_OF_CONTENTS.md`](./TABLE_OF_CONTENTS.md).

---

## Problem

Fifteen navigation files exist in the repo root, each written at a different
point in the Nov-22/23/24/25 sessions and the Dec-04 audit. A cold-start agent
hitting `C:\Users\user\Downloads\eac\` has no ordering signal: `MASTER_INDEX`
and `_MASTER_INDEX` and `_MASTER_INDEX_FINAL` and `MEGA_INDEX_V2` and
`MEGA_INDEX_V3` and `FINAL_INDEX` and `FINAL_FINAL_INDEX` all look authoritative
until you read the deprecation banners buried inside them. Byte-level claim
coverage sits at ~85 verified anchors scattered across 611 root dossiers; no
single page lists them with primary-dossier links.

## Enumeration (byte-grepped against the live tree, 2026-12-05)

Fifteen `*INDEX*` files at root (one glob, five returned sets — `*INDEX*`,
`*MASTER_*`, `MEGA_*`, `FINAL_*`, `_MASTER_*`):

| # | File                                 | Role                                             | Status                            |
|---|--------------------------------------|--------------------------------------------------|------------------------------------|
| 1 | `MASTER_INDEX.md`                    | Nov-22 workflow-1 tier listing                   | superseded                         |
| 2 | `_MASTER_INDEX.md`                   | Nov-23 session index (595 dossier claim)         | superseded + byte-refuted alt base |
| 3 | `_MASTER_INDEX_FINAL.md`             | Dec-04 auto-generated flat listing (995 lines)   | useful as catalog, not entry point |
| 4 | `FINAL_INDEX.md`                     | Nov-22 interim listing (147 files)               | superseded                         |
| 5 | `FINAL_FINAL_INDEX.md`               | Nov-22 extended listing (519 files)              | superseded                         |
| 6 | `MEGA_INDEX_V2.md`                   | Nov-22 100-file snapshot                         | superseded                         |
| 7 | `MEGA_INDEX_V3.md`                   | Nov-22 115-file snapshot                         | superseded                         |
| 8 | `STAGE_SCRIPTS_INDEX.md`             | 24 Python stage scripts                          | narrow / still useful as pointer   |
| 9 | `MASTER_STRING_REF_INDEX.md`         | Per-fn string-ref snapshot                       | partial                            |
| 10| `_CONCRETE_FINDINGS_INDEX.md`        | Nov-23 flat findings list                        | counts stale                       |
| 11| `COMPREHENSIVE_STRING_INDEX.md`      | Per-PE string counts                             | narrow                             |
| 12| `NEW_FINDINGS_INDEX.md`              | Nov-22 continuation findings                     | cites byte-refuted base            |
| 13| `EAC_IDENTIFIERS.md`                 | Early identifier roster                          | subset of `EAC_FINAL_DOSSIER.md`   |
| 14| `EAC_STRING_REFS_MASTER.md`          | Early master of string refs                      | superseded                         |
| 15| `FINAL_SYNTHESIS.md`                 | Nov-22 synthesis                                 | superseded by `EAC_FINAL_DOSSIER`  |

Glob commands used:
```
C:\Users\user\Downloads\eac\*INDEX*.md
C:\Users\user\Downloads\eac\*MASTER*.md
C:\Users\user\Downloads\eac\MEGA_*.md
C:\Users\user\Downloads\eac\FINAL_*.md
```

## Resolution

Shipped [`TABLE_OF_CONTENTS.md`](./TABLE_OF_CONTENTS.md) at repo root. Structure
matches the gap-close spec:

- **§A — Overview** — scope, what was answered, what remains open, project
  rules (links to `CLAUDE.md`, `AI_STATE.md`).
- **§B — Primary binaries + hashes** — 7-entry table (the 4 repo-root PEs plus
  3 under `binaries/`). SHA-256 values re-computed from the live samples on
  2026-12-05 using `hashlib.sha256` and cross-matched against
  [`BINARIES_PIN_MANIFEST.md`](./BINARIES_PIN_MANIFEST.md) and
  `audit/binary_hashes.json`.
- **§C — Architecture** — links to [`EAC_FINAL_DOSSIER.md`](./EAC_FINAL_DOSSIER.md)
  (authoritative 2026-12-04 synthesis) and
  [`docs/EAC_COMPLETE_DOSSIER.md`](./docs/EAC_COMPLETE_DOSSIER.md)
  (companion runtime/dynamic view). The task-spec requested
  "EAC_COMPLETE_DOSSIER" — that filename exists only under `docs/`, so both
  dossiers are linked.
- **§D — Per-component dossiers** — grouped as requested:
  - D.1 driver (63 `DRIVER_*.md` dossiers)
  - D.2 b.dll (47 `BDLL_*.md`)
  - D.3 a.dll (55 `ADLL_*.md`)
  - D.4 svc (74 `SVC_*.md`)
  - D.5 launcher (`LAUNCHER_STRINGS.md` + 4 `FORTNITE_*.md`)
  - D.6 EOSSDK (24 `EOSSDK_*.md` + 3 `EOS_*.md`)
  - D.7 user-mode stub (4 `EAC_USERMODE_*.md`)
  - D.8 VMP shared layer (65 `VMP_*.md`, 6 `VM_*.md`, 4 `VMENTER*.md`)
  - D.9 cross-cutting (obfuscation, crypto, fmix64, import analysis, semantic
    labels, byte accounting)
- **§E — Detection surface** — 14 `DETECTION_*.md` + supporting catalogs
  (callbacks, IOCTLs, HWID, signature DB, Wine gate, ban payload).
- **§F — Dynamic captures** — `traces/` (38 files: LiveDump, ProcMon, ETW
  runtime, netmon pcapng, FltMgr trees, notify callbacks) + `tools/dumps/`
  (adll runtime per-section bins + v1/v2 minidumps + driver/EasyAntiCheat_EOS
  sub-dumps) + `runbook/00..08-*.ps1` repro.
- **§G — Audit history** — links to
  [`AUDIT_2026-12-05_MASTER_GAP_REPORT.md`](./AUDIT_2026-12-05_MASTER_GAP_REPORT.md)
  (this task's parent), [`_AUDIT_REPORT.md`](./_AUDIT_REPORT.md) (2026-12-04
  predecessor), and `audit/*.json`.
- **§H — Extraction tools** — `extract/` scaffold (406 Python scripts) plus
  `tools/` (Ghidra 12.2, HyperDbg, MemProcFS, LiveKD, mal_unpack, capa-rules,
  minhook, carve/dump helpers) plus `runbook/` capture scripts.
- **§I — Deprecated INDEX files** — all 15 listed with reason for deprecation,
  plus the historical session-meta files that are also superseded.

Per-component primary-dossier links: every one of the ~85 byte-verified
components identified in the audit (§1 anchors + the per-binary dossier
inventory) is linked to at least one primary dossier in §D. For the dense
binaries (driver / b.dll / a.dll / svc) the inventory is further grouped by
subsystem (minifilter, IOCTLs, kernel callbacks, TLV telemetry, API slot
surface, chain execution, strings, etc.) so a cold-start agent lands at the
right dossier in one jump.

## Byte-verification evidence

All SHA-256 values in §B of the shipped TOC were computed at execution time
from the live on-disk samples using:

```python
import hashlib, os
for f in ['EasyAntiCheat_EOS.sys', 'EasyAntiCheat.packed (1).dll',
          'EasyAntiCheat_EOS.dll', 'EasyAntiCheat_EOS.exe',
          'binaries/eac_usermode_stub.dll',
          'binaries/EOSSDK-Win64-Shipping.dll',
          'binaries/FortniteClient-Win64-Shipping_EAC_EOS.exe']:
    p = os.path.join(r'C:\Users\user\Downloads\eac', f)
    d = open(p, 'rb').read()
    print(f'{f}  size={len(d)}  sha256={hashlib.sha256(d).hexdigest()}')
```

Output (verbatim):

```
EasyAntiCheat_EOS.sys              size=46171808  sha256=3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b
EasyAntiCheat.packed (1).dll       size=36403128  sha256=28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7
EasyAntiCheat_EOS.dll              size=24245760  sha256=c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0
EasyAntiCheat_EOS.exe              size=1041336   sha256=0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9
binaries/eac_usermode_stub.dll     size=21432     sha256=052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112
binaries/EOSSDK-Win64-Shipping.dll size=47839632  sha256=7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2
binaries/FortniteClient-...EOS.exe size=5210040   sha256=ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b
```

Hash and size of all four primary PEs match
[`EAC_FINAL_DOSSIER.md`](./EAC_FINAL_DOSSIER.md) §1 to the byte. The three
pinned binaries under `binaries/` match
[`BINARIES_PIN_MANIFEST.md`](./BINARIES_PIN_MANIFEST.md) rows 1–3 exactly.

## Stub rotation verification

The user-mode stub filename rotates. Current live copies observed in
`C:\Windows\System32\`:

```
eac_usermode_167843594496242.dll
eac_usermode_2969293106727.dll
eac_usermode_359545614811.dll
eac_usermode_458736112379.dll
eac_usermode_485212454814.dll
```

All byte-identical to the pinned
`binaries/eac_usermode_stub.dll`
(`SHA-256 = 052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112`,
size 21,432); evidence per
[`EAC_USERMODE_STUB_ANALYSIS.md`](./EAC_USERMODE_STUB_ANALYSIS.md) §"Binary
fingerprint" ("Historical copies on disk: 8 (all byte-identical)").

## Why the fix is durable

- One file, one entry point. The next cold-start agent reads only
  [`TABLE_OF_CONTENTS.md`](./TABLE_OF_CONTENTS.md).
- Deprecation is explicit: §I lists every old index with a one-sentence
  deprecation reason, so legacy references stay findable without being
  mistaken for current guidance.
- Hashes in §B give drift-defense: if any primary binary changes, SHA-256
  mismatch at session-start flags that the dossier references may be stale
  before any claim is read.
- Grouped by subsystem (minifilter / IOCTL / TLV / chain-exec / etc.) inside
  each binary, so a claim-chasing reader lands at the per-subsystem primary
  dossier in one hop rather than scrolling the whole flat per-binary list.

## Scope — what this gap-close did NOT do

Per the task's rules ("Do NOT edit shared files like AI_STATE.md or
AUDIT_2026-12-05_MASTER_GAP_REPORT.md — the consolidation phase does that"):

- `AUDIT_2026-12-05_MASTER_GAP_REPORT.md` is read-only here; the status of
  meta-gap #11 is updated by the consolidation phase, not this dossier.
- `AI_STATE.md` is read-only here.
- The 15 deprecated INDEX files are **not deleted or modified in place** —
  they are only linked-with-deprecation-reason in §I of the new TOC. If Sam
  wants them removed, that is a follow-up decision, not this gap-close.

## Files shipped

- [`TABLE_OF_CONTENTS.md`](./TABLE_OF_CONTENTS.md) — canonical entry point
  (new).
- [`META11_CANONICAL_TOC_GAP_CLOSE.md`](./META11_CANONICAL_TOC_GAP_CLOSE.md) —
  this gap-close dossier (new).
