# EAC IOCTL Handler Direct-Path Classification — QUARANTINED

**Superseded:** 2026-12-05 by `IOCTL_ENTRY_ALIGNMENT_AUDIT.md`.

## Verdict

The earlier direct VMPLift runs in `extract/vmplift_handler_*/` **do not establish
IOCTL semantics**. They treated protected dispatch continuation labels as fresh
VMENTER addresses and supplied unrelated/zero VM state. The resulting short paths
and `0 unknown` counts measure only the decoder's behavior on that fabricated
state.

The labels are not ordinary C function entries:

- 11 of 14 delegated labels land inside an instruction in their containing
  PDATA function.
- `0x22E023` and `0x22E04B` have no containing PDATA entry.
- Only `0x22E047` begins at a normal instruction boundary in its PDATA function.
- A mid-instruction label can still be an intentional protected control-flow
  entry; it is not thereby a standalone VMENTER site.

## Source-table corrections

- `0x22E00F` is RVA `0xCA4A3`, not `0xC74A3`.
- `0x22E017` at `0x1400CAEC3` is **not** an entry correction: it remains inside
  the `movabs rax, ...` instruction beginning at `0x1400CAEBC`.
- The earlier table omitted `0x22E00F` entirely and must not be used as a
  coverage checklist.

## Status of retained artifacts

The files under `extract/vmplift_handler_*/` are retained only as failed-probe
evidence. Their `summary.json`, `devirt.vasm`, `lifted.c`, and `lifted.ll` files
are **unverified fabricated-state decodes**, not devirtualized IOCTL bodies.
Do not cite their `0 unknown` counts as semantic coverage.

## Valid path forward

1. Recover same-epoch live driver globals and delegated-entry register/stack
   state from the top-level dispatcher, or capture that state dynamically.
2. Lift the actual VMENTER paths reached by each input-dependent dispatch.
3. Cross-check bounded field accesses against the source ABI in
   `extract/public_refs/bishop_appendices_device-control.md`.

Reproduction: `python extract/audit_ioctl_entries.py`.
