# EAC-for-Fortnite Documentation

Byte-verified reverse-engineering and public-research documentation for the
Easy Anti-Cheat deployment that ships with Fortnite (pinned build:
**EAC-EOS, Nov 2026**).

## Start here

- **[`01_reading_order.md`](./01_reading_order.md)** — full topic index,
  recommended reading paths (fast tour, kernel-only, user-mode-only,
  detection coverage, bypass surface), file-ownership map, and the
  contract fingerprint every numbered doc follows.
- **[`00_glossary.md`](./00_glossary.md)** — shared vocabulary,
  byte-pinned binary roster, evidence-tier legend
  (`[byte] / [emu] / [dyn] / [inf] / [ext] / [verify]`).

## The numbered set at a glance

| Range | Layer | Owner | Summary |
|---|---|---|---|
| `00`, `01` | meta | lead | Glossary + reading-order index |
| `10`-`23` | kernel | lead | Driver load, callbacks, handles, scans, DSE/HVCI, HV detection, PatchGuard, TSC, cert chains, DMA, IOCTL, kmod integrity, historical kernel bypass surface |
| `24`-`29` | kernel (deep) | lead | fmix64 dispatch catalog, splitmix64-m2 clustering (b.dll), b.dll syscall table, full 15-IOCTL walk, minifilter extension table, per-thread context table |
| `30`-`38` | user | partner | Module layout, hooks, env scans, input integrity, overlay/window, DXGI/GPU, launcher & svc, EOS SDK, UE5 anti-tamper |
| `39` | network | partner | Telemetry channel (DataRouter, libcurl + Schannel) |
| `40`-`42` | backend | partner | Verdict pipeline, ban taxonomy, HWID |
| `43`-`44` | user | partner | BattlEye coexistence, user-mode historical bypass surface |
| `45` | meta | partner | Master references + BYOVD CVE map |
| `46`-`49` | meta / user-mode (deep) | partner | UnknownCheats thread catalog, EOSSDK full export walk, launcher strings + 62 error keys, VMP/Themida coverage map |

Total: 42 numbered documents (`00`, `01`, `10`-`29`, `30`-`49`). Every doc
follows the same contract: YAML front-matter + five sections
(Overview / Internals / Detection Vectors / Known Bypass Surface
(historical/public) / References).

## The underlying corpus

These numbered docs are a readable layer on top of ~700 byte-verified
dossier files already in this folder — `EAC_FINAL_DOSSIER.md`,
`ARCHITECTURAL_FACTS.md`, `CORRECTIONS.md*`, `BINARIES_PIN_MANIFEST.md`,
`EAC_USERMODE_STUB_ANALYSIS.md`, `BAN_PAYLOAD_CARVE.md`,
`EOS_ANTICHEAT_EXPORTS_FULL.md`, `SVC_TELEMETRY_ENDPOINTS.md`, the
`DETECTION_*.md` family, etc. Every `[byte]` claim in the numbered set
cites the exact dossier it draws from. Public-research references are
URL-anchored where verifiable, or kept at site-root + `[verify]` where
only the source is certain.

## Status

- All 42 numbered docs are `status: final` as of 2026-12-05.
- Known `[verify]` items (inherently external): current-season
  BattlEye/EAC per-platform split (43); some `secret.club` /
  `alex-ionescu.com` article URLs where only the site root is anchored;
  Epic infrastructure behaviour (`[ext]` tier in 40, 42) which is not
  byte-verifiable from the client sample.

## What is NOT in here

- No working bypass code, memory-edit scripts, DMA firmware, or
  signature-bypass recipes. The documentation is conceptual and
  public-research-grade; the point is the defensive surface, not
  attack enablement.
- No modifications to anything outside this folder.
