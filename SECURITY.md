# Security policy

This repo is a byte-level reverse engineering teardown of EasyAntiCheat
on Fortnite. It is defensive-research material: the goal is to map
what the shipped anti-cheat stack does so the defender side can reason
about it, and so builders of competing anti-cheat / integrity systems
have a reference.

## Scope

**In scope for the repo:**
- Structural claims about shipped EAC binaries (driver, launcher DLL,
  agent DLL, service EXE) — RVAs, section layout, PE metadata,
  signature chains, IOCTL surfaces, telemetry endpoints.
- The pipe protocol framing, named-object inventory, rules / pbrules
  file formats, module manifest decode.
- EAC's detection surface — kernel callbacks, hook audit, memory
  integrity, enumeration, named-object probes.
- Historical bypass surfaces (public RE, pre-published).
- PoCs that emulate or blind EAC *locally*, on a machine the operator
  owns.

**Out of scope:**
- Any working cheat for Fortnite or any live EAC-protected title.
- Any server-side session-signing bypass (the private PKI chain is
  intact; the handshake cannot be faked from client-side material
  alone, and this repo does not try).
- Any attack on Epic's infrastructure — the `research/EPIC_*` dossiers
  are passive recon of externally-visible surfaces only; no active
  probing beyond standard HTTP(S) / DNS / CT that any user of a
  public site generates incidentally.

## Reporting a security issue

If you find something in this repo that you believe is inappropriate
to publish — a leaked secret, a credential, an attack path that
crosses the scope line above — open an issue flagged with
`security:scope` and the maintainer will triage within one week.

If you are from Epic Games and want a specific claim retracted, open
an issue flagged `epic:retraction-request` and name the file + line.
The maintainer will remove the material and replace the line with a
retraction stub pointing at the request.

## What this repo is not

This repo is not an attack enablement kit. The PoCs are deliberately
written to stop at the server-side handshake — see
`docs/60_eac_emulation_reality.md` Part 2 for the signature-chain
analysis that explains why. Anyone expecting a shippable cheat is in
the wrong repo; this is a reference.

## Responsible use

Anyone building on this material is responsible for their own
compliance with the EULAs and terms of service of the games covered
(Fortnite, Halo MCC, Helldivers 2, VRChat, and other EOS-integrated
titles cited in `external_research/`). This repo does not grant or
imply permission to use any of this material against a live service.

## License

See `LICENSE` (MIT). The MIT license governs the research text and
PoC source only. Third-party material under `external_research/` is
credited inline and retains the upstream project's own license.
