# EAC Driver — 34 MB Handler Blob API Name Scan + Codename Grep

## Blob stats

- Range: `0x46a616..0x2692400` (35,814,890 bytes = 34.16 MB)
- Total ASCII/UTF-16 strings in blob: **55**
- Kernel-API-prefix hits: **0**

## Prefix histogram

| prefix | hits |
|---|---:|

## First 100 kernel-API-name strings

| # | kind | file offset | name |
|---:|---|---|---|

## `Selkie` cross-module byte-grep

| PE | occurrences | first file offsets |
|---|---:|---|
| driver | 1 | `0x31c574` |
| bdll | 0 | (none) |
| adll | 1 | `0xff02c` |
| eossdk | 0 | (none) |
| launcher | 0 | (none) |
| svc | 0 | (none) |

## Other candidate EAC/Epic internal codenames

| codename | total | distribution |
|---|---:|---|
| `Selkie` | 2 | driver=1, adll=1 |
| `Kraken` | 2 | driver=1, adll=1 |
| `Hydra` | 3 | driver=1, adll=1, launcher=1 |
| `Theia` | 1 | svc=1 |
| `Cerberus` | 3 | eossdk=3 |
| `Nyx` | 3 | adll=1, eossdk=1, launcher=1 |
