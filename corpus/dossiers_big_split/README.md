# Mega-dump aggregates — split under 100MB/chunk for GitHub

These are the aggregate "ALL chains in one file" dossiers from the research
tree, split into ~95MB chunks so GitHub will accept them (100MB hard limit
per file). They are strict concatenations of the per-chain files already
under `corpus/devirt_chains/`.

## Reconstitute the original dossiers

Each file is split by newline boundaries, so reassembly is literal
concatenation:

```
# POSIX
cat DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.part*.md \
    > DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md

# PowerShell
Get-Content DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.part*.md `
    | Set-Content DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md
```

The `<!-- part N/M of X.md -->` header at the top of each chunk is
deliberately NOT stripped on reconstitute — it's a readable breadcrumb
if the file ends up in a diff tool.

## Files split here

| Original | Size | Chunks |
|-|-|-|
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 1.11 GB | 12 |
| `BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 540 MB | 6 |
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 350 MB | 4 |
| `BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 179 MB | 2 |
| `DRIVER_ALL_CHAINS_PER_INSN_SEMANTIC.md` | 70 MB | 1 |
| `ADLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 52 MB | 1 |
| `VMP_1000_CHAINS_DATAFLOW.md` | 43 MB | 1 |
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED.md` | 38 MB | 1 |
| `BDLL_ALL_CHAINS_PER_INSN_SEMANTIC.md` | 30 MB | 1 |
| `DRIVER_LOOP_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 28 MB | 1 |

Total: 10 originals -> 30 chunks, 2.3 GB.
