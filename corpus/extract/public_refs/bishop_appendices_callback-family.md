# Retiring the “Work Item” False Positive

I analyzed one fixed driver build using two passive physical-memory epochs, its exact loaded image, matched kernel symbols, and captured thread-stack inventories. This appendix contains structure and ownership findings only.

## Result

The sixteen callback-bearing records do not form one `WORK_QUEUE_ITEM` family.

They split into:

- two Windows `KBUGCHECK_REASON_CALLBACK_RECORD` registrations; and
- fourteen active proprietary per-thread callback contexts owned by the driver.

The earlier work-item classification came from a superficial `LIST_ENTRY`, callback, parameter layout match across the first `0x20` bytes. I retired that label. Ownership has to survive the allocator, list head, lifecycle, dispatcher, and surrounding object layout—not merely resemble a public structure.

## Evidence labels

| Label | Meaning |
| --- | --- |
| **Exact** | Literal captured bytes, links, values, or symbol-derived addresses |
| **Derived** | Deterministic instruction, ABI, paging, or cross-artifact correlation |
| **Interpretive** | Multiple exact observations support the semantic name, but the proprietary source type is unavailable |
| **Unknown** | The captured evidence does not close the claim |

## Family split

| Finding | Status |
| --- | --- |
| Sixteen unique callback-bearing scanner records | **Exact** |
| Two records belong to the kernel bugcheck-reason list | **Exact** |
| Fourteen records belong to a private driver list | **Exact** |
| The private records are per-current-thread callback invocation/guard contexts | **Interpretive**, supported by allocator and dispatcher evidence |
| These records are executive work items, DPCs, timers, or APCs | **Excluded** |

## Kernel bugcheck-reason records

The first two records match the complete `KBUGCHECK_REASON_CALLBACK_RECORD` ABI:

| Offset | Field |
| --- | --- |
| `+0x00` | `LIST_ENTRY` |
| `+0x10` | callback routine |
| `+0x18` | component pointer |
| `+0x20` | checksum |
| `+0x28` | callback reason |
| `+0x2c` | state |

Both records are linked bidirectionally beneath the matched kernel symbol `KeBugCheckReasonCallbackListHead`. Their captured reasons are 1 and 2, both have state 1, and both reference the same empty component string.

The matched callback ABI is:

- `RCX`: reason
- `RDX`: callback record
- `R8`: reason-specific data
- `R9`: reason-specific data length

List membership proves completed registration. It does not reveal the protected registration callsite, deregistration path, cleanup order, or a real bugcheck invocation frame. Those remain unknown.

## Proprietary per-thread context

The remaining records are owned by a private driver sentinel at module RVA `0x30cb90`.

This corrects an earlier `0x2fcb90` normalization error. The corrected value comes directly from the native list-query instruction and agrees with both captured list walks.

The recovered object is exactly `0x78` bytes:

| Offset | Recovered field | Status |
| --- | --- | --- |
| `+0x00` | primary private `LIST_ENTRY` | **Exact** |
| `+0x10` | active protected callback entry | **Exact** |
| `+0x18` | associated context or parameter pointer | **Exact value; interpretive role** |
| `+0x20` | mode/flags | **Exact**, observed as `0`, `1`, `0x200`, or `0x201` |
| `+0x28` | current `KTHREAD` | **Derived exact** from the allocator's `gs:[0x188]` load |
| `+0x30` | embedded notification event | **Derived exact** |
| `+0x48` | second embedded notification event | **Derived exact** |
| `+0x60` | byte exposed by the thread-membership query | **Derived exact** |
| `+0x68` | unresolved qword | **Unknown** |
| `+0x70` | unresolved qword | **Unknown** |

The allocation wrapper records the same `0x78` payload size. Physical pool allocation rounds the object upward, but that rounding is not part of the proprietary ABI. Pool tags vary between instances and are not ownership evidence.

## Lifecycle proof

The early epoch contains fifteen private-list members:

