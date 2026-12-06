# b.dll - VMP uses DOUBLE-WRITE handler template

## Key discovery

b.dll's handler template is DIFFERENT from the driver's.

- Driver: single K2 that gets added to old_VIP and stored in one slot
- b.dll: TWO keys per handler:
  - K2a: stored DIRECTLY as literal to slot A
  - K2b: added to old_VIP, stored to slot B

This gives b.dll handlers **4 keys per instruction** (K1, K2a, K2b, K3)
vs driver's 3 keys (K1, K2, K3).

## Numbers

- Total b.dll double-write handlers matched: 0
- Unique K3: 0

## Slot A distribution (literal-store slot)


## Slot B distribution (K2b+VIP result slot)


## Base slot (dispatcher base read)

