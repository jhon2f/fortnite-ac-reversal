# adll primary-region evidence boundary

**Pinned adll SHA-256:** `28B0756D2BE21386AE826511DEAFEC906976CF7E10DB6E34856AD3B863ECD6E7`

## Exact result

The primary `.data` region at RVA `0x103000`, length 22,272,811 bytes, has:

- SHA-256 `0C869C053F02B0E28644A800726113E93FE87C4F125D048DACB36215ADD8F1BE`.
- Entropy `7.999993170` bits/byte on the pinned on-disk bytes.
- **Zero different bytes** between that on-disk region and the fully mapped
  `traces/adll_loaded_v2.image.bin` capture.

Reproduce:

```powershell
cd C:\Users\user\Downloads\eac
python extract/audit_adll_payload_boundary.py
```

Machine output: `extract/adll_payload_boundary.json`.

## What this proves

- This captured load path did not transform the primary region.
- The region is high-entropy stored content of unknown purpose.
- The result is consistent with encrypted, compressed, random-looking, or
  precomputed data; entropy alone cannot distinguish those cases.

## What remains open

The comparison does not prove plaintext, absence of encryption, absence of a later
consumer, or absence of out-of-place plaintext. It only rejects a transformation of
this region in the captured load path. `ADLL_DECRYPTOR_LIFT.md` and
`ADLL_BSS_POINTER_TABLE.md` retain the unresolved consumer and replay candidates.

The older statements that the region is definitively "plaintext on disk" or that
the encrypted-payload theory is disproven are therefore overclaims. Replace them
with **not transformed in this capture; nature unresolved**.
