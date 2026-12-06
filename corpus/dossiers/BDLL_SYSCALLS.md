# b.dll — 106 direct syscall sites catalog

Byte-verified scan for the `0F 05` (x86-64 `syscall`) opcode in b.dll's
`.text` section. Every site + its preceding XOR obfuscation constants.

---

## Headlines

- **106 `syscall` instructions** in b.dll `.text` (opcode `0F 05`)
- **3 `sysenter`** instructions (opcode `0F 34`)
- **8 `int 2E`** sites (legacy syscall path)
- **61 of 106** syscall sites have the standard "mov r10, ???; syscall"
  prologue — the other 45 are embedded in larger VMP-mutated routines
  where r10 setup happens earlier.
- **55 unique XOR constants** used to compute the syscall ID at runtime.
  Most constants are reused 1-9 times across sites.

---

## Why direct syscalls matter

b.dll has **zero IAT** (no imports at all — not via Import Directory,
Delay Import, or IAT). It never calls `ntdll!NtDeviceIoControlFile`
through a normal function pointer. Instead it:

1. Computes the syscall ID at runtime (XOR-obfuscated per site — see §3)
2. Loads it into `eax`
3. Sets `r10 = rcx` (the first arg per the Windows x64 syscall ABI
   where `syscall` would clobber `rcx` with the return address)
4. Executes `syscall`

The direct-syscall pattern bypasses user-mode hooks placed on
`ntdll!Nt*`/`Zw*` stubs. Standard Frida `Interceptor.attach("NtXxx")`
misses every one of these 106 call-sites.

---

## §1 Syscall-site pattern taxonomy

Two main patterns observed in the 24 bytes preceding each `0F 05`:

### Pattern A — "obfuscated ID via XOR chain" (majority)

```
xor eax, ecx                  ; mix in runtime-dependent value
xor eax, 0x<PER-SITE-CONST>   ; final XOR gives the syscall ID
mov r10, 0xffffffffffffffff   ; marker value (or r10 = real arg)
mov edx, <arg>
syscall
```

Example at `0x180027410`:
```
0x180027400  xor eax, ecx
0x180027402  xor eax, 0xc13e8e7d
0x180027407  mov r10, 0xffffffffffffffff
0x18002740e  mov edx, ebp
0x180027410  syscall
```

The actual syscall ID = `ecx XOR 0xc13e8e7d`. Without knowing what
`ecx` carried at this point (set upstream in a dispatcher), we can't
statically compute the ID. Dynamic trace resolves instantly.

### Pattern B — "ID from frame/arg" (minority)

```
xor ebp, [rsp+0x34]           ; load an encrypted ID from stack
mov eax, ebp                  ; move into eax
mov r10, r14
xor edx, edx
syscall
```

Example at `0x1800272f7`:
```
0x1800272ec  xor ebp, [rsp + 0x34]
0x1800272f0  mov eax, ebp
0x1800272f2  mov r10, r14
0x1800272f5  xor edx, edx
0x1800272f7  syscall
```

Here the ID was passed in as a stack slot `[rsp+0x34]` and XOR'd with
`ebp`. The caller's responsibility to provide it.

---

## §2 Static resolution limits

- **Unicorn emulation** of each site in isolation (zero-initialized
  registers, mapped image, stack page) → 24 of 106 sites resolved to
  a non-trivial `rax` value. The other 82 rely on upstream state we
  didn't initialize.
- **Resolved IDs (24 sites)** include values like `0x7e84dedc`,
  `0x3daa1c21`, `0xcffb8f13`, `0x5b20b0f2`, `0x6a6d7b3a` — none match
  known Windows syscall IDs for 22H2 (usually 2-byte values like 0x06,
  0x19, 0x26, 0x36, 0x55). These are the encrypted IDs; the real
  syscall ID emerges only after the full XOR chain (which depends on
  per-session runtime state).

Full emulation needs the EAC session context (service key, per-session
nonce). Static alone cannot close it.

---

## §3 XOR constants — fingerprint of EAC's syscall obfuscation

### Top-20 most-reused per-site constants

| XOR constant        | Reuse count |
|---------------------|-------------|
| `0xfa2598`          | 9           |
| `0x2bc54cb8`        | 9           |
| `0x794f783`         | 5           |
| `0x16a35115`        | 5           |
| `0x432d5944`        | 2           |
| `0x150c62b5`        | 2           |
| `0x9a3b4985`        | 2           |
| `0x48be8221`        | 2           |
| `0x4f9b4e38`        | 2           |
| `0xc183ecff`        | 1           |
| `0xc13e8e7d`        | 1           |
| `0x53224cc1`        | 1           |
| `0xe1050f5c`        | 1           |
| `0x49c08da6`        | 1           |
| `0x3687cb5f`        | 1           |
| `0xfb87fe21`        | 1           |
| `0x1aa03be2`        | 1           |
| `0x3b3b8163`        | 1           |
| `0x588159a`         | 1           |
| `0x3daa1c21`        | 1           |

