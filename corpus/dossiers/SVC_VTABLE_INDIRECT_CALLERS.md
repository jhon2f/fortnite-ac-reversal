# svc.exe — stage 1c-vtable-trace: indirect callers of writer 0x0042b650

Target writer fn: `0x0042b650`
Inferred pointer slot (.rdata): `0x004b19a4`
Inferred table head: `0x004b1960`
Scan window: `[0x004b1900, 0x004b1a00)`
Slot index 17 → offset `0x44` from table head

## 1. 32-bit pointer-value hits

### 0x004b1960 (inferred table head) — 1 hit(s)
- `0x00428a2c`  (`.text`)

### 0x004b19a4 (slot 17 VA) — 0 hit(s)

### 0x0042b650 (target fn) — 1 hit(s)
- `0x004b19a4`  (`.rdata`)

## 2a. `FF 15 <disp32>` sites with disp32 in the window

_No `FF 15` call sites found with disp32 in [0x004b1900, 0x004b1a00)._

## 2b. Register loads of candidate table-head/slot VAs

Candidates scanned (22): `0x004b1960`, `0x004b1970`, `0x004b1974`, `0x004b1978`, `0x004b197c`, `0x004b1980`, `0x004b1984`, `0x004b1988`, `0x004b198c`, `0x004b1990`, `0x004b1994`, `0x004b1998`, `0x004b199c`, `0x004b19a0`, `0x004b19a4`, `0x004b19b4`, `0x004b19c0`, `0x004b19cc`, `0x004b19d8`, `0x004b19e4`, `0x004b19f0`, `0x004b19fc`

_No loads of any candidate table-head VA were found._

## 2c. Indirect-call sites matching the slot-17 pattern

Indirect callers resolved: **0**

_No indirect call sites matched._

## 3. Meta-table / pointer-to-table chase

Pointer slots holding a table-head VA (candidates for an outer vtable or meta-dispatch):

| slot VA | section | holds |
|---|---|---|
| `0x00428a2c` | `.text` | `0x004b1960` |

_No loads of meta-table slots found._

## 4. Enclosing fns + direct `E8` callers

_No enclosing fns resolved (no call/load sites survived)._

## 5. Chain verdict

**No chain reaches a named detection trigger.** 0 indirect-call match(es), 0 enclosing fn(s), 0 upstream `E8` caller(s). The writer `0x0042b650` remains orphaned under the simple load+call pattern; the real call must flow through a more obfuscated construct (e.g. SIB-indexed table load, VMProtect-wrapped dispatch, run-time computed pointer, or a function pointer imported into another binary).

## Reproducibility

```bash
python svc_vtable_indirect_callers.py
```
