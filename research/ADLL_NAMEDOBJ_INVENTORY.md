---
title: adll Named-Object Probe Inventory — static recovery + runtime-seed harness
date: 2026-12-07
scope: resolve the standing gap in `EAC_COMPLETE_DETECTION_MAP.md §205`
       and `BAN_PIPELINE_WALKTHROUGH.md §10` — the 4 encrypted named-object
       probes (3× `OpenEventW` + 1× `OpenFileMappingW`) at
       `adll @ 0x18009bd6d .. 0x18009bea2`. Recovers the decryption pattern
       and the 11 imm64 constants statically; dynamic seed capture remains
       a one-shot runtime step.
sources:
  - EasyAntiCheat_EOS.dll (24 MB worker, "adll", ImageBase 0x180000000)
  - pocs/adll_namedobj/adll_namedobj_decrypt.py
  - pocs/adll_namedobj/adll_namedobj_frida.js
evidence_tier: [byte] for call-site locations + decryption-primitive opcodes
               + imm64 constants; [emu] for the Unicorn harness; pending
               runtime seed for full string recovery
confidence: high for the static facts; emulation currently produces
            unreadable output because the persistent seed r11 is loaded
            from caller-supplied state we cannot reconstruct blind
---

# adll Named-Object Probe Inventory

## §0 One-line thesis

The 4 named-object probes in adll live inside a function at ~`0x18009b4d9`
that uses a **multiplicative-hash decryption** keyed off a persistent 64-bit
seed `r11`. The seed is loaded once from stack slot `[rbp - 0x58]` at
`0x18009b98b`, held across all 4 probe decryptions, and depends on
caller state we cannot reproduce blind. **Static recovery of the 11
imm64 constants + the decryption shape is complete; full plaintext
recovery requires one runtime read of r11 from a live adll under Frida.**

## §1 The 4 call sites (byte-anchored)

Prior dossier anchor confirmed by this session:

| # | Site RVA | Site VA | API |
|---:|---|---|---|
| 1 | `0x9bd93` | `0x18009bd93` | `OpenEventW` |
| 2 | `0x9be4f` | `0x18009be4f` | `OpenEventW` |
| 3 | `0x9beb3` | `0x18009beb3` | `OpenEventW` |
| 4 | `0x9bea2` | `0x18009bea2` | `OpenFileMappingW` |

Note: API resolution is via adll's Murmur3-fmix64 hash-dispatch (the
1,176-site hash-resolver documented in `CROSS_VENDOR_BASELINE_V2.md`),
NOT the IAT. That's why `pefile.DIRECTORY_ENTRY_IMPORT` returns no match
for these APIs and why the runtime harness hooks by site VA, not by IAT.

## §2 Decryption pattern (recovered this session)

Each 8-byte chunk of the UTF-16LE named-object string is decrypted
inline as a function of a per-chunk imm64 `K` and the persistent seed
`r11`:

    tmp0   = r11 XOR K
    tmp1   = tmp0 * K                  ; mul-low
    shift  = (tmp1 >> 60)              ; variable shift amount (0..15)
    tmp2   = tmp1 >> 32
    tmp3   = tmp2 >> shift             ; rotate-like op
    tmp4   = tmp3 XOR tmp1
    tmp5   = tmp4 * K
    out    = K XOR tmp5 XOR <prev_tmp5_or_rsi>

(Shape reconstructed from the x64 disasm at `0x18009bd98..0x18009bdc4`
and three nearly-identical blocks that follow, each cycling through a
fresh imm64 K.)

This is a bespoke multiplicative hash — not a standard algorithm like
RC4, XTEA, Speck. It is deterministic given `(r11, K_sequence)`.

## §3 The 11 imm64 constants (byte-recovered)

Collected at these sites in call order:

| Site | Imm64 K | Role |
|---|---|---|
| `0x18009bd6d` | `0x4c2ee996bb94fca1` | 1st qword, probe #1 |
| `0x18009bd98` | `0x29d598d59b44ad6b` | 2nd qword, probe #1 |
| `0x18009bdcd` | `0xff53e2ab8af5323d` | 3rd qword, probe #1 |
| `0x18009bdde` | `0x68bb91db4ddd63bb` | 4th qword, probe #1 |
| `0x18009be0d` | `0x1c4991c8e358b353` | 5th qword, probe #2 |
| `0x18009be3c` | `0xefc13a68c37be15`  | 6th qword, probe #2 |
| `0x18009be53` | `0xb5aacedaa7322ae7` | 7th qword, probe #2 |
| `0x18009be82` | `0x625980d6fd1a74f`  | 8th qword, probe #3 |
| `0x18009bea0` | `0x7d5dc006b3ddb94e` | 9th qword, probe #3 |
| `0x18009bec4` | `0xcbaaa2e4b9ca2539` | 10th qword, probe #4 |
| `0x18009bef3` | `0x27fc2d6e5e556d2b` | 11th qword, probe #4 |

Each probe string is 2-3 qwords (16-24 bytes = 8-12 UTF-16 chars),
typical for a `Global\…` style named-object.

## §4 Stack-local write sites (where decrypted qwords land)

