# EAC — handler exit trampoline target analysis

Each handler ends with: `lea rsp,[rsp-0x1c0]; call <helper>; and rsp,-16; sub rsp,8; jmp <next>`.

- Total handler exits catalogued: **2865**
- Distinct `call` targets: **1**
- Distinct `jmp` targets: **2865**

---

## Top 30 helper call targets

The helper is called before dispatch — it does key-material setup, cookie check, or similar machinery.

| Call target VA | Hit count | % |
|---|---|---|
| `0x14038d2b0` | 2865 | 100.00% |

## Top 30 dispatcher jmp targets

Where each handler jumps NEXT — the dispatch loop lives here.

| Jmp target VA | Hit count | % |
|---|---|---|
| `0x1400af751` | 1 | 0.03% |
| `0x14000af30` | 1 | 0.03% |
| `0x14173956b` | 1 | 0.03% |
| `0x1400605f3` | 1 | 0.03% |
| `0x14002199f` | 1 | 0.03% |
| `0x141d155ff` | 1 | 0.03% |
| `0x14000e5b0` | 1 | 0.03% |
| `0x14018c508` | 1 | 0.03% |
| `0x141eafbf1` | 1 | 0.03% |
| `0x14108945e` | 1 | 0.03% |
| `0x142688947` | 1 | 0.03% |
| `0x1400a15e2` | 1 | 0.03% |
| `0x141e5ae6e` | 1 | 0.03% |
| `0x141a27299` | 1 | 0.03% |
| `0x1400af2f6` | 1 | 0.03% |
| `0x14000f5a0` | 1 | 0.03% |
| `0x14000ffe5` | 1 | 0.03% |
| `0x140f8805b` | 1 | 0.03% |
| `0x141021834` | 1 | 0.03% |
| `0x142909a59` | 1 | 0.03% |
| `0x1413323f2` | 1 | 0.03% |
| `0x141e0dcb0` | 1 | 0.03% |
| `0x140ebc26d` | 1 | 0.03% |
| `0x14122adf7` | 1 | 0.03% |
| `0x141826403` | 1 | 0.03% |
| `0x1428be94f` | 1 | 0.03% |
| `0x14014f71a` | 1 | 0.03% |
| `0x141d74f5b` | 1 | 0.03% |
| `0x141d23791` | 1 | 0.03% |
| `0x1401be1bc` | 1 | 0.03% |
