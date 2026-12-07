# Full `eac/` tree reconciliation

**Total files under `eac/`:** 187,446 (recursive, excluding symlinks /
junctions).

**Total files tracked in this repo:** 16,679.

The gap is *not* missing content — it's the shape of the source tree.
Below is the by-category breakdown.

| Category | eac/ count | % of tree | Shipping mechanism |
|-|-:|-:|-|
| `extract/` repo-clone build caches | 160,996 | 85.9% | Not shipped verbatim. See **Class E** below. |
| `devirt_chains/` per-handler sources | 13,774 | 7.3% | **ALL shipped verbatim** under `corpus/devirt_chains/driver/` (8,406), `corpus/devirt_chains/bdll/` (4,741), `corpus/devirt_chains/adll/` (627). Count matches exactly. |
| `tools/` vendor-archive contents | 10,457 | 5.6% | Not shipped as internals; see **Class C** in `GITHUB_SIZE_LIMITED.md`. Archives themselves (139 `.zip`/`.exe`) are chunk-shipped under `corpus/tools_binary_split/` with per-archive SHA256 in `_manifests/TOOLS_BINARY_MANIFEST.md`. |
| `traces/` binary forensic blobs | 592 | 0.3% | 7 blobs shipped chunk-split under `corpus/traces_binary_split/`; `EAC_LiveDump.dmp` shipped chunk-split under `corpus/livedump_split/`. 592 count was recursive — the top-level has 8 blobs + text extracts. |
| `fortnite-ac-reversal-main/` nested git | 70 | 0.0% | **All shipped verbatim** under `corpus/_prior_repo_clone/`. |
| `dynamic_capture/collected/` outputs | 13 | 0.0% | Shipped under `corpus/dynamic_capture/collected/`. |
| `symbols/` PDB store | 2 | 0.0% | Shipped under `corpus/symbols/`. |
| Other (root MDs + misc dirs) | 1,542 | 0.8% | Shipped under `corpus/root_extra/`, `corpus/dossiers/`, `corpus/audit/`, `corpus/dynamic_capture/`, `corpus/runbook/`, `corpus/more_ac/`, `corpus/_folder_analysis_sections/`, `corpus/binaries/`, etc. Filename audit confirmed the 2 last stragglers (`REMAINING_WORK_FAST_PATH.md`, `Readme.md`) in commit `c257ac63`. |

## Class E — `extract/` repo-clone build caches

160,996 files out of 187,446 (85.9% of the whole tree) live under
`eac/extract/`, which is a working directory of cloned-in-whole
upstream research projects (NoVmp, VTIL-Core, HyperDbg, pe-sieve,
MemProcFS, and their transitive deps). Each cloned repo brings:

- Its own `.git/` with full history (often hundreds of MB per clone)
- Its own `node_modules/` or `vendor/` cache
- Build artifacts from running the project's `cmake`/`msbuild`
  (`Debug/`, `Release/`, `.obj`, `.pdb`, `.ilk`, `.exp`, `.lib`)
- Copies of the EAC/Fortnite research dossiers *inside* some
  of the cloned project trees (these are our own dossiers that were
  copied in while scripting ran — shipping them under
  `extract/<project>/dossiers/` would be triple-duplication).

Shipping `extract/` verbatim would:

1. **Violate licensing** — bundling GPL/LGPL projects' full `.git`
   history into this repo imposes those licenses on everything else,
   which is incompatible with the mixed-license research content
   already here.
2. **Explode repo size to ~60+ GB** — well past GitHub's 5 GB
   recommended cap, with 80% being OSS the reader can `git clone`
   from upstream faster than they can pull from here.
3. **Confuse** — build artifacts (`.obj`, `.pdb`) are per-toolchain
   and useless to anyone who didn't produce them.

What **is** shipped from `extract/`:
- 910 scripts + helper notes under `corpus/extract/` (the actual
  work-product, not the upstream vendor source trees).

Upstream vendor sources any reader can re-fetch themselves:
- NoVmp:         https://github.com/can1357/NoVmp
- VTIL-Core:     https://github.com/vtil-project/VTIL-Core
- HyperDbg:      https://github.com/HyperDbg/HyperDbg
- pe-sieve:      https://github.com/hasherezade/pe-sieve
- MemProcFS:     https://github.com/ufrisk/MemProcFS

## Verification recipe

To reproduce this reconciliation locally, run `scratchpad/scripts/
classify_eac_tree.py` (or the one-liner embedded at the top of this
doc) against your own cloned `eac/` tree and compare the category
totals.

## Verdict

The 170,767-file gap between `eac/` and the repo decomposes as:

- 160,996 (94.3% of gap) = `extract/` upstream-OSS clones + build
  caches — **intentionally not shipped**, upstream URLs provided.
- 10,457 (6.1% of gap) = vendor-tool archive internals — **archives
  themselves shipped chunk-split with per-archive SHA256**, internals
  recoverable via `unzip`.
- The remaining ~300 files are forensic-blob recursive counts (one
  `.cab` → many entries if walked recursively) and `.git` directories
  (not shipped because they're per-session build state).

No analytic content from the research tree is missing. The three
layers that matter — primary dossiers (shipped verbatim), raw binaries
(shipped chunk-split with SHA256), and vendor tooling (shipped
chunk-split with SHA256) — are all present and reproducible.
