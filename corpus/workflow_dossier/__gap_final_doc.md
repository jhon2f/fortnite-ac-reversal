Final dossier written to `C:\Users\user\Downloads\eac\EAC_MASTER_DOSSIER_FINAL.md` (sections §19 – §35 appended after §18 of `EAC_MASTER_DOSSIER.md`).

Tally of this gap-closing pass:

- 1 new high-confidence finding promoted: §32.1 — b.dll has no TLS directory (`DataDirectory[9] == (0,0)`, `hasattr(pe,'DIRECTORY_ENTRY_TLS') == False`).
- 11 prior high-confidence findings retained unchanged (dispatcher primitives, driver intrinsics, two IOCTL edges).
- 2 prior high-confidence findings explicitly downgraded to inferred:
  - §24 — 11 `CmRegisterCallbackEx` subkey helpers (no plaintext, API not in IAT, registration inside VMP, Dna lifter incomplete).
  - §25 — 41 minifilter extensions (no plaintext, hash-based Murmur-fmix1 seed `0x08266e79a7b37da5`, no reproducible 41-element table at any stride).
- 15 topics flagged as still-blocked in §35, each with the verbatim structural blocker (VMP dispatcher dynamic VAs, missing `game.bin` sample, undumped IAT slots `[rip+0x247d6c]` / `[rip+0x24ce2b]` / `[rip+0x24ce17]`, sentinel-VA ambiguity `0x14030cb90` vs `0x14032cb90`, etc.).
- 0 prior findings refuted.

Every section carries a `failure_scenario` block so any claim (including the one promoted) can be refuted with a single disasm / PE-tool check. All sections reference exact VAs and immediates supplied by the verifier bundles; no soft inferences are elevated.