# DriverEntry handlers 97–98 — native transition

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**Handler 97:** `0x1401145A2`  
**Final instruction:** `0x1401145E1: jmp rax`  
**Capture:** `extract/driverentry_handler97_full_state.bin` plus stack, image, and extra-page companions

## Handler 97 result

For `input0 = qword [initial_r12+0x00]`, arithmetic is modulo 2^64:

```text
rolling_key = input0 + 0xEC08179A6AE16B24
slot_198    = input0 + 0x08FE517F77401589
slot_1B0    = 0
next        = input0 + 0xF192FE9DB953AC81
```

This is a ten-instruction native dispatcher. Static instructions directly prove:

```asm
mov rax, [r12]
movabs rcx, 0xEC08179A6AE16B24
add rcx, rax
mov [r12], rcx                  ; rolling_key
movabs rdx, 0x08FE517F77401589
add rdx, rax
mov [r12+0x198], rdx
add rcx, [r12+0xC0]             ; dispatcher base
movabs rax, 0x058AE7020E72039A
add rax, rcx
jmp rax
```

With captured dispatcher base `0x140003DC3`, that sequence is algebraically the
`next` formula above. `slot_1B0` is not written by these instructions and remains
at its captured zero value.

Baseline:

```text
input0   = 0x0E6D016386E573C6
slot_198 = 0x176B52E2FE25894F
slot_1B0 = 0
next     = 0x140392047
```

The baseline next matches VMPLift exactly. Generic Unicorn differential checks
pass 8/8 for slot198, slot1B0, and next with zero faults or mismatches.

## Handler 98 classification

`0x140392047` is only `jmp 0x1404D5D66`, a direct continuation to handler 99.
It needs no separate semantic lift.

## Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python extract/lift_captured_handler.py `
  --entry 0x1401145A2 --final-jmp 0x1401145E1 --next-reg rax `
  --state extract/driverentry_handler97_full_state.bin `
  --input-offset 0 --expected-next 0x140392047 `
  --output extract/driverentry_handler97_formula.json
```

Expected: `PASS steps=10 validated=8 faulting=0 outputs=3`. Machine output:
`extract/driverentry_handler97_formula.json`.

## Scope

Exact for this captured synthetic transition plus the directly disassembled native
instructions. No other instances or live-driver states are claimed.
