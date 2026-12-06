# ADLL VMP-encrypted IAT thunk resolution (Stage 90)
- Binary: `EasyAntiCheat.packed (1).dll` (AMD64, ImageBase `0x180000000`)
- Helper fn: `0x1800472bc`  (section `.text`)
- Decoded 74 insns across 0x140 bytes
- Key-fold triplets found: **3**
- rbx(caller #1 key=`0x74b60fc63c364c6e`) = `0x0eaa3c30386a67b7`
- K0 (fold base) = `0x94d049bb133111eb`

## 1. Key-fold prologue

The function head computes a per-invocation `rbx` from the caller's `rdx` argument (which also becomes `rsi` on entry):

```asm
  0x1800472bc  56                    push rsi
  0x1800472bd  57                    push rdi
  0x1800472be  53                    push rbx
  0x1800472bf  4883ec40              sub rsp, 0x40
  0x1800472c3  4889d6                mov rsi, rdx
  0x1800472c6  4889cf                mov rdi, rcx
  0x1800472c9  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
  0x1800472d3  480fafd0              imul rdx, rax
  0x1800472d7  4889d3                mov rbx, rdx
  0x1800472da  48c1eb20              shr rbx, 0x20
  0x1800472de  4889d1                mov rcx, rdx
  0x1800472e1  48c1e93c              shr rcx, 0x3c
  0x1800472e5  48d3eb                shr rbx, cl
  0x1800472e8  4831d3                xor rbx, rdx
  0x1800472eb  480fafd8              imul rbx, rax
  0x1800472ef  4831f3                xor rbx, rsi
  0x1800472f2  4c8d4728              lea r8, [rdi + 0x28]
  0x1800472f6  48b8369e7c3dcf998c7c  movabs rax, 0x7c8c99cf3d7c9e36
  0x180047300  480fafc3              imul rax, rbx
  0x180047304  48b96d2923d61ad693cf  movabs rcx, 0xcf93d61ad623296d
```

Simulating this with caller #1's constant key `0x74b60fc63c364c6e` yields `rbx = 0x0eaa3c30386a67b7`.  Caller #2 feeds `rdx = r12`, a per-process runtime value, so `rbx` for caller #2 is not statically computable.

## 2. Per-site key-fold detail

### Site 1: `call r9` at `0x180047331`

| field | value |
|---|---|
| `movabs rax, K64` VA | `0x180047314` |
| K64 | `0x64825341ca52e31f` |
| `imul rax, rbx` VA | `0x18004731e` |
| `mov r9, [rip+disp]` VA | `0x180047322` |
| slot VA | `0x1800facb8` (.rdata) |
| slot raw qword | `0x0784be414d83f38b` |
| decrypt_caller1 = slot - K64*rbx1 | `0x00000001800c1f62` |
| `sub r9, rax` VA | `0x180047329` |
| candidate API | **CreateEventW** (confidence `medium`) |

**Rationale:** rdx=stack-local out ptr, pattern matches event handle creator; preceded by rcx-fold via K64; returns handle to [rsp+0x38] which caller #1 then installs into [rdi+0x..].

### Site 2: `call r8` at `0x18004737e`

| field | value |
|---|---|
| `movabs rax, K64` VA | `0x180047366` |
| K64 | `0xc7492caf88b09b56` |
| `imul rax, rbx` VA | `0x180047370` |
| `mov r8, [rip+disp]` VA | `0x180047374` |
| slot VA | `0x1800facc0` (.rdata) |
| slot raw qword | `0xad8014b66665c2e0` |
| decrypt_caller1 = slot - K64*rbx1 | `0x00000001800b1e66` |
| `sub r8, rax` VA | `0x18004737b` |
| candidate API | **SetEvent** (confidence `medium`) |

**Rationale:** rdx = existing [rdi+0x18] handle; preceded by `xchg byte [rdi+0x20], 0` (release latch); call passes a single handle arg -> SetEvent or ResetEvent/CloseHandle.

### Site 3: `call r8` at `0x1800473ef`

| field | value |
|---|---|
| `movabs rax, K64` VA | `0x1800473d4` |
| K64 | `0x358ed83b41f1221a` |
| `imul rax, rbx` VA | `0x1800473de` |
| `mov r8, [rip+disp]` VA | `0x1800473e2` |
| slot VA | `0x1800facc8` (.rdata) |
| slot raw qword | `0x338af41376e7f77c` |
| decrypt_caller1 = slot - K64*rbx1 | `0x00000001800c20e6` |
| `sub r8, rax` VA | `0x1800473e9` |
| candidate API | **CloseHandle** (confidence `medium`) |

**Rationale:** post-CreateThread cleanup; call receives thread handle in rcx; result not used - pattern consistent with CloseHandle to drop the returned thread handle.

## 3. Slot reader fan-out (binary-wide rip-rel readers)

### Slot `0x1800facb8` (site 1, candidate `CreateEventW`)

- readers: **1**

| reader VA | section | insn |
|---|---|---|
| `0x180047322` | `.text` | `mov r9, qword ptr [rip + 0xb398f]` |

### Slot `0x1800facc0` (site 2, candidate `SetEvent`)

- readers: **1**

| reader VA | section | insn |
|---|---|---|
| `0x180047374` | `.text` | `mov r8, qword ptr [rip + 0xb3945]` |

### Slot `0x1800facc8` (site 3, candidate `CloseHandle`)

- readers: **1**

| reader VA | section | insn |
|---|---|---|
| `0x1800473e2` | `.text` | `mov r8, qword ptr [rip + 0xb38df]` |

## 4. fmix64 hash cross-reference

Loaded 1490 unique fmix64 hashes from `fmix64_hashes.txt`.  Hashed {len(CANDIDATE_APIS)} candidate API names under two schemes (single-word fmix64 and xor-fold).

_No candidate API name produced a hash that appears in the harvested fmix64 hash set._

Interpretation: adll's VMP-encrypted thunks do **not** re-use the driver's fmix64 name-hash scheme; the IAT slot decryption is a direct `slot_value - K64*rbx` pointer subtract, not a hash lookup.

## 5. Summary

The 3 VMP-encrypted IAT thunks inside the anti-debug helper `0x1800472bc` decrypt to:

- Site 1 (`call r9` @ `0x180047331`) -> **CreateEventW** (conf `medium`)
- Site 2 (`call r8` @ `0x18004737e`) -> **SetEvent** (conf `medium`)
- Site 3 (`call r8` @ `0x1800473ef`) -> **CloseHandle** (conf `medium`)

The trio bootstraps an auxiliary synchronization + watcher thread: create an event, signal/reset it, and close a handle. Combined with the plaintext `CreateThread` at `0x1800473a0`, the helper installs a kernel-object-backed latch guarding the preflight anti-debug probe loop.
