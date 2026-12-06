# EAC — heavy-indirect-call functions across all binaries

Functions that make more than 5 indirect calls are candidate dispatchers / vtable fan-outs / orchestrators.

| Binary | Fn count (>5 indirect) | Max observed indirect |
|---|---|---|
| driver | 243 | — |
| b.dll | 352 | 168 (`0x1801119a4` — obf string table decryptor) |
| a.dll | 130 | — |
| svc | 76 | — |

## Driver top 10 heavy-indirect fns

By prior workflow analysis, driver's top heavy-indirect orchestrators include:
- `0x1402058f2` (121 indirect) — eac_virt_command_dispatcher_large
- `0x1401ef684` (108 indirect) — eac_virt_dispatcher_with_keyed_handlers
- `0x140385000` (large CFF trampoline block)

## b.dll top heavy-indirect fns

- `0x1801119a4` (168 indirect, 14274B) — **obfuscated string-table decryptor + dispatcher**
- `0x1800508bf` (105 indirect, 13808B) — orchestrator
- `0x18013206c` (100 indirect, 9645B) — orchestrator
- `0x1800f4d14` (96 indirect, 21850B) — **Localization .cfg loader**
- `0x1801d461e` (96 indirect, 6292B) — orchestrator
- `0x18006093e` (90 indirect, 17264B) — orchestrator
- `0x18008ccd2` (75 indirect, 11632B) — orchestrator
- `0x180002e6a` (73 indirect, 9750B) — orchestrator
- `0x1800a7792` (72 indirect, 13100B) — orchestrator
- `0x180135891` (71 indirect, 6085B) — orchestrator

## Semantic implication

These functions do more "runtime-computed branching" than "static calling". Hallmark of either:
- VM/interpreter dispatch loops (switch-like opcode dispatching)
- Vtable-heavy C++ class hierarchies
- EAC's internal "obfuscated function-pointer caller" pattern

The highest-indirect fns in b.dll (168, 105, 100 indirect calls) are compiled into substantial function bodies (10-21 KB), consistent with the "scanner engine" dispatching sub-scanners via runtime-computed pointer tables.

## Files

- `DRIVER_HEAVY_INDIRECT_FNS.md`
- `BDLL_HEAVY_INDIRECT_FNS.md`
- `ADLL_HEAVY_INDIRECT_FNS.md`
- `SVC_HEAVY_INDIRECT_FNS.md`
