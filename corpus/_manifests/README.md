# corpus/_manifests

Manifests + verification reports that back the "nothing missing" claim
in [`../GITHUB_SIZE_LIMITED.md`](../GITHUB_SIZE_LIMITED.md) and the
README.

- [`TRACES_BINARY_MANIFEST.md`](TRACES_BINARY_MANIFEST.md) — SHA256 +
  size + mtime + path for every `.etl` / `.pml` / `.dmp` /
  `.pcap*` / `.cab` under `eac/traces/` (8 files, 9.7 GB).
- [`TOOLS_BINARY_MANIFEST.md`](TOOLS_BINARY_MANIFEST.md) — SHA256 +
  size + mtime + path for every `.zip` / `.exe` under `eac/tools/`
  (139 files, 797 MB).
- [`MEGA_DUMPS_MANIFEST.md`](MEGA_DUMPS_MANIFEST.md) — SHA256 + size
  + chunk count + recombine recipe for every >25 MB dossier.
- [`OPSEC_VERIFY.md`](OPSEC_VERIFY.md) — this-session output of the
  15-literal OPSEC blacklist grep across the entire repo tree.

Each manifest row is enough to verify you fetched / regenerated the
same artifact we worked against (`sha256sum --check` compatible if
you strip the markdown formatting).
