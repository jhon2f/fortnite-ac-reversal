# adll targeted `b(2)` and runtime-primary-pointer results

Pinned adll SHA-256: `28B0756D2BE21386AE826511DEAFEC906976CF7E10DB6E34856AD3B863ECD6E7`.

## Targeted live export test

`python tools/probe_adll_b2_targeted.py` loads adll and calls export `b` with a
valid 64 KiB buffer whose first DWORD is `2`.

- Return: `0x2`.
- Primary RVA `0x103000`, length 22,272,811 bytes.
- Before/after SHA-256: `0C869C053F02B0E28644A800726113E93FE87C4F125D048DACB36215ADD8F1BE`.
- Changed primary bytes: **0**.
- No game process access and no whole-process churn measurement.

This is a targeted write test for the specific nonzero path identified by the
synthetic argument matrix. It does not prove that other inputs or asynchronous
consumers do not exist.

## Same-epoch pointer audit

`python extract/audit_adll_runtime_primary_pointers.py` scans the loaded image
and post-b() BSS for aligned pointers into the runtime primary range.

- `traces/adll_loaded_v2.image.bin`: **0** aligned primary pointers.
- `tools/dumps/adll_bss_after_b.bin`: **0** aligned primary pointers.

Machine evidence: `extract/adll_runtime_primary_pointers.json` (2/2) and
`extract/adll_b2_targeted.json` (unchanged primary hash).

## Boundary

The direct-reference, aligned-runtime-pointer, and targeted `b(2)` paths produce
no positive consumer evidence. The blob's purpose remains unresolved; these
results do not prove it is unused or that no computed/asynchronous consumer
exists. No old whole-process churn probe was rerun.
