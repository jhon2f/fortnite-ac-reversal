# DriverEntry handler 230 — validated arithmetic lift

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler:** `0x141B3533F`  
**Final dispatch:** `0x141B36D6F: jmp rax`  
**Input state:** `extract/driverentry_dispatch230_state.bin` (0x240 bytes: 0x1C0-byte VM context plus 16 GPRs)

## Result

For the concrete branch path captured at handler 230, with
`input0 = qword [initial_r12 + 0x00]`, the complete 1,509 instructions before the
final jump reduce to:

```text
qword [r12 + 0x198] = input0 + 0x8B0035CBF584168C  (mod 2^64)
next_target         = input0 + 0xB35D783BBA638400  (mod 2^64)
```

The first store is directly visible at `0x141B36B2B: mov [r15+0x198], rax` after
the handler has made `r15` address the active VM context. The formulas above are
from symbolic execution of the entire handler, not inferred from that one store.

The unrolled Triton expressions are:

```smt
; slot +0x198
(bvadd (_ bv11699959021392095162 64)
  (bvadd (_ bv9287552410436857656 64)
    (bvadd input0 (_ bv7475297363266289562 64))))

; next target
(bvadd (_ bv3401646810416555743 64)
  (bvadd input0 (_ bv9522971893132123425 64)))
```

Z3 simplifies these to the two additions above. Machine output, including the
unsimplified expressions, is `extract/driverentry_handler230_formula.json`.

## Differential validation

Each row was independently evaluated with Z3 and replayed from the full captured
state in Unicorn. Every predicted slot value and next target matched exactly.
The baseline also matches the original VMPLift trace.

| `input0` | Produced `+0x198` | Next target | Result |
|---:|---:|---:|---|
| `0x4CA287C585DD7ACD` (captured) | `0xD7A2BD917B619159` | `0x14040FECD` | MATCH |
| `0x0000000000000000` | `0x8B0035CBF584168C` | `0xB35D783BBA638400` | MATCH |
| `0x0000000000000001` | `0x8B0035CBF584168D` | `0xB35D783BBA638401` | MATCH |
| `0x0000000000000002` | `0x8B0035CBF584168E` | `0xB35D783BBA638402` | MATCH |
| `0x0102030405060708` | `0x8C0238CFFA8A1D94` | `0xB45F7B3FBF698B08` | MATCH |
| `0x7FFFFFFFFFFFFFFF` | `0x0B0035CBF584168B` | `0x335D783BBA6383FF` | MATCH |
| `0x8000000000000000` | `0x0B0035CBF584168C` | `0x335D783BBA638400` | MATCH |
| `0xFFFFFFFFFFFFFFFF` | `0x8B0035CBF584168B` | `0xB35D783BBA6383FF` | MATCH |

## Scope and remaining work

- This is exact semantic devirtualization of handler 230's **original
  exit-to-producer path**, with all context/GPR state other than `input0` held at
  the saved values. The replay stack is zero-initialized because this legacy
  capture did not include stack bytes.
- The seven mutations stayed on that path. This is not a claim about untaken
  branches, other handler instances, or a live DriverEntry invocation. A current
  capture with its full stack selects a different self-loop path; see
  `DRIVERENTRY_HANDLER230_STACK_PATHS.md`. Context/GPR-only replay must not be
  applied to new captures without stack validation.
- Handler 230 is therefore an affine rolling-state update plus affine dispatcher
  target calculation on this path, not an unresolved 1,510-instruction blob.
- The later producer at `0x141644A01` and the outer
  `0x140BFC0CD ↔ 0x1403C595C` loop remain separate problems. This result does not
  escape that loop or complete DriverEntry.
- Full-state formulas are required: the earlier incomplete producer byte/qword
  AST attempts remain ruled out and were not reused.

## Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_driverentry_handler230.py
```

Expected: `PASS steps=1509 differentials=8`, zero mismatches. The script exits
nonzero if any non-faulting Unicorn result differs from either formula.