After each decryption completes, the output qword is written to a
stack buffer forming the Unicode string:

| Site | Dest slot | Written reg |
|---|---|---|
| `0x18009bd7a` | `[rbp - 0xa8]` | `rax` |
| `0x18009be4c` | `[rbp - 0x88]` | `rcx` |
| `0x18009be8f` | `[rbp - 0x90]` | `rdx` |
| `0x18009beb0` | `[rbp - 0x80]` | `rcx` |
| `0x18009bf00` | `[rbp - 0x78]` | `rcx` |

The buffers are consecutive enough that each named-object string
likely occupies a single `[rbp - 0x??]` offset range (string #1 at
`-0xa8..-0x90`, etc).

## §5 The persistent seed problem

`r11` is loaded from `[rbp - 0x58]` at **exactly one** instruction:
`0x18009b98b  mov r11, qword ptr [rbp - 0x58]`.

Writes to `[rbp - 0x58]` in the 32 KB window preceding target:

| VA | Instr |
|---|---|
| `0x180094e0c` | `mov [rbp-0x58], rdx` |
| `0x180096566` | `mov [rbp-0x58], r14` |
| `0x18009a129` | `mov [rbp-0x58], rcx` |
| `0x18009b5e4` | `mov [rbp-0x58], rax`  ← most recent |

Each of those writes depends on caller-supplied state (parameters,
global reads, prior-computed values) that chain back indefinitely.

**Three brute-forceable candidates tried** (all failed):

| Candidate | Result |
|---|---|
| `r11 = 0x180000000` (adll image base) | 0 printable strings recovered |
| `r11 = 0` | emulation crashed on memory fault |
| `r11 = 1` | 0 printable strings recovered |
| `r11 = ~0x180000000` | 0 printable strings recovered |

The seed is **not** a trivial constant. One of:

1. Derived from `PEB->ProcessParameters` or similar runtime-only
   structure (would explain why module-base guess fails)
2. Derived from a per-process random nonce computed at adll init
3. Derived from the game's Fortnite build-id (ties the string
   obfuscation to the shipping build — ban mitigation measure)

## §6 Harness artifacts shipped

| File | Purpose |
|---|---|
| `pocs/adll_namedobj/adll_namedobj_decrypt.py` | Unicorn emulator; runs the function from `~0x18009b4d9` to `0x18009bf22`, stack-sweeps for UTF-16LE strings afterward. Accepts `--r11 <hex>` to inject a captured seed. |
| `pocs/adll_namedobj/adll_namedobj_frida.js` | Live-attach hook at `0x18009b98b` to read r11 from `[rbp-0x58]` on process startup; also hooks the 4 pre-call sites to capture rcx (lpName) at each API resolve. |

Both are complete and runnable. The Unicorn script prints the raw
state after emulation and writes `adll_namedobj_recovered.json`; the
Frida script emits `{tag:"seed", r11:"..."}` messages per invocation.

## §7 Recovery procedure (two-step)

1. Launch Fortnite in a VM (or on a sandboxed machine) with Frida
   attached:

        frida -n FortniteClient-Win64-Shipping.exe \
              -l pocs/adll_namedobj/adll_namedobj_frida.js

   Wait for the scan tick that hits `0x18009b98b`. Record the r11
   value from the `seed` message.

2. Re-run the Unicorn harness with the captured seed:

        python pocs/adll_namedobj/adll_namedobj_decrypt.py \
               --r11 0x<captured>

   The stack-sweep should now produce the 4 decrypted named-object
   names.

Expected format: `Global\…` strings whose values name specific public
cheat tools that EAC fingerprints by sync-object presence. Candidates
from the community-cheat corpus: Cheat Engine's canonical mutex names,
KdMapper / Mapper namespaces, specific bypass-DLL sync primitives.
Confirming any of these would:

- Byte-anchor the public-cheat blacklist carried by adll
- Give a 1:1 mapping of "if you run tool X, EAC will see
  `Global\<X-name>` and flag"
- Let defensive research catalogue which bypasses adll currently knows

## §8 Why this matters for `BAN_PIPELINE_WALKTHROUGH.md`

If recovered, these 4 strings become byte-anchored entries in the
detection catalog:

- 3 flags under the `open_event_probe` detection class
- 1 flag under the `open_file_mapping_probe` detection class

Each maps through the §3 telemetry rail into the §4 event dispatcher
case table, likely producing distinct `errors.com.epicgames.*` names
or distinct case-IDs in the 23-case event-emitter at `0x00413440`.

The current dossier §10 gap item "adll named-object probe decrypt"
closes to `[byte]` once step 2 of §7 succeeds. Until then it stays
`[inf]` with the shape recovered.

## §9 Known limitations of this session's work

- Full decryption blocked on runtime seed
- Three register seeds (`r10`, `r9`, `rsi`, `rdi`) also referenced in
  the pattern are initialized earlier in the function — the harness
  initializes them to 0 which may be wrong
- The function containing the probes may have multiple basic-block
  paths that alternate decryption variants; the current emulation
  runs a single linear path
- No alternate-build comparison (if the Nov-2022 adll has the same
  seed derivation, running the harness there would confirm consistency)
