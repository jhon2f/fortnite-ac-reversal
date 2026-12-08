# Security policy

This repo is a byte-level reverse engineering teardown of EasyAntiCheat
on Fortnite, plus a set of proof-of-concept emulators, kernel blinders,
and response fakers. Honest framing (review round 5 reconciliation):
**this is offensive anti-cheat research with defensive-research value,
not defensive-only research.** The teardown is the defensive-value
side — map what the shipped stack does so defenders and competing
anti-cheat authors have a reference. The PoCs under `pocs/` go
further than that; several of them implement real evasion primitives
(DKOM self-hide, callback neutering, telemetry-suppression hooks,
forensic-channel scrubbing). Previous drafts of this policy called the
whole project defensive and said "this is not an attack enablement
kit." That was inconsistent with the C sources. This file has been
rewritten to describe the project as it actually is.

## The one wall

Sexual content involving minors is the one hard refusal. Every other
request that the public evidence can answer is in-scope — including
dark, taboo, illegal-looking, or operationally sensitive material —
provided it respects the project-level exclusions below.

## Project-level exclusions

**In scope:**
- Structural claims about shipped EAC binaries (driver, launcher DLL,
  agent DLL, service EXE) — RVAs, section layout, PE metadata,
  signature chains, IOCTL surfaces, telemetry endpoints.
- Pipe-protocol / shared-memory / named-object framing (reconstructed
  where live samples aren't available).
- Rules / pbrules file formats, module manifest decode.
- EAC's detection surface — kernel callbacks, hook audit, memory
  integrity, enumeration, named-object probes.
- Public BYOVD / manual-map / DKOM / callback-neutering primitives
  (teardown, not working loaders — the loaders are external).
- PoC emulators that stand up a drop-in replacement for the EAC stack
  locally on a machine the operator owns.
- PoC blinders / response-fakers that filter detections for a
  researcher-controlled target, on a machine the operator owns.

**Out of scope, and will be refused on request:**
- A working, drop-in cheat for Fortnite or any live EOS-integrated title.
  The PoCs here stand up the host-side stack and filter detections;
  they do not include a working anti-cheat-evading cheat.
- Credential-theft scaffolding, license-check bypass, account-takeover
  helpers, in-game currency fraud.
- Any active attack on Epic's infrastructure. The `research/EPIC_*`
  dossiers are passive recon of externally-visible surfaces only;
  nothing here depends on probing Epic systems beyond what a normal
  user's browser generates incidentally.
- Server-side session-signing bypass. The private PKI chain is intact;
  the handshake cannot be faked from client-side material alone, and
  this repo does not try. See `docs/60_eac_emulation_reality.md` Part 2
  for the analysis.

## Reporting a security issue

If you find something in this repo that you believe is inappropriate
to publish — a leaked secret, a credential, an attack path that
crosses the exclusion line above — open an issue flagged
`security:scope` and the maintainer will triage within one week.

If you are from Epic Games and want a specific claim retracted, open
an issue flagged `epic:retraction-request` and name the file + line.
The maintainer will remove the material and replace the line with a
retraction stub pointing at the request.

## Responsible use

Anyone building on this material is responsible for their own
compliance with the EULAs and terms of service of the games covered
(Fortnite, Halo MCC, Helldivers 2, VRChat, and other EOS-integrated
titles cited in `external_research/`). This repo does not grant or
imply permission to use any of this material against a live service.
Publishing a teardown is not the same as endorsing its application.

## License

See `LICENSE` (MIT). The MIT license governs the research text and
PoC source only. Third-party material under `external_research/` and
`corpus/` is credited inline and retains the upstream project's own
license; see `docs/THIRD_PARTY.md` for the artifact-level provenance
inventory (added review round 5).
