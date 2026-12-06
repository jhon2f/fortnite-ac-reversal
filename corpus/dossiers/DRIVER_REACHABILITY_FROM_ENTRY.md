# Driver — reachability from DriverEntry / CRT

- DriverEntry `0x14046e812` reaches **1 functions** via direct-call edges
- CRT prologue `0x14027c438` reaches **1 functions**

Driver total fns: 5,602. So **5601** fns are NOT reachable from CRT via direct calls (they're reached only via VMP indirect dispatch — classic VMP CFG flattening).

## Depth distribution from DriverEntry

- Level 0: 1 fns
