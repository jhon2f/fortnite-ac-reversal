# Top-level IOCTL VMP native bridges

**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`  
**VMENTER:** `0x140433822`  
**Scope:** the existing synthetic top-level IOCTL path, not a live IOCTL request.

## Captured bridge sites

Reproduction:

```bash
vmp-lift.exe devirt EasyAntiCheat_EOS.sys --vmenter 0x140433822 --max-handlers 100
```

The current instrumented run identifies:

| VMP handler | Native call site | Target | RCX, RDX, R8, R9 |
|---|---|---|---|
| `0x1403A06C4` | `0x1403A06D4` | `0x14014FF6F` | `0, 0, 0x6E0EF6515C7010D0, 0` |
| `0x14039FFCB` | `0x14039FFDB` | `0x8962BFAF5BB97D89` | initially `0x1111111111111111, 0, 0x6E0EF6515C7010D0, 0` |

The second target is outside the driver image under the current synthetic state. It is not claimed as a valid native target. Only the first bridge is statically resolved below.

## First native wrapper — `0x14014FF6F..0x140150061`

This PDATA-backed native function hashes its third argument using the recovered EAC mixer:

```c
s = R8;
t = s * 0xFF51AFD7ED558CCD;
k = ((((t >> 32) >> (t >> 60)) ^ t) * 0xFF51AFD7ED558CCD) ^ s;
```

For captured `s = 0x6E0EF6515C7010D0`, `k = 0x16E1723A0C476B42`. All arithmetic is modulo 2^64.

The wrapper resolves three data dependencies:

```c
table = global_0x14031AC38;
index = -(0xED9E169C7CD2A4A1 * k);
call0_arg2 = *(uint64_t *)(table + index);
call0 = global_0x140316390 - 0xAB3BC7AF24F85902 * k;
call1 = global_0x140316398 - 0xCCCB803A342ACDBE * k;
```

The captured-state calculations give:

| Item | Value |
|---|---:|
| Wrapped table-entry address | `0x14032E020` |
| On-disk table-entry value / first callee divisor | `0` |
| First callee | `0x140097D8E` |
| Second callee | `0x140150062` |
| First-callee RCX | `0xAE8DDEA9D0C44927` |
| First-callee RDX / modular base | `0` |

## First callee is modular cube

For its captured selector, `0x140097D8E..0x140097E59` derives:

```text
EAC-hash key       = 0xB6EE75632CE924D9
initial accumulator = 1
exponent mask       = 3
shift count         = 1
loop threshold      = 2
```

The 128-bit `mul`/`div` loop therefore reduces to:

```c
uint32_t first_callee(uint64_t base, uint64_t modulus) {
    return (uint32_t)pow_mod(base, 3, modulus);
}
```

`python extract/probe_ioctl_native_modexp.py` executes the actual native bytes.
All **31/31** base/modulus cases match Python's `pow(base, 3, modulus) & 0xFFFFFFFF`,
including fixed edge cases and 20 deterministic random 64-bit cases. These are
native-helper characterization tests with synthetic nonzero moduli, not a claim
that the live bridge completed.

Because the captured base is zero, this call returns zero and leaves outgoing
RDX zero for every valid nonzero modulus. The second callee consequently receives
RCX=RDX=0 and also returns zero. The wrapper's final shift is 32, producing a zero
wrapper return.

## Exact wrapper terminal state

Executing the complete wrapper with six different nonzero synthetic moduli
(`1, 2, 3, 5, 0xFFFFFFFF, 0xFFFFFFFFFFFFFFC5`) produces this identical state:

| Register | Value |
|---|---:|
| RAX | `0` |
| RCX | `0x0F43D820` |
| RDX | `0` |
| R8 | `0` |
| R9 | `0` |
| R10 | `0` |
| R11 | `0x28ABEC110AC498E5` |

Total probe result: **37/37 PASS**; machine evidence is
`extract/ioctl_native_modexp_probe.json`. VMPLift now applies this proven terminal
state only when the wrapper target and all four captured arguments exactly match.
Other native calls retain their existing behavior.

With those side effects applied, the later bridge's R8 changes from the original
salt to zero, proving propagation, but its target remains
`0x8962BFAF5BB97D89`. The wrapper is therefore ruled out as the cause of that
non-image target. The path remains **27 VIP steps / 26 classified operations**
(`extract/vmplift_ioctl_native_state.log`).

## Original execution blocker

Directly executing the wrapper with the unmodified on-disk table reaches
`0x140150009: call r9` and enters `0x140097D8E`. That callee divides by R8 at
`0x140097E22`/`0x140097E44`; the table supplies zero, causing `UC_ERR_EXCEPTION`
at internal handler index 11. The incomplete direct-execution run has 13
classified operations and is not used as the baseline. No unknown divisor was
silently substituted.

## Second-target producer recovered

Full captures at internal indices 14/15 identify the second target's stack slot and
writer:

1. The call at `0x14039FFDB` reads its target from synthetic VM stack
   `0x7FFFFB58`.
2. Handler 14 (`0x140EA3788`) writes the target at `0x140EA4008` with
   `mov [rcx+rsi], rax`.
3. RAX comes from local `[rbp-0x58]`, produced at `0x140EA38D7` by
   `mov [rbp-0x58], rdx`.
4. A captured context/GPR differential sweep isolates context `+0x1A8` as the only
   tested slot that changes the target. Structural pointer slots and RSP/R12 can
   fault and are not semantic degrees of freedom.

The captured `+0x1A8 = 0xBB5C03405A2DB1D5` produces non-image target
`0x8962BFAF5BB97D89` and next handler `0x14039FFCB`. Zero, one, and several other
mutations instead leave the first bridge address `0x14014FF6F` in the slot and
select `0x1404757EE`. The handler directly compares +0x1A8 against
`0xA86E27F28AC9DCF1`, `0xA86E27F28AC9DCF2`, and `0xCCAD7D10F7A01D2D`.
Intermediate threshold mutations can fault before final dispatch; their partial
slot contents are not claimed as valid transitions.

`python extract/trace_ioctl_second_bridge.py` reproduces the writer and ten
baseline/boundary mutations: **11/11 PASS**. Machine evidence:
`extract/ioctl_second_bridge_trace.json`.

## Remaining requirement

The producer is now located, but the captured +0x1A8 value is synthetic and its
higher-level request meaning is unknown. Genuine input-dependent IOCTL coverage
still requires same-epoch request state; arbitrary mutations that reach a valid
address are not live evidence. No detection or ban verdict is inferred from the
modular-cube helper or this control-flow selection alone.
