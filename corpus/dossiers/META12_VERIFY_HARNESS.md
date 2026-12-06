# META12 — automated re-verification harness

## Scope

Closes META12 from `AUDIT_2026-12-05_MASTER_GAP_REPORT.md`:

> No automated re-verification harness; 80+ extract scripts have no CI /
> freshness probe. If the dossier drifts from the actual binary (version
> bump, rebuild), no alarm fires.

Deliverables (all in-repo, no external deps beyond `pyyaml` + the tools
the extract scripts already use — `pefile`, `capstone`):

- `extract/verify_harness.py` — single-file runner (stdlib + PyYAML).
- `extract/verify_harness_claims.yaml` — 23-claim index backing 9 gaps
  (G001 · G003 · G004 · G010 · G014 · G019 · G029 · G031 · META12).
- `extract/verify_harness_report.{json,md}` — produced on each run.
- `extract/verify_harness_logs/<claim_id>.{stdout,stderr}.log` — per-script
  tails preserved for forensics when a script claim fails.

## Claim taxonomy

The harness recognizes four kinds of claims:

| kind | engine | runs any subject-under-test code? | gates |
|---|---|---|---|
| `hash`    | SHA-256 of a pinned binary against the yaml-known good | no | binary drift sentinel (G003) |
| `byte`    | open file, `seek(offset)`, `read(len)`, compare hex   | no | exact-bytes dossier anchors (G004, G010, G014, G031, launcher cert) |
| `entropy` | Shannon entropy over `[off, off+size)` ∈ [min, max]   | no | ciphertext-class/compressed blob invariants (G014) |
| `script`  | `subprocess.run([python, -I, -B, <script>])` → probe `output` | **yes** | the 24-rule sig DB, Authenticode, PE headers, debug dir, rich header, pdata, trampolines |

Only `script` claims execute subject-under-test code; the rest are pure
static reads. `script` claims are gated by `required_binaries`: if any
required binary's SHA-256 has drifted the claim is marked `STALE_INPUT`
instead of getting falsely failed. This is the "version bump ≠ drift
alarm" invariant.

## Status vocabulary

| status | meaning | exit code contribution |
|---|---|---|
| `PASS`          | claim verified against live bytes / live output | 0 |
| `FAIL`          | claim contradicted by live bytes / script output / probe | → `rc=1` |
| `STALE_INPUT`   | upstream binary missing or SHA drifted; verdict deferred, not failed | → `rc=3` if all |
| `INDETERMINATE` | `--no-run` mode and claim needed execution | → `rc=3` if all |
| `ERROR`         | internal harness fault (bad yaml field, spawn failure, …) | → `rc=2` |

Exit-code decision order (first match wins):

1. any `FAIL` → **rc = 1**
2. any `ERROR` → **rc = 2**
3. zero `PASS` but at least one `STALE_INPUT`/`INDETERMINATE` → **rc = 3**
4. otherwise → **rc = 0**

CI integration: alarm on `rc != 0`.

## Operator usage

The harness is self-contained and takes no mandatory arguments.

```
cd C:\Users\user\Downloads\eac\extract
python -I -B verify_harness.py                # run everything
python -I -B verify_harness.py --no-run       # static byte-only sweep
python -I -B verify_harness.py --lint         # validate yaml + claim inventory
python -I -B verify_harness.py --only G004    # filter by claim id / gap / severity
python -I -B verify_harness.py --only critical --only high
python -I -B verify_harness.py --python C:\Python311\python.exe
```

The `-I -B` flags isolate the interpreter (no `PYTHONPATH`, no `.pyc`
litter in untrusted dirs — see AGENTS.md session-start note on untrusted
data). The harness passes the same flags to each subject script it
re-runs.

### Flags

- `--yaml PATH` — alternate claim index. Default
  `extract/verify_harness_claims.yaml`.
- `--report-json PATH`, `--report-md PATH` — override default report sinks.
- `--log-dir PATH` — where per-script stdout/stderr tails land. Default
  `extract/verify_harness_logs/`.
- `--python PATH` — interpreter used to re-run scripts. Default `sys.executable`.
- `--run` / `--no-run` — enable (default) or skip `kind: script` execution.
  `--no-run` still runs every `hash`/`byte`/`entropy` claim.
- `--only TOKEN` — filter: match on claim id, gap id, severity, or kind.
  May be repeated; union of matches.
- `--lint` — load the yaml, print the claim inventory, and exit.
  Returns `rc=2` if any claim is malformed.

## Reading the report

`verify_harness_report.md` has three sections:

1. **Counts** — per-status tally.
2. **Binaries** — each pinned binary's observed SHA-256 next to its yaml
   expected value.
3. **Claims** — every claim's `(id, gap, severity, kind, status, detail)`.

`verify_harness_report.json` contains the same data plus returncodes,
durations, probe-by-probe pass/fail, and absolute paths to the preserved
stdout/stderr tails.

## What to do when a claim fails

