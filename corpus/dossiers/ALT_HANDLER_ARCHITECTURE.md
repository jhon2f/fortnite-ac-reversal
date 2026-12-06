# EAC Driver — alternate-pool VMP handlers are NOT uniform

Critical architectural finding: the alt-prologue dispatcher (0x14038d2b0) serves 2,865 handlers that have **non-uniform entry patterns** — each alt handler starts with CUSTOM field-reads from `r12` (VM context base).

## Primary vs Alternate contrast

| Attribute | Primary (0x14038d063) | Alternate (0x14038d2b0) |
|---|---|---|
| Handler count | 9,191 | 2,865 |
| Entry template | **UNIFORM** `mov->movabs->add` for all 9,191 | **CUSTOM** per-handler field-reads |
| Per-handler keys | 2 x 64-bit (K1 + K2), all unique | varies per-handler |
| Role | pure VM opcodes (uniform semantic) | orchestrators / glue / complex ops |
| First-handler reuse | 0% (9191/9191 unique) | 0% (2865/2865 unique) |

## Sample alt handlers with custom entry

### `0x14000adc8` — reads 4 r12 fields for a comparison/state op

```asm
mov rcx, [r12 + 0x80]     ; load thread-state field  
mov rsi, [r12 + 0xa0]     ; load secondary context
mov r10, [r12 + 0xe8]     ; load flags
mov rdx, [r12 + 0x118]    ; load working register
xor eax, eax
test r10b, r10b           ; test flags byte
mov edi, 0
cmove rdi, rcx            ; conditional move
mov r8, r10
movabs r9, 0xfffffffff    ; mask constant
```

### `0x14000af30` — reads/writes many fields, has internal `jmp rax` + falls into primary template

```asm
mov rax, [r12 + 0xb8]
mov qword ptr [r12 + 0x190], 0xffffffffffffff58   ; write constant to state
lea rcx, [rax + 0x44f06c]
mov [r12 + 0x198], rcx
add rax, 0x38b1f3
jmp rax                   ; indirect jump to computed target
(fall-through)
mov rax, [r12]            ; THEN picks up primary template
movabs rcx, 0xc6b9839ebe4495e0
add rcx, rax
mov [r12], rcx
```

### `0x14000b1dc` — reads 5+ r12 fields

```asm
mov rax, [r12 + 0x28]
mov rcx, [r12 + 0x80]
mov rdx, [r12 + 0xb8]
mov rsi, [r12 + 0x168]
mov ecx, [rcx + 0x520]
mov rdi, rax
and rdi, 0xffffffffffffff00
inc rdi
test rcx, rcx
cmove rdi, rax
```

## Interpretation

The dual-dispatcher model splits VM work by complexity:

- **Primary (9,191 handlers)**: each handler is a simple VM op (arithmetic, stack push/pop, register move, flag update). All share the same prologue template because they all just need VIP + key material.
- **Alternate (2,865 handlers)**: each handler is a complex orchestrator (conditional branches, multi-field reads, computed jumps, sub-dispatches). They need specialized entry code that primary's uniform template can't express.

Some alt handlers fall through into the primary template after their custom setup (like 0x14000af30), suggesting hybrid paths where a complex alt-op completes with a uniform primary-style key update.

## Key counts

- Primary K1 extracted: 9,090 unique
- Primary K2 extracted: 9,090 unique
- Alt K1/K2: non-uniform entry means no fixed K1/K2 pair to extract
- Total documented per-handler constants: **18,180** (primary pool only; alt pool's constants embedded in specific per-handler bodies)

## r12 field access pattern (seen in alt handlers)

Alt handlers read from `r12 + offset` where the offset is a specific VM context field. Observed offsets so far:

- `0x00` — current VIP
- `0x28` — scratch register A
- `0x80` — thread-state or primary scratch
- `0xa0` — secondary context pointer
- `0xb8` — pointer-to-code or image base
- `0xc0` — dispatcher table base (used in `add rcx, [r12+0xc0]`)
- `0xe8` — flags byte
- `0xf8` — dword register
- `0x118` — working register
- `0x150` — pointer scratch
- `0x168` — pointer scratch
- `0x190` — write-back state A (zeroed by primary template)
- `0x198` — vector result slot (updated by both pools)
- `0x1a0` — next-IP slot

The VM context layout spans at least 0x200 bytes of state at `[r12..r12+0x1a0+]`.
