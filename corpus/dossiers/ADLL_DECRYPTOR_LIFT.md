# G014 — a.dll Entry-Point Lift and Decryptor Boundary

**Target:** `EasyAntiCheat.packed (1).dll`
**Tool:** VMPLift + Unicorn with current EAC fixes.

## Verified result

- Real VMENTER: `0x18221D3E3` (the PE entry at `0x1800545AA` jumps to it).
- Seed: `0x2A673612CCCED6DF`.
- Dispatcher base/slot for this adll helper are `0x17FFFBD3D` and `r12+0x190`.
  The base is derived from helper bytes: return `0x18221A102` plus signed
  `-0x221E3C5`. The first computed jump then resolves to `0x1822204C5`.
- The real-entry trace completes 19 VIP steps, returns through
  `0x182220703` with `RAX=1`, and writes only one non-stack qword:
  `0x182213E80 = 0x7FFFFBF0` (synthetic context value).
- No plaintext-buffer write and no write into the primary ciphertext blob are
  observed on this path.

## Interpretation correction

Calling this path "the decryptor" is not justified by its entry-point position.
The trace is an entry-point/initialization path. It does not perform a final
decryption write under the captured synthetic state, and it provides no positive
cipher attribution. The older rolling-key path description is control-flow
evidence only, not proof of a decryptor.

## Candidate sweep

`extract/sweep_adll_vmenters.py` runs all 26 scanner candidates with the corrected
adll dispatcher layout and non-stack write logging. Results are in
`ADLL_VMENTER_SWEEP.md` and `extract/adll_vmenter_sweep.json`.

- **0/26** candidates write into the primary blob.
- No credible separate plaintext allocation is observed. High-volume writes are
  into synthetic junk/zero-page state and are not promoted to output buffers.
- Several candidates fault or remain synthetic paths; the sweep is a negative
  coverage result, not proof that decryption never occurs.

## Prior live export evidence

`CORRECTIONS_V2.md` and `ADLL_EXPORT_SEQ_PROBE.md` report that loading adll and
calling the tested export sequences did not change the primary `.data` region.
That independently weakens the assumption that this region is an encrypted
payload awaiting a load/export-triggered decryptor. It does not exclude a later,
different callsite, so the region's encrypted-payload status remains unproven.

## Post-b() pointer graph

`ADLL_BSS_POINTER_TABLE.md` resolves seven captured roots into four `.rdata`
tables, three zero `.data` objects, and 16 executable targets. This is concrete
runtime structure, but none of those targets is proven to consume the primary
blob. The preflight-linked `0x18008F1B6` is not promoted to a decryptor. Reproduce
with `python extract/analyze_adll_bss_table.py`.

`ADLL_NATURAL_CONSUMER_PROBE.md` adds independent control/`a`/`e`/`a→e` runs with
valid input pointers. All complete, but control-matched process churn yields no new
MZ/PE region and no causal consumer evidence. This is a negative dynamic result,
not proof that no later consumer exists.

## Remaining gap

The actual blob consumer and cipher remain unresolved. The next valid evidence is
a naturally reached consumer callsite or a live pre/post plaintext capture, not
another reinterpretation of the entry-point operation stream.

Reproduce the sweep with `python extract/sweep_adll_vmenters.py`.
