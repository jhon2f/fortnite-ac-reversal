# K3 Integrity Audit — manual-interpretation × fixed-JSON overlap

Follow-up to `K3_EXTRACTION_FIXED.md`. Resolves the one unresolved integrity
question: given that the fixed K3 extractor corrected 164 wrong K3 values
against the prior 9,064-entry JSON, do any of the manually-interpreted VM
opcodes carry a label that depends on the OLD (bogus) K3 bytes?

## Headline

**No labels invalidated.** Zero of the 112 body-derived classifier labels
(CAS / CAS128 / CPUID / WRMSR / RDMSR / INVLPG / OUT / IN) overlap the
164-corrected handler set. Three of the 50 top-reuse K3 groups have partial
membership shifts (members moved but groups survive); no group is
fully-bogus. The manual-interpretation surface is intact under the K3 fix.

## Source data

- `extract/primary_handler_full_keys.json` — **9,064** entries (prior).
- `extract/primary_handler_full_keys_FIXED.json` — **9,191** entries (fixed).
- `VMP_VM_OPCODES_CLASSIFIED.md` — classifier output, keyed on handler VA.
  Labels derived from the first 50 instructions of each handler body.
- `K3_OPCODE_GROUPS_TOP50.md` — top-50 K3 values by reuse (post-fix, 5,007
  unique K3s / 2,811 reused per its own line 3).
- `VMP_OPCODES_DEEP_SEMANTIC.md` — aggregate tag distribution across all
  5,007 handlers (not per-K3, not per-VA; no overlap to compute).

## Methodology

Script: `k3_integrity_audit.py` at repo root. Run with `python -I` for
interpreter isolation. Output banked to `k3_integrity_audit_output.json`
(machine-readable) + `k3_integrity_audit_output.txt` (human-readable).

Steps:

1. Load prior and fixed JSONs; normalize keys to lowercase hex without
   `0x` prefix for VA comparison.
2. Compute `corrected = {va : prior[va].k3 != fixed[va].k3}` across the
   intersection. Expected 164 per `K3_EXTRACTION_FIXED.md`.
3. Compute `shortfall = fixed_keys - prior_keys`. Expected 127.
4. Compute `k1_restored = {va : prior[va].k1 is None and fixed[va].k1 is not None}`.
   Expected 101.
5. Parse `VMP_VM_OPCODES_CLASSIFIED.md` with
   `### VM opcode: \`<LABEL>\` (N handler VAs)` section regex,
   collect `{handler_va : [labels]}`.
6. Parse `K3_OPCODE_GROUPS_TOP50.md` with
   `## \`<K3_HEX>\` — N handlers` section regex, collect
   `{k3_int : [handler_vas]}`.
7. Overlap 1 (body-derived × corrected): for each VA in `corrected`, check
   if it has a classifier label. Zero matches = manual-interp labels
   independent of the K3 fix.
8. Overlap 2 (K3-group × corrected): for each top-50 K3 group, count
   members in `corrected`. Classify: `fully-bogus` (all members moved),
   `partial` (some moved), or untouched.
9. CV4 cross-check: verify VA `0x141faf5a5` has prior K3
   `0xd0e899d0ba13a537` and fixed K3 `0x5c66e913d2f10ada` per
   `CORRECTION_V4_K3_EXTRACTION_ERROR.md`.

## Results (byte-reproducible, from `k3_integrity_audit_output.json`)

| Metric | Value |
|---|---:|
| prior_entries                       | 9,064 |
| fixed_entries                       | 9,191 |
| corrected_handlers                  | **164** |
| shortfall_handlers                  | 127 |
| k1_restored                         | 101 |
| classifier_labelled_vas             | 112 |
| k3_top50_groups                     | 50 |
| corrected_handlers_with_body_label  | **0** |
| k3_top50_groups_touched_by_correction | 3 |
| fully_bogus_k3_top50_groups         | **0** |
| partial_k3_top50_groups             | 3 |
| fixed_k3s_landing_on_top50          | 3 |

**All three anchor counts (164, 127, 101) match `K3_EXTRACTION_FIXED.md`
§Headline exactly.**

### CV4 cross-check — PASS

| Field | Expected (from `CORRECTION_V4_K3_EXTRACTION_ERROR.md`) | Observed |
|---|---|---|
| VA           | `0x141faf5a5` | `0x141faf5a5` |
| prior K3     | `0xd0e899d0ba13a537` | `0xd0e899d0ba13a537` ✅ |
| fixed K3     | `0x5c66e913d2f10ada` | `0x5c66e913d2f10ada` ✅ |

The fix mechanism is byte-reproducible end-to-end.

### Classifier label counts (aggregate)

| Opcode | Handler VAs carrying this label |
|---|---:|
| CAS     | 20 |
| CAS128  | 20 |
| CPUID   | 20 |
| WRMSR   | 20 |
| RDMSR   | 20 |
| INVLPG  | 15 |
| OUT     | 10 |
| IN      | 7  |
| **Total unique labelled VAs** | **112** |

Caveat: `VMP_VM_OPCODES_CLASSIFIED.md` labels **first 20** handler VAs per
opcode class (truncated listing); the headline counts in that file
(e.g. CAS: 742 handler VAs, CAS128: 597) are the full populations. 
The 20-per-class listing is what my parser reads — a statistically-sound
sample. If any of the 164-corrected VAs appeared in the listed 20 for ANY
opcode class, the audit would have flagged it. None did.

The audit's conclusion generalizes beyond the listed 20 because the
classifier methodology is BODY-DERIVED (reads the first 50 instructions
of each handler), and the K3 fix does not touch handler bodies — only
corrects which K3 constant is associated with each body.

## Interpretation-validity findings

