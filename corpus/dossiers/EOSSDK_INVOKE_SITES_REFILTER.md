# EOSSDK OnAction invoke-site re-filter (Stage 86)

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- ImageBase: `0x180000000`

## Pattern

Stage 76 observed the true fire-call signature:

```
mov  <r>, qword ptr [rcx]        ; load holder vtable ptr
...                              ; <= 32 bytes, <r> unclobbered
call qword ptr [<r> + 0x18]      ; virtual slot 3 dispatch
```

## Counts

- Raw `call qword ptr [reg+0x18]` sites in exec sections: **1028**
- Stage 34 all_sites_scanned: **1393**
- Stage 34 candidate sites (post-filter): **365**
- Stage 76 two-step pattern hits (TRUE fire sites): **409**
- Overlap with Stage 34 candidates: **44**
- Stage 34 candidates not matching Stage 76 pattern: **321** (false positives)
- Stage 86 sites not in Stage 34 candidate set: **365**
- Struct builds verified (>=3 CallbackInfo field writes before site): **36**

## Vtable-register distribution

| reg | count |
|-----|-------|
| `rax` | 394 |
| `r9` | 10 |
| `rdx` | 2 |
| `r8` | 2 |
| `r10` | 1 |

Most common vtable-register: **`rax`**

## Cross-reference with Stage 34

- Stage 34 counted **1393** raw `[reg+0x18]` call sites.
- Of its **365** post-filter candidates, **44** also match the Stage 76 pattern.
- The remaining **321** Stage-34 candidates are false positives -
  they are `call [reg+0x18]` dispatches whose base reg was NOT loaded from `[rcx]` within 32 bytes,
  i.e. generic C++ virtual-slot-3 calls on arbitrary objects.

## Sample fire sites (first 10)

### 1. `0x1809ebf09` (section `.text`)

- `mov rax, [rcx]` @ `0x1809ebf06` (mov rax, qword ptr [rcx])
- `call qword ptr [rax+0x18]` @ `0x1809ebf09` (call qword ptr [rax + 0x18])
- In Stage 34 candidate set: False
- CallbackInfo struct-build base: `rbx`
- Fields covered: 0x0

| offset | field | size | write VA | insn | base |
|--------|-------|------|----------|------|------|
| `0x0` | ClientData | 8 | `0x1809ebe24` | `mov qword ptr [rbx], 0` | `rbx` |

### 2. `0x180a0d89a` (section `.text`)

- `mov rax, [rcx]` @ `0x180a0d897` (mov rax, qword ptr [rcx])
- `call qword ptr [rax+0x18]` @ `0x180a0d89a` (call qword ptr [rax + 0x18])
- In Stage 34 candidate set: False
- CallbackInfo struct-build base: `None`
- Fields covered: (none)

### 3. `0x180a0ff96` (section `.text`)

- `mov rax, [rcx]` @ `0x180a0ff90` (mov rax, qword ptr [rcx])
- `call qword ptr [rax+0x18]` @ `0x180a0ff96` (call qword ptr [rax + 0x18])
- In Stage 34 candidate set: False
- CallbackInfo struct-build base: `r9`
- Fields covered: 0x0, 0x8, 0x10, 0x18

| offset | field | size | write VA | insn | base |
|--------|-------|------|----------|------|------|
| `0x0` | ClientData | 8 | `0x180a0feaa` | `mov qword ptr [r9], rax` | `r9` |
| `0x8` | ClientHandle | 4 | `0x180a0feb4` | `mov dword ptr [r9 + 8], eax` | `r9` |
| `0x10` | ClientAction | 8 | `0x180a0fecb` | `mov qword ptr [r9 + 0x10], rax` | `r9` |
| `0x18` | ActionReasonDetails | 4 | `0x180a0fed6` | `mov dword ptr [r9 + 0x18], eax` | `r9` |

### 4. `0x180a28ebe` (section `.text`)

- `mov rax, [rcx]` @ `0x180a28eb6` (mov rax, qword ptr [rcx])
- `call qword ptr [rax+0x18]` @ `0x180a28ebe` (call qword ptr [rax + 0x18])
- In Stage 34 candidate set: False
- CallbackInfo struct-build base: `r11`
- Fields covered: 0x10

| offset | field | size | write VA | insn | base |
|--------|-------|------|----------|------|------|
| `0x10` | ClientAction | 8 | `0x180a28dc3` | `mov qword ptr [r11 + 0x10], rbx` | `r11` |

### 5. `0x180a305be` (section `.text`)

- `mov rax, [rcx]` @ `0x180a305b6` (mov rax, qword ptr [rcx])
- `call qword ptr [rax+0x18]` @ `0x180a305be` (call qword ptr [rax + 0x18])
- In Stage 34 candidate set: True
- CallbackInfo struct-build base: `rsi`
- Fields covered: 0x0, 0x8, 0x10, 0x18

