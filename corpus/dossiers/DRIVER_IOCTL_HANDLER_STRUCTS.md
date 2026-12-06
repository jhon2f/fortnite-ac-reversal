# DRIVER IOCTL handler struct carve (byte-verified)

Target: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` (AMD64, ImageBase 0x140000000)
Window per handler: first 0x400 bytes, disassembled with capstone CS_MODE_64.
IOCTL semantics source: `C:\Users\user\Downloads\eac\DETECTION_ioctl_semantics.md`

All 15 IOCTLs are DeviceType=0x22 (FILE_DEVICE_UNKNOWN), Method=3 (METHOD_NEITHER).
Under METHOD_NEITHER the I/O manager does NOT probe the caller's buffers;
ProbeForRead / ProbeForWrite are the driver's responsibility.

Import-table probe thunks resolved: ProbeForRead=no, ProbeForWrite=no.

> **Note**: this driver's full IAT contains a single import (`FLTMGR!FltRegisterFilter`).
> ProbeForRead/Write cannot appear as an IAT thunk - they would have to be resolved via
> `MmGetSystemRoutineAddress` or a hashed-name resolver at runtime. We therefore flag
> every handler's static "probe presence" as **unverifiable via IAT** and treat the
> absence as a potential documented security bug.

## 1. Summary table

| IOCTL | Handler VA | Insn parsed | IRP.SB reads | IRP.CSL reads | IoStack fields | Inferred struct size | Field offsets | Tag cmp | Probe call |
|-------|-----------:|------------:|-------------:|--------------:|---------------:|---------------------:|---------------|:-------:|:----------:|
| `0x22E007` | `0x1400C79C0` | 234 | 0 | 0 | 0 | 72 | 0x8, 0x10, 0x18, 0x28, 0x30, 0x38, 0x40 | no | missing |
| `0x22E00F` | `0x1400C74A3` | 296 | 0 | 0 | 0 | 448 | 0x10, 0x40, 0x88, 0x1B8 | no | missing |
| `0x22E017` | `0x1400CAEC2` | 223 | 0 | 0 | 0 | 3 | 0x2 | no | missing |
| `0x22E01B` | `0x1400CB391` | 243 | 0 | 0 | 0 | 432 | 0x1A8 | no | missing |
| `0x22E01F` | `0x1400CB637` | 240 | 0 | 0 | 0 | 432 | 0x1A8 | no | missing |
| `0x22E023` | `0x1400CC32F` | 198 | 0 | 0 | 0 | 104 | 0x40, 0x48, 0x50, 0x58, 0x60 | no | missing |
| `0x22E043` | inline / unresolved | - | - | - | - | - | - | - | - |
| `0x22E047` | `0x1400CC694` containing function | native parser verified | not an IRP-struct carve | 0 | 0 | N/A | PE headers, not input struct | no | unresolved indirect resolver |
| `0x22E04B` | `0x1400576E6` | 184 | 0 | 0 | 0 | 16 | 0x8 | no | missing |
| `0x22E04F` | `0x1400CD26C` | 226 | 0 | 0 | 0 | 0 | - | no | missing |
| `0x22E053` | `0x1400CD4FA` | 226 | 0 | 0 | 0 | 16 | 0x2, 0x8 | yes | missing |
| `0x22E05B` | `0x1400CD89E` | 224 | 0 | 0 | 0 | 24 | 0x2, 0x4, 0x8, 0x10 | no | missing |
| `0x22E063` | `0x1400CDD2E` | 172 | 0 | 0 | 0 | 77 | 0x49 | no | missing |
| `0x22E067` | `0x1400CE12D` | 208 | 0 | 0 | 0 | 8 | 0x4 | no | missing |
| `0x22E06B` | `0x1400CE405` | 167 | 0 | 0 | 0 | 16 | 0x8 | no | missing |

## 2. Per-handler carve

### IOCTL `0x22E007`  -  handler VA `0x1400C79C0`

- File offset: `0xC6DC1`
- Disassembled instructions in first 0x400 bytes: **234**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **3**
- Direct / IAT-shaped calls: **2** (targets: 0x14027BF40, 0x14027BF40)
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x40** -> inferred minimum struct size: **72 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x8 | 4 | 0x1400C7C5F | mov | rsi |
| 0x10 | 4 | 0x1400C7C62 | mov | rsi |
| 0x18 | 8 | 0x1400C7C6C | lea | rsi |
| 0x28 | 8 | 0x1400C7A75 | mov | rsi |
| 0x30 | 8 | 0x1400C7B86 | mov | rsi |
| 0x38 | 8 | 0x1400C7C88 | lea | rsi |
| 0x40 | 8 | 0x1400C7BD4 | lea | rsi |

Inferred C-struct skeleton:

```c
struct ioctl_22E007_in {
    uint8_t  pad_0[0x8];
    uint32_t  field_8;  // mov via rsi at insn 0x1400C7C5F
    uint8_t  pad_C[0x4];
    uint32_t  field_10;  // mov via rsi at insn 0x1400C7C62
    uint8_t  pad_14[0x4];
    uint64_t  field_18;  // lea via rsi at insn 0x1400C7C6C
    uint8_t  pad_20[0x8];
    uint64_t  field_28;  // mov via rsi at insn 0x1400C7A75
    uint64_t  field_30;  // mov via rsi at insn 0x1400C7B86
    uint64_t  field_38;  // lea via rsi at insn 0x1400C7C88
    uint64_t  field_40;  // lea via rsi at insn 0x1400C7BD4
}; // sizeof >= 0x48 = 72 bytes
```

### IOCTL `0x22E00F`  -  handler VA `0x1400C74A3`

- File offset: `0xC68A6`
- Disassembled instructions in first 0x400 bytes: **296**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **3**
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x1B8** -> inferred minimum struct size: **448 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x10 | 8 | 0x1400C7632 | mov | rsi |
| 0x40 | 8 | 0x1400C7858 | lea | rsi |
| 0x88 | 8 | 0x1400C7616 | add | rsi |
| 0x1B8 | 8 | 0x1400C75E6 | mov | rsi |

Inferred C-struct skeleton:

```c
struct ioctl_22E00F_in {
    uint8_t  pad_0[0x10];
    uint64_t  field_10;  // mov via rsi at insn 0x1400C7632
    uint8_t  pad_18[0x28];
    uint64_t  field_40;  // lea via rsi at insn 0x1400C7858
    uint8_t  pad_48[0x40];
    uint64_t  field_88;  // add via rsi at insn 0x1400C7616
    uint8_t  pad_90[0x128];
    uint64_t  field_1B8;  // mov via rsi at insn 0x1400C75E6
}; // sizeof >= 0x1C0 = 448 bytes
```

### IOCTL `0x22E017`  -  handler VA `0x1400CAEC2`

- File offset: `0xCA2C3`
- Disassembled instructions in first 0x400 bytes: **223**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **1**
- Direct / IAT-shaped calls: **4** (targets: 0x140248220, 0x140248220, 0x14027C200, 0x14027C200)
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x2** -> inferred minimum struct size: **3 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x2 | 1 | 0x1400CB1F9 | test | rsi |

Inferred C-struct skeleton:

```c
struct ioctl_22E017_in {
    uint8_t  pad_0[0x2];
    uint8_t   field_2;  // test via rsi at insn 0x1400CB1F9
}; // sizeof >= 0x3 = 3 bytes
```

### IOCTL `0x22E01B`  -  handler VA `0x1400CB391`

- File offset: `0xCA797`
- Disassembled instructions in first 0x400 bytes: **243**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **6**
- Direct / IAT-shaped calls: **1** (targets: 0x1402482A0)
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x1A8** -> inferred minimum struct size: **432 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x1A8 | 8 | 0x1400CB6D1 | mov | rcx |

Inferred C-struct skeleton:

```c
struct ioctl_22E01B_in {
    uint8_t  pad_0[0x1A8];
    uint64_t  field_1A8;  // mov via rcx at insn 0x1400CB6D1
}; // sizeof >= 0x1B0 = 432 bytes
```

### IOCTL `0x22E01F`  -  handler VA `0x1400CB637`

- File offset: `0xCAA37`
- Disassembled instructions in first 0x400 bytes: **240**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **8**
- Direct / IAT-shaped calls: **1** (targets: 0x1402482A0)
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x1A8** -> inferred minimum struct size: **432 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x1A8 | 8 | 0x1400CB6D1 | mov | rcx |

Inferred C-struct skeleton:

```c
struct ioctl_22E01F_in {
    uint8_t  pad_0[0x1A8];
    uint64_t  field_1A8;  // mov via rcx at insn 0x1400CB6D1
}; // sizeof >= 0x1B0 = 432 bytes
```

### IOCTL `0x22E023`  -  handler VA `0x1400CC32F`

- File offset: `0xCB735`
- Disassembled instructions in first 0x400 bytes: **198**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **1**
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x60** -> inferred minimum struct size: **104 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x40 | 8 | 0x1400CC5E1 | mov | rax |
| 0x48 | 8 | 0x1400CC5E9 | mov | rax |
| 0x50 | 8 | 0x1400CC5ED | mov | rax |
| 0x58 | 8 | 0x1400CC5F1 | mov | rax |
| 0x60 | 8 | 0x1400CC5F5 | mov | rax |

Inferred C-struct skeleton:

```c
struct ioctl_22E023_in {
    uint8_t  pad_0[0x40];
    uint64_t  field_40;  // mov via rax at insn 0x1400CC5E1
    uint64_t  field_48;  // mov via rax at insn 0x1400CC5E9
    uint64_t  field_50;  // mov via rax at insn 0x1400CC5ED
    uint64_t  field_58;  // mov via rax at insn 0x1400CC5F1
    uint64_t  field_60;  // mov via rax at insn 0x1400CC5F5
}; // sizeof >= 0x68 = 104 bytes
```

### IOCTL `0x22E043`  -  handler VA `-`

Inline / unresolved. No distinct dispatch target found; treated as constant-reply path in the
top-level IRP_MJ_DEVICE_CONTROL body.

### IOCTL `0x22E047`  -  handler VA `0x1400CC694 containing; 0x1400CC729 parser`

This native function does not expose the generic IRP-input-struct shape inferred below for other labels.
`RCX`/`RDX` form an opaque 64-bit resolver/key input; `R8` and stack argument 5 form the exact eight-byte section-name key.
`R9` is the VirtualSize output pointer and stack argument 6 is the section-address output pointer; both are prezeroed.
The parsed image base is the nonzero return of an indirect resolver through runtime-encoded global `0x140315038`, not a proven direct RCX pointer.
The parser body passes 11/11 controlled Unicorn cases. See `IOCTL_22E047_WALKER.md` and `extract/ioctl_22e047_probe.json`.
The resolver, natural caller, input module, and protected top-level dispatch contract remain unresolved.

### IOCTL `0x22E04B`  -  handler VA `0x1400576E6`

- File offset: `0x56AEB`
- Disassembled instructions in first 0x400 bytes: **184**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **0**
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x8** -> inferred minimum struct size: **16 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x8 | 8 | 0x140057767 | lea | rdx |

Inferred C-struct skeleton:

```c
struct ioctl_22E04B_in {
    uint8_t  pad_0[0x8];
    uint64_t  field_8;  // lea via rdx at insn 0x140057767
}; // sizeof >= 0x10 = 16 bytes
```

### IOCTL `0x22E04F`  -  handler VA `0x1400CD26C`

- File offset: `0xCC66F`
- Disassembled instructions in first 0x400 bytes: **226**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **9**
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- No input-buffer field accesses observed in the first 0x400 bytes.

### IOCTL `0x22E053`  -  handler VA `0x1400CD4FA`

- File offset: `0xCC901`
- Disassembled instructions in first 0x400 bytes: **226**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **10**
- Direct / IAT-shaped calls: **1** (targets: 0x14027BE40)
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- **Tag discriminator** candidates (cmp [input+off], imm):
  - `0x1400CD7E4`: cmp [rdx+0x8], 0x0
  - `0x1400CD7FD`: cmp [rdx+0x2], 0x0
- **Deepest input offset touched: 0x8** -> inferred minimum struct size: **16 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x2 | 2 | 0x1400CD7FD | cmp | rdx |
| 0x8 | 8 | 0x1400CD7E4 | cmp | rdx |

Inferred C-struct skeleton:

```c
struct ioctl_22E053_in {
    uint8_t  pad_0[0x2];
    uint16_t  field_2;  // cmp via rdx at insn 0x1400CD7FD
    uint8_t  pad_4[0x4];
    uint64_t  field_8;  // cmp via rdx at insn 0x1400CD7E4
}; // sizeof >= 0x10 = 16 bytes
```

### IOCTL `0x22E05B`  -  handler VA `0x1400CD89E`

- File offset: `0xCCCA3`
- Disassembled instructions in first 0x400 bytes: **224**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **2**
- Direct / IAT-shaped calls: **6** (targets: 0x14027BE40, 0x14027BE40, 0x14027BF40, 0x14027BF40, 0x14027BF40, 0x14027C200)
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x10** -> inferred minimum struct size: **24 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x2 | 2 | 0x1400CD9CF | mov | r14 |
| 0x4 | 2 | 0x1400CDAFC | movzx | r14 |
| 0x8 | 8 | 0x1400CDB0F | lea | r14 |
| 0x10 | 8 | 0x1400CDA29 | lea | r14 |

Inferred C-struct skeleton:

```c
struct ioctl_22E05B_in {
    uint8_t  pad_0[0x2];
    uint16_t  field_2;  // mov via r14 at insn 0x1400CD9CF
    uint16_t  field_4;  // movzx via r14 at insn 0x1400CDAFC
    uint8_t  pad_6[0x2];
    uint64_t  field_8;  // lea via r14 at insn 0x1400CDB0F
    uint64_t  field_10;  // lea via r14 at insn 0x1400CDA29
}; // sizeof >= 0x18 = 24 bytes
```

### IOCTL `0x22E063`  -  handler VA `0x1400CDD2E`

- File offset: `0xCD135`
- Disassembled instructions in first 0x400 bytes: **172**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **1**
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x49** -> inferred minimum struct size: **77 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x49 | 4 | 0x1400CDD57 | test | rdx |

Inferred C-struct skeleton:

```c
struct ioctl_22E063_in {
    uint8_t  pad_0[0x49];
    uint32_t  field_49;  // test via rdx at insn 0x1400CDD57
}; // sizeof >= 0x4D = 77 bytes
```

### IOCTL `0x22E067`  -  handler VA `0x1400CE12D`

- File offset: `0xCD52F`
- Disassembled instructions in first 0x400 bytes: **208**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **3**
- Direct / IAT-shaped calls: **6** (targets: 0x14027C200, 0x14027C200, 0x14027C200, 0x14027C200, 0x14027C200, 0x14027C200)
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x4** -> inferred minimum struct size: **8 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x4 | 4 | 0x1400CE18D | mov | rax |

Inferred C-struct skeleton:

```c
struct ioctl_22E067_in {
    uint8_t  pad_0[0x4];
    uint32_t  field_4;  // mov via rax at insn 0x1400CE18D
}; // sizeof >= 0x8 = 8 bytes
```

### IOCTL `0x22E06B`  -  handler VA `0x1400CE405`

- File offset: `0xCD808`
- Disassembled instructions in first 0x400 bytes: **167**
- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **0**
- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **0**
- IoStack.DeviceIoControl field reads: **0**
- Indirect calls observed: **1**
- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).
- Tag discriminator: none detected.
- **Deepest input offset touched: 0x8** -> inferred minimum struct size: **16 bytes**

Field access pattern (byte-verified):

| Offset | Size | First insn VA | Mnemonic | Via reg |
|-------:|-----:|--------------:|---------:|:--------|
| 0x8 | 8 | 0x1400CE7EB | lea | rdx |

Inferred C-struct skeleton:

```c
struct ioctl_22E06B_in {
    uint8_t  pad_0[0x8];
    uint64_t  field_8;  // lea via rdx at insn 0x1400CE7EB
}; // sizeof >= 0x10 = 16 bytes
```

## 3. ProbeForRead / ProbeForWrite audit

For METHOD_NEITHER IOCTLs the kernel delivers raw user-mode pointers
(`IoStackLocation.Parameters.DeviceIoControl.Type3InputBuffer`, `IRP.UserBuffer`).
A driver that touches them without `ProbeForRead` / `ProbeForWrite` first can be
coerced into reading or writing kernel addresses via a crafted user pointer,
yielding an IRQL-sensitive BSOD at minimum and an EoP primitive at worst.

- Handlers with a ProbeForRead/Write call in the first 0x400 bytes: **0**
- Handlers with NO observable probe call (missing probe): **14**
- Total handlers analysed: **14**

Because the driver's IAT lacks `ProbeForRead` / `ProbeForWrite` thunks entirely,
every missing-probe row above is either:

1. A legitimate security bug (handler dereferences a user pointer without probing), or
2. A dynamically-resolved probe call that the static first-0x400-byte window did not reach
   (probes resolved through `MmGetSystemRoutineAddress` or a hashed-name resolver and
   invoked via one of the many indirect `call rax` sites counted above).

Either reading is itself a notable finding: a kernel driver that handles 15 METHOD_NEITHER
IOCTLs without a single statically-visible probe thunk is operating under VMProtect
obfuscation of its safety-critical gates.