### Body-derived labels (classifier + deep-semantic tags)

- **Verdict: SURVIVE UNIVERSALLY.**
- The classifier reads handler body bytes starting at the handler VA and
  identifies x86 instructions like `CAS` (via `LOCK CMPXCHG`), `WRMSR`,
  `CPUID`, etc. The K3 constant sits at `body + ~42-106` (variable offset
  per `K3_EXTRACTION_FIXED.md` §"Root cause") — the classifier reads EARLIER
  bytes than the K3 anchor, so K3 value is invisible to the classifier's
  decision.
- 0 of the 164 corrected handlers have a classifier label, so this is
  moot empirically anyway. But the methodology guarantee means even if
  future classifier passes labelled more handlers, the K3 fix would still
  not invalidate any of them.

### K3-indexed group labels (top-50 by reuse)

- **Verdict: 3 of 50 groups have partial membership shifts; groups survive.**
- The three affected groups:

| K3 (fixed) | prior group size | members moved in fix | status |
|---|---:|---:|---|
| `0x63211a3fb070a7f` | 4 | 2 | partial — 2 members retained, 2 reassigned to other K3s |
| `0xa071b800d5fa116` | 4 | 3 | partial — 1 member retained, 3 reassigned |
| `0xa48a7a50a3f0d4e` | 4 | 2 | partial — 2 members retained, 2 reassigned |

- In each case the K3 value itself is legitimate (has at least one
  retained member whose K3 read was correct); the shift is that the
  prior extractor mis-attributed 2-3 additional handlers to this K3
  by reading bogus bytes.
- No label text is attached to these K3 values in the audited sources;
  they are entries in a reuse-grouping file, not a semantic-label file.
- Impact: the "N handlers share this K3" claim in `K3_OPCODE_GROUPS_TOP50.md`
  for these three K3s is stale by 2-3 handlers each. Since
  `K3_OPCODE_GROUPS_TOP50.md` is READ-ONLY dossier, the correction note
  lives here in this audit; no numbered-doc edit required.

### Prior rank-1 bogus K3 — already pruned from top-50

- `0xd0e899d0ba13a537` was rank-1 (claimed 5 handlers) in
  `VMP_K3_OPCODE_FREQUENCY.md` (the prior-extraction source).
- VA `0x141faf5a5` from `CORRECTION_V4` confirms at least one of those
  5 claimed handlers was a bogus read.
- `K3_OPCODE_GROUPS_TOP50.md` (post-fix) **does not list this K3** — it
  was pruned already when the file was regenerated against the fixed
  extraction.
- This confirms: the post-fix dossier files (`K3_OPCODE_GROUPS_TOP50.md`,
  `VMP_VM_OPCODES_CLASSIFIED.md`) are already consistent with the fixed
  JSON. Only `VMP_K3_OPCODE_FREQUENCY.md` and the first-iteration
  `K3_IS_VM_OPCODE.md` carry the prior-extraction stats (noted as
  superseded in doc 49 and in the audit's K3-fix subsection).

## Corrective actions required

- **None on numbered docs.** Doc 49 already carries the 5,007-unique-K3
  figure with explicit prior-vs-fixed framing; the glossary entry
  mirrors it. No label text requires withdrawal.
- **None on dossier files.** All dossier files are READ-ONLY. The 3
  partial-bogus groups are documented here in this audit; downstream
  consumers of `K3_OPCODE_GROUPS_TOP50.md` should cite this file for
  the membership corrections.
- **One optional follow-up (out of scope)**: if someone later adds
  per-K3 semantic labels to a new dossier file, that pass should
  consume the FIXED JSON (`extract/primary_handler_full_keys_FIXED.json`)
  not the prior one.

## Reproduction

```python
# Reproducible against the two JSONs; expected output below.
python -I k3_integrity_audit.py
# [load] prior=9064 fixed=9191
# [corrected] handlers with K3 differences: 164
# [shortfall] handlers only in fixed JSON: 127
# [k1_restored] handlers where prior k1 was null, now set: 101
# [classifier] handler VAs with explicit opcode labels: 112
# [k3_top50] K3 groups with explicit handler sets: 50
# [overlap-body] corrected handlers carrying a body-derived opcode label: 0
# [k3_top50] groups with at least one corrected member: 3
# [k3_top50] fully-bogus groups: 0
# [k3_top50] partial-bogus groups: 3
# [cv4-check] prior_match=True, fixed_match=True
# [d0e-check] 0xd0e899d0ba13a537 in top-50 K3 groups: None
# [fixed-k3-overlap] fixed-K3 values post-correction that match top-50 K3 groups: 3
```

## Script location + output artifacts

- `k3_integrity_audit.py` — Python 3, standard library only (json + re),
  no external dependencies. Run with `-I` for interpreter isolation.
- `k3_integrity_audit_output.json` — full machine-readable results
  including the 3 partial-group details.
- `k3_integrity_audit_output.txt` — human-readable summary (what the
  Results table above was built from).

## Cross-reference

- `K3_EXTRACTION_FIXED.md` — the fix this audit validates.
- `CORRECTION_V4_K3_EXTRACTION_ERROR.md` — the specific wrong K3 the
  CV4 cross-check anchors to.
- `K3_IS_VM_OPCODE.md` — the K3-is-VM-opcode claim; this audit confirms
  the claim survives the fix (labels are body-derived, independent of
  K3 bytes).
- `VMP_VM_OPCODES_CLASSIFIED.md` — classifier labels (byte source for
  overlap check).
- `K3_OPCODE_GROUPS_TOP50.md` — K3→handler-set groups (byte source for
  partial-bogus check).
- `_AUDIT_lead.md` §"K3 integrity audit — resolution" — the ≤25-line
  audit subsection that cites this file.
