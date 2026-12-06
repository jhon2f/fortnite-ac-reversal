# EAC user-mode stub — all 8 hook trampolines, byte-verified

Companion to `EAC_USERMODE_STUB_ANALYSIS.md`. That file documents slots 0-1
(NtAllocateVirtualMemory, NtReadVirtualMemory) and asserted the remaining
six "follow the same shape." This file byte-verifies that claim across all
eight, nails down per-API record layouts and override write-back patterns,
and corrects two global-vs-per-API mis-attributions in the prior write-up.

## Byte provenance

- Stub analysed: `C:\Windows\System32\eac_usermode_167843594496242.dll`
  (member of the rotating set; SHA256 of this content matches the
  `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`
  fingerprint documented in the earlier analysis — all rotating copies
  are byte-identical).
- Full capstone disasm of each trampoline: scratchpad script
  `disasm_8_trampolines.py` and captured output
  `full_8_trampolines.txt` (643 lines, head truncation lifted).
- RIP-relative target computations: scratchpad script `compute_targets.py`.

## The eight hook-target trampolines

| Slot | API                              | VA range             | Len (B) | Rec size | Rec type |
|------|----------------------------------|----------------------|---------|----------|----------|
| 0    | `NtAllocateVirtualMemory`        | `0x1800020e3..207`   | 292     | `0x28`   | 1        |
| 1    | `NtReadVirtualMemory`            | `0x180002207..2ff`   | 248     | `0x28`   | 2        |
| 2    | `NtWriteVirtualMemory`           | `0x1800022ff..3f7`   | 248     | `0x28`   | 3        |
| 3    | `NtProtectVirtualMemory`         | `0x1800023f7..50e`   | 279     | `0x20`   | 4        |
| 4    | `NtQueryVirtualMemory`           | `0x18000250e..5ea`   | 220     | `0x1c`   | 5        |
| 5    | `NtFreeVirtualMemory`            | `0x1800025ea..6d9`   | 239     | `0x24`   | 6        |
| 6    | `NtFlushVirtualMemory`           | `0x1800026d9..7f6`   | 285     | `0x24`   | 7        |
| 7    | `NtSetInformationVirtualMemory`  | `0x1800027f6..902`   | 268     | `0x24`   | 8        |

Each trampoline ends immediately before the next, forming a contiguous
`.text` block `0x1800020e3..0x180002902` of 2079 bytes covering all 8
hooks. Target of the `call 0x180002902` that every trampoline makes is
the next byte after the final trampoline's `ret` — the shared event-
submit routine.

## Uniform skeleton (all 8 trampolines)

Verified across all eight — not just slots 0 and 1.

```
push r15; push r14; [push r13;] push r12; push rsi; push rdi; push rbp; push rbx
sub  rsp, STACK                         ; STACK ∈ {0x40, 0x48, 0x50, 0x58}
<spill arg regs into callee-saved>
lock inc dword ptr [rip + X_COUNTER]    ; -> 0x18000406c (GLOBAL, shared)
<read any extra stack args>
mov  al, byte ptr [rip + X_BYPASS]      ; -> 0x180004068 (GLOBAL, shared)
test rcx, rcx / je  skip_report          ; null ProcessHandle -> skip
test al, 1    / jne skip_report         ; bypass bit set    -> skip
mov  rcx, <ProcessHandle>
call 0x180001659                         ; caller-RIP/ownership resolver
test <extra arg regs>, <extra arg regs> ; null out-param    -> skip
je   skip_report
mov  r15d/ebp, eax                      ; preserve resolver NTSTATUS
test eax, eax / je skip_report          ; resolver returned 0 -> skip
lea  r12, [rsp + REC_OFF]               ; stack-resident record
xor  ebp/r15d, ebp/r15d                 ; return-NTSTATUS slot = 0
mov  r8d, REC_SIZE
mov  rcx, r12 / xor edx, edx
call 0x180001000                         ; memset(record, 0, REC_SIZE)
<populate per-API fields into record>
mov  rcx, r12 / mov edx, REC_SIZE
call 0x180002902                         ; EVENT SUBMIT -> driver IOCTL
<post-submit per-API dispatch>           ; see "override logic" below
<lock dec dword ptr [rip + 0x18000406c]>
<forward to real ntdll fnptr OR skip>
.epilogue:
mov  eax, <result dword>
add  rsp, STACK
pop  rbx; pop rbp; pop rdi; pop rsi; pop r12; [pop r13;] pop r14; pop r15
ret
```

