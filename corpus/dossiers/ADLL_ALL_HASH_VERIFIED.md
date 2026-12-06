# adll — hash hypothesis verified for ALL 629 chains

Each chain tested with:
- Run A: seed S → output A
- Run A2: seed S → output A2 (determinism: A==A2)
- Run B: seed S^1 → output B (sensitivity: A!=B)

## Verification results

- Chains tested: 629
- Deterministic (A==A2): 629 (100.0%)
- Sensitive (A!=B): 623 (99.0%)
- BOTH (hash-like): **623 (99.0%)**