```text
sentinel -> lifecycle-null node -> first active node -> ... -> sentinel
```

The later epoch contains fourteen:

```text
sentinel -> first active node -> ... -> sentinel
```

The removed record had a null callback. The first active node's `Blink` changed from the removed record to the sentinel, and the sentinel's `Flink` changed to that active node. Every one of the fourteen callback-bearing records persisted.

This is an exact, backlink-valid unlink of one lifecycle-only context. It is not evidence of an executive work queue consuming an item.

## Allocation, lookup, and removal semantics

The native allocator performs the following sequence:

1. Allocate a `0x78`-byte payload.
2. Clear the callback, context, and mode region.
3. Store the current `KTHREAD`.
4. Initialize two notification events in the unsignaled state.
5. Store a selector-derived byte.
6. Acquire the private list lock.
7. Validate the tail backlink.
8. Insert the new record at the tail.
9. Release the lock and return the object.

The corresponding removal routine:

1. Treats a null record as a no-op.
2. Acquires the same lock.
3. Validates both neighboring backlinks.
4. Unlinks the record in both directions.
5. Releases the lock.
6. Transfers to the driver's free wrapper.

The query routine accepts a sought thread, walks the same private sentinel, compares each record's `KTHREAD` field, optionally returns the byte at `+0x60`, and returns zero when no record matches.

These actions come from complete native function extents. The proprietary names and the final allocator/free primitive beneath the wrappers remain unknown.

## Registration evidence

Two native constructor paths expose direct callback-address materialization:

- one allocates a `0x160`-byte associated context and later links through a context-local list entry;
- one allocates a `0x80`-byte associated context and stores the registration result near its tail.

Other active callback families use protected or indirect registration paths. I can prove their registered state and active dispatch, but not name callsites that never emerge into recoverable native code.

## Dispatch proof

Each of the fourteen active records is associated with a captured System thread.

For every record:

1. Its callback pointer occurs exactly once on the associated kernel stack.
2. The matching dispatcher return address occurs exactly `0x10` below it.
3. That spacing agrees with the recovered indirect-call instruction after the call pushes its return address.

This closes active dispatch independently of list membership. It is stronger than finding callback-looking pointers in pool memory.

The callback entries themselves are five-byte relative-jump veneers into protected context-save stubs. The veneers and initial stubs are exact. None is covered by a native PDATA function extent, so I cannot honestly assign a larger source-level function boundary. Protected-body effects beyond the first recovered state remain unknown.

## Why this is not an executive scheduler object

| Candidate mechanism | Exclusion |
| --- | --- |
| `WORK_QUEUE_ITEM` | Only the first `0x20` bytes resemble it; the real object is `0x78` bytes with thread state, events, a private sentinel, and private lifecycle functions |
| `IO_WORKITEM` | No active record appears on the captured executive worker queues |
| `KDPC` | Its list and deferred-routine offsets conflict with the observed layout |
| `KTIMER` | It begins with a dispatcher header and places its list entry at a different offset |
| `KAPC` | Its header, list-entry, and kernel-routine offsets conflict with the observed object |
| Embedded event/timer parent | The two `KEVENT`s are members used for synchronization; they do not define the parent object |

The passive inventories also contained no EAC-owned queued DPC, timer, APC, or executive-worker match for these records.

## What remains unknown

I do not claim recovery of:

- proprietary source-level type or member names;
- protected callback bodies beyond their first recovered state;
- protected registration callsites for most callback families;
- bugcheck registration or deregistration callsites;
- a real bugcheck callback invocation;
- callback-specific meanings of the mode bits or both events;
- the semantic meaning of the tail qwords;
- the final external primitive beneath the private allocation wrappers.

Those are evidence boundaries, not blanks to fill with guesses.

The central lesson is simple: layout similarity is a lead, not a type system. I only accepted ownership after the list head, allocator, object lifetime, thread association, and dispatcher all agreed.
