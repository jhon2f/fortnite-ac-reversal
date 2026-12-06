# DEVIRT_TARGET_CHAINS — Driver (EasyAntiCheat_EOS.sys)

Three chains selected from `extract/all_driver_chains.json` for symbolic-execution-based devirtualization per fuse's approach.

Byte-verified against `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`.

## Environment

| Tool     | Status | Notes                                                    |
|----------|--------|----------------------------------------------------------|
| triton   | OK     | installed via `triton-library` (1.0.0rc4, win_amd64)     |
| miasm    | OK     | preinstalled                                             |
| angr     | OK     | installed; required `pycparser==3.11` pin                |
| z3       | OK     | bundled with angr / preinstalled                         |
| unicorn  | OK     | 2.1.4                                                    |
| capstone | OK     | 5.0.6                                                    |

## PE layout (driver)

- Image base: `0x140000000`
- `.text`      VA `0x140001000..0x14027c463`  file `0x400..0x27b863`
- (unnamed)    VA `0x14038d000..0x142c45fff`  file `0x33a800..0x2bf37ff`  (the big VM payload section)

## VMENTER prologue template (byte-exact, 40 bytes)

```
48 8d a4 24 40 fe ff ff     lea  rsp, [rsp-0x1C0]
e8 ?? ?? ?? ??              call <dispatcher = 0x14038D063>
48 b8 ?? ?? ?? ?? ?? ?? ?? ??  movabs rax, <seed>
49 89 04 24                 mov  [r12], rax          ; VIP := seed
48 83 e4 f0                 and  rsp, -0x10
48 83 ec 08                 sub  rsp, 8
e9 ?? ?? ?? ??              jmp  <first_handler>
```

The dispatcher call (`0x14038D063`) returns execution back to the next instruction after the call, i.e. the `movabs rax, <seed>` — so the dispatcher's purpose is to establish the VM context (save callee-saved regs, set up r12 = VIP pointer, etc.). The seed is then written to `[r12]`, stack is aligned, and control jumps into the handler chain. All three first_handlers begin with `49 8b 04 24` = `mov rax, [r12]` (fetch VIP).

## Targets

### 1. shortest_natural — `0x14041BF98`

| Field              | Value                                   |
|--------------------|-----------------------------------------|
| VMENTER VA         | `0x14041BF98`                           |
| File offset        | `0x3C9798`                              |
| Seed               | `0x950CD9E11932A8F7`                    |
| Dispatcher         | `0x14038D063`                           |
| First handler VA   | `0x140095216`                           |
| Expected insns     | 271                                     |
| Transitions        | 2                                       |
| Natural exit       | yes                                     |

Prologue raw bytes:
```
48 8d a4 24 40 fe ff ff
e8 be 10 f7 ff
48 b8 f7 a8 32 19 e1 d9 0c 95
49 89 04 24
48 83 e4 f0
48 83 ec 08
e9 56 92 c7 ff
```
First-handler leading bytes (16): `49 8b 04 24 48 b9 25 a9 51 62 11 b2 b3 2e 48 01`

### 2. medium_natural — `0x1403C5386`

| Field              | Value                                   |
|--------------------|-----------------------------------------|
| VMENTER VA         | `0x1403C5386`                           |
| File offset        | `0x372B86`                              |
| Seed               | `0x9281B3F79BCD726C`                    |
| Dispatcher         | `0x14038D063`                           |
| First handler VA   | `0x142680F2E`                           |
| Expected insns     | 1000                                    |
| Transitions        | 1                                       |
| Natural exit       | yes                                     |

Prologue raw bytes:
```
48 8d a4 24 40 fe ff ff
e8 d0 7c fc ff
48 b8 6c 72 cd 9b f7 b3 81 92
49 89 04 24
48 83 e4 f0
48 83 ec 08
e9 80 bb 2b 02
```
First-handler leading bytes (16): `49 8b 04 24 48 b9 f5 f4 1e 0c a6 71 c3 17 48 01`

### 3. driver_entry — `0x14046E812`

| Field              | Value                                   |
|--------------------|-----------------------------------------|
| VMENTER VA         | `0x14046E812`                           |
| File offset        | `0x41C012`                              |
| Seed               | `0x43DFAAD29144AE98`                    |
| Dispatcher         | `0x14038D063`                           |
| First handler VA   | `0x142517718`                           |
| Expected insns     | 1973                                    |
| Transitions        | 3                                       |
| Natural exit       | yes (loop-dominated — reference target) |

Prologue raw bytes:
```
48 8d a4 24 40 fe ff ff
e8 44 e8 f1 ff
48 b8 98 ae 44 91 d2 aa df 43
49 89 04 24
48 83 e4 f0
48 83 ec 08
e9 de 8e 0a 02
```
First-handler leading bytes (16): `49 8b 04 24 48 b9 20 fa 7b e4 90 49 cc b8 48 01`

## Byte-verification checks (all passed)

For each target:
- bytes `[0x00..0x08)` == `48 8D A4 24 40 FE FF FF`                         (lea rsp,[rsp-0x1C0])
- byte  `[0x08]`       == `E8`                                              (call rel32)
- `va + 0x08 + 5 + sxt(rel32)` == `0x14038D063`                             (dispatcher match)
- bytes `[0x0D..0x0F)` == `48 B8`                                           (movabs rax, imm64)
- qword `[0x0F..0x17)` == the JSON-recorded seed                            (seed match)
- bytes `[0x17..0x1B)` == `49 89 04 24`                                     (mov [r12], rax)
- bytes `[0x1B..0x1F)` == `48 83 E4 F0`                                     (and rsp, -0x10)
- bytes `[0x1F..0x23)` == `48 83 EC 08`                                     (sub rsp, 8)
- byte  `[0x23]`       == `E9`                                              (jmp rel32)
- `va + 0x23 + 5 + sxt(rel32)` resolves inside the PE                       (first_handler in-image)
- First handler opens with `49 8B 04 24` (`mov rax, [r12]` = VIP fetch)

## Next step

For each target, start from the first_handler VA, step x86-64 instructions one at a time (capstone), and feed them into a symbolic executor (triton `TritonContext`, X86_64) with:
- all registers symbolized (`r12` = VIP pointer, `rsp` the aligned stack, GPRs, flags);
- a symbolic memory model for `[r12-N..r12+N]` representing the VIP tape;
- the seed concretized as the initial `*r12` only if required for byte-accurate dispatch, otherwise left symbolic.

Record every register/memory write as an SSA assignment; opt-pass as per fuse's list (constant fold, DCE, CSE, GVN, MBA deobfuscation). Terminate when the chain hits its natural exit (ret / jmp outside the VM region) at the recorded insn count.
