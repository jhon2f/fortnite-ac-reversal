# Kernel Architecture and Execution

The driver is large enough to make “open it in a disassembler and start at `DriverEntry`” a bad strategy.

The captured loaded image is about 42.9 MiB. Roughly 39.45 MiB belongs to one high-entropy executable section behind a protected state machine. The normal native surface—entry, callback veneers, dispatch functions, string and structure helpers, crypto, decompression, and a few large policy bodies—is the scaffolding around that machine.

I mapped the scaffolding first.

## Image layout

The raw file and loaded image have different sizes:

| Form | Size | Identity |
| --- | ---:| --- |
| Raw signed PE | 44,666,520 bytes | SHA-256 `020d5da6…ef74` |
| Captured loaded image | 44,986,368 bytes | epoch-specific full-image hash |
| Stable executable aggregate | 43,859,748 bytes | SHA-256 `99802a5b…d1` |

The executable aggregate is made of three sections:

| Section | RVA | Virtual size | SHA-256 |
| --- | ---: | ---: | --- |
| `.text` | `0x1000` | 2,458,916 | `fab345a8…f9` |
| unnamed executable | `0x35a000` | 31,232 | `576fa921…21` |
| protected executable | `0x362000` | 41,369,600 | `2cbc7606…e4` |

I normalized 6,015 relocations before comparing raw and loaded code. All three executable sections matched across five complete images from two launches.

## Entry

The native entry sequence is short:

1. preserve the two incoming arguments;
2. initialize and validate the security cookie;
3. pass the saved arguments into the protected initializer;
4. transition into the protected state machine.

The cookie helper compares the global against zero and the default cookie constant, fail-fasts on an invalid/default state, stores the complement, and returns. The meaningful initialization work begins after the protected transition.

## Driver object

The live `DRIVER_OBJECT` is conventionally linked. Its loader entry agrees with the linked module list. I found no evidence that this build hid its primary driver object or main image from normal kernel enumeration.

The dispatch table is intentionally narrow:

| Major function | Target |
| --- | --- |
| CREATE | shared EAC create/close dispatcher |
| CLOSE | shared EAC create/close dispatcher |
| DEVICE_CONTROL | protected EAC dispatcher |
| CLEANUP | `nt!IopInvalidDeviceRequest` |
| READ | `nt!IopInvalidDeviceRequest` |
| WRITE | `nt!IopInvalidDeviceRequest` |
| all other majors | `nt!IopInvalidDeviceRequest` |

CREATE and CLOSE do not establish a session object in the recovered trace. They write success and zero information, complete the IRP, and return. The communication surface is DEVICE_CONTROL.

## Registered callback architecture

The stable registration set is:

```text
Ps process notify        1 EAC callback
Ps thread notify         1 EAC callback
Ps load-image notify     1 EAC callback
OB process type          create + duplicate, pre + post
OB thread type           create + duplicate, pre + post
Cm registry              altitude 327530
Bugcheck reason          two records
Filter Manager           CREATE, SET_INFORMATION, acquire-for-section
```

The process, thread, image, Object Manager, and registry entries all lead through short native veneers into protected context-save bridges. Their public registration structures are still useful because they expose ABI, operations, altitude, state, and callback identity before the virtualized body begins.

## The protected state machine

The recurring protected entry pattern is:

```text
native callback or handler veneer
  -> relative jump
  -> context-save stub
  -> 0x1c0-byte saved state frame
  -> keyed selector/dispatcher transitions
  -> native helper or another protected state
```

`r12` frequently anchors the saved state frame in the bounded models. Registers, continuation values, state qwords, resolver keys, and external return values are moved through that frame.

The machine contains deliberately awkward control flow:

- complementary conditional branches that reconverge;
- dead prefix bytes;
- state-dependent indirect calls;
- short veneers outside PDATA;
- mutable resolver inputs;
- native helper islands inside long protected flows;
- instruction-byte sequences that are not all reachable instructions.

That last point matters for low-level instruction counts. The raw protected section contains many `0f 30`, `0f 31`, `0f 32`, and similar byte pairs. I only promoted sites reached by the conservative control-flow inventory, then decoded and modeled each local body.

## Native API resolution

The driver does not expose a friendly conventional import table for every kernel service it uses. Protected paths recover or decode native targets from keyed state.

I closed a large resolver census by combining:

- callsite instruction bytes;
- captured mutable data slots;
- cross-launch state rotation;
- exact native image exports;
- expected calling ABI;
- downstream field behavior.

Two caller-frame-keyed sites remain because the needed runtime RCX values were not captured. I keep them unresolved rather than naming a convenient export.

## Function census

The exception directory defines 5,476 exact PDATA functions:

```text
.text                 1,462
small unnamed code        1
protected executable  4,013
```

The first complete census produced:

| Measure | Count |
| --- | ---: |
| Fully decoded | 1,380 |
| At least 90% decoded | 1,455 |
| Zero decoded | 1 |
| Named PDATA functions | 64 |
| Unnamed PDATA functions | 5,412 |
| Phase-1 unresolved records | 18,125 |
| Deduplicated direct edges | 25,548 |
| Direct calls | 4,424 |

Fully decoded is not the same as understood. A function can decode perfectly while calling an unresolved state-dependent target or operating on an unnamed proprietary object.

## Private per-thread execution contexts

EAC maintains a private circular list rooted at RVA `0x30cb90`. Each active record is `0x78` bytes and stores:

```text
+0x00  LIST_ENTRY
+0x10  callback veneer
+0x18  associated context
+0x20  flags/mode
+0x28  current KTHREAD
+0x30  KEVENT
+0x48  KEVENT
+0x60  queryable byte
+0x68  unresolved qword
+0x70  unresolved qword
```

The allocator stores the current thread, initializes both notification events, sets the query byte, validates the list tail, and inserts the object. The query routine finds a record by thread. The remover validates both neighbors, unlinks, releases the lock, and frees the allocation.

Fourteen active records persisted across both physical captures. A fifteenth lifecycle-only record with a null callback disappeared through an exact backlink-valid unlink.

For every active node, the callback pointer and matching dispatcher return address appeared on the associated System thread's captured stack at the exact spacing produced by the recovered indirect call. That turns passive list membership into active-dispatch evidence.

## Deferred execution

I separately walked the standard scheduler structures:

- 32 executive worker lists;
- two DPC queues on each of 16 CPUs;
- current and saved kernel/user APC lists for 2,246 and 2,303 threads;
- two 256-slot timer tables on each CPU;
- a complete physical EAC-code-pointer scan.

No EAC-owned work item, DPC, APC, or timer survived either capture.

Six APCs did survive at steady state. They were exact embedded `KTHREAD.SchedulerApc` records using the normal Windows scheduler routines. They belonged to Fortnite and a background task, not to EAC callbacks.

The negative is capture-scoped. I did not conclude that EAC never queued a DPC or worker item at another time.

## Bugcheck integration

Two `KBUGCHECK_REASON_CALLBACK_RECORD`s sit on the matched kernel reason list:

- reason 1, state 1;
- reason 2 (`KbCallbackSecondaryDumpData`), state 1.

Reason 1 reaches a bounded path with an atomic global state transition.

Reason 2 preserves reason-specific data through a protected bridge, resolves a kernel offset, derives self-map bases, checks page-table presence and large-page state, reads and reloads CR3, and advances candidates by `0x1000` in the observed loop model.

I have not observed an actual bugcheck invocation. Registration is exact. Final secondary-dump output is not.

## Minifilter integration

The Filter Manager graph contains one EAC filter with four instances in the captured state. The operation table covers create, set-information, and acquire-for-section synchronization. No post callbacks or Filter Manager contexts are registered.

This keeps most state in EAC's own structures. The 41-row name-policy table, per-record counters, retained names, access snapshots, timing, and frame-chain snapshots are proprietary state beside the Filter Manager objects.

## Page permissions

One live page-table sample marked 43,864,064 of 44,986,368 driver-image bytes both writable and executable.

```text
W+X fraction: 97.505235%
```

The exact cross-run code comparison found no executable mutation. Those two facts coexist:

- I did not observe modified executable bytes.
- The sampled permissions would allow modification without a permission transition if some independent kernel write primitive existed.

I treat that as a hardening issue, not proof of exploitation.

## Outside-image execution

The broad executable-memory surveys found no new MZ image unique to the live EAC phase. One 4 KiB W+X thunk page appeared near the module in one capture, but no driver pointer, callback, dispatch field, or thread start targeted it.

Its proximity is interesting. Its ownership is unknown.

## Unload

The final snapshot after normal teardown contains no linked EAC module, named EAC driver/device object, or EAC process/thread/image callback. The baseline and final enumerated object/callback sets match.

A supplemental lifecycle capture shows the minifilter dispatcher entering a teardown target, callbacks disappearing, instances draining, and fresh identities on reload.

What I still lack is one exact, fully ordered destructor graph covering callbacks, minifilter, device, symbolic link, private lists, events, section handles, and every initialization-failure rollback.
