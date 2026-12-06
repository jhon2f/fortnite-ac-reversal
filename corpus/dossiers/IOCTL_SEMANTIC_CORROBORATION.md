# EAC IOCTL Semantic Corroboration

**Revised:** 2026-12-05

## Evidence boundary

`IOCTL_HANDLER_PATHS.md` is quarantined. Its VMPLift runs treated protected
continuation labels as fresh VMENTER sites with fabricated state. Direct-path
operations and zero-unknown counts are excluded here.

The native helper map contains bounded static observations from short code
windows. Those calls do not prove an IOCTL's product purpose: the labels are
mostly mid-function protected continuations, and helper use may belong to shared
or adjacent logic. Prior names such as `READ_MEM`, `GET_VAD`, `ENUM_HANDLES`,
`CRL_UPDATE`, and `SELF_CHECK` remain **unverified hypotheses**, not findings.

| IOCTL | Bounded native observation | Current verdict |
|---|---|---|
| `0x22E007` | `memmove`-shaped helpers in the enclosing window | Purpose unresolved |
| `0x22E00F` | Source label corrected to RVA `0xCA4A3`; bounded source ABI reads input length, Type3 pointer, and IRP.UserBuffer | Exact packet semantics unresolved |
| `0x22E017` | Preserve-flags dispatcher and `memset`-shaped helpers in the enclosing window | Purpose unresolved; `+1` is not an alignment fix |
| `0x22E01B` | User-callback dispatcher in the enclosing window | Purpose unresolved |
| `0x22E01F` | User-callback dispatcher; source appendix reports paired input/output forwarding | Callee and purpose unresolved |
| `0x22E023` | No helper established in the bounded window | Unresolved |
| `0x22E047` | Native PE section-header walker | Section lookup verified; input module unresolved |
| `0x22E04B` | Protected dispatch machinery | `SESSION_AUTH` not semantically proven |
| `0x22E04F` | No reliable direct-path evidence | Unresolved |
| `0x22E053` | `memcmp`-shaped helper in the enclosing window | Comparison target unresolved |
| `0x22E05B` | `memcmp`/`memmove`/`memset`-shaped helpers in the enclosing window | Buffer ownership and purpose unresolved |
| `0x22E063` | No reliable direct-path evidence | Unresolved |
| `0x22E067` | Repeated `memset`-shaped helpers in the enclosing window | Cleared object and purpose unresolved |
| `0x22E06B` | No reliable direct-path evidence | Unresolved |
| `0x22E043` | Inline dispatcher class | Unresolved |

## Bounded source evidence

`extract/public_refs/bishop_appendices_device-control.md` supplies exact
**seeded-model** observations for another captured image: handler-specific
stack-location registers, selected length splits, and one four-byte zero write.
They are useful cross-check targets, but are not automatically promoted to
current-build semantic claims.

## Required proof

Recover same-epoch live globals and delegated-entry state, then lift each actual
input-dependent path and validate its field accesses, statuses, memory writes,
and downstream calls. See `IOCTL_ENTRY_ALIGNMENT_AUDIT.md` for the reproducible
entry audit and `dynamic_capture/G005_README.md` for the dynamic fallback.
