# EAC-EOS (Fortnite build) full research corpus

This is the full research corpus against `EasyAntiCheat_EOS` as it ships with
Fortnite builds through 2026-11-20 (driver `TimeDateStamp 0x6AFBE7DD`) and
the launcher signed 2026-11-26. The `docs/` tree at the repo root is the
curated, byte-verified summary; this corpus is the raw research output that
produced those docs — dossiers, extraction scripts, dynamic-capture kits,
devirtualized VMProtect chains, workflow-agent findings.

Everything here is a copy of the local research tree with OPSEC literals
redacted (email, machine GUIDs, Epic account id, API keys, HWIDs, local IPs,
usernames, local tool names). Non-obvious redactions use `[REDACTED]`;
usernames in paths were rewritten to `user`.

## Layout

```
corpus/
├── INDEX.md                    this file
├── BIG_FILES_NOT_INCLUDED.md   why DRIVER_ALL_CHAINS_*_FULL.md etc are absent
├── dossiers/                   754 root-level .md dossiers (<25MB each)
├── docs-source/                 4 original docs/ files (pre-audit copies)
├── devirt_chains/              13,774 devirtualized VMProtect chain dumps
│   ├── adll/                     627 files (a.dll chains)
│   ├── bdll/                   4,741 files (b.dll chains)
│   └── driver/                 8,406 files (EasyAntiCheat_EOS.sys chains)
├── extract/                    910 extraction scripts + helper docs
├── dynamic_capture/            104 live-capture kits (PowerShell/WinDbg/WPR)
├── audit/                       21 audit-pipeline scripts + stale-finding outputs
├── runbook/                     28 live-capture runbook recipes
├── workflow_dossier/            19 workflow-agent structured findings (JSON)
├── root_scripts/                 2 root-level analysis scripts
├── sidecars/                    55 root-level JSON/YAML sidecars + notes.txt
└── fortnite_side/                2 Fortnite-side protocol JSON documents
```

## What's here, by topic

### Driver (`EasyAntiCheat_EOS.sys`)
- Signature-DB structure (41 sub-patterns, 19 outer records, `SIG_DB_RECORD_FORMAT.md`)
- IOCTL surface (`0x22E007..0x22E06B`, arbitrate channel `0x22E043`)
- Minifilter registration + `0xFF` major-function decoy (`DECOY_fltmgr_major_ff.md`)
- VMProtect handler dispatch (K1/K2/K3) + full devirt chain dumps (`devirt_chains/driver/`)
- PE + load-config fingerprint, `.pdata` unwind graph (`LIVE_DRIVER_PE_REFINGERPRINT.md`)
- 7 side-channel sites (RDTSC, LFENCE/RDMSR, CPU dispatcher, RDPMC, XABORT_DEBUG, CET, WRMSR)

### User-mode stub (`eac_usermode_<random>.dll`)
- 8 `Nt*VirtualMemory` hooks + trampoline counter/bypass globals
- Session-driven stub rotation mechanism
- IOCTL dual-direction 40-byte in/out framing

### Launcher (`FortniteClient-Win64-Shipping_EAC_EOS.exe`)
- Protocol harvest from `a.dll` (strings, URLs, retry/backoff)
- Driver cert chain (`Epic Games Inc.` leaf, `3CD980E3...47A8`)
- VMP decryptor at `0x18221a000`, ciphertext blob at `0x180103000`

### Cross-cutting
- Custom MurmurHash3 fmix64 variant with per-site salts (not standard)
- 1,059 "unresolved hashes" = multiplier constants, not hashes (`CORRECTION_V4_K3_EXTRACTION_ERROR.md`)
- Registry surface + persistent `ErrRpt_LastInitInfo` anchors
- SCM SDDL harvest including non-default `(A;;RPWPRC;;;WD)` ACE

### Scripts (`extract/`)
Mostly Python, one script per analysis step — walk the tensor table (so to
speak) of the binary: section-wise pattern scans, vmp-handler extractors,
devirt step-walkers, per-handler disassemblers, hash probers.

### Dynamic capture (`dynamic_capture/`)
Live-capture recipes — WPR profiles, WinDbg scripts, PowerShell drivers.
Each kit named `G###` (gap ID from the research pipeline) or `META#`.
Covers: DKOM scans, syscall traces, IOCTL arbitrate replay, ETW ring reads,
TPM attestation dumps, HSM-key certificate re-verification, procmon mines.

### Workflow dossiers (`workflow_dossier/`)
Structured JSON findings produced by workflow-agent passes during the
research cycles. Each file is a scanner-agent's output on one bounded
question (VMENTER classification, VM-entry count, exit-signature mapping,
IOCTL dispatcher naming, threat model, IPC lifecycle, etc).

## Byte-verification discipline

Every claim in a dossier is anchored to raw PE bytes or disassembled
output. The project rule — "never ship a finding that wasn't verified
against raw bytes" — governed every cycle. When claims survived scrutiny
they stayed; when they didn't, they were corrected (see
`CORRECTION_V4_K3_EXTRACTION_ERROR.md`) or dropped.

If you find a claim you can't reproduce from the cited bytes, open an
issue — this corpus is meant to be challengeable at the byte level, not
just read.

## OPSEC

Scrubbed with `opsec_redact.py` + secondary `.ps1/.yaml/.wprp/.wdbg/.jsonl`
pass. Residual-grep for a 14-pattern blacklist at zero before publish. If
you spot anything that slipped, open an issue.
