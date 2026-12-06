# EAC driver — alt-pool chain re-walk with Stage-99 formula (Stage 117)

> **AUDIT NOTE (2026-12-04):** Any re-walk below computed with base `0x14004DCC3` is suspect: that constant is byte-refuted. Sample bytes: alt seed sub @0x14038d3bb = `mov rax, 0xFFC76AA2` (−0x38955E), retaddr 0x14038d321 → base **0x140003DC3**. See `audit/dispatcher_base_check.json` and `_AUDIT_REPORT.md`.

Static re-walk of all 12,674 alt first-handler seeds using the alt-dispatcher K-formula that Stage 99 recovered from the decrypted dispatcher assembly:

```
next_VA = K3 + (K1 + VIP + 0x14004dcc3)
VIP0    = caller_RAX_at_VMENTER       (fallback: 0)
```

Stages 32 and 62 enumerated 70 (base, formula, VIP-mode) combinations but did NOT try base `0x14004dcc3`, so every chain terminated in `off_graph` at hop 1. This stage verifies whether the Stage-99 base finally yields productive walks.

## Inputs

- Alt first-handler seed VAs (unique anchor targets): **12674**
- Alt handlers with K-triple extracted:               **9566**
- VMP LONG handler VAs:                               **161**
- Primary handler VA set:                             **9064**
- Max hops per chain:                                 **50**
- Seeds with statically resolved caller_RAX:          **9232**
- Seeds using VIP0=0 fallback:                        **3442**

## Walk outcome summary

- chains walked:                     **12674**
- chains reaching LONG handler:      **0**
- chains reaching primary handler:   **9064**
- chains cleanly terminated:         **0**
- max chain length observed:         **1**

- improvement vs Stage 32/62 (both 0 reached): **+0**

### Secondary VIP-update mode (`VIP stays constant`) for comparison

- chains reaching LONG:       **0**
- chains reaching primary:    **9064**
- chains cleanly terminated:  **0**
- max chain length:           **1**

## Chain-length distribution

| Chain length | Count |
|---:|---:|
| 1 | 12674 |

## Termination reasons

| Reason | Count |
|---|---:|
| `off_graph` | 9566 |
| `no_k_triple` | 3108 |

## 10 sample full-path chains

Legend: `[LONG]` = VMP LONG handler, `[PRIM]` = primary handler VA, no tag = alt handler.

- **seed #1** `0x14000ad87`  | VIP0=`0xc95e1a9da8236` | reason=`off_graph` | len=**1** | LONG=`False` | PRIM=`True`
    - path: 0x14000ad87[PRIM]
- **seed #2** `0x14000adc8`  | VIP0=`0x0` | reason=`no_k_triple` | len=**1** | LONG=`False` | PRIM=`False`
    - path: 0x14000adc8
- **seed #3** `0x14000aedd`  | VIP0=`0x2acab3aeac9c6903` | reason=`off_graph` | len=**1** | LONG=`False` | PRIM=`True`
    - path: 0x14000aedd[PRIM]
- **seed #4** `0x14000af30`  | VIP0=`0x0` | reason=`no_k_triple` | len=**1** | LONG=`False` | PRIM=`False`
    - path: 0x14000af30
- **seed #5** `0x14000af5b`  | VIP0=`0xa60a46fd6decc707` | reason=`off_graph` | len=**1** | LONG=`False` | PRIM=`True`
    - path: 0x14000af5b[PRIM]
- **seed #6** `0x14000b044`  | VIP0=`0xf5cd1d97a42a83dd` | reason=`off_graph` | len=**1** | LONG=`False` | PRIM=`True`
    - path: 0x14000b044[PRIM]
- **seed #7** `0x14000b085`  | VIP0=`0xc61a11b3503955fe` | reason=`off_graph` | len=**1** | LONG=`False` | PRIM=`True`
    - path: 0x14000b085[PRIM]
- **seed #8** `0x14000b107`  | VIP0=`0xbd185b1d2e75b608` | reason=`off_graph` | len=**1** | LONG=`False` | PRIM=`True`
    - path: 0x14000b107[PRIM]
- **seed #9** `0x14000b15a`  | VIP0=`0x1f33b1c4b3d07099` | reason=`off_graph` | len=**1** | LONG=`False` | PRIM=`True`
    - path: 0x14000b15a[PRIM]
- **seed #10** `0x14000b19b`  | VIP0=`0x1c3009a468257240` | reason=`off_graph` | len=**1** | LONG=`False` | PRIM=`True`
    - path: 0x14000b19b[PRIM]

## Methodology notes

1. Seed set = every unique target of the 9-byte alt post-call anchor `48 83 e4 f0 48 83 ec 08 e9 <rel32>` in exec sections.
2. `(K1,K2,K3)` for each handler = the LAST three `movabs r64, imm64` immediates preceding `jmp reg` in the handler body (same rule as Stage 18).
3. `caller_RAX_at_VMENTER` is best-effort: we disassemble up to 48 bytes before the anchor site, and if a `mov rax/eax, imm` or `xor rax/eax, rax/eax` appears, we use that value. Otherwise `VIP0 = 0`.
4. Next-hop set = alt-set (12,674) ∪ LONG-set (161) ∪ primary-set (9064). Off-graph next_VA terminates the chain.
5. VIP is NOT updated by the K formula; the handler body mutates it. Under the static degenerate interpretation VIP stays constant for the whole walk.