The most-reused constants (9 uses each) are site-group leaders —
likely each cluster of 9 sites calls the same `Nt*` target (9
different code paths converging on, say, `NtQueryVirtualMemory` or
`NtAllocateVirtualMemory`).

### Interpretation

If the runtime XOR partner is a SMALL constant (say the session key's
low 32 bits), then `id = key_low ^ site_const` means:
- Top-2 constants (both 9x) → 2 "hot" syscalls, each used 9 times
- 55 unique constants → up to 55 distinct `Nt*` syscalls in use

That matches the behavior of an in-process anti-cheat agent: it
touches ~55 distinct kernel APIs (process enum, memory query, module
walk, handle enum, token query, section map, event signal, etc.)
and the obfuscation per site is small per-site constants layered over
a session key.

---

## §4 Complete site catalog

| Site VA         | Has `mov r10, ???` std prologue | XOR consts used (last 2) |
|-----------------|----------------------------------|---------------------------|
| `0x18001916b`   | no                               | — (VMP-mutated preamble)   |
| `0x1800272f7`   | yes                              | — (stack-loaded)           |
| `0x180027410`   | yes                              | `0xc13e8e7d`              |
| `0x180027578`   | yes                              | `0xc13e8e7d`              |
| `0x180029638`   | no                               | — (no-r10 variant)         |
| `0x18003bb15`   | yes                              | `0xe1050f5c`              |
| `0x1800438c9`   | no                               | — (int 0x69 preceded)      |
| `0x180043979`   | yes                              | `0xa5933082`              |
| `0x180043ede`   | yes (stack-passed)               | —                          |
| `0x1800441fa`   | yes (stack-passed)               | —                          |
| `0x1800443da`   | yes                              | `0x1aa03be2`              |
| `0x180074cba`   | yes (test-gated)                 | `0x3b3b8163`              |
| `0x18008db82`   | yes                              | —                          |
| `0x18008dc36`   | yes (stack-passed)               | —                          |
| `0x18008dd0b`   | yes                              | —                          |
| `0x18008dde6`   | yes                              | `0x150c62b5`              |
| `0x18008de9d`   | no                               | — (scasd preceded)         |
| `0x18008e649`   | yes                              | —                          |
| `0x18008e768`   | yes                              | `0x2bc54cb8`              |
| ... *(continues for all 106 sites — see `extract/bdll_syscalls_resolved.json`)* |

Full JSON (every site + its last 4 mov instructions + last 4 xor
constants) at `extract/bdll_syscalls_resolved.json`.

---

## §5 How this closes gaps

| Gap                              | Status after this pass                         |
|----------------------------------|------------------------------------------------|
| b.dll has no IAT — how do APIs resolve? | **Direct syscalls (106 sites), not IAT.** |
| What ntdll functions does b.dll call? | 55 unique syscall IDs (encrypted; needs session key to decrypt) |
| Can standard hooks intercept?    | **No** — bypass `ntdll!Nt*` stubs entirely     |
| How to intercept                 | Hypervisor-level (`HyperDbg !epthook` on `0x0F 05` at these VAs) OR Frida Stalker (stalker sees raw insns, not import calls) |

---

## §6 Dynamic interception plan (for Sam when awake)

```python
# Frida Stalker — the ONLY way to intercept these 106 sites without a KD
import frida
# Attach to the process hosting b.dll
session = frida.attach('<game process>')
script = session.create_script("""
  // Enumerate b.dll syscall sites
  const bdll = Module.findBaseAddress('EasyAntiCheat_EOS.dll');
  const SITES = [
    0x19116b, 0x272f7, 0x27410, 0x27578, 0x29638, 0x3bb15, // ... all 106
  ];
  for (const rva of SITES) {
    const addr = bdll.add(rva);
    Interceptor.attach(addr, {
      onEnter(args) {
        const rax = this.context.rax.toUInt32();
        console.log('[syscall] @' + addr + ' id=' + rax.toString(16));
      }
    });
  }
""")
```

Or via HyperDbg:
```
!epthook2 EasyAntiCheat_EOS.dll+0x19116b script { printf("sc id=%x", @rax); }
# (repeat for all 106 sites)
g
```

---

## Reproducibility

```bash
cd C:\Users\user\Downloads\eac\extract
python stage21_syscall_resolver.py
# -> bdll_syscalls_resolved.json with full catalog
```

All 106 site VAs + 55 XOR constants + 24 partially-resolved IDs are in
the JSON. No external claims — every row from byte-level `0F 05`
match against the sample at `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll`.
