# META4 — Remaining Claim Audit

**Date:** 2026-12-05

## TPM handle `0x810EAC00`

**Verdict:** `[inferred]`, not byte-proven.

- UC analysis claims `TPM2_GetCapability` / `TPM2_ReadPublic` with handle `0x810EAC00`.
- The little-endian DWORD `00 AC 0E 81` is **absent** from the driver, bdll, adll, and service EXE.
- Service imports `tbs.dll`, so TPM use is real; the exact handle may be stack-constructed or encoded inside a TBS wrapper.
- **Next proof:** dynamic trace of the service's TBS calls, or devirtualized service handler showing the constant.

## "9-key rolling cert pinning"

**Verdict:** **Retracted.**

- The claim confused VMProtect per-handler VIP encryption keys with certificate pins.
- Actual certificate model: **1 root SPKI pin + 2 embedded intermediate certs** (`CA1`, `CA10`).
- Rotation occurs by binary update, not runtime key roll.
- Source: `SVC_LIBCURL_PIN_ANALYSIS.md` §6.3.

## Hyperion / Denuvo AC comparison rows

**Verdict:** `[no-local]`.

- No local Hyperion or Denuvo AC binaries are pinned in this corpus.
- Any feature claims about them must be marked public/community evidence and must not be used to prove EAC novelty.

## Corrections applied

- `CROSS_VENDOR_BASELINE.md` now marks TPM and Zstd claims as unverified where appropriate.
- Signature DB description corrected to the byte-verified **41 sub-patterns** rather than 24 rules.
- Rolling-cert claim removed and replaced with the actual pin model.

## References

- `SVC_LIBCURL_PIN_ANALYSIS.md` §6.2–6.3
- `UC_SIBLING_REPO_CROSSCHECK.md` TPM row
- `CROSS_VENDOR_BASELINE_V2.md`
- `DRIVER_24_RULE_SIG_DB.md`
