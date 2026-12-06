# EAC IOCTL Entry-Alignment Audit

Driver SHA256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

Source labels: `extract/public_refs/bishop_appendices_device-control.md`.
These are protected dispatch continuations, **not VMENTER addresses**.

## Result

- `11` labels land inside an instruction in their containing PDATA function.
- `1` label is a normal instruction start (`0x22E047`).
- `2` labels have no containing PDATA entry and are marked unresolved here.
- A mid-instruction label can be an intentional protected entry, but a fresh VMPLift run from it with zeroed/unrelated state is not semantic proof.

## Per-IOCTL evidence

| IOCTL | Label | PDATA parent | Alignment | Native instruction covering label |
|---|---:|---|---|---|
| `0x0022E007` | `0x1400C79C0` | `0xC7788..0xCB129` | `mid_instruction` | `0x1400C79BE: mov r10, qword ptr [rip + 0x24d7cb]` (label +2) |
| `0x0022E00F` | `0x1400CA4A3` | `0xC7788..0xCB129` | `mid_instruction` | `0x1400CA49C: movabs rdx, 0x5de655ac95c6d1` (label +7) |
| `0x0022E017` | `0x1400CAEC2` | `0xC7788..0xCB129` | `mid_instruction` | `0x1400CAEBC: movabs rax, 0xb572979a444432dd` (label +6) |
| `0x0022E01B` | `0x1400CB391` | `0xCB129..0xCB459` | `mid_instruction` | `0x1400CB390: imul ebx, edx, 0x4f` (label +1) |
| `0x0022E01F` | `0x1400CB637` | `0xCB459..0xCB753` | `mid_instruction` | `0x1400CB634: lea r8, [rbp - 0x50]` (label +3) |
| `0x0022E023` | `0x1400CC32F` | none | `no_pdata` | — |
| `0x0022E047` | `0x1400CC729` | `0xCC694..0xCC7F2` | `instruction_start` | — |
| `0x0022E04B` | `0x1400576E6` | none | `no_pdata` | — |
| `0x0022E04F` | `0x1400CD26C` | `0xCD1FA..0xCD42F` | `mid_instruction` | `0x1400CD268: movabs rax, 0x78e2b3c65c9ea85e` (label +4) |
| `0x0022E053` | `0x1400CD4FA` | `0xCD42F..0xCD7AE` | `mid_instruction` | `0x1400CD4F1: movabs rax, 0xb17d5a3a413a7056` (label +9) |
| `0x0022E05B` | `0x1400CD89E` | `0xCD7AE..0xCDBD2` | `mid_instruction` | `0x1400CD89C: movabs rax, 0x42946f86ff0e61c1` (label +2) |
| `0x0022E063` | `0x1400CDD2E` | `0xCDBD2..0xCECB6` | `mid_instruction` | `0x1400CDD2C: movabs rdx, 0x8861275019105617` (label +2) |
| `0x0022E067` | `0x1400CE12D` | `0xCDBD2..0xCECB6` | `mid_instruction` | `0x1400CE12C: xor rax, qword ptr [rsp + 0x140]` (label +1) |
| `0x0022E06B` | `0x1400CE405` | `0xCDBD2..0xCECB6` | `mid_instruction` | `0x1400CE402: movabs rax, 0xce19a78df8d31a4` (label +3) |

## Corrections forced by this audit

1. `0x22E00F` is source label RVA `0xCA4A3`, not `0xC74A3`.
2. `0x22E017 + 1` (`0x1400CAEC3`) remains inside the `movabs rax, ...` at `0x1400CAEBC`; it is not an alignment fix.
3. `IOCTL_HANDLER_PATHS.md` direct traces are quarantined as unseeded protected-entry decodes. Their zero-unknown counts do not establish IOCTL semantics.
4. `0x22E023` (`0xCC32F`) and `0x22E04B` (`0x576E6`) need protected-state evidence; absence of PDATA alone does not make them VMENTER sites.

## Next valid experiment

Replay the top-level dispatcher with same-epoch live globals and the source ABI, or capture delegated-entry register/stack state dynamically. Do not restart VMPLift at these labels with a fabricated VIP seed.

Machine-readable evidence: `extract/ioctl_entry_alignment_audit.json`.
