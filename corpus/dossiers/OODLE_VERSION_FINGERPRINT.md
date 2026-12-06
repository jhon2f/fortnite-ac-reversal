# EAC Oodle Version Fingerprint Byte-Grep

Per research §164 (Oodle deep-dive agent): co-presence of Leviathan + legacy LZ codecs (LZA/LZNA/BitKnit/LZH/LZHLW/LZBLW/LZNIB) implies **Oodle 2.6.x - 2.8.x** (pre-2.9.0, March 2021).

## Fingerprint hits per PE

### driver - 27 fingerprint hits

| string | count | meaning |
|---|---:|---|
| `LZH` | 5 | Oodle LZH (LEGACY, removed in 2.9.0) |
| `Leviathan` | 1 | Oodle Leviathan codec (>= 2.6.0) |
| `Kraken` | 1 | Oodle Kraken codec |
| `Mermaid` | 1 | Oodle Mermaid codec |
| `Selkie` | 1 | Oodle Selkie codec |
| `Hydra` | 1 | Oodle Hydra adaptive codec |
| `BitKnit` | 1 | Oodle BitKnit (LEGACY, removed in 2.9.0) |
| `LZA` | 1 | Oodle LZA (LEGACY, removed in 2.9.0) |
| `LZNA` | 1 | Oodle LZNA (LEGACY, removed in 2.9.0) |
| `LZNIB` | 1 | Oodle LZNIB (LEGACY, removed in 2.9.0) |
| `LZBLW` | 1 | Oodle LZBLW (LEGACY, removed in 2.9.0) |
| `LZHLW` | 1 | Oodle LZHLW (LEGACY, removed in 2.9.0) |
| `LZB16` | 1 | Oodle LZB16 |
| `newlz chunk type` | 1 | Oodle newlz (Kraken/Mermaid/Selkie) |
| `newlzf chunk type` | 1 | Oodle newlzf (Selkie fast/raw) |
| `newlzhc chunk type` | 1 | Oodle newlzhc (Leviathan HC, >= 2.6.0) |
| `HyperFast1` | 1 | Oodle compression level |
| `HyperFast2` | 1 | Oodle compression level |
| `HyperFast3` | 1 | Oodle compression level |
| `HyperFast4` | 1 | Oodle compression level |
| `Optimal1` | 1 | Oodle compression level |
| `Optimal2` | 1 | Oodle compression level |
| `Optimal3` | 1 | Oodle compression level |
| `Optimal4` | 1 | Oodle compression level |
| `Optimal5` | 1 | Oodle compression level |
| `SuperFast` | 1 | Oodle compression level |
| `VeryFast` | 1 | Oodle compression level |

### bdll - 1 fingerprint hits

| string | count | meaning |
|---|---:|---|
| `LZH` | 1 | Oodle LZH (LEGACY, removed in 2.9.0) |

### adll - 28 fingerprint hits

| string | count | meaning |
|---|---:|---|
| `LZA` | 4 | Oodle LZA (LEGACY, removed in 2.9.0) |
| `LZH` | 3 | Oodle LZH (LEGACY, removed in 2.9.0) |
| `Leviathan` | 1 | Oodle Leviathan codec (>= 2.6.0) |
| `Kraken` | 1 | Oodle Kraken codec |
| `Mermaid` | 1 | Oodle Mermaid codec |
| `Selkie` | 1 | Oodle Selkie codec |
| `Hydra` | 1 | Oodle Hydra adaptive codec |
| `BitKnit` | 1 | Oodle BitKnit (LEGACY, removed in 2.9.0) |
| `LZNA` | 1 | Oodle LZNA (LEGACY, removed in 2.9.0) |
| `LZNIB` | 1 | Oodle LZNIB (LEGACY, removed in 2.9.0) |
| `LZBLW` | 1 | Oodle LZBLW (LEGACY, removed in 2.9.0) |
| `LZHLW` | 1 | Oodle LZHLW (LEGACY, removed in 2.9.0) |
| `LZB16` | 1 | Oodle LZB16 |
| `newlz chunk type` | 1 | Oodle newlz (Kraken/Mermaid/Selkie) |
| `newlzf chunk type` | 1 | Oodle newlzf (Selkie fast/raw) |
| `newlzhc chunk type` | 1 | Oodle newlzhc (Leviathan HC, >= 2.6.0) |
| `oo2` | 1 | any oo2 version string prefix |
| `HyperFast1` | 1 | Oodle compression level |
| `HyperFast2` | 1 | Oodle compression level |
| `HyperFast3` | 1 | Oodle compression level |
| `HyperFast4` | 1 | Oodle compression level |
| `Optimal1` | 1 | Oodle compression level |
| `Optimal2` | 1 | Oodle compression level |
| `Optimal3` | 1 | Oodle compression level |
| `Optimal4` | 1 | Oodle compression level |
| `Optimal5` | 1 | Oodle compression level |
| `SuperFast` | 1 | Oodle compression level |
| `VeryFast` | 1 | Oodle compression level |

### eossdk - 2 fingerprint hits

| string | count | meaning |
|---|---:|---|
| `LZA` | 2 | Oodle LZA (LEGACY, removed in 2.9.0) |
| `oo2` | 1 | any oo2 version string prefix |

### launcher - 2 fingerprint hits

| string | count | meaning |
|---|---:|---|
| `Hydra` | 1 | Oodle Hydra adaptive codec |
| `oo2` | 1 | any oo2 version string prefix |

### svc - 0 fingerprint hits

_(no Oodle fingerprints)_

## Byte-verified version pin (across all PEs)

Verdict: **Oodle 2.6.0 - 2.8.x** (circa 2018-2020)

- **No `oo2core_X_` DLL export name present** → Oodle is **statically linked**, not dynamically loaded (all codec code baked into the EAC PE itself)
