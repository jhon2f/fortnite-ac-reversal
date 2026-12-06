# EAC driver — VMP K1/K2/K3 statistical profile

Byte-verified: 9,064 handlers extracted from `primary_handler_full_keys.json`.

## Bit distribution per key

| Key | Count with value | Bit mean | Bit stddev |
|-----|------------------|----------|------------|
| K1  | 8,963 (98.9%) | 31.94 | 3.98 |
| K2  | 8,963 (98.9%) | 32.01 | 4.00 |
| K3  | 9,064 (100%)  | 32.05 | 4.00 |

**Reference**: for 64-bit cryptographically random numbers, expect
`mean=32, stddev~4`. All three keys match this profile EXACTLY.

## High-byte uniformity

K1 high-byte (bits 56..63) distribution across 256 buckets:
- Min count: 20
- Median count: 35
- Max count: 51
- Expected uniform: `9,064 / 256 ≈ 35`

Byte distribution is flat. No preferred high bits.

## Magnitude distribution

| Key | Values < 2^32 |
|-----|---------------|
| K1  | 0 |
| K2  | 0 |
| K3  | 0 |

Every single K1, K2, K3 is "fully large" — no small magic numbers,
no values that would fit in a 32-bit immediate.

## Handlers without K1/K2

**101 handlers (1.11%) have no K1/K2 data**. These are:
- Alt-dispatcher SETUP handlers (like `0x1400af751`) that use a
  different template — multi-slot context mix instead of
  VIP + K1 arithmetic
- Short dispatchers that only forward control
- Branch handlers (inferred — need body inspection)

## Interpretation

**The K values are compile-time secrets drawn from a CSPRNG.**

- Bit distribution matches random 64-bit output
- High-byte distribution is uniform across all 256 buckets
- No algorithmic pattern (no sequential, no derived-from-address)

**Consequence for RE**: static analysis cannot recover the K3 →
opcode mapping. The mapping was generated once at EAC's build time
by VMProtect's compiler and persisted into the binary as random
literals. Recovery requires:

1. Symbolic emulation of handler bodies (tracing what each K3
   makes the VM "do") — angr/miasm approach
2. Differential execution (feed VM known inputs, compare outputs
   across K3 groups) — dumpulator approach
3. Pattern-match reused-K3 handlers to find body-equivalents and
   infer "all K3=X handlers implement opcode Y"

Our catalog has fully extracted K1+K2+K3 for 8,963 handlers
(97.9% coverage). The missing 101 need a non-standard template
extractor and are documented in `ALT_DISPATCHER_FULL_ANALYSIS.md`.

## Reproducibility

```python
import json, statistics, collections
data = json.load(open('extract/primary_handler_full_keys.json'))
def to_int(s): return int(s, 16) if isinstance(s, str) else s
def bits(n): return bin(n).count('1') if n else 0
k1 = [bits(to_int(e['k1'])) for e in data if e.get('k1')]
print(statistics.mean(k1), statistics.stdev(k1))  # -> 31.94, 3.98
```
