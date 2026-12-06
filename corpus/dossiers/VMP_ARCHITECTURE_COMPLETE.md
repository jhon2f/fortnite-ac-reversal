# EAC driver — complete VMP architecture (byte-verified)

> **AUDIT NOTE (2026-12-04):** Any `0x14004DCC3` alt-dispatcher base below is byte-refuted. Sample bytes: alt seed sub @0x14038d3bb = `mov rax, 0xFFC76AA2` (−0x38955E), retaddr 0x14038d321 → base **0x140003DC3** (same as primary). See `CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md`, `audit/dispatcher_base_check.json`, `_AUDIT_REPORT.md`.

This document combines all byte-verified observations into a single
model. Every address and value is bit-exact from `EasyAntiCheat_EOS.sys`.

## Two dispatchers, one VM frame

| Property | Primary | Alt |
|----------|---------|-----|
| Dispatcher VA | `0x14038d063` | `0x14038d2b0` |
| Call sites | **9,191** | **2,865** |
| VMENTER stack reserve | `lea rsp, [rsp-0x1c0]` | same |
| Seed passing | Inline `movabs rax, <seed>; mov [r12], rax` | Derived inside dispatcher subroutine |
| First-handler jmp | Caller-chosen | Caller-chosen |
| r12 set via | `lea r12, [rsp+8]; ret` | same |
| Context-slot 0xc0 | Set by caller | Set by sub `0x14038d3bb` = `0x14004dcc3` (fixed) |
| Vector-result slot | `[r12+0x198]` | `[r12+0x1b0]` (in handlers like 0x1400af79b) |

## The single VM frame layout

Both dispatchers share the same 448-byte VM frame layout, with an
8-byte offset between "rsp-relative during dispatch" and "r12-relative
in handlers" because `lea r12, [rsp+8]` precedes the dispatcher's ret.

**Offset mapping rule**: `[r12+K]` in a handler reads `[rsp+K+8]`
at dispatch time.

### r12-relative view (what handlers see)

| [r12+off] | Content |
|-----------|---------|
| 0x000 | VIP (primary: written by VMENTER caller; alt: set by first handler) |
| 0x008 | caller's rcx |
| 0x010 | caller's xmm2 |
| 0x020 | caller's xmm12 |
| 0x030 | caller's r8 |
| 0x038 | caller's xmm9 |
| 0x048 | caller's r12 (recursive save) |
| 0x050 | caller's r14 |
| 0x058 | caller's xmm3 |
| 0x068 | caller's xmm8 |
| 0x078 | caller's xmm5 |
| 0x088 | caller's rsi |
| 0x098 | caller's xmm15 (dispatcher double-wrote: RFLAGS then xmm15) |
| 0x0b0 | caller's xmm7 (dispatcher double-wrote: saved-RSP then xmm7) |
| 0x0b8 | caller's saved RSP (overwritten by xmm7 in some paths) |
| 0x0c0 | DISPATCHER BASE — alt sub makes it 0x14004dcc3; primary leaves as xmm14-slot value until handler writes |
| 0x0c8 | caller's xmm14 |
| 0x0d8 | caller's xmm6 |
| 0x0e8 | caller's r9 |
| 0x0f0 | caller's rax (post-sub for alt) |
| 0x0f8 | caller's r13 |
| 0x100 | caller's r15 |
| 0x108 | caller's r11 |
| 0x110 | caller's xmm11 |
| 0x120 | caller's rbp |
| 0x128 | caller's r10 |
| 0x130 | caller's xmm4 |
| 0x140 | caller's xmm10 |
| 0x150 | caller's rbx |
| 0x158 | caller's rdi |
| 0x160 | caller's xmm0 |
| 0x170 | caller's rdx |
| 0x178 | caller's xmm1 |
| 0x188 | caller's xmm13 |
| 0x198 | VECTOR RESULT (primary handler template writes here) |
| 0x1b0 | VECTOR RESULT (alt handler template writes here) |

**Key insight**: the VM context = the saved register frame. Every VM
scratch slot the handlers read/write IS a saved CPU register slot.
When the VM eventually unwinds (VMEXIT), the host-visible register
state is restored from this same frame.

## Numbers we have byte-verified

| Fact | Value | Source |
|------|-------|--------|
| Total VMENTER sites | 12,056 | regex scan |
| Primary dispatcher sites | 9,191 | X = 0x14038d063 |
| Alt dispatcher sites | 2,865 | X = 0x14038d2b0 |
| Unique primary seeds | 9,191 (all unique) | movabs rax immediates |
| Unique handlers extracted | 9,064 | pattern scan |
| K1 values (primary) | all unique | all handlers |
| K2 values (primary) | all unique | all handlers |
| K3 unique (opcodes) | 4,877 | identifies VM opcode |
| Reused-K3 groups | 2,766 | 2,707 (97.9%) have identical body-size |
| VM context slots used | 77 fields | enumerated |
| VMEXIT target | 0x14038d3d8 | restore-all routine |
| Alt-dispatcher base | 0x14004dcc3 | fixed via sub 0x14038d3bb |

## What is still unknown

1. The 4,877 K3 opcode semantics — static enumeration done, semantic
   labeling requires emulation.
2. Alt-chain final handlers K-schedules.
3. Formal VM instruction set mapping K3 to opcode name.
