# Object-callback evidence boundary

Driver SHA-256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`.

## Verdict

The old pre/post callback addresses and the claim of a byte-proven identity
access-rights transform are **not sustained by the current evidence**. Live
registration was not reacquired. Neither active stripping nor identity
transformation is asserted for the pinned build.

## Label audit

- Old pre label `0x1400EA9B9` is not a function entry. It is a `mov r10,[rip+...]`
  inside PDATA function `0x1400EA8EE..0x1400EAADF`.
- Old post label `0x1400EBD81` has no PDATA parent and decodes as
  `xchg esp,eax; ret` (`94 c3`). That is not a viable x64 callback entry.
- WDK `10.0.26100.0/km/wdm.h:43488-43502` requires the pre-op callback to return
  `OB_PREOP_CALLBACK_STATUS`; `OB_PREOP_SUCCESS` is zero.

The early null-context and flagged-context paths of the containing native
function return a nonzero RAX. That is incompatible with the alleged pre-op
callback return contract and further weakens the registration attribution.

## Controlled containing-function execution

```bash
python extract/probe_ob_preop.py
```

Result: **37/37 PASS**. WDK layout assertions compile and run:
`OB_PRE_OPERATION_INFORMATION` is `0x28` bytes with `Parameters` at `+0x20`;
`OB_POST_OPERATION_INFORMATION` is `0x30` bytes with `Parameters` at `+0x28`.

| Case | Native calls | Operation-info reads/writes | Info/mask unchanged | RAX |
|---|---:|---:|---|---:|
| Null context | 0 | 0 | yes | nonzero |
| Flagged context | 0 | 0 | yes | nonzero |
| Full create model | 4 | 0 | yes | 0 under final-call model |
| Full duplicate model | 4 | 0 | yes | 0 under final-call model |

The full create and duplicate cases make four native calls and four sparse
zero-mapped resolver reads. All native calls return zero by explicit model.
`DesiredAccess`, `OriginalDesiredAccess`, and every other operation-information
byte remain unchanged, and no operation-information read or write occurs.

This proves only what the containing native function does under that model. It
does **not** prove the function is the registered pre-op callback and must not
be used to claim either stripping or an identity transform. Recovering the
actual registration entries requires a same-epoch callback registration capture
or another genuine caller.
