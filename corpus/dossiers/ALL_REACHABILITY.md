# EAC — reachability from known anchors (all binaries)

For each known semantic anchor, BFS direct-call-out edges within its binary. Shows how much of the binary is reachable via normal call-graph (vs. unreachable → only reached via VMP indirect dispatch).

---

## driver

- Total fns: 5602
- Union reachable from anchors: **7**
- Unreachable via static call graph: **5595** (99.9%)

### Per-anchor:

- `0x14027c438`: 1 fns
- `0x14000bb97`: 3 fns
- `0x1401737ce`: 1 fns
- `0x140243410`: 1 fns
- `0x14001c5fc`: 1 fns

## bdll

- Total fns: 2894
- Union reachable from anchors: **5**
- Unreachable via static call graph: **2889** (99.8%)

### Per-anchor:

- `0x18023f0b3`: 1 fns
- `0x18023f2e0`: 2 fns
- `0x180291f30`: 1 fns
- `0x1800d4ba4`: 1 fns
- `0x18000d322`: 1 fns

## svc

- Total fns: 5236
- Union reachable from anchors: **0**
- Unreachable via static call graph: **5236** (100.0%)

### Per-anchor:


