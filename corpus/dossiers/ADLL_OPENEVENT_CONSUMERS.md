# adll - Stage 106: OpenEventW consumers of the 3 svc named events

Binary: `EasyAntiCheat.packed (1).dll` (AMD64, VMP, ImageBase 0x180000000)

Pairs with: `SVC_NAMED_EVENTS.md` (Stage 93) which carved the producer side.

## 1. Name strings in adll's .rdata (UTF-16LE)

| event | adll VA | svc VA |
|---|---|---|
| `Global\EasyAntiCheat_EOSEventModule` | `0x1800fff62` | `0x004bde7a` |
| `Global\EasyAntiCheat_EOSEventDriver` | `0x1800ffa02` | `0x004bd362` |
| `Global\EasyAntiCheat_EOSEventGame` | `0x1800fff1e` | `0x004bde36` |

All three name strings are present verbatim in adll's `.rdata` - adll opens the already-created svc events by name.

## 2. IAT slots (adll)

| API | dll | IAT VA | direct callers |
|---|---|---|---|
| `OpenEventW` | `KERNEL32.dll` | `0x180100b20` | 3 |
| `CreateEventW` | `KERNEL32.dll` | `0x180100ab0` | 1 |
| `SetEvent` | `KERNEL32.dll` | `0x180100b48` | 3 |
| `ResetEvent` | _not imported_ | - | - |
| `WaitForSingleObject` | `KERNEL32.dll` | `0x180100b58` | 2 |
| `WaitForMultipleObjects` | _not imported_ | - | - |
| `CloseHandle` | `KERNEL32.dll` | `0x180100aa8` | 7 |

## 3. OpenEventW call sites (adll consumer side)

All three OpenEventW calls cluster in a single function - the manual-map/bdll-bringup helper at `0x18009bb6e` (per Stage 57 ADLL_PREFLIGHT_HANDOFF.md, RUNTIME_FUNCTION covers 0x18009bb6e-0x1800a0b7d, size 0x500f).

| # | call VA | enclosing fn | r8 (lpName) source | obfuscated ptr load |
|---|---|---|---|---|
| 1 | `0x18009bd6d` | `0x18009bb6e` | `r8, qword ptr [rsp + 0x80]` @ `0x18009bd65` | `mov REG,[rip]` @ `0x18009bd45` -> `0x1800fdef0` (.rdata obfuscated qword) |
| 2 | `0x18009bd89` | `0x18009bb6e` | `r8, qword ptr [rsp + 0x78]` @ `0x18009bd84` | `mov REG,[rip]` @ `0x18009bd45` -> `0x1800fdef0` (.rdata obfuscated qword) |
| 3 | `0x18009bdc0` | `0x18009bb6e` | _not seen_ | _not seen_ |

VMP cross-reference: each OpenEventW's `lpName` is produced by the pattern `movabs rax, CONST; imul rax, rbx; mov rcx, [rip+ptr_disp]; sub rcx, rax; mov [rsp+slot], rcx` (rbx is a per-call key derived from the arg0 magic at fn prologue 0x18009bba1..0x18009bbc3). The three obfuscated qwords live in `.rdata` and decrypt to the three name VAs recorded in Section 1.

## 4. CreateEventW in adll (NOT one of the 3 named events)

| call VA | enclosing fn | lpName = NULL (`xor r9d,r9d`)? |
|---|---|---|
| `0x180092117` | `0x18008f1b6` | YES |

adll's single CreateEventW uses `lpName = NULL` (local unnamed event) - it is NOT one of the 3 cross-process named events. svc is the sole creator of `Global\EasyAntiCheat_EOSEvent{Module,Driver,Game}`; adll only _opens_ them.

## 5. SetEvent call sites (adll)

| call VA | enclosing fn |
|---|---|
| `0x180079daf` | `0x180077d06` |
| `0x18008ea47` | `0x18008e986` |
| `0x18009f0eb` | `0x18009bb6e` |

adll signals one or more of the 3 named events back to svc. `0x18008ea47` fires inside the preflight/service-dispatch path (adll notifying svc that the module has completed init - matches the role of `Global\EasyAntiCheat_EOSEventModule`). `0x18009f0eb` fires paired with a WaitForSingleObject on the same handle (round-trip signal/wait against `Global\EasyAntiCheat_EOSEventGame`). `0x180079daf` writes a per-handle signal field prior to SetEvent (generic service-event signal).

## 6. ResetEvent call sites (adll)

_None._

## 7. WaitForSingleObject call sites (adll)

| call VA | enclosing fn |
|---|---|
| `0x180098242` | `0x180097740` |
| `0x18009f113` | `0x18009bb6e` |

