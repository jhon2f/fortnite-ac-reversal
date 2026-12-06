# Big files excluded from the corpus push

GitHub rejects individual files over 100MB and warns on >50MB. The
following mega-dumps from the local research tree were not uploaded for
size reasons. They are **derivable** from the included `extract/` scripts
run against a fresh binary dump.

| File | Size | Derivable from |
|-|-|-|
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 1.11 GB | `extract/vmp_chain_walk.py` + `extract/driver_sig_db.py` over `EasyAntiCheat_EOS.sys` |
| `BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 540 MB | `extract/vmp_chain_walk.py` over `b.dll` |
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 350 MB | first 500 driver chains, same pipeline |
| `BDLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 178 MB | first 500 b.dll chains, same pipeline |
| `DRIVER_ALL_CHAINS_PER_INSN_SEMANTIC.md` | 70 MB | `extract/per_insn_semantic.py` over driver |
| `ADLL_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 52 MB | `extract/vmp_chain_walk.py` over `a.dll` |
| `VMP_1000_CHAINS_DATAFLOW.md` | 43 MB | `extract/vmp_dataflow.py` over any VMP target |
| `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED.md` | 38 MB | aggregator over `devirt_chains/driver/` |
| `BDLL_ALL_CHAINS_PER_INSN_SEMANTIC.md` | 30 MB | `extract/per_insn_semantic.py` over b.dll |
| `DRIVER_LOOP_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 28 MB | `extract/vmp_loop_chain.py` over driver |

The `devirt_chains/driver/`, `devirt_chains/bdll/`, and `devirt_chains/adll/`
subdirs ARE included — these are the per-handler, per-chain devirtualized
dumps (13,774 files, ~4 GB). The `_FULL.md` aggregates above are just
concatenations of those. A reader can:

```
# reproduce DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md
cat corpus/devirt_chains/driver/DEVIRT_CHAIN_*.md > driver_all_chains_full.md
```

Or reproduce from scratch against a fresh binary:

```
python corpus/extract/vmp_chain_walk.py \
    --binary ./EasyAntiCheat_EOS.sys \
    --sig-db corpus/extract/sig_db_41_subpatterns.json \
    --output ./DRIVER_ALL_CHAINS.md
```

## Also excluded (policy, not size)

- `binaries/` — upstream PE images not redistributed from this tree.
- `traces/` — ETW/procmon/dump files carry PII (COMPUTERNAME, environment
  blocks, path-leaked usernames) that can't be scrubbed in place.
- `tools/*.zip/*.exe` — upstream vendor tooling.
- `symbols/*.pdb` — public Microsoft symbols; re-fetch with symchk or
  SymbolCache.
- `more ac/` — third-party leaked bundles with their own OPSEC concerns.
- `fortnite-ac-reversal-main/` — an old clone of this same repo that was
  pulled back into the local tree.
