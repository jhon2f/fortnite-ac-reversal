# SVC Pipe Queue Global (Stage 39)

## Setup

- Binary: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe`
- Image base: 0x00400000
- Pipe-reader fns (6): 0x004329c0, 0x00480940, 0x00496341, 0x004968a1, 0x004969f4, 0x0049a7f5
- Consumer wrapper: 0x00425570
- Dispatcher caller: 0x004267a8
- Broker writer fn: 0x0042b650
- Broker global: 0x004d4660
- Dispatcher: 0x00413440
- Dispatcher caller inside consumer body (0x00425570-0x0042814b): YES

## Counts

- Reader .data writes total: **3**
- Consumer .data reads total: **0**
- Distinct writer VAs: 1
- Distinct consumer read VAs: 0
- Intersection VAs: **0**
- Queue-shaped triplets found: 891 (0 anchored to intersection)
- Reader indirect-writes (load ptr from .data, store through ptr): 0
- Consumer indirect-reads (load ptr from .data, read through ptr): 0
- Indirect-pointer intersection (queue-head-ptr candidates): **0**

## Per-reader-fn .data writes

### reader 0x004329c0  (body 0x004329c0-0x00432af6)

_no .data writes_

### reader 0x00480940  (body 0x00480940-0x00480d6e)

_no .data writes_

### reader 0x00496341  (body 0x00496341-0x00496e57)

| ins_va | target .data VA | mnemonic | op_str |
|---|---|---|---|
| 0x00496d06 | 0x004d54c4 | mov | `dword ptr [0x4d54c4], eax` |

### reader 0x004968a1  (body 0x004968a1-0x00496e57)

| ins_va | target .data VA | mnemonic | op_str |
|---|---|---|---|
| 0x00496d06 | 0x004d54c4 | mov | `dword ptr [0x4d54c4], eax` |

### reader 0x004969f4  (body 0x004969f4-0x00496e57)

| ins_va | target .data VA | mnemonic | op_str |
|---|---|---|---|
| 0x00496d06 | 0x004d54c4 | mov | `dword ptr [0x4d54c4], eax` |

### reader 0x0049a7f5  (body 0x0049a7f5-0x0049ae6a)

_no .data writes_

## Consumer .data reads  (fn 0x00425570)

Body 0x00425570-0x0042814b; dispatcher call @ 0x004267a8 lies inside: YES

| ins_va | target .data VA | mnemonic | op_str |
|---|---|---|---|

## Reader indirect pointer-loads (queue-head-ptr producer side)

_no indirect pointer-loads from .data found in any reader._

## Consumer indirect pointer-loads (queue-head-ptr consumer side)

_no indirect pointer-loads from .data found in consumer._

## Candidate queue globals  (intersection of writer & consumer sets)

_empty **direct** intersection — no shared `[imm32]` .data VAs between the 6 pipe readers and the consumer wrapper. The queue global is NOT a bare `[imm32]` access inside the consumer body._

## Queue-shape triplets (anchored to intersection)

_no triplets in the (ptr, ptr, small_int) shape intersect the producer-consumer VA set._

## Top-ranked queue global + layout

_no candidate — see notes below._

## Structural findings (why the queue-global search returns empty)

The consumer wrapper 0x00425570 opens with:
- 0x00425579: `sub esp, 0x5f0` (stack-frame alloc)
- 0x0042557f: `mov esi, esp` (esi aliased to esp)

Every `esi + N` dereference within the consumer therefore addresses a LOCAL STACK BUFFER, not a .data global. The dispatcher-call setup at 0x004267a8 pushes `lea eax, [esi + 0xb8]` + `lea eax, [esi + 0x94]` -- both stack locals. The 'queue' consumed here is the dispatcher's per-invocation event struct, allocated on the consumer wrapper's own stack.

The only .data VA that would appear in a naive intersection -- 0x004d2340 -- is `__security_cookie` (MSVC /GS). Fn 0x0044c771 is `__security_check_cookie`: `cmp ecx, dword ptr [0x4d2340]`. Every reader and the consumer call it on function exit; the resulting write at 0x00483884 (reader 0x00480940) is `__security_init_cookie` (adjacent sibling fn), not an enqueue.

## Chain

```
pipe reader(s) [0x004329c0, 0x00480940, 0x00496341, 0x004968a1, 0x004969f4, 0x0049a7f5]
    -- parse pipe message --
    -> (no global enqueue; readers hand-off synchronously via
        case-switch call into consumer wrapper, OR via a
        shared helper, OR via a callee at depth > 1)
consumer wrapper 0x00425570
    allocates stack frame esp -= 0x5f0; esi := esp  <-- local event ctx
    populates fields esi+0x94, esi+0xb8, esi+0x64..
    -> call 0x004267a8 with stack-local pointers
    -> broker writer fn 0x0042b650
    -> write broker 0x004d4660
    -> dispatcher 0x00413440
```

