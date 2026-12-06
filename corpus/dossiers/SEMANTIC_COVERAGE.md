# EAC — final semantic coverage report

Every function in every binary, categorized by its most-specific label:
1. **CONFIRMED-INHERITED**: matches signature of a workflow-confirmed cluster rep (adversarially verified)
2. **KNOWN ANCHOR**: has a pre-documented semantic name
3. **AUTO-LABELED**: rule-based heuristic label
4. **UNLABELED**: still unknown

---

## Coverage per binary (confirmed inheritance only)

| Binary | Total fns | Confirmed-inherited | % |
|---|---|---|---|
| driver | 5,602 | 4,190 | **74.8%** |
| bdll | 2,894 | 865 | **29.9%** |
| adll | 689 | 49 | **7.1%** |
| svc | 5,236 | 357 | **6.8%** |
| **Total** | **14,421** | **5,461** | **37.9%** |

## Why driver has highest coverage

Driver's top 2 confirmed clusters are massive:
- `0x14038f750` VMP handler body template: **3,374 members (60.2% of driver)**
- `0x1403914b5` VMP sub-dispatcher handler: 618 members (11.0%)

Combined: 71% of driver's 5,602 functions are these two VMP handler families. One confirmed label inherits to 3,374+618 = 3,992 functions.

## Why svc + adll have lower coverage

- svc is 32-bit I386 — the workflow ran heuristics tuned for x86-64
- adll has 689 fns across 300 clusters — small avg cluster size (2.3 members/cluster) means each confirmed label only covers ~2 fns

## Where to read the inheritance maps

- `extract/fn_dossier/cross_ref/driver_confirmed_inheritance.md`
- `extract/fn_dossier/cross_ref/bdll_confirmed_inheritance.md`
- `extract/fn_dossier/cross_ref/adll_confirmed_inheritance.md`
- `extract/fn_dossier/cross_ref/svc_confirmed_inheritance.md`

Each file lists every function and its inherited semantic name.