**Byte-verified structural invariants on all 8:**
- Prologue saves 8 (slots 0-3, 6-7) or 7 (slots 4, 5 — no `r13` save) non-volatile regs.
- Single call to `0x180001659` (caller resolver) per trampoline.
- Single call to `0x180001000` (memset).
- Single call to `0x180002902` (event submit).
- Single indirect call via `[rip+disp]` to the cached ntdll fnptr for the slot (slot-unique offset).
- Single `test al, 1 / jne` bypass short-circuit.

**So yes:** all 8 follow the uniform log-and-arbitrate shape. Deviations
are confined to (a) stack frame size, (b) which extra stack args are
read, (c) record field layout, (d) override write-back strategy.

## Correction to prior analysis: the counter and bypass flag are GLOBAL, not per-API

`EAC_USERMODE_STUB_ANALYSIS.md` lines 98-99 described the `lock inc` as a
"per-API" in-flight counter and the `mov al, byte ptr [rip + Y]` as a
"per-API bypass flag." Direct RIP-relative resolution across all 8
trampolines proves otherwise:

| Role                | Targets                                   | Count |
|---------------------|-------------------------------------------|-------|
| `lock inc/dec`      | `0x18000406c` only                        | 24/24 |
| `mov al bypass`     | `0x180004068` only                        | 8/8   |
| Cached ntdll fnptr  | `0x180004070 + 8*slot`                    | 8/8   |

All 24 `lock inc/dec dword ptr [rip + X]` instructions across the 8
trampolines (one inc + two dec per API = 3 × 8) resolve to the **same
dword** at `0x18000406c`. All 8 `mov al, byte ptr [rip + Y]` resolve to
the **same byte** at `0x180004068`. Only the cached ntdll function
pointer is per-slot, in an array `0x180004070..0x1800040a8` — 8
contiguous qwords, matching the 8 `.data` fnptr globals already
documented.

