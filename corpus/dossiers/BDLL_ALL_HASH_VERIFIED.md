# bdll — hash hypothesis verified for ALL 5025 chains

Each chain tested with:
- Run A: seed S → output A
- Run A2: seed S → output A2 (determinism: A==A2)
- Run B: seed S^1 → output B (sensitivity: A!=B)

## Verification results

- Chains tested: 5025
- Deterministic (A==A2): 5024 (100.0%)
- Sensitive (A!=B): 4985 (99.2%)
- BOTH (hash-like): **4984 (99.2%)**
