# EAC Driver — complete handler-exit signature taxonomy

Byte-verified enumeration of every VMProtect handler-exit trampoline in
`EasyAntiCheat_EOS.sys`. Pattern matched (hex):

```
48 8D A4 24 40 FE FF FF    lea rsp, [rsp - 0x1C0]
E8 ?? ?? ?? ??             call  <next_handler_body>
48 83 E4 F0                and rsp, -16
48 83 EC 08                sub rsp, 8
E9 ?? ?? ?? ??             jmp   <dispatcher>
```

For each hit, the 6 instructions **immediately before** the `lea rsp`
form the handler's semantic tail signature (what the VM handler
actually did before entering the shared exit stub).

**Totals**:

- Handler-exit trampolines recovered: **2,173**
- Distinct signature classes: **73**

This corrects an earlier estimate of 2,865 trampolines / 103 classes
which included alternate-dispatcher exits under a different exit-tail
pattern. This file catalogues only the primary-dispatcher footprint.

---

## Top-20 signatures (96.78% coverage)

| Rank | Count | %     | Cumul % | Signature                                  | Inferred VM op class |
|------|-------|-------|---------|--------------------------------------------|----------------------|
| 1    | 900   | 41.42 | 41.42   | `jmp jmp mov call lea call`                | ADD-family or PUSH_REG64 (stack-neutral exit) |
| 2    | 622   | 28.62 | 70.04   | `sub jmp mov call lea call`                | PUSH_IMM / PUSH_REG (leading `sub VSP, N` reserves stack slot) |
| 3    | 267   | 12.29 | 82.33   | `mov jmp mov call lea call`                | POP_REG / MOV-to-vcontext (final store into VREG slot before dispatch) |
| 4    | 60    | 2.76  | 85.09   | `call movabs mov and sub jmp`              | VMCALL / VMENTER glue (native call + handler-table base + and/sub key update) |
| 5    | 41    | 1.89  | 86.98   | `lea ret mov call lea call`                | JCC conditional branch (textbook VMP `lea` + `ret` target-select) |
| 6    | 36    | 1.66  | 88.63   | `movabs mov and sub jmp jmp`               | VMRET / indirect VMJMP (pops VIP from vstack, key updates, indirect branch) |
| 7    | 28    | 1.29  | 89.92   | `mov and sub jmp jmp jmp`                  | Direct VMJMP (key rotation + multi-level jmp, no table lookup) |
| 8    | 24    | 1.10  | 91.03   | `ret jmp mov call lea call`                | JCC-variant OR PUSHFQ/POPFQ (ret outside 6-mnemonic window) |
| 9    | 18    | 0.83  | 91.85   | `and sub jmp jmp jmp jmp`                  | Indirect VMJMP (longer key-rotation chain) |
| 10   | 16    | 0.74  | 92.59   | `call lea call and sub jmp`                | VMCALL variant (shorter mnemonic depth) |
| 11   | 14    | 0.64  | 93.24   | `add add in mov jmp jmp`                   | Port-read VM op (`in` reads an IO port — hardware probing) |
| 12   | 13    | 0.60  | 93.83   | `xor mov mov jmp mov jmp`                  | XOR-class arithmetic |
| 13   | 11    | 0.51  | 94.34   | `jmp jmp jmp jmp jmp jmp`                  | Chain-jump dispatcher (6-level deep) |
| 14   | 11    | 0.51  | 94.85   | `int jmp mov call lea call`                | INT3 / INT1 — intentional breakpoint as VM control signal (anti-debug) |
| 15   | 9     | 0.41  | 95.26   | `sub jmp jmp jmp jmp jmp`                  | Chain-jump variant |
| 16   | 8     | 0.37  | 95.63   | `add in mov jmp jmp jmp`                   | Port-read (shorter prefix) |
| 17   | 8     | 0.37  | 96.00   | `jmp jmp mov call lea ret`                 | Return-from-handler (not re-entering dispatcher) |
| 18   | 6     | 0.28  | 96.27   | `pause jmp mov call lea call`              | Spin-wait variant (`pause` for SMT-friendly spin) |
| 19   | 6     | 0.28  | 96.55   | `lea call and sub jmp jmp`                 | Native-call-with-key-update |
| 20   | 5     | 0.23  | 96.78   | `mov jmp jmp jmp jmp jmp`                  | Chain-jump prefix variant |