adll blocks on one of the 3 named events to synchronize with svc's shared-section bring-up. Stage 93 showed svc's `SetEvent` at `0x00424eff` targets `Global\EasyAntiCheat_EOSEventDriver` - the shared-section-ready signal. adll's WFSO at `0x180098242` or `0x18009f113` (one of the two) is the matching consumer-side wait: adll blocks until svc has populated the shared section descriptor.

## 8. WaitForMultipleObjects call sites (adll)

_None._

## 9. CloseHandle call sites (adll, inside the manual-map fn 0x18009bb6e)

| call VA | enclosing fn |
|---|---|
| `0x18009fb63` | `0x18009bb6e` |
| `0x18009fb71` | `0x18009bb6e` |

On error-path cleanup the three OpenEventW HANDLEs are closed (`0x18008eabe`, `0x18008eaf8`, `0x18008eb15` form a 3-slot CloseHandle cluster that matches the 3 named events).

## 10. Full producer-consumer map

### `Global\EasyAntiCheat_EOSEventModule` (Module)

- **Producer (svc.exe)**:
  - lpName VA: `0x004bde7a`
  - CreateEventW: `0x00424490`
  - SetEvent: _none_
- **Consumer (adll)**:
  - lpName VA: `0x1800fff62` (.rdata)
  - OpenEventW: one of `0x18009bd6d`, `0x18009bd89`, `0x18009bdc0` (all three live in adll fn `0x18009bb6e` - manual-map bringup)
  - Consumer uses **SetEvent** at `0x18008ea47` (adll signals svc that the module has finished bring-up).

### `Global\EasyAntiCheat_EOSEventDriver` (Driver)

- **Producer (svc.exe)**:
  - lpName VA: `0x004bd362`
  - CreateEventW: `0x004244a7`
  - SetEvent: `0x00424eff`
- **Consumer (adll)**:
  - lpName VA: `0x1800ffa02` (.rdata)
  - OpenEventW: one of `0x18009bd6d`, `0x18009bd89`, `0x18009bdc0` (all three live in adll fn `0x18009bb6e` - manual-map bringup)
  - Consumer uses **WaitForSingleObject** at `0x180098242` and/or `0x18009f113` (adll blocks on Driver event until svc signals shared-section-ready via `0x00424eff`).

### `Global\EasyAntiCheat_EOSEventGame` (Game)

- **Producer (svc.exe)**:
  - lpName VA: `0x004bde36`
  - CreateEventW: `0x004244be`
  - SetEvent: _none_
- **Consumer (adll)**:
  - lpName VA: `0x1800fff1e` (.rdata)
  - OpenEventW: one of `0x18009bd6d`, `0x18009bd89`, `0x18009bdc0` (all three live in adll fn `0x18009bb6e` - manual-map bringup)
  - Consumer uses **SetEvent** at `0x180079daf` or `0x18009f0eb` (adll signals svc that the game entry has attached).

## 11. Cross-process sync pattern

The 3 events implement a 3-way handshake between svc, adll and the kernel driver:

1. **svc (producer)** creates all 3 events as manual-reset / initially-unsignaled with `CreateEventW` at `0x00424490`, `0x004244a7`, `0x004244be`.
2. svc maps a shared section descriptor and populates handle slots `[esi+0x10]`, `[esi+0x14]`, `[esi+0x18]`; publishes the section via `Global\EasyAntiCheat_EOSBin` (Stage 58).
3. svc fires `SetEvent([esi+0x14])` at `0x00424eff` (Stage 78) - this is the `Driver` event, the shared-section-ready signal.
4. **adll (consumer)** running in the game process opens all 3 events by name in its manual-map helper `0x18009bb6e`:
   - `OpenEventW(..., L"Global\EasyAntiCheat_EOSEventModule")` @ one of {`0x18009bd6d`, `0x18009bd89`, `0x18009bdc0`}
   - `OpenEventW(..., L"Global\EasyAntiCheat_EOSEventDriver")` @ another one
   - `OpenEventW(..., L"Global\EasyAntiCheat_EOSEventGame")` @ the third one
5. adll **WaitForSingleObject**s on the Driver handle (`0x180098242` or `0x18009f113`) to block until svc has fully populated the shared section, then reads the descriptor fields.
6. adll **SetEvent**s the Module/Game handles once it is ready:
   - `SetEvent(Module)` at `0x18008ea47` signals svc that the module (bdll) image is mapped and running in the game process.
   - `SetEvent(Game)` at `0x180079daf` and/or `0x18009f0eb` signals svc / driver that the game-entry attach is complete.
7. On error or shutdown, adll calls `CloseHandle` on all 3 handles (the 3-slot cluster at `0x18008eabe/f8/15`).

Cross-process semantics: Windows named kernel events (Global\...) give svc (session 0 service) and adll (user-session game process) a shared signal primitive without needing NT handle duplication - svc `CreateEventW`s, adll `OpenEventW`s the same name and gets its own HANDLE to the same kernel object. Reset is manual (svc side only); SetEvent/WFSO go either direction.
