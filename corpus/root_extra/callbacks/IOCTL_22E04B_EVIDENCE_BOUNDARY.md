# IOCTL `0x22E04B` — protected dispatch evidence only

Driver SHA-256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`.

## Verdict

`0x1400576E6` is a protected next-dispatch microhandler, not a native IOCTL
function and not a VMENTER. The body has no PDATA parent. Its arithmetic is
fully recoverable; `SESSION_AUTH`, signer/challenge validation, and
per-`EPROCESS` authorization are not recovered from it.

## Verified arithmetic

```bash
python extract/audit_ioctl_22e04b.py
```

Result: **24/24 PASS**, including eight independent Unicorn arithmetic cases.

Let `old_vip = *r12` and `base = *(r12+0xC0)`. The 12-instruction body computes:

```text
new_vip     = old_vip + 0x864A24965B9EFB16        (mod 2^64)
*(r12)      = new_vip
*(r12+198)  = old_vip + 0x58217A2608B1D9B4        (mod 2^64)
next        = new_vip + base + 0x7D138C06E585A82F (mod 2^64)
jmp next
```

The initial `xor eax,[rax]` is scratch and is overwritten by the old-VIP load.
A readable scratch address is supplied in the probe; it does not affect the
formula. No request, auth blob, process object, or session state is modeled.

## Boundary

This audit deliberately does not start a fresh VMENTER at the protected label,
which would violate the existing entry-alignment quarantine. It proves only the
microhandler's dispatch arithmetic. The earlier high-confidence `SESSION_AUTH`
label and detailed signer/public-key/session-context description are
**unverified**, not byte-proven. Recovering those semantics requires the real
delegated-entry state or same-epoch dispatcher/request capture.
