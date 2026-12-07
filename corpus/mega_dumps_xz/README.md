# Single-file xz-compressed mega-dumps

Each of the 10 mega-dumps also shipped as a single xz-compressed file,
so the "one file per mega-dump" form exists in the repo (not only the
split-chunk `.part*.md` form in `dossiers_big_split/`).

xz -9 on markdown of this shape compresses ~95-98%, so the largest
original (`DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` = 1.0 GB)
is under 84 MB compressed — well under GitHub's 100 MB per-file hard
limit.

## Reconstitute

```
xz -d <NAME>.md.xz           # produces <NAME>.md
sha256sum   <NAME>.md        # compare against table below
```

## SHA256 of each `.md.xz` (shipped bytes)

| File | xz size | SHA256 (.md.xz) |
|-|-:|-|
| `ADLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md.xz` | 1.83 MB | `2e88240933f25b19e3f39d01e077be3287e5dec542461c7c232be6f534f7b27f` |
| `BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_500.md.xz` | 11.1 MB | `b31a2e6f245cf25f46a7d8e327b2d849e957b2432bba8be222cc848bf83df44b` |
| `BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md.xz` | 37.9 MB | `a7a4a545ceacaf1f9188ca706f927b7f6ef9d5613fb500ebf809ab9ffaeee0de` |
| `BDLL_ALL_CHAINS_PER_INSN_SEMANTIC.md.xz` | 1.52 MB | `389287b163fdcd98d7c33190bb45936154bfc7d340631864ddff7acc45d3414b` |
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED.md.xz` | 2.13 MB | `f061958ef4fcb2a4fa2492c48858e62b629bfbfcd63d654b765b2e1684d61096` |
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_500.md.xz` | 24.2 MB | `da269ae63f48a645bb13b81f6f8528d3c13fbfe5c131e5f37aef3db288c730bb` |
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md.xz` | 80.1 MB | `389b67b5f1d20ff3e09906a29c2b4bcfc503f89f53d0401382f40501df157344` |
| `DRIVER_ALL_CHAINS_PER_INSN_SEMANTIC.md.xz` | 3.50 MB | `8691bfa8608f51f7a80a2da7b35ffd840a01fb217d9cfb1b51c65f8543d1bea8` |
| `DRIVER_LOOP_CHAINS_LINE_BY_LINE_INTERPRETED_500.md.xz` | 2.54 MB | `31a8e3748992b379d5903c7a255ff6624c73206fc8463359b6381c05c53d47d2` |
| `VMP_1000_CHAINS_DATAFLOW.md.xz` | 3.25 MB | `f6222664ca14b6936f3b52976a3e016fca2d47f1da3ca500ffb4a687ff9d26e3` |

The decompressed-content SHA256 of each (which equals the `cat .part*.md`
recombine) is in [`../_manifests/MEGA_DUMPS_MANIFEST.md`](../_manifests/MEGA_DUMPS_MANIFEST.md)
under the `Concat SHA256` column.