| observed | most likely cause | fix |
|---|---|---|
| `HASH_*` → FAIL | binary rebuilt or swapped | re-pin via a fresh `BINARIES_PIN_MANIFEST.md` run, then update `binaries[<name>].sha256` in the yaml AND update every `byte`/`entropy` claim whose offset might have shifted |
| `BYTE_*` → FAIL on a binary whose `HASH_*` passes | dossier made a wrong byte claim, or the dossier was correct but the binary was re-patched at that offset only | diff the actual bytes against the expected bytes, update whichever is wrong |
| `ENTROPY_*` → FAIL (H below window) | packer removed or swapped to a lower-entropy format (compression without encryption) | treat as a research event, NOT a lint fix — the ciphertext-class claim in G014 was wrong or the packer changed |
| `SCRIPT_*` → FAIL with rc≠0 | missing dep (`pefile`, `capstone`), missing input binary path hard-coded in the script, or the script bug-regressed | open the preserved stderr log; usually a `FileNotFoundError` on a canonical install path (`C:\Program Files\…`) |
| `SCRIPT_*` → FAIL with rc=0 but probes missed | the script still runs but its output no longer contains the load-bearing substring | binary semantics changed; re-reverse that offset and update the dossier before updating the probe |
| `STALE_INPUT` everywhere | one of the pinned binaries disappeared or was rebuilt | re-run `BINARIES_PIN_MANIFEST.md` workflow, re-pin, refresh yaml |
| `ERROR` | yaml typo, unknown claim kind, script missing from disk | `python verify_harness.py --lint` names the bad row |

## What the current index covers

23 claims across 7 binaries. Mapping to gaps:

| gap  | title                                                   | claims                                                                 |
|------|----------------------------------------------------------|------------------------------------------------------------------------|
| G001 | Preserve rotating usermode stub                          | HASH_STUB                                                              |
| G003 | Pin binaries + hashes                                    | HASH_{DRIVER,BDLL,ADLL,SVC,EOSSDK,LAUNCHER}, BYTE_MZ_*, BYTE_LAUNCHER_DIGICERT_PEM, SCRIPT_{SECTION_HASHES,DOS_STUB,PE_HEADER_FULL,DEBUG_DIR,RICH_HEADER} |
| G004 | 24-rule driver sig DB attribution                        | BYTE_DRIVER_SIG_DB_FIRST_RULE                                          |
| G010 | Disasm stub IPC dispatcher @ 0x180002902                 | BYTE_STUB_IPC_DISPATCHER_PROLOGUE                                      |
| G014 | adll .data high-entropy content                          | BYTE_ADLL_DATA_CIPHERTEXT_HEAD, ENTROPY_ADLL_DATA_CIPHERTEXT            |
| G019 | Per-IOCTL caller-identity validation                     | SCRIPT_AUTHENTICODE (signer-chain backstop)                            |
| G029 | Static VMP residue decode (pdata)                        | SCRIPT_RUNTIME_FUNCTIONS                                               |
| G031 | Disasm all 8 stub trampolines                            | BYTE_STUB_TRAMPOLINE_1_PROLOGUE, SCRIPT_STUB_DISASM_TRAMPOLINES        |

## Scope limits (what this harness does NOT do)

- Does not drive a live game, service, or driver. Per AGENTS.md §Runtime
  it never spawns unknown binaries; only Python files already inside
  `extract/`.
- Does not re-hash every section of every PE — only whole-file SHA-256.
  Section-level re-hashing is the job of `SCRIPT_SECTION_HASHES`.
- Does not touch binaries that are only installed in canonical
  `C:\Program Files*\` locations (eossdk, launcher, svc). The repo-pinned
  copies under `binaries/` and the three artifacts in `eac/` are the
  canonical source. Scripts that still hard-code `C:\Program Files\…`
  paths (e.g. `section_hashes.py`) will FileNotFoundError on machines
  without Fortnite installed — that surfaces as a `SCRIPT_*` → `FAIL`
  with the error preserved in the per-claim stderr log.
- Does not re-run the ~380 non-indexed extract scripts. Those are either
  one-shot manual investigations or write large dossiers whose claims are
  already covered by the byte-anchored probes above. Adding more claims
  is a yaml-only change — no harness edit required.

## Adding a new claim

1. Pick an anchor in an existing dossier whose claim is one of:
   - a specific byte range at a specific file offset,
   - a SHA-256 of a binary or section,
   - an entropy / size invariant,
   - a substring/regex that must appear in a script's output.
2. Add a row under `claims:` in the yaml with a unique `id`, the `gap:`
   it backs, a `severity:`, and the engine-specific fields
   (see the top of `verify_harness_claims.yaml` for the schema).
3. Run `python verify_harness.py --lint` to validate the row.
4. Run `python verify_harness.py --only <new-id>` to smoke the row.
5. Commit the yaml alone. The harness code does not change.

## Freshness mode (CI probe)

For a nightly/weekly CI step the recommended command is:

```
python -I -B verify_harness.py --report-json ci/verify.json --report-md ci/verify.md
# then: fail the CI job on 'exit code != 0'
```

Because the yaml pins real SHA-256s and real byte offsets, any upstream
binary rebuild lights up at least one `HASH_*` claim as `FAIL` and
cascades every downstream `byte`/`script` claim that touches that
binary to `STALE_INPUT`, giving the reviewer a one-screen diff of what
needs re-pinning before anything else gets re-verified.
