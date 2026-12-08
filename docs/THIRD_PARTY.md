# Third-party artifacts — provenance and licensing

Created review round 5 to resolve reviewer finding 76 ("Third-party
binary provenance and licensing need clarification"). This file is the
artifact-level inventory of every piece of material in this repo that
is **not** original to the author.

The MIT license at the repo root governs the author's own research
text and PoC source. It does **not** grant permission to redistribute
every third-party executable, capture, certificate, or upstream
research artifact beyond what the upstream's own license allows. If
you are redistributing this repo in whole, read the per-row license
before doing so.

## Scope conventions

- **Origin** — where the artifact came from (upstream project, forum
  thread, researcher, vendor).
- **Upstream license** — the license under which the upstream
  distributed the artifact, as best determined from public sources.
  `UNKNOWN` means we could not establish it from the material we have.
- **Redistribution status** — our judgement on whether redistribution
  from this repo is appropriate.
- **Notes** — additional constraints, redactions, or caveats.

Treat `UNKNOWN` as the strongest warning: if you plan to redistribute
further, do your own provenance check first.

## 1. Upstream research dossiers (`external_research/`, `research/`)

| Artifact | Origin | License | Redistribution | Notes |
|-|-|-|-|-|
| `external_research/hendev75-fortnite-linux-cheat.md` | hendev75 (GitHub) | UNKNOWN | Text-only summary and excerpts; original project under upstream's own terms | Linked out to the original repo; this file is annotation, not a copy. |
| `external_research/notes/uc_*.txt` | UnknownCheats forum threads | Forum TOS | Excerpted with thread-URL citation | Short quotes only, no full-thread dumps. |
| `research/EAC_*.md` | Author's own synthesis; references upstream | MIT (author portion); upstream citations retained | OK | Each file cites its upstream sources inline. |
| `corpus/dossiers/*` | Mixed upstream dossiers | Mixed / UNKNOWN | Cited; not redistributed as standalone copies | Indexed in `corpus/INDEX.md`. |

## 2. Third-party binaries + bundles (`corpus/eacemu/`, `corpus/more_ac/`, `corpus/binaries/`)

| Artifact | Origin | License | Redistribution | Notes |
|-|-|-|-|-|
| `corpus/eacemu/eos.json` (full `desire-market` bundle) | `desire-market` emulator bundle, publicly circulated | UNKNOWN | **Credential fields `client_secret` / `server_client_secret` redacted in `docs/analysis/01-desire-market-emulator.md`.** Full bundle available from the upstream source on the public internet. | Reviewer flagged as Critical in review round 5; prior drafts republished full credentials verbatim. See the credential redaction note in `docs/analysis/01-desire-market-emulator.md`. |
| `corpus/eacemu/eac_pack_extracted/EasyAntiCheat/Certificates/base.bin` | Real EAC install, bundled verbatim by the emulator author | Epic Games proprietary | **Treat as Epic-proprietary.** Analysis of the file format is published here; the file itself is kept for completeness in `corpus/` but should not be treated as freely redistributable. | File is byte-identical to what ships in any installed EAC-EOS product. |
| `corpus/eacemu/spoof.sys`, `eacemu_emu.dll`, `eacemu_game.exe` | `desire-market` emulator | UNKNOWN | **Treat as upstream-only.** Byte analysis is published here; the binaries themselves are retained in `corpus/` for cross-reference. | 1970-01-01 timestamp wipe on `eacemu_emu.dll` noted in `docs/analysis/01`. |
| `corpus/more_ac/eac-eos-fortnite-analysis-main_[unknowncheats.me]_/` | UnknownCheats-hosted upstream analysis kit | UNKNOWN | **Deleted from the tree (review round 3 Windows long-path cleanup; see CHANGELOG).** | No longer present. |
| `corpus/binaries/*` | Various EAC-shipped binaries from the author's installed-Fortnite sample | Epic Games proprietary | **Treat as Epic-proprietary.** Analysis is in `docs/`; raw PEs are kept for fingerprinting only. | Not shipped in the public repo at full size; see `corpus/GITHUB_SIZE_LIMITED.md`. |

## 3. Cert and TLS artifacts (`corpus/*/Certificates/`)

| Artifact | Origin | License | Redistribution | Notes |
|-|-|-|-|-|
| `base.cer` (Fortnite leaf) | Installed EAC install | Epic Games proprietary | **Treat as Epic-proprietary.** Analysis published; raw DER retained for cross-reference. | Byte-verified subject `CN=prod-fn`; issuer `Anti-Cheat Integrity Intermediate CA1`. |
| Embedded intermediate certs (`a.dll:0xf4d50`, `b.dll:0x2f46c0`) | Embedded in EAC product binaries | Epic Games proprietary | Analysis only; raw DER would require re-extraction from the installed binary. | 1511 bytes DER each; byte-identical in both DLLs. |

## 4. Toolchain references (`TOOLS.md`)

| Tool | Origin | License | Redistribution | Notes |
|-|-|-|-|-|
| MSVC 14.51.36231 (Visual Studio 2026) | Microsoft | Microsoft toolchain license | Not redistributed; the repo pins the toolset version only | PoC `build.bat` files invoke `cl.exe`; no copy ships here. |
| WDK 10.0.26100.0 | Microsoft | Microsoft WDK license | Not redistributed | Kernel-blinder PoCs only. |

## 5. What this inventory does not cover

- Transient artifacts inside `scratchpad/` (session-scoped working files, never published).
- Link-outs to public forum threads (treat forum TOS as the binding constraint for the source; we quote under fair-use excerpting).
- Any artifact that appears in `corpus/_prior_repo_clone/` — that subtree is the verbatim history snapshot and inherits whatever license the original sibling has. Separate review deferred (flagged in `STATUS.md` row J.6).

## Reporting a provenance issue

If you believe any row above is wrong — the wrong upstream named, the
wrong license inferred, or an artifact that should be removed from
this repo — open an issue flagged `provenance:fix` with the file path
and the correction.
