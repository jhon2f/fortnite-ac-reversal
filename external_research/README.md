# external_research/

Third-party reversal corpora and public research references. Nothing here
was produced by this repo — all content is credited inline. Kept for
cross-reference, technique catalog, and gap analysis against
`FORTNITE_EAC_COMPLETE.md`.

The subdirectories only carry our own write-ups, not the upstream kits
themselves. Where an upstream repo or binary matters, the row below names
it.

---

## Contents

### 1. `eac-eos-fortnite-analysis-UC/`

Pointer to an independently-released EAC-EOS reversal (UnknownCheats
author credits Gemini 4 Hydrogen). The upstream work is heavy on Unicorn
emulation + static deobfuscation scripts; this repo's primary pipeline
is NoVmp + VTIL fallback. The two lines of work cross-validate on
architectural claims (VMProtect layout, callback inventory, enforcement
ladder).

**Upstream:** UC thread (see
`../research/EAC_HANDBOOK_HONEST_GAPS.md` for the citation chain —
the thread URL rotates occasionally).

**What we did not vendor:** the 7 docs + 50+ scripts + sample tree the
upstream ships. We only kept a pointer note here, because the upstream
material is covered by its own license and is under active churn.

### 2. `hd2mem-bypass-pattern/`

Reference pattern for the "allow unsigned kernel driver on a VBS +
HVCI host" problem that every EAC-adjacent build eventually hits.
Upstream is a PowerShell kit for Helldivers 2 (different game, same
Windows-side anti-cheat bypass pattern). We keep a write-up of the
toggle sequence here so the pattern is discoverable from the repo
without shipping the upstream binaries.

**Upstream binary SHA-256 (hd2mem.exe, for forensic cross-reference):**
`75F4AD7974F5AE269CF7757CB2FA64BEAF596704F95EC7AD18E39B60E291F1B1`.

**Canonical toggle recipe** (what the upstream script does, distilled):

```
bcdedit /set hypervisorlaunchtype off
HKLM\...\DeviceGuard\EnableVirtualizationBasedSecurity              = 0
HKLM\...\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity\Enabled = 0
HKLM\...\LSA\LsaCfgFlags                                            = 0
HKLM\...\CI\Config\VulnerableDriverBlocklistEnable                  = 0
```

Reboot, load the unsigned driver, run, reverse the toggles. The
canonical "safely reversible" implementation is a snapshot-JSON
restore pass — the upstream kit is the reference for that pattern.

**Documented in:** `FORTNITE_EAC_COMPLETE.md` §22.

### 3. `hendev75-fortnite-linux-cheat.md`

Standalone analysis of `github.com/hendev75/fortnite-linux-cheat` — a
Linux-Proton external cheat for Fortnite 44.00. Covers **why it's
undetected** (zero ptrace, zero injection, `/proc/<pid>/pagemap` +
`/proc/kcore` read path, XTest input injection) and where EAC-Linux
would need to extend detection to catch it.

**Source not vendored** — the repo brief asked for the anti-cheat angle,
not the cheat itself. Upstream is the canonical public demonstration of
the "LSM-hook-gap external" class — a defender-research value
reference.

**Cross-reference:** `FORTNITE_EAC_COMPLETE.md` §18 (Linux EAC v2 port)
lists EAC-Linux's current LSM hook set — this cheat exploits a gap in
that set.

### 4. `notes/`

Primary-source community evidence trail — UnknownCheats thread captures
from the research window. Low-signal per byte but occasionally resolves
unclear architecture claims.

- `uc_thread_hwid_detection.txt` — UC thread "Research on EAC how it
  detects, and send information to determine HWID" (29 KB).
- `uc_hd2mem_thread.txt` — UC thread related to the hd2mem bypass
  pattern above (16 KB).

---

## What gets dropped

Every item here passed the keep-test:

| Item | Why keep |
|-|-|
| `eac-eos-fortnite-analysis-UC/` | Independent toolchain → cross-validation of key claims |
| `hd2mem-bypass-pattern/` | Canonical VBS/HVCI toggle recipe for any EAC-adjacent Windows target |
| `hendev75-fortnite-linux-cheat.md` | Documents an active EAC-Linux detection gap |
| `notes/*.txt` | Primary-source community evidence |

If it was marketing, low-signal noise, or stale enough to no longer
match its upstream, it was dropped before this index was written.

If a conflict surfaces between external-source material and this repo's
own reversal, the shipped-binary bytes are ground truth; external
sources are secondary evidence.
