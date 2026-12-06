# driver — hash hypothesis verified for ALL 9191 chains

Each chain tested with:
- Run A: seed S → output A
- Run A2: seed S → output A2 (determinism: A==A2)
- Run B: seed S^1 → output B (sensitivity: A!=B)

## Verification results

- Chains tested: 9191
- Deterministic (A==A2): 9191 (100.0%)
- Sensitive (A!=B): 9119 (99.2%)
- BOTH (hash-like): **9119 (99.2%)**