**Semantic consequence:** EAC's "bypass" switch is a single bit that
disables *all eight* VM-API reports at once — flipping `*0x180004068 |= 1`
inside the process would un-hook the entire VM surface. The in-flight
counter is a single process-wide refcount of any VM hook in flight
(DllMain's unload path likely spin-waits on this to reach zero).

## Per-slot cached ntdll fnptr addresses

Each `call qword ptr [rip + X_FNPTR]` resolves to:

| Slot | API                  | Fnptr VA (in `.data`) |
|------|----------------------|-----------------------|
| 0    | NtAllocateVirtualMem | `0x180004070`         |
| 1    | NtReadVirtualMem     | `0x180004078`         |
| 2    | NtWriteVirtualMem    | `0x180004080`         |
| 3    | NtProtectVirtualMem  | `0x180004088`         |
| 4    | NtQueryVirtualMem    | `0x180004090`         |
| 5    | NtFreeVirtualMem     | `0x180004098`         |
| 6    | NtFlushVirtualMem    | `0x1800040a0`         |
| 7    | NtSetInformationVM   | `0x1800040a8`         |

Confirms the "8 ntdll fnptr globals in `.data`" table in the top-level
analysis is a contiguous array.

## Per-API record layouts

Standard Windows NT prototype shown first, then the stub's register-arg
→ local-reg spill, then the record builder writes.

### Slot 0 — NtAllocateVirtualMemory (type=1, record 0x28)

Prototype: `(HANDLE h, PVOID* BaseAddr, ULONG_PTR ZeroBits, PSIZE_T RegionSize, ULONG AllocType, ULONG Protect)`

Spill: `r14←rcx`, `rdi←rdx`, `rbx←r8`, `rsi←r9`, `r13d←[rsp+0xc0]` (AllocType), `ebp←[rsp+0xc8]` (Protect).

```
[rec+0x00] = 1                       ; type
[rec+0x04] = r15d                    ; caller-resolved PID from 0x180001659
[rec+0x08] = *rdi                    ; *BaseAddress (current value)
[rec+0x10] = rbx                     ; ZeroBits
[rec+0x18] = *rsi                    ; *RegionSize (current value)
[rec+0x20] = r13d                    ; AllocationType
[rec+0x24] = [rsp+0xc8]              ; Protect (re-read from caller stack)
```

Override (al != 0): `[rsp+0x38] -> *rdi` (BaseAddress), `[rsp+0x48] -> *rsi` (RegionSize).
Then unconditional forward to real ntdll (even on override). NTSTATUS from
real call (or 0 on override path's fallthrough via `r15d`→`ebp`).

### Slot 1 — NtReadVirtualMemory (type=2, record 0x28)

Prototype: `(HANDLE h, PVOID BaseAddr, PVOID Buffer, SIZE_T Count, PSIZE_T *NumRead)`

Spill: `r14←rcx`, `rbx←rdx` (BaseAddr), `rdi←r8` (Buffer), `rsi←r9` (Count), `r13←[rsp+0xc0]` (*NumRead).

```
[rec+0x00] = 2
[rec+0x04] = r15d                    ; PID
[rec+0x08] = rbx                     ; BaseAddress (value)
[rec+0x10] = rsi                     ; Count
[rec+0x18] = rdi                     ; Buffer
```

Post-submit: hybrid — `cl = al ^ 1`, `dl = (r13 == 0)`. If **both** `al` is
set **and** `r13` (the out-pointer) is non-null, write `[rsp+0x50] -> *r13`
(the synthesized bytes-read value). Then `test al,al`: if override set
(`al!=0`), **skip the real syscall** and return STATUS_SUCCESS (`ebp=0`);
if not, forward to real ntdll via `[rip+0x1d8e]` → `0x180004078`.

### Slot 2 — NtWriteVirtualMemory (type=3, record 0x28)

Prototype: same shape as Read, with Buffer being source.

Spill: `r14←rcx`, `rbx←rdx` (BaseAddr), `rdi←r8` (Buffer), `rsi←r9` (Count), `r13←[rsp+0xc0]` (*NumWritten).

```
[rec+0x00] = 3
[rec+0x04] = r15d                    ; PID
[rec+0x08] = rdi                     ; Buffer   <-- note swapped vs. Read
[rec+0x10] = rsi                     ; Count
[rec+0x18] = rbx                     ; BaseAddress
```

Logger records data direction (Read: BaseAddr→Buffer; Write: Buffer→BaseAddr)
by swapping which operand lands in `rec+0x08` vs `rec+0x18` — so the
driver sees a canonical (source, size, dest) record regardless of direction.

Override: identical hybrid pattern to Read. If `al!=0 && r13!=0`, write
`[rsp+0x50] -> *r13`; skip real syscall and return 0. Else forward via
`[rip+0x1c9e]` → `0x180004080`.

### Slot 3 — NtProtectVirtualMemory (type=4, record 0x20)

Prototype: `(HANDLE h, PVOID* BaseAddr, PSIZE_T NumBytes, ULONG NewProt, PULONG *OldProt)`

Spill: `r14←rcx`, `rbx←rdx` (*BaseAddr), `rsi←r8` (*NumBytes), `edi←r9d` (NewProt), `r13←[rsp+0xb0]` (*OldProt).

```
[rec+0x00] = 4
[rec+0x04] = r15d                    ; PID
[rec+0x08] = *rbx                    ; *BaseAddress (current)
[rec+0x10] = *rsi                    ; *NumBytes (current)
[rec+0x18] = edi                     ; NewProtect
[rec+0x1c] = *r13 (dword)            ; *OldProtect (current — read before syscall!)
```

Override: writes **three** fields back: `[rsp+0x30] -> *rbx`,
`[rsp+0x38] -> *rsi`, `[rsp+0x44] (dword) -> *r13`. Skips real syscall on
override, else forwards via `[rip+0x1b8f]` → `0x180004088`.

### Slot 4 — NtQueryVirtualMemory (type=5, record 0x1c)

Prototype: `(HANDLE h, PVOID BaseAddr, MEMORY_INFORMATION_CLASS Class, PVOID MemInfo, SIZE_T InfoLen, PSIZE_T *RetLen)`

Spill: `r14←rcx`, `rbx←rdx` (BaseAddr), `rsi←r8` (ostensibly Class, used as ptr below), `edi←r9d` (ostensibly MemInfo low dword).

```
[rec+0x00] = 5
[rec+0x04] = r15d                    ; PID
[rec+0x08] = *rbx                    ; qword deref of BaseAddr arg
[rec+0x10] = *rsi                    ; qword deref of third arg
[rec+0x18] = edi                     ; fourth arg low dword
```

Override: `[rsp+0x2c] -> *rbx`, `[rsp+0x34] -> *rsi`.

**Note (worth flagging):** the standard NtQueryVirtualMemory prototype has
`BaseAddress` as a *value* (PVOID, the address to query), not a pointer.
Dereferencing it via `[rbx]` and writing back via `*rbx` on override reads
and writes the **first 8 bytes of the queried memory**. This is either
(a) a kernel-arbitrated memory peek/poke primitive using the query address
as target, or (b) EAC assumes an internal signature where callers pass
pointers. The byte sequence is literal; interpretation is semantic.

Stack prologue is shallow (7 pushes, no r13 save) because this is the
only query-shaped hook — no extra callee-saved regs needed beyond the
record pointer in r12.

### Slot 5 — NtFreeVirtualMemory (type=6, record 0x24)

Prototype: `(HANDLE h, PVOID* BaseAddr, PSIZE_T RegionSize, ULONG FreeType)`

Spill: `r14←rcx`, `rbx←rdx` (*BaseAddr), `rdi←r8` (*RegionSize), `rsi←r9` (FreeType — held as full qword despite being ULONG).

```
[rec+0x00] = 6
[rec+0x04] = r15d                    ; PID
[rec+0x08] = *rbx                    ; *BaseAddress (current)
[rec+0x10] = *rdi                    ; *RegionSize (current)
; rec+0x18..0x23 stay zero from memset
```

Override: **four** write-backs — `[rsp+0x34] -> *rbx`, `[rsp+0x3c] -> *rdi`,
`[rsp+0x44] (dword) -> *rsi`, `[rsp+0x48] -> *(rsi+8)`. The last two
treat `rsi` (FreeType value) as a pointer, which would fault for any
caller passing a real ULONG. Either (a) the override branch is unreachable
for standard callers, or (b) EAC's hook expects FreeType to be passed as
a pointer by internally-aware callers. Flagged: semantic-mismatch vs the
public Windows prototype.

Forward via `[rip+0x19d2]` → `0x180004098`. Only 7 pushes (no r13 save).

### Slot 6 — NtFlushVirtualMemory (type=7, record 0x24)

Public prototype: `(HANDLE h, PVOID* BaseAddr, PSIZE_T RegionSize, PIO_STATUS_BLOCK Iosb)` — 4 args.

Spill: `r14←rcx`, `rbx←rdx` (*BaseAddr), `edi←r8d` (RegionSize **truncated to dword**), `rsi←r9` (Iosb), `r13←[rsp+0xc0]` (5th arg, qword, treated as dword in record), `r12←[rsp+0xc8]` (6th arg, qword ptr).

```
[rec+0x00] = 7
[rec+0x04] = r15d                    ; PID
[rec+0x08] = rbx                     ; *BaseAddress pointer value
[rec+0x10] = edi                     ; RegionSize low dword
[rec+0x1c] = r13d                    ; 5th arg low dword
[rec+0x20] = 0                       ; explicit zero fill
```

**Byte-verified oddity:** this hook reads a 5th and 6th stack argument
(`[rsp+0xc0]`, `[rsp+0xc8]`) that the public 4-arg NtFlushVirtualMemory
prototype does not define. Possibilities: (a) EAC's hook targets an
internal extended variant, (b) the hook relies on callers to zero/pass
these slots, (c) stale stack — either way, the record field at 0x1c
is populated from whatever those slots contain at call time.

Post-submit: hybrid like Read/Write — if `al!=0 && r12!=0`, write
`[rsp+0x54] (dword zero-extended) -> *r12`. Skip real syscall on override.
Forward via `[rip+0x18bf]` → `0x1800040a0`.

### Slot 7 — NtSetInformationVirtualMemory (type=8, record 0x24)

Prototype: `(HANDLE h, VM_INFORMATION_CLASS Class, ULONG_PTR NumEntries, PMEMORY_RANGE_ENTRY VAs, PVOID Info, ULONG InfoLen)`

Spill: `r14←rcx`, `ebx←edx` (Class), `rdi←r8` (NumEntries), `rsi←r9` (VAs), `r13d←[rsp+0xc8]` (InfoLen), `r12←[rsp+0xc0]` (Info ptr).

```
[rec+0x00] = 8
[rec+0x04] = ebp                     ; PID (stored via ebp this time, not r15d)
[rec+0x08] = ebx                     ; VmInformationClass (dword)
[rec+0x0c] = rsi                     ; VirtualAddresses ptr (qword)
[rec+0x14] = edi                     ; NumberOfEntries (low dword)
[rec+0x18] = [rsp+0xc0]              ; VmInformation ptr (qword, re-read)
[rec+0x20] = r13d                    ; VmInformationLength
```

**The only trampoline with zero override write-back.** If driver returns
`al!=0`, the hook simply skips the real syscall and returns the resolver's
NTSTATUS via `r15d=0`. If `al==0`, forwards via `[rip+0x17bd]` →
`0x1800040a8`. This matches the API's role as a *policy setter* with
no out-parameters to synthesize.

## Override write-back pattern — classification

Three families of post-submit dispatch were byte-verified:

### Family A — unconditional override (slots 0, 3, 4, 5)
```
call 0x180002902
test al, al
je   .no_override
<write synth values back to out-params>
lock dec counter
jmp  .return
.no_override:
mov  ebp, r15d
lock dec counter
<forward to real fnptr>
```
Override bypasses the real syscall entirely. Never calls both.

### Family B — hybrid: override writes an out-param, then **unconditional** forward (slots 1, 2, 6)
```
call 0x180002902
mov  ecx, eax
xor  cl, 1               ; cl = !al
test <out-ptr>, <out-ptr>
sete dl                  ; dl = (ptr == 0)
or   dl, cl              ; skip write if !al || ptr==0
jne  .skip_write
mov  <qword>, [rsp+WHERE]
mov  [<ptr>], <qword>
.skip_write:
lock dec counter
test al, al
je   .forward            ; al==0 -> forward to real syscall
jmp  .return             ; al!=0 -> skip real syscall, return 0
```
If `al!=0`, the out-param is populated from the driver's synth value
and the real syscall is skipped (returns STATUS_SUCCESS via `ebp=0`).
If `al==0`, the real syscall is called.

### Family C — report-only, no override write-back (slot 7)
```
call 0x180002902
lock dec counter
test al, al
je   .forward
jmp  .return             ; al!=0 -> skip real syscall
```
Driver can veto but cannot alter return values.

## Event-submit ABI shape (inferred from call sites)

All 8 trampolines marshal arguments to `0x180002902` identically:

- `rcx` = pointer to stack record (zero-initialized, then filled)
- `rdx` = record size in bytes (one of `{0x1c, 0x20, 0x24, 0x28}`)
- returns `al`: `0` = allow/forward, `1` (or any non-zero) = override/veto.
  Additional bytes in the record memory (at `rsp+WHERE` offsets listed
  above) hold synthesized return values that the trampoline writes back.

The synth-value slots live *inside the record* (which the caller zeroed
via memset before calling event submit). So the IOCTL round-trip returns
with: `al` flag + synth values stamped in-place in the caller's
stack-resident record. This is a single kernel round-trip per hooked call.

## Scripts producing this analysis

In scratchpad:
- `disasm_8_trampolines.py` — capstone disasm of all 8 trampolines (full).
- `full_8_trampolines.txt` — 643-line capture of the disasm.
- `compute_targets.py` — resolves all 40 RIP-rel data references and
  classifies them per-API vs global.

## Known gaps

- Semantic of the `[r8] / [rsi]` deref on NtQueryVirtualMemory and the
  `[rsi]`/`[rsi+8]` deref on NtFreeVirtualMemory override path — the
  byte sequence is literal, but whether these branches ever fire with
  real callers (or exist to be fired by EAC-internal callers only)
  requires a dynamic trace of a live hooked process. Marked **inferred**,
  not byte-verified semantically.
- The NtFlushVirtualMemory 5th/6th stack-arg reads targetting a non-
  standard extended signature — same situation, dynamic confirmation
  needed to prove whether those slots carry meaningful args or not.
- Record field semantics for type=5, 7, 8 beyond the obvious register→slot
  mapping (e.g., whether the driver interprets `[rec+0x10]` differently
  per type) — would require reversing `0x180002902` and the driver's
  IOCTL handler. Out of scope for this gap.