---

## Long tail (53 classes covering 3.22%)

Classes 21-73 cover rare / specialized ops. Notable entries:

| Count | Signature                                       | Notes                                                 |
|-------|--------------------------------------------------|-------------------------------------------------------|
| 4     | `sub jmp lea mov jmp jmp`                       | Stack-pointer adjust + fetch sequence                 |
| 3     | `mov mov pushfq pop mov jmp`                    | **PUSHFQ** — VM FLAGS read into vcontext              |
| 3     | `mov call lea ret jmp jmp`                      | Call-and-return handler (sub-routine exit from VM)    |
| 3     | `jmp mov call lea ret jmp`                      | Variant of #23                                        |
| 2     | `in mov jmp jmp jmp jmp`                        | **IN** — hardware port read                           |
| 2     | `wrmsr jmp mov call lea call`                   | **WRMSR** — kernel MSR write (anti-hypervisor probe!) |
| 2     | `pop mov jmp jmp jmp jmp`                       | POP flavor                                            |
| 2     | `jmp mov jmp jmp jmp jmp`                       | Micro-chain                                           |
| 2     | `test add add in mov jmp`                       | Port-read with pre-flag-test                          |
| 2     | `mov xor mov jmp mov jmp`                       | XOR variant (ordering different from #12)             |

The remaining 43 singleton classes each represent a single bespoke
handler — either an uncommon instruction width/addressing combo or a
one-off anti-analysis trap (self-modifying code, `rdtsc`, `cpuid`,
`sidt`, `sldt`, etc.) that the VM uses sparingly.

---

## What the top-3 signatures tell us

- **#1 `jmp jmp mov call lea call` (41.42%)** — The handler body did
  ALU work (ADD, SUB, XOR, NOT, etc.) via register-register operations
  and dispatched to the next handler. No stack-pointer motion.
- **#2 `sub jmp mov call lea call` (28.62%)** — The handler pushed
  something onto the VM stack (either an immediate from the VIP
  stream, or a VM register value). The leading `sub VSP, N` reserves
  the slot. 28.62% of all VM ops are PUSHes — extremely high, which
  matches the stack-machine design of VMProtect 3.x.
- **#3 `mov jmp mov call lea call` (12.29%)** — The handler popped
  from the VM stack or did a direct MOV-to-vcontext. Finalizes an ALU
  result into a VM register slot.

Together these three classes account for **82.33% of all handler
trampolines**. The remaining 17.67% are the actually-interesting ops:
conditional branches (#5, #8), VM calls (#4, #10), direct jumps
(#7, #9), arithmetic variants (#12), and hardware-interaction ops
(#11, #14, #16, #26).

---

## Why this matters

1. **73 classes, not 103, not "thousands"** — the true semantic surface
   of the EAC VM's primary dispatcher is small. If you lift each of
   the 73 class-representative handlers once, you have the complete
   semantic alphabet.
2. **The hot classes are ALU + stack, not crypto** — the VM is
   general-purpose. Crypto (SHA-256, HWID hashing) is invoked via
   **native call-outs** (class #4 `call movabs mov and sub jmp`,
   60 occurrences), not re-implemented in VM ops.
3. **`int`, `wrmsr`, `in` presence** — the VM intentionally exposes
   privileged kernel-mode hardware ops as VM ops (not as pure
   arithmetic). This means some scanner routines touch hardware
   state directly: port I/O (`in`), MSR writes (`wrmsr`), and
   `int`-based breakpoint traps.
4. **`pause` (class #18)** — SMT-friendly spin-wait in the VM; the
   scanner has busy-wait loops (probably polling detection queues or
   IRQ latency fences).

---

## Reproducibility

```python
import pefile, capstone, re
pe = pefile.PE(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys', fast_load=True)
raw = open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys', 'rb').read()
EXIT = re.compile(bytes.fromhex('488da42440feffff') + b'\\xe8....\\x48\\x83\\xe4\\xf0\\x48\\x83\\xec\\x08\\xe9....', re.DOTALL)
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
# Walk each hit, disasm the 60 bytes before, take last-6-mnemonic tuple.
# Group into Counter, report top-30. Full taxonomy in handler_exit_classes.json.
```

Full 73-class table is persisted at
`extract/handler_exit_classes.json` (every signature + sample VA +
disasm snippet for each class).
