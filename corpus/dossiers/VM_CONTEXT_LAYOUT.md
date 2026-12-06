# EAC Driver — VMP VM context layout (r12-based)

The VMP primary context prologue at 0x14038d063 sets `r12 = rsp + 8` (VM context base). Every VMP handler accesses the VM state via `[r12 + offset]`.

Sampling the first 1MB of the VMP executable section for `mov [r12+disp]` + `mov r?, [r12+disp]` instructions:

**8354 r12-relative accesses sampled, 32 distinct offsets.**

---

## Top 50 most-accessed r12 offsets

| Offset | Accesses | Role (inferred) |
|---|---|---|
| `[r12+0x198]` | 3574 | vector result slot |
| `[r12+0x190]` | 3006 | write-back state A |
| `[r12+0x1a0]` | 497 | next-IP slot |
| `[r12+0xf0]` | 460 | (unknown) |
| `[r12+0x194]` | 179 | (unknown) |
| `[r12+0x19c]` | 174 | (unknown) |
| `[r12+0x8]` | 147 | VIP delta / next-op pointer |
| `[r12+0xe8]` | 95 | flags / handle slot C |
| `[r12+0x191]` | 53 | (unknown) |
| `[r12+0x118]` | 30 | working register |
| `[r12+0x120]` | 30 | (unknown) |
| `[r12+0x192]` | 25 | (unknown) |
| `[r12+0x199]` | 18 | (unknown) |
| `[r12+0x168]` | 10 | pointer scratch F |
| `[r12+0x50]` | 7 | (unknown) |
| `[r12+0x19a]` | 7 | (unknown) |
| `[r12+0xa0]` | 5 | secondary VM context pointer |
| `[r12+0x1a8]` | 5 | carry flag / overflow bit |
| `[r12+0x148]` | 4 | (unknown) |
| `[r12+0x170]` | 4 | (unknown) |
| `[r12+0xe0]` | 4 | handle slot B |
| `[r12+0x48]` | 3 | writer-state field (init 0xa per prior analysis) |
| `[r12+0x30]` | 3 | scratch register B |
| `[r12+0x88]` | 3 | (unknown) |
| `[r12+0xa8]` | 2 | tertiary context ptr |
| `[r12+0x100]` | 2 | (unknown) |
| `[r12+0x150]` | 2 | pointer scratch E |
| `[r12+0x28]` | 1 | scratch register A |
| `[r12+0x128]` | 1 | (unknown) |
| `[r12+0x158]` | 1 | (unknown) |
| `[r12+0xf8]` | 1 | dword scratch |
| `[r12+0x80]` | 1 | thread-state / primary scratch |
