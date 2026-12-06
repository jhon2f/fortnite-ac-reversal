# EAC .pdata UNWIND_INFO Opcode Histogram

Generated: 2026-11-23 15:43:23

Byte-decoded UNWIND_INFO + UNWIND_CODE streams across every RUNTIME_FUNCTION entry.

## Overview

| binary | total funcs | chained | with handler | unwind opcodes |
|---|---:|---:|---:|---:|
| driver | 5,602 | 34 | 4,163 | 9,811 |
| bdll | 2,894 | 148 | 745 | 14,362 |
| adll | 689 | 42 | 0 | 4,541 |
| eossdk | 80,681 | 32,783 | 6,209 | 223,152 |
| launcher | 12,995 | 4,433 | 1,050 | 41,916 |

## UNWIND_CODE opcode frequency

| opcode | driver | bdll | adll | eossdk | launcher |
|---|---:|---:|---:|---:|---:|
| 0 PUSH_NONVOL | 8,092 | 11,700 | 3,702 | 115,241 | 20,146 |
| 1 ALLOC_LARGE | 369 | 489 | 178 | 8,903 | 652 |
| 2 ALLOC_SMALL | 962 | 1,428 | 403 | 38,153 | 7,635 |
| 3 SET_FPREG | 72 | 33 | 1 | 141 | 217 |
| 4 SAVE_NONVOL | 162 | 488 | 128 | 53,206 | 11,705 |
| 5 SAVE_NONVOL_FAR | 0 | 0 | 0 | 0 | 0 |
| 6 EPILOG | 8 | 8 | 8 | 0 | 10 |
| 7 SPARE_CODE | 0 | 0 | 0 | 0 | 0 |
| 8 SAVE_XMM128 | 146 | 213 | 121 | 7,508 | 1,551 |
| 9 SAVE_XMM128_FAR | 0 | 0 | 0 | 0 | 0 |
| 10 PUSH_MACHFRAME | 0 | 3 | 0 | 0 | 0 |

## PUSH_NONVOL register-save distribution

| register | driver | bdll | adll | eossdk | launcher |
|---|---:|---:|---:|---:|---:|
| RBX | 1,180 | 1,574 | 491 | 18,180 | 3,019 |
| RBP | 901 | 1,146 | 368 | 12,501 | 2,164 |
| RSI | 1,349 | 1,879 | 572 | 19,211 | 2,442 |
| RDI | 1,269 | 1,757 | 562 | 26,565 | 4,475 |
| R12 | 768 | 1,282 | 405 | 7,993 | 1,726 |
| R13 | 676 | 1,125 | 364 | 6,733 | 1,491 |
| R14 | 1,059 | 1,535 | 490 | 13,528 | 2,668 |
| R15 | 883 | 1,402 | 450 | 10,530 | 2,161 |

## Prologue stack-allocation distribution

| size | driver | bdll | adll | eossdk | launcher |
|---|---:|---:|---:|---:|---:|
| 0 | 4,141 | 838 | 55 | 33,031 | 4,546 |
| <=32 | 105 | 135 | 39 | 506 | 169 |
| <=64 | 233 | 347 | 107 | 22,668 | 4,879 |
| <=128 | 562 | 737 | 220 | 12,160 | 2,021 |
| <=256 | 305 | 590 | 148 | 6,537 | 998 |
| <=512 | 168 | 130 | 65 | 3,511 | 197 |
| <=1024 | 45 | 65 | 25 | 1,505 | 102 |
| >1024 | 43 | 52 | 30 | 763 | 83 |

## UNWIND_INFO version + flag distribution

Flags: 0x1=EHANDLER, 0x2=UHANDLER, 0x4=CHAININFO

### driver

version counts: v1=5598, v2=4

flag counts: 0x00=1405, 0x01=4094, 0x03=69, 0x04=34

### bdll

version counts: v1=2890, v2=4

flag counts: 0x00=2001, 0x01=665, 0x03=80, 0x04=148

### adll

version counts: v1=685, v2=4

flag counts: 0x00=647, 0x04=42

### eossdk

version counts: v1=80681

flag counts: 0x00=41689, 0x01=130, 0x02=2, 0x03=6077, 0x04=32783

### launcher

version counts: v1=12990, v2=5

flag counts: 0x00=7512, 0x01=13, 0x02=50, 0x03=987, 0x04=4433

