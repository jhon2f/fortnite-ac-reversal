# EAC — reachability from known entry points (all binaries)

## driver (5602 fns)
- `0x14027c438` (CRT prologue) → reaches **1 fns** via direct-call edges
- `0x14017d881` (Secondary pre-DriverEntry (contains tail jmp to real DriverEntry)) — NOT in function map
- `0x14046e812` (Real DriverEntry (VMP-virtualized)) — NOT in function map
- `0x140004ef0` (TLV telemetry serializer msg 0x176) — NOT in function map

## bdll (2894 fns)
- `0x18000a9ee` (DllMain stub) — NOT in function map
- `0x18023f0b3` (xxHash64 main) → reaches **1 fns** via direct-call edges
- `0x180291f30` (MSVC CRT memcpy) → reaches **1 fns** via direct-call edges

## adll (689 fns)
- `0x18009bcae` (manual-map fn (OpenEventW + MapViewOfFile)) — NOT in function map
- `0x18008f1b6` (pre-flight orchestrator (30KB)) → reaches **37 fns** via direct-call edges
- `0x1800545aa` (PE EP = VM dispatcher) — NOT in function map
- `0x1800473a0` (CreateThread call site) — NOT in function map

## svc (5236 fns)
