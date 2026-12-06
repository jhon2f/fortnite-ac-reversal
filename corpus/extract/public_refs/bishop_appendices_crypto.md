# Clean cryptographic function semantics

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

This package closes four large, fully decoded, no-direct-call PDATA ranges without turning static presence into an execution claim.

## Exact results

- `0x14b22c..0x14c2ee` is a 64-round, 64-byte-block MD5 compression transform when its decoder produces internal key `0xe7c9ceb6`. Exact captured bytes match the independent MD5 reference on three digest vectors and 64 deterministic randomized state/block vectors (1-3 blocks). State words are at context offsets `+0x8..+0x14`; `r9d` is a byte count reduced by 64; return is the advanced input pointer.
- `0xbcd22..0xbd23b` and `0xbd526..0xbda66` are two SHA-512 compression ABIs. Both decode the exact 80-qword table at RVA `0x2c4ae0`, use the SHA-512 rotation tuple, byte-swap the first 16 message words, expand the schedule, execute 80 rounds, and feed forward eight 64-bit state words. The exact SHA-512 IV is resident at RVA `0x2c4a00`.
- `0xbf24c..0xbf9a0` has the exact 48-round MD4 body, block/state shape, nonlinear rounds, rotation cycle, and constants for the two recovered low-32 decoder-key classes. It remains a conditional family match because no live caller argument or invocation was captured.

## SHA-512 cross-boot pointer recovery

Both independent boots rotate the encoded qwords at RVAs `0x2f1560` and `0x2f1570`, but base-normalization and the per-ABI subtraction reconstruct the same RVA `0x2c4ae0`. The decoded internal keys are `0xb5e09b7166f3d4d` and `0xc5de007c26b1e0e0`; both produce left rotations `[50,46,23,36,30,25]`, equivalent to the SHA-512 right rotations `[14,18,41,28,34,39]`.

## Evidence boundary

These are exact static/behavioral semantics for the captured image. None of the four entrypoints has a resolved direct caller or a captured live invocation. The MD5 seed is a constructive key preimage used to prove the captured body; it is not claimed as the driver's observed call argument. MD4 remains conditional for the same reason.

## Reproduce

```bash
PYTHONDONTWRITEBYTECODE=1 python3 analysis/clean-crypto-semantics/build_crypto_semantics.py
PYTHONDONTWRITEBYTECODE=1 python3 analysis/clean-crypto-semantics/validate_crypto_semantics.py
```
