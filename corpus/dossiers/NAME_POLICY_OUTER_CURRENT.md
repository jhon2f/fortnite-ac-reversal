# Current Name-Policy Outer Consumer

Driver SHA256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

## Location and structural identity

The current outer body is `0x1400AC77B..0x1400AD108`. This is not derived by
shifting the older public RVA. It was found through the current record-callback
access and independently matches the expected counter and call structure:

- `0x1400ACCF1`: add to `record+0x28` under the corresponding access predicate.
- `0x1400ACD11`: add to `record+0x2C` under the corresponding access predicate.
- `0x1400ACD2F`: `call qword ptr [r14+0x18]`; the returned EAX is saved in `r14d`.
- `0x1400AD0F1`: `mov eax, r14d` immediately before the common epilogue, providing
  a direct callback-to-return propagation path.

## Current native callback values

The current native access callback `0x1400AA3CE` is:

```asm
and edx, 0x10116
xor eax, eax
cmp edx, 1
adc eax, 1
ret
```

It returns 2 for zero masked access and 1 otherwise. The current unconditional
callback `0x1400AA482` is `mov eax,1; ret`.

## Keyed callback-result gate

The callback result is not compared to a plain immediate 1. The current code does:

```asm
0x1400ACD04: imul ebp, edi, 0xA531E5BA   ; scaled = low32(key * 0xA531E5BA)
...
0x1400ACE5C: mov  eax, r14d             ; callback result
0x1400ACE5F: xor  eax, ebp
0x1400ACE61: cmp  eax, 0x0F599197
0x1400ACE6A: jne  0x1400ACECC           ; skip the helper-call branch
...
0x1400ACEBB: call r10                   ; helper target is runtime-resolved
0x1400ACEBE: xor  ebp, 0x0F599197
0x1400ACEC4: mov  r14d, ebp
```

Exact gate:

```c
scaled = (uint32_t)(key * 0xA531E5BAULL);
if ((callback_result ^ scaled) == 0x0F599197) {
    runtime_helper(...);  // r10 is resolved through runtime globals
    scaled ^= 0x0F599197;
    result = scaled;
}
```

`key` (`edi`) is produced from the incoming second native argument by the
prologue's multiply/shift/xor mixer beginning at `0x1400AC794`. The gate remains
caller-keyed rather than a universal immediate comparison. The concrete FLT
caller's key and gate are resolved below; other callers are not generalized.

## Resolved FLT caller, gate, and helper

The native FLT body calls this outer body at `0x140220796` and `0x14022095F`.
Both encoded targets resolve to `0x1400AC77B` using global `0x140318160`, the
captured FLT salt, and its key. The outer second argument is
`0xD12725A2E287F656`; its mixer produces key `0xD30CB2405AF28BC7` and
`scaled = 0x0F599196`.

For this concrete caller:

| Callback result | `(result ^ scaled) == 0x0F599197` | Outer result |
|---:|---|---:|
| 0 | false | not the gated path |
| 1 | **true** | **1** after the helper call |
| 2 | false | not the gated path |

The formerly unresolved runtime helper is now byte-resolved to PDATA function
`0x1400AD108..0x1400AD875` using global `0x140314EE8` and the recovered outer key.
The earlier candidate is therefore confirmed, not speculative.

The outer result 1 satisfies both FLT deny-helper predicates documented in
`FLT_CONTROLLED_PREOP_BASELINE.md`, producing `STATUS_ACCESS_DENIED`; the examined
FLT branch also uses `FLT_PREOP_COMPLETE`. This closes the static linkage from the
protected callback result to the FLT deny surface. It does not prove live activation
or generalize this concrete key to other callers.

`python extract/probe_flt_name_policy_chain.py` verifies the callsites, formulas,
gate values, and helper target: **29/29 PASS**. Machine evidence:
`extract/flt_name_policy_chain.json`.

## Current extension SHA-1 helpers — native execution proof

The two extension-path calls at `0x1400ACAA1` and `0x1400ACAE5` resolve to:

- Update `0x14001A9D4..0x14001ABE8`, selector `0xB7AB34034609E73A`;
- Final `0x14001ABE8..0x14001AF96`, selector `0x24E997CC9DC3D06E`.

