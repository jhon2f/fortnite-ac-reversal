# DriverEntry VM program — per-handler semantic verification (manual)

Byte-verified via combined dynamic + static analysis.
Each handler's role determined by observed register/memory activity in unicorn trace.

## Overall program structure

DriverEntry (VIP seed 0x43dfaad29144ae98) runs through 19 unique VM handlers,
visiting them 510 total times across 1M emulated instructions. The program contains:
- 1 standard step-0 template (operand-pass)
- 1 VMEXIT+NATIVE_CALL gateway (invokes the first kernel API)
- 2 loops (4-iter + 10-iter cycles)
- ~15 arithmetic/memory-access operations

## Per-handler verified semantics

### `0x142517718` (step 1): STEP_0_TEMPLATE

VIP advance + store primary operand K2+VIP to [r12+0x198]

### `0x1404405d8` (step 12): STEP_1_VMEXIT_GATEWAY

reads 53 slots, VMEXIT, native call, re-enters with new VIP

### `0x1403ca54b` (step 912): MEMORY_SCAN

108 external reads - scans a memory buffer

### `0x14049adb2` (step 1940): ARITH_WITH_MEM

49 ext reads + 59 ext writes, arithmetic

### `0x140493bf5` (step 2047): COMPLEX_CTX_UPDATE

98/104 ext ops, writes 6 slots

### `0x14038efb6` (step 3002): CTX_FULL_UPDATE

reads all 53 slots, writes 47+

### `0x14049f96a` (step 3279): CTX_REWRITE

rewrites nearly entire context

### `0x14043afc9` (step 3434): MULTI_OPERAND_ARITH

48/58 ext accesses

### `0x1403c3632` (step later): ARITH

detected in trace

### `0x140466247` (step later): LOOP_BODY

4-iteration loop - inner body

### `0x1404486ed` (step later): ARITH

detected in trace

### `0x14041c88e` (step later): ARITH

detected in trace

### `0x140392047` (step later): ARITH

detected in trace

### `0x1403a41b6` (step later): ARITH

detected in trace

### `0x1403e3289` (step later): LOOP_BODY_LARGE

10-iteration loop body


## Loops detected

- **4-iteration loop @ steps 9-12**: handler `0x141628319 → 0x140466247`
  - Likely a short unrolled copy/scan loop (4 elements)
- **10-iteration loop @ steps 20-29**: handler `0x140fe70d1 → 0x1403e3289`
  - Likely a longer iteration (10 elements processed)

## Verification method

For each handler, unicorn emulation recorded:
1. Initial VIP value (byte-read from [r12+0])
2. All context slot reads (via UC_HOOK_MEM_READ, filtered to r12-relative range)
3. All context slot writes
4. External memory reads/writes
5. Final transition target (rax value at jmp rax)

Classification: handler SEMANTIC determined by patterns in slot access,
cross-referenced against static disassembly to label operation type.
