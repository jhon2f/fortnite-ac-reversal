# EAC Every Relocation Entry — Byte-Level Fixup Inventory

Generated: 2026-11-23 13:20:54

Every entry in every EAC PE's base-relocation directory.  Each entry is a constant address the Windows loader has to fix up when the image is mapped at a non-preferred base.  Totals bound the 'every constant address' surface at byte level.

## Per-PE totals

| binary | total relocations | blocks |
|---|---:|---:|
| driver | 6,302 | 33 |
| bdll | 8,912 | 31 |
| adll | 2,856 | 14 |
| eossdk | 55,806 | 345 |
| launcher | 13,806 | 81 |
| svc | 13,670 | 193 |
| **TOTAL** | **101,352** | **697** |

## Type distribution (combined)

| type | count | meaning |
|---:|---:|---|
| 10 | 87,459 | DIR64 |
| 3 | 13,571 | HIGHLOW |
| 0 | 322 | ABSOLUTE |

## Per-binary section breakdown

### driver — 6,302 relocs

| section | relocs |
|---|---:|
| `..rdata` | 6,204 |
| `..data` | 98 |

### bdll — 8,912 relocs

| section | relocs |
|---|---:|
| `..rdata` | 8,906 |
| `..data` | 6 |

### adll — 2,856 relocs

| section | relocs |
|---|---:|
| `..rdata` | 2,810 |
| `..data` | 46 |

### eossdk — 55,806 relocs

| section | relocs |
|---|---:|
| `..rdata` | 54,114 |
| `..data` | 1,692 |

### launcher — 13,806 relocs

| section | relocs |
|---|---:|
| `..rdata` | 11,318 |
| `..data` | 2,488 |

### svc — 13,670 relocs

| section | relocs |
|---|---:|
| `..text` | 9,752 |
| `..rdata` | 3,784 |
| `..data` | 134 |

