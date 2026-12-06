# DriverEntry Producer and Loop — Full-State Replay

States captured by instrumented VMPLift at the first producer/loop entry.
Each legacy row uses complete context/GPR state but a zero-initialized stack.
Optional captured-stack replay is now supported; handler 230 demonstrates that
stack bytes can change path selection. See `DRIVERENTRY_HANDLER230_STACK_PATHS.md`.
Current full-stack producer/loop lifts are in `DRIVERENTRY_PRODUCER_STACK_FORMULA.md`
and `DRIVERENTRY_LOOP_STACK_FORMULA.md`; the loop control/next SMT matches legacy.

## Baseline validation

- Producer wrote `r12+0x1B0 = 0xFA2D175FA22EB841` and selected `0x1403C595C`.
- Loop handler selected `0x1403C595C`.
- Handler 230 wrote `+0x198 = 0xD7A2BD917B619159` and selected `0x14040FECD`.
All three exactly match the original VMPLift trace.

The loop handler now has exact full-state `control_after` and next-target bitvector expressions. Ten completed Unicorn comparisons match; eight low or threshold-equal mutations fault before final dispatch and are not exits. See `DRIVERENTRY_LOOP_FORMULA.md`.

The producer is semantically lifted on its captured path: `+0x1B0 = input0 + 0x29622B1EBC25E053` and `next = input0 + 0x2F3513C05A33816E` modulo 2^64. Both formulas match Unicorn on all eight tested inputs. Consequently `+0x1B0 = next + 0xFA2D175E61F25EE5`; changing loop control while preserving the same successor is impossible on this path. See `DRIVERENTRY_PRODUCER_FORMULA.md`.

Handler 230 is semantically lifted on the captured path: `+0x198 = input0 + 0x8B0035CBF584168C` and `next = input0 + 0xB35D783BBA638400` modulo 2^64, where `input0` is initial context qword `+0x00`. Both formulas match Unicorn on all eight tested inputs. See `DRIVERENTRY_HANDLER230_FORMULA.md`.

## Handler 230 input mutations

Handler `0x141B3533F` writes `+0x198` at `0x141B36B2B` and ends at
`0x141B36D6F: jmp rax`. Each row replaces one direct context input with zero.

| Input slot | Produced +0x198 | Next/status |
|---:|---:|---:|
| `+0x0` | `0x8B0035CBF584168C` | `0xB35D783BBA638400` |
| `+0x8` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0x50` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0x88` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0x90` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0xC0` | `0xA25E9ABDACB3E7BA` | FAULT at `0x141B35AA5`: Invalid memory read (UC_ERR_READ_UNMAPPED) |
| `+0xF0` | `0xA25E9ABDACB3E7BA` | FAULT at `0x141B354A8`: Invalid memory read (UC_ERR_READ_UNMAPPED) |
| `+0x100` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0x120` | `0xA25E9ABDACB3E7BA` | FAULT at `0x141B35873`: Invalid memory write (UC_ERR_WRITE_UNMAPPED) |
| `+0x128` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0x150` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0x158` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0x170` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0x198` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0x1A8` | `0xD7A2BD917B619159` | `0x14040FECD` |
| `+0x1B0` | `0xA25E9ABDACB3E7BA` | FAULT at `0x141B354A8`: Invalid memory read (UC_ERR_READ_UNMAPPED) |

Only the rolling-key input `+0x00` changes both output and dispatch without
faulting. Several other inputs are required as valid pointers/state.

## Producer one-slot mutations

| Input slot | Replacement | Produced +0x1B0 | Next/status |
|---:|---:|---:|---:|
| `+0x0` | `0x0` | `0x29622B1EBC25E053` | `0x2F3513C05A33816E` |
| `+0x0` | `0x1` | `0x29622B1EBC25E054` | `0x2F3513C05A33816F` |
| `+0x158` | `0x0` | `0xFA2D175FA22EB841` | `0x1403C595C` |
| `+0x158` | `0x1` | `0x33B72C580F655F67` | FAULT at `0x141644BB9`: Invalid memory read (UC_ERR_READ_UNMAPPED) |
| `+0x198` | `0x0` | `0xFA2D175FA22EB841` | `0x1403B7536` |
| `+0x198` | `0x1` | `0xFA2D175FA22EB841` | `0x1403B7536` |

## Loop-control mutations

| r12+0x1B0 | Next/status |
|---:|---:|
| `0x0` | FAULT at `0x140BFC3A5`: Invalid memory write (UC_ERR_WRITE_UNMAPPED) |
| `0x1` | FAULT at `0x140BFC3A5`: Invalid memory write (UC_ERR_WRITE_UNMAPPED) |
| `0x2` | FAULT at `0x140BFC3A5`: Invalid memory write (UC_ERR_WRITE_UNMAPPED) |
| `0x3` | FAULT at `0x140BFC3A5`: Invalid memory write (UC_ERR_WRITE_UNMAPPED) |
| `0xFF` | FAULT at `0x140BFC3A5`: Invalid memory write (UC_ERR_WRITE_UNMAPPED) |
| `0x100` | FAULT at `0x140BFC3A5`: Invalid memory write (UC_ERR_WRITE_UNMAPPED) |
| `0x10000` | FAULT at `0x140BFC3A5`: Invalid memory write (UC_ERR_WRITE_UNMAPPED) |
| `0x100000000` | FAULT at `0x140BFC3A5`: Invalid memory write (UC_ERR_WRITE_UNMAPPED) |
| `0x7FFFFFFFFFFFFFFF` | `0x14043E38E` |
| `0x8000000000000000` | `0x140492618` |
| `0xFFFFFFFFFFFFFFFF` | `0x1403C595C` |
| `0xFA2D175FA22EB841` | `0x1403C595C` |

These are differential probes around the captured synthetic state, not a
claim that the replacement values occur in a live driver.

Reproduce: `python extract/replay_driverentry_states.py`.
