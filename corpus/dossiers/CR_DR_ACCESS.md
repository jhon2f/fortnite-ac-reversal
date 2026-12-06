# EAC Every CR / DR Register Access

Generated: 2026-11-23 14:00:32

Every `mov cr?, reg` / `mov reg, cr?` / `mov dr?, reg` / `mov reg, dr?` instruction across every PE.  These are ring-0 privileged instructions.  Presence in a user-mode PE (bdll, adll, launcher, eossdk) indicates misalignment by linear-sweep (false positives in VMP code) OR a legitimate privileged entry site from kernel-shellcode-staging.

## Summary

| binary | cr_read | cr_write | dr_read | dr_write |
|---|---:|---:|---:|---:|
| driver | 89 | 49 | 2 | 22 |
| bdll | 0 | 0 | 0 | 0 |
| adll | 0 | 0 | 0 | 0 |
| eossdk | 0 | 0 | 0 | 0 |
| launcher | 0 | 0 | 0 | 0 |
| svc | 0 | 0 | 0 | 0 |

## driver

### CR READS — 89 total

| register | count |
|---|---:|
| `cr8` | 71 |
| `cr3` | 10 |
| `cr4` | 4 |
| `cr0` | 4 |

**Sample sites (first 10):**

| VA | op |
|---|---|
| `0x14038dbca` | `rax, cr8` |
| `0x1403957f8` | `rax, cr3` |
| `0x140396a92` | `rax, cr8` |
| `0x140398e66` | `rax, cr8` |
| `0x14039a6b4` | `rax, cr8` |
| `0x14039a9e7` | `rax, cr4` |
| `0x1403a02fc` | `rax, cr3` |
| `0x1403a6c8d` | `rax, cr3` |
| `0x1403a861e` | `rax, cr8` |
| `0x1403a9a59` | `rax, cr8` |

### CR WRITES — 49 total

| register | count |
|---|---:|
| `cr8` | 24 |
| `cr3` | 14 |
| `cr0` | 7 |
| `cr4` | 4 |

**Sample sites (first 10):**

| VA | op |
|---|---|
| `0x140391de8` | `cr8, rax` |
| `0x1403930a4` | `cr8, rax` |
| `0x14039376c` | `cr0, rax` |
| `0x14039b4f2` | `cr0, rax` |
| `0x14039dd11` | `cr3, rax` |
| `0x1403a0a4a` | `cr3, rax` |
| `0x1403a34c4` | `cr8, rax` |
| `0x1403af3db` | `cr8, rax` |
| `0x1403b5df5` | `cr3, rax` |
| `0x1403b6f90` | `cr3, rax` |

### DR READS — 2 total

| register | count |
|---|---:|
| `dr7` | 2 |

**Sample sites (first 10):**

| VA | op |
|---|---|
| `0x1403f56eb` | `rax, dr7` |
| `0x14042c78d` | `rax, dr7` |

### DR WRITES — 22 total

| register | count |
|---|---:|
| `dr7` | 9 |
| `dr0` | 7 |
| `dr1` | 6 |

**Sample sites (first 10):**

| VA | op |
|---|---|
| `0x14039ae64` | `dr7, rax` |
| `0x1403ac123` | `dr0, rax` |
| `0x1403b262e` | `dr0, rax` |
| `0x1403b4226` | `dr7, rax` |
| `0x1403cadb7` | `dr1, rax` |
| `0x1403de328` | `dr1, rax` |
| `0x1403f3b58` | `dr7, rax` |
| `0x1403f5790` | `dr7, rax` |
| `0x14040e18d` | `dr1, rax` |
| `0x14041290b` | `dr1, rax` |

