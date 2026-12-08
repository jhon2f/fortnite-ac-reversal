# Contributors

Single-author project. Attribution and dispute path only.

---

## Author

- **jhon2f** — reversal, write-ups, PoC code, OPSEC pass. Everything in this
  repo was produced by the same hand against the pinned Nov 2026 Fortnite
  build. If a specific claim is wrong, the owner for every subtree is the
  same person; open an issue and it gets corrected or dropped.

Who did what and when is recorded in `CHANGELOG.md` per commit, not here.

---

## Review credit

Thanks to the UC community threads cited throughout for primary-source
corroboration, especially the HWID-detection thread (UC #772331) and the
hd2mem bypass thread that seeded `external_research/hd2mem-bypass-pattern/`.
Those are external sources — they did not contribute to this repo, but the
findings there anchor several `[ext]`-tier claims in the master dossier.

---

## How to show up

1. Pick a specific claim in `FORTNITE_EAC_COMPLETE.md` or in a numbered doc
   and verify it against your own pulled binaries. If you cannot reproduce,
   that is the strongest kind of issue — open it with the exact command
   you ran and the output you got.
2. If you have new material (a new build pass, a fresh LSM-hook table, a
   PoC that compiles clean under your toolchain), open a PR into
   `research/` for raw notes or `docs/` if the material belongs in the
   numbered reading order.
3. Keep OPSEC scrubbed per the redactor script in `scratchpad/` — no
   personal paths, no HWID GUIDs, no live deployment tokens, no API key
   prefixes. Paths go through `./` relative form; if a leak lands on
   `main`, call it out in an issue and it gets rewritten in the next pass.

Everything in this repo is meant to be reproducible from the shipped
sample. If a claim here cannot be re-derived from the sample, the claim
is wrong and the correction is welcome.
