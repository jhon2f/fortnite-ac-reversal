# EAC TPM command-buffer recovery

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Scope and claim boundary

This is an offline scan of sealed memflow page-version blobs for the exact EAC service process in two protected-launch captures. The scanner validates complete TPM 2.0 wire layouts before admitting a finding. `Observed exact` means the buffer bytes and their page/sample location survived capture. `ABI-derived` means big-endian fields were assigned TPM 2.0 structure names. `Strongly inferred` is limited to the shared-handle relationship between two resident request buffers.

A resident request buffer is **not** proof that EAC submitted it, that a TPM transport accepted it, that the device executed it, or that any response returned. No such claim is made here.

## Exact resident command buffers

| Evidence | Capture | Sample / UTC | Buffer VA | Command | Exact parameters | Buffer SHA-256 |
|---|---|---|---:|---|---|---|
| `launch-1-cmd-001` | `launch-1` | `771` / `2026-09-13T23:24:07.167Z` | `0x3056760` | `TPM2_GetCapability` (`0x0000017a`) | capability=0x00000001 (TPM_CAP_HANDLES); property=0x810eac00; count=1 | `1589216b0f48d54c73eb1cdd4e0edcd70f372eefb77ef4a72d9bd6ae9cab1d20` |
| `launch-1-cmd-002` | `launch-1` | `771` / `2026-09-13T23:24:07.167Z` | `0x30577a0` | `TPM2_ReadPublic` (`0x00000173`) | objectHandle=0x810eac00 | `ee1add22be3728bdd28986a025af1d7c9e066236eaacbfa4ea9ae9a3e3157c3e` |
| `launch-2-cmd-001` | `launch-2` | `3275` / `2026-09-14T00:00:48.903Z` | `0x34c69a0` | `TPM2_GetCapability` (`0x0000017a`) | capability=0x00000001 (TPM_CAP_HANDLES); property=0x810eac00; count=1 | `1589216b0f48d54c73eb1cdd4e0edcd70f372eefb77ef4a72d9bd6ae9cab1d20` |

Every admitted request uses `TPM_ST_NO_SESSIONS` (`0x8001`) and has a header length equal to the exact captured buffer length. The first capture contains both commands in the same page-version sample and both name handle `0x810eac00`. Their virtual-address ordering is memory layout only; it is not execution ordering.

## Cross-run result

- `TPM2_GetCapability` with `{"capability": "0x00000001", "capability_name": "TPM_CAP_HANDLES", "property": "0x810eac00", "property_count": 1}` occurs in `launch-1`, `launch-2`; byte-identity assessment: `identical_across_multiple_occurrences`.
- `TPM2_ReadPublic` with `{"object_handle": "0x810eac00"}` occurs in `launch-1`; byte-identity assessment: `not_applicable_single_occurrence`.

`TPM2_GetCapability(TPM_CAP_HANDLES, property=0x810eac00, propertyCount=1)` is reproduced byte-for-byte in both launches. `TPM2_ReadPublic(objectHandle=0x810eac00)` survives only in the first launch. The same-sample, same-handle relationship strongly supports an intended enumerate-then-read dependency, while submission and order remain unobserved.

## Response search and blocker

The strict success-response scan admitted `0` correlated resident response buffer(s). It required either a complete `TPM_CAP_HANDLES` response containing a requested persistent handle or a complete outer `TPM2_ReadPublic` response shape with internally consistent TPM2B lengths and name algorithms.

No admitted response means the captured page versions do not close transport, completion, response-code, public-area, name, qualified-name, or certificate semantics. The page-version collector records new anonymous pages once and did not continuously version every non-executable write, so an overwritten response can be absent even when a request was submitted. Polling/captured-state absence is therefore not treated as proof of non-occurrence.

## Coverage and reproducibility

- `launch-1`: 24875 EAC page records, 14383 unique blobs hash-verified, 2 admitted requests, 0 admitted strict success responses.
- `launch-2`: 22724 EAC page records, 11693 unique blobs hash-verified, 1 admitted requests, 0 admitted strict success responses.

Reproduce from the workspace root:

```text
eac_tpm_repro=$(mktemp -d <temporary-directory>)
PYTHONDONTWRITEBYTECODE=1 python3 analysis/tpm/analyze_tpm_buffers.py --capture launch-1=<private-capture-01> --capture launch-2=<private-capture-02> --output "$eac_tpm_repro/public" --restricted-output-root "$eac_tpm_repro/restricted"
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest analysis/tpm/test_analyze_tpm_buffers.py
```

The released ledger contains hashes and decoded fields; byte-exact request slices are sealed in explicitly selected, capture-external restricted bundles with independent manifests. Public artifacts retain only opaque bundle identity, entry count, and storage/restriction/source-provenance classifications: they intentionally do not serialize or commit to a restricted-manifest digest. This prevents a public digest from becoming an offline oracle over restricted provenance. The analyzer rejects restricted destinations beneath either sealed source capture.
