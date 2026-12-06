# svc.exe - Stage 93: Named-event carve (3 shared-section sync events)

Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)

CreateEventW IAT thunk (expected 0x4cbf40 per Stage 58): `0x004cbf40` (match)

## 1. Name strings

| VA | string | EAC/EasyAntiCheat prefix? |
|---|---|---|
| `0x004bde7a` | `Global\EasyAntiCheat_EOSEventModule` | YES |
| `0x004bd362` | `Global\EasyAntiCheat_EOSEventDriver` | YES |
| `0x004bde36` | `Global\EasyAntiCheat_EOSEventGame` | YES |

## 2. CreateEventW call sites (lpName + slot store)

| call VA | lpName imm | string | enclosing fn | post-call store |
|---|---|---|---|---|
| `0x00413d25` | ? | `<unresolved>` | `0x00413d10` | `?` |
| `0x00424394` | ? | `<unresolved>` | `0x00424350` | `[esi+0xc]` |
| `0x00424490` | `0x004bde7a` | `Global\EasyAntiCheat_EOSEventModule` | `0x004243c0` | `[esi+0x10]` |
| `0x004244a7` | `0x004bd362` | `Global\EasyAntiCheat_EOSEventDriver` | `0x004243c0` | `[esi+0x14]` |
| `0x004244be` | `0x004bde36` | `Global\EasyAntiCheat_EOSEventGame` | `0x004243c0` | `[esi+0x18]` |

## 3. IAT slots

| API | IAT slot | caller count |
|---|---|---|
| `CreateEventW` | `0x004cbf40` | 5 |
| `CreateEventA` | _not imported_ | - |
| `OpenEventW` | _not imported_ | - |
| `OpenEventA` | _not imported_ | - |
| `SetEvent` | `0x004cc110` | 3 |
| `ResetEvent` | `0x004cc100` | 1 |
| `CloseHandle` | `0x004cbf30` | 41 |
| `WaitForSingleObject` | `0x004cc168` | 5 |
| `WaitForMultipleObjects` | `0x004cc164` | 4 |

## 4. Per-event producer/consumer map

### `Global\EasyAntiCheat_EOSEventModule` (lpName @ `0x004bde7a`)

- slot: `[esi+0x10]`
- creator (CreateEventW) VA: `0x00424490` (fn `0x004243c0`)
- SetEvent sites: _none_
- ResetEvent sites: _none_
- CloseHandle sites: _none_
- WaitForSingleObject sites: _none_
- **Role**: module-side cross-process sync (bdll module loaded in adll - signaled by adll, waited on by svc)

### `Global\EasyAntiCheat_EOSEventDriver` (lpName @ `0x004bd362`)

- slot: `[esi+0x14]`
- creator (CreateEventW) VA: `0x004244a7` (fn `0x004243c0`)
- SetEvent sites: `0x00424eff`
- ResetEvent sites: _none_
- CloseHandle sites: _none_
- WaitForSingleObject sites: _none_
- **Role**: ready-signal (producer SetEvent at Stage 78 `0x00424eff`; consumed by adll preflight / driver via OpenEventW-by-name)

### `Global\EasyAntiCheat_EOSEventGame` (lpName @ `0x004bde36`)

- slot: `[esi+0x18]`
- creator (CreateEventW) VA: `0x004244be` (fn `0x004243c0`)
- SetEvent sites: _none_
- ResetEvent sites: _none_
- CloseHandle sites: _none_
- WaitForSingleObject sites: _none_
- **Role**: game-side cross-process sync (game-process attach signal - signaled by adll on game entry, waited on by svc)

## 5. Stage 78 cross-reference

SetEvent at `0x00424eff` (Stage 78's shared-section-ready signal) binds to slot `[esi+0x14]` -> event name string `0x004bd362` (`Global\EasyAntiCheat_EOSEventDriver`).

## 6. All SetEvent sites (raw)

| call VA | fn | handle push | bound slot | bound name |
|---|---|---|---|---|
| `0x00413d55` | `0x00413d50` | `ebp` | - | `-` |
| `0x0042450b` | `0x00424507` | `ebp` | - | `-` |
| `0x00424eff` | `0x004246f0` | `dword ptr [edx + 0x14]` | 0x14 | `Global\EasyAntiCheat_EOSEventDriver` |

## 7. All ResetEvent sites (raw)

| call VA | fn | handle push | bound slot | bound name |
|---|---|---|---|---|
| `0x00413d65` | `0x00413d60` | `ebp` | - | `-` |

## 8. OpenEventW call sites

_No OpenEventW call sites found in svc - these events are produced (CreateEventW) by svc and consumed (OpenEventW) by the peer (adll preflight in Fortnite client or the kernel driver proxy via NT handle dup). Consumer side lives in a different binary._

## Reproducibility

```bash
python svc_named_events_carve.py
```