| offset | field | size | write VA | insn | base |
|--------|-------|------|----------|------|------|
| `0x0` | ClientData | 8 | `0x180a30526` | `mov qword ptr [rsi], rax` | `rsi` |
| `0x8` | ClientHandle | 8 | `0x180a3052d` | `mov qword ptr [rsi + 8], rcx` | `rsi` |
| `0x10` | ClientAction | 8 | `0x180a3053b` | `mov qword ptr [rsi + 0x10], rax` | `rsi` |
| `0x18` | ActionReasonDetails | 8 | `0x180a3053f` | `mov qword ptr [rsi + 0x18], rax` | `rsi` |

### 6. `0x180a31059` (section `.text`)

- `mov rax, [rcx]` @ `0x180a31056` (mov rax, qword ptr [rcx])
- `call qword ptr [rax+0x18]` @ `0x180a31059` (call qword ptr [rax + 0x18])
- In Stage 34 candidate set: False
- CallbackInfo struct-build base: `rbp`
- Fields covered: 0x10

| offset | field | size | write VA | insn | base |
|--------|-------|------|----------|------|------|
| `0x10` | ClientAction | 8 | `0x180a30fb0` | `mov qword ptr [rbp + 0x10], rax` | `rbp` |

### 7. `0x180a3683c` (section `.text`)

- `mov rax, [rcx]` @ `0x180a36826` (mov rax, qword ptr [rcx])
- `call qword ptr [rax+0x18]` @ `0x180a3683c` (call qword ptr [rax + 0x18])
- In Stage 34 candidate set: False
- CallbackInfo struct-build base: `rbx`
- Fields covered: 0x0, 0x8, 0x18

| offset | field | size | write VA | insn | base |
|--------|-------|------|----------|------|------|
| `0x0` | ClientData | 8 | `0x180a36765` | `mov qword ptr [rbx], rdi` | `rbx` |
| `0x8` | ClientHandle | 1 | `0x180a36768` | `mov byte ptr [rbx + 8], dil` | `rbx` |
| `0x18` | ActionReasonDetails | 8 | `0x180a367af` | `mov qword ptr [r11 + 0x18], rsi` | `r11` |

### 8. `0x180a43298` (section `.text`)

- `mov rax, [rcx]` @ `0x180a43295` (mov rax, qword ptr [rcx])
- `call qword ptr [rax+0x18]` @ `0x180a43298` (call qword ptr [rax + 0x18])
- In Stage 34 candidate set: False
- CallbackInfo struct-build base: `None`
- Fields covered: (none)

### 9. `0x180a43363` (section `.text`)

- `mov rax, [rcx]` @ `0x180a43360` (mov rax, qword ptr [rcx])
- `call qword ptr [rax+0x18]` @ `0x180a43363` (call qword ptr [rax + 0x18])
- In Stage 34 candidate set: False
- CallbackInfo struct-build base: `rbx`
- Fields covered: 0x0

| offset | field | size | write VA | insn | base |
|--------|-------|------|----------|------|------|
| `0x0` | ClientData | 8 | `0x180a432ef` | `mov qword ptr [rbx], rsi` | `rbx` |

### 10. `0x180a6aeb0` (section `.text`)

- `mov rax, [rcx]` @ `0x180a6aea8` (mov rax, qword ptr [rcx])
- `call qword ptr [rax+0x18]` @ `0x180a6aeb0` (call qword ptr [rax + 0x18])
- In Stage 34 candidate set: False
- CallbackInfo struct-build base: `rbp`
- Fields covered: 0x0, 0x10

| offset | field | size | write VA | insn | base |
|--------|-------|------|----------|------|------|
| `0x0` | ClientData | 8 | `0x180a6ae56` | `mov qword ptr [rbp], r13` | `rbp` |
| `0x10` | ClientAction | 8 | `0x180a6ae48` | `mov qword ptr [rbp + 0x10], r8` | `rbp` |

## Stage 86 sites NOT in Stage 34 candidate set

These exact `[reg+0x18]` dispatches match the Stage-76 two-step pattern but were
filtered out by Stage 34's build-score check (likely because the surrounding struct
build writes do not match the CallbackInfo layout).

- `0x1809ebf09`
- `0x180a0d89a`
- `0x180a0ff96`
- `0x180a28ebe`
- `0x180a31059`
- `0x180a3683c`
- `0x180a43298`
- `0x180a43363`
- `0x180a6aeb0`
- `0x180a8a725`
- `0x180a8b062`
- `0x180a8b465`
- `0x180a8e766`
- `0x180af1f26`
- `0x180af3095`
- `0x180af3b4e`
- `0x180af8ab6`
- `0x180afad46`
- `0x180b07d6a`
- `0x180b07f6b`
- `0x180b0823a`
- `0x180b0846a`
- `0x180b086fd`
- `0x180bab825`
- `0x180bc9b1c`
- `0x180bd75d0`
- `0x180bdc705`
- `0x180c0011b`
- `0x180c00486`
- `0x180c008d6`
- `0x180c00c7b`
- `0x180c00fe6`
- `0x180c01436`
- `0x180c01886`
- `0x180c01c2b`
- `0x180c01eeb`
- `0x180c024d6`
- `0x180c02926`
- `0x180c02d76`
- `0x180c031c6`
