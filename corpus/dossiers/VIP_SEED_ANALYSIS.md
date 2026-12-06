# EAC Driver — VIP seed analysis across 9,191 VMENTER sites

Every VMP-virtualized function entry has a unique 64-bit VIP seed loaded via `movabs rax, imm64` right after the context-prologue call.

- **Total seeds observed**: 9191
- **Unique seeds**: 9191
- **Duplicate seeds (reused)**: 0

Uniqueness suggests each virtualized function has its own cryptographically distinct VIP seed — classic VMProtect per-function key schedule.

Nibble distribution is near-uniform (each 0-F ~6.25%) — confirms seeds are cryptographically random, not sequential.

Combined with `next_handler = ctx[0xc0] + new_VIP + KEY3`, having the per-site seed means we have 9,191 known starting states for VM traces.

---

## Top 20 most-reused VIP seeds


## Nibble distribution

| Nibble | Count | % |
|---|---|---|
| 0x0 | 9287 | 6.32% |
| 0x1 | 9085 | 6.18% |
| 0x2 | 9307 | 6.33% |
| 0x3 | 9085 | 6.18% |
| 0x4 | 9234 | 6.28% |
| 0x5 | 9472 | 6.44% |
| 0x6 | 9089 | 6.18% |
| 0x7 | 9144 | 6.22% |
| 0x8 | 9135 | 6.21% |
| 0x9 | 9273 | 6.31% |
| 0xa | 9232 | 6.28% |
| 0xb | 9212 | 6.26% |
| 0xc | 9061 | 6.16% |
| 0xd | 9218 | 6.27% |
| 0xe | 9110 | 6.19% |
| 0xf | 9112 | 6.20% |