The update receives extension character count (the outer body shifts the UTF-16
byte Length right by 1), its derived selector, hash state, and split input pointer.
Final receives digest output, its distinct selector, and the state. Current initial
state at `0x140313184` is the standard SHA-1 initial-word byte sequence; default
empty digest at `0x1402E1B9C` is SHA1(empty).

`python extract/probe_name_policy_sha1.py` executes the actual native update/final
code for every nonempty extension and uses the verified default for the empty row.
All **41/41** resulting digests match SHA1(UTF-16LE). Seven additional native cases
prove that `BMP`, `Bmp`, `ExE`, `EXE`, and `TXT` hash exactly as their lowercase
records, while `é` and `€` retain their exact input encoding. The current helper
therefore folds ASCII case before SHA-1 rather than being case-sensitive.
Total: **48/48 PASS**. Machine evidence, selectors, and per-input digests:
`extract/name_policy_sha1_current.json`.

## Current Startup parent-path fallback

When no extension record matches, the current native body has a separate deny
fallback. For the recovered FLT key, its gates are exactly:

- callback/no-record result `2`;
- mapped access intersects mutation mask `0x10116`;
- `NamesParsed & 8` (NameInfo `+0x02`);
- non-null ParentDir.Buffer at NameInfo `+0x70`;
- nonzero ParentDir.Length at NameInfo `+0x68`.

The encoded 94-byte source resolves to `0x1402E1BB0`. The first loop performs 23
DWORD decodes with seed `0xC97AAFEA`, multiplier `0x43FD43FD`, increment
`0xC39EC3`, and ROL 3. A second two-byte loop starts at index 92 with XOR state
`0x961F5E5F` and shift 8. The deterministic result is:

```text
\\Microsoft\\Windows\\Start Menu\\Programs\\Startup + UTF-16 NUL
```

The resulting parent-component matcher resolves to current native function
`0x1400AB945..0x1400ABA85`. Its direct boundary test accepts a NUL following code
unit; the keyed backslash arithmetic remains documented but is not generalized to
arbitrary synthetic pointers. A successful fallback match produces outer result 1;
a non-match produces 2.

`python extract/probe_startup_fallback.py` verifies the source, both decode loops,
all fallback gates, and matcher target: **36/36 PASS**. Machine evidence:
`extract/startup_fallback_current.json`. No live path match is claimed.

## Current record layout and counters

Outer R14 is the record base. `0x1400ACC42` sets R13=`record+0x20`, and the deny
helper receives that pointer in RDX, becoming helper RDI. At the callback site,
arg0 is the original NameInfo pointer (R15=R8 at entry, saved at `[rsp+0x38]`, then
passed through RSI/RCX), so `word(arg0+2)` is WDK `NamesParsed`. Arg1 is normalized
access and arg2 is record+0x20; arg3 is the outer sixth native argument and is not
assigned an unproven type.

The helper's direct mutations therefore map to the following current record offsets:

| Record offset | Current evidence / role |
|---:|---|
| `0x00` | 20-byte SHA1(UTF-16LE extension), all 41 recomputed |
| `0x18` | Callback pointer invoked at `0x1400ACD2F` |
| `0x28` | Read-side access counter; add exactly 1 under its predicate |
| `0x2C` | Mutation-side access counter; add exactly 1 under its predicate |
| `0x34` | Deny-helper call counter (helper `[rdi+0x14]`) |
| `0x38` | Retained Name.Length (helper `[rdi+0x18]`) |
| `0x3A` | Retained name capacity (helper `[rdi+0x1A]`) |
| `0x40` | Retained name buffer (helper `[rdi+0x20]`) |
| `0x48` | 64-byte snapshot area based at helper `[rdi+0x28]` |
| `0x88` | Process-context age field (helper `[rdi+0x68]`) |
| `0x8C` | Original desired-access field (helper `[rdi+0x6C]`) |

`python extract/verify_name_policy_records.py` recomputes every digest, verifies
all callback assignments and these native mutations, and proves both counter
increments are 1 for the recovered key: **61/61 PASS**. Machine evidence:
`extract/name_policy_records_current.json`. Roles are cross-checked against the
older captured-build layout; no live counter values are claimed from the on-disk
zero state.
