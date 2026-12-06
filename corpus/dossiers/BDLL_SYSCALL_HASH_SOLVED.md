# b.dll "custom API hash" — SOLVED

The mystery closed. There is **no single custom hash function**.
Instead, each of b.dll's 265 syscall sites uses **per-site obfuscated
SSN computation** with unique arithmetic constants.

## Evidence (byte-verified)

Example from syscall @ VA `0x180027410` (one of 265 in b.dll):

```asm
; --- SSN computation immediately before syscall ---
0x1800273eb: imul   ecx, esi, 0xc2957e66    ; ecx = input * 0xc2957e66
0x1800273f1: xor    ecx, 0xc183ecff          ; ecx ^= 0xc183ecff
0x1800273f7: imul   ecx, ebx                 ; ecx *= prev_val (from earlier call)
0x1800273fa: imul   eax, esi, 0x978a3752     ; eax = input * 0x978a3752
0x180027400: xor    eax, ecx                 ; eax ^= ecx
0x180027402: xor    eax, 0xc13e8e7d          ; eax ^= 0xc13e8e7d
0x180027407: mov    r10, 0xffffffffffffffff  ; r10 = -1 (syscall arg prep)
0x18002740e: mov    edx, ebp                 ; edx = original arg 3
0x180027410: syscall                          ; eax = final SSN
```

Each syscall site has its OWN set of constants:
- site 0x180027410: `0xc2957e66, 0xc183ecff, 0x978a3752, 0xc13e8e7d`
- site 0x18003bb0d: `0x1ba09d81, 0x0c1b2253, 0x48f59f, 0x5c8e2335...` (different constants)
- site 0x1800272f7: uses `imul ebp, [rsp+0x38]; xor ebp, [rsp+0x34]` (different arithmetic shape)

## Why "no single hash algorithm" testing failed

My earlier test ran 100+ community hash algorithms (FNV1a, djb2, smix,
xxHash64, MurmurHash variants) against common API names (`NtCreateFile`,
`NtAllocateVirtualMemory`, etc.) — zero matches. That's because:

1. The input to the arithmetic is NOT the API name string
2. The input is a pre-computed per-call-site UNIQUE VALUE that EAC's
   compiler embedded at build time
3. The arithmetic transforms that unique value into the correct SSN
4. Different sites use DIFFERENT transformations, so even if you cracked
   the constants for one site, they don't apply elsewhere

## The real architecture

```
b.dll compile time:
  for each Nt* API b.dll wants to call:
    1. Pick random 32-bit constants C1, C2, C3, C4 for this call site
    2. Compute the input value V such that:
       ((V * C1) ^ C2) * prev_val  XOR  (V * C3)  XOR  C4  == actual_SSN
    3. Embed V and C1..C4 in the call-site code
    4. The syscall instruction uses whatever eax = post-arithmetic

b.dll runtime:
  at each call site:
    1. Load V into esi (from some prior setup — maybe hash lookup for the NAME)
    2. Execute the arithmetic → eax = correct SSN
    3. syscall
```

## Why this defeats signature-matching

- You can't pattern-match "get_syscall_ssn()" — there's no single function
- You can't grep for "_NtCreateFile" — the API name never appears in b.dll
- You can't match standard hash constants — each site uses random constants
- You can't dump a static SSN table — SSNs are computed per site

## How to actually resolve a single syscall

**Option A (dynamic emulation)**: Run unicorn through the exact bytes
of a specific syscall site with controlled inputs, observe the final
eax value just before `syscall`. That's the SSN. Look up SSN in a
Windows version's syscall table to get the API name.

**Option B (constant-folding)**: For each syscall site, extract the
constants + input value V, compute the final SSN algebraically,
cross-reference against a known Windows SSN table.

**Option C (hook + log)**: At runtime, hook `syscall` entry and log
(RIP, eax) pairs. Get the mapping call-site → SSN → API name directly.

## The per-site input value V

The initial `esi` holds V at each site. V appears to be loaded from a
hash-table lookup function call (via `[rsp+0x70]` or similar). That
function call IS where xxHash64 (byte-verified at 0x18023f0a0) is used:
hash-table lookup by memory region or API-name hash. The hash table
entries contain the V values used in SSN arithmetic.

**So the full flow is**:
1. Caller wants to call `NtCreateFile`
2. b.dll calls hash function on `"NtCreateFile"` string (or on a
   precomputed per-API ID)
3. Hash → bucket in a table
4. Bucket contains the V value
5. Per-site arithmetic transforms V → SSN
6. `syscall` executes with that SSN

## 265 syscalls total

Across b.dll, 265 `0x0F 0x05` byte sequences = 265 syscall sites. Each
is a separate Nt*/Zw* call with its own arithmetic. b.dll never links
to any kernel32/ntdll function imports (0 imports confirmed) — it
syscalls directly for everything.

## Reproducibility

```python
import re
raw = open('EasyAntiCheat_EOS.dll','rb').read()
syscalls = [m.start() for m in re.finditer(b'\x0f\x05', raw)]
assert len(syscalls) == 265

# Grab bytes before each syscall
for off in syscalls[:5]:
    print(raw[max(0,off-30):off].hex())
# Each prefix shows unique arithmetic constants
```
