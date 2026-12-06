# EOSSDK OnClientActionRequired Callback Carve (Stage 20)

- DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- ImageBase: `0x180000000`
- AntiCheatServer vtable (Stage 10): `0x181bb4b80`
- `AddNotifyClientActionRequired` impl (slot 0x10): `0x180a28920`
- Notify-manager singleton (SDK-wide): `0x182d41b68`
- **Holder vtable pinned at**: `0x181bb55e8` (section `.rdata`)

## 1. Holder vtable slot table

Reading up to 32 qword slots; stopping once a slot points outside `.text`.

| idx | offset | slot_va | fn_va | section | head_mnem | stub? | ret-imm? | delete/free? |
|-----|--------|---------|-------|---------|-----------|-------|----------|--------------|
| 0 | 0x0 | `0x181bb55e8` | `0x181a6e1a8` | .text | jmp | Y | N | N |
| 1 | 0x8 | `0x181bb55f0` | `0x180a28d00` | .text | lea | N | N | N |
| 2 | 0x10 | `0x181bb55f8` | `0x180a28eb0` | .text | push | N | N | N |
| 3 | 0x18 | `0x181bb5600` | `0x180a2b620` | .text | mov | N | N | N |
| 4 | 0x20 | `0x181bb5608` | `0x181a6e1a8` | .text | jmp | Y | N | N |
| 5 | 0x28 | `0x181bb5610` | `0x180a2d1b0` | .text | lea | N | N | N |
| 6 | 0x30 | `0x181bb5618` | `0x180a28eb0` | .text | push | N | N | N |
| 7 | 0x38 | `0x181bb5620` | `0x180a35b20` | .text | mov | N | N | N |
| 8 | 0x40 | `0x181bb5628` | `0x180a35fb8` | .text | movsxd | N | N | N |
| 9 | 0x48 | `0x181bb5630` | `0x180a35f4c` | .text | movsxd | N | N | N |
| 10 | 0x50 | `0x181bb5638` | `0x180a35ecc` | .text | movsxd | N | N | N |
| 11 | 0x58 | `0x181bb5640` | `0x180a35d7c` | .text | movsxd | N | N | N |
| 12 | 0x60 | `0x181bb5648` | `0x180a35fe4` | .text | movsxd | N | N | N |
| 13 | 0x68 | `0x181bb5650` | `0x180a35fd8` | .text | movsxd | N | N | N |
| 14 | 0x70 | `0x181bb5658` | `0x180a35c24` | .text | movsxd | N | N | N |
| 15 | 0x78 | `0x181bb5660` | `0x180a35c24` | .text | movsxd | N | N | N |
| 16 | 0x80 | `0x181bb5668` | `0x180a35c80` | .text | movsxd | N | N | N |
| 17 | 0x88 | `0x181bb5670` | `0x1809db1d0` | .text | ret | N | Y | N |
| 18 | 0x90 | `0x181bb5678` | `0x1809db1d0` | .text | ret | N | Y | N |
| 19 | 0x98 | `0x181bb5680` | `0x1809db9b0` | .text | mov | N | N | N |
| 20 | 0xa0 | `0x181bb5688` | `0x1809dc520` | .text | push | N | N | N |
| 21 | 0xa8 | `0x181bb5690` | `0x1809db9b0` | .text | mov | N | N | N |
| 22 | 0xb0 | `0x181bb5698` | `0x180a16370` | .text | mov | N | N | N |
| 23 | 0xb8 | `0x181bb56a0` | `0x180a28d10` | .text | add | N | N | N |
| 24 | 0xc0 | `0x181bb56a8` | `0x1809dbeb0` | .text | push | N | N | N |
| 25 | 0xc8 | `0x181bb56b0` | `0x180a291a0` | .text | add | N | N | N |
| 26 | 0xd0 | `0x181bb56b8` | `0x1809dbeb0` | .text | push | N | N | N |
| 27 | 0xd8 | `0x181bb56c0` | `0x181a6e1a8` | .text | jmp | Y | N | N |
| 28 | 0xe0 | `0x181bb56c8` | `0x180a2d1b0` | .text | lea | N | N | N |
| 29 | 0xe8 | `0x181bb56d0` | `0x180a305b0` | .text | push | N | N | N |
| 30 | 0xf0 | `0x181bb56d8` | `0x180a30a10` | .text | mov | N | N | N |
| 31 | 0xf8 | `0x181bb56e0` | `0x180a28bb0` | .text | jmp | N | N | N |

### Slot bodies (first 0x60 bytes)

#### Slot 0 (+0x0) @ `0x181a6e1a8`

```
0x0000000181a6e1a8: ff2572a70000             jmp      qword ptr [rip + 0xa772]
0x0000000181a6e1ae: ff257ca70000             jmp      qword ptr [rip + 0xa77c]
0x0000000181a6e1b4: ff2586a70000             jmp      qword ptr [rip + 0xa786]
0x0000000181a6e1ba: ff2590a70000             jmp      qword ptr [rip + 0xa790]
0x0000000181a6e1c0: ff2592a70000             jmp      qword ptr [rip + 0xa792]
0x0000000181a6e1c6: ff2594a70000             jmp      qword ptr [rip + 0xa794]
0x0000000181a6e1cc: ff2596a70000             jmp      qword ptr [rip + 0xa796]
0x0000000181a6e1d2: ff2598a70000             jmp      qword ptr [rip + 0xa798]
0x0000000181a6e1d8: ff25b2a70000             jmp      qword ptr [rip + 0xa7b2]
0x0000000181a6e1de: ff25a4a70000             jmp      qword ptr [rip + 0xa7a4]
0x0000000181a6e1e4: ff258ea70000             jmp      qword ptr [rip + 0xa78e]
0x0000000181a6e1ea: ff25b8a70000             jmp      qword ptr [rip + 0xa7b8]
0x0000000181a6e1f0: ff25a2a70000             jmp      qword ptr [rip + 0xa7a2]
0x0000000181a6e1f6: ff2584a70000             jmp      qword ptr [rip + 0xa784]
0x0000000181a6e1fc: ff259eaa0000             jmp      qword ptr [rip + 0xaa9e]
0x0000000181a6e202: ff2548af0000             jmp      qword ptr [rip + 0xaf48]
```

#### Slot 1 (+0x8) @ `0x180a28d00`

```
0x0000000180a28d00: 488d4108                 lea      rax, [rcx + 8]
0x0000000180a28d04: c3                       ret      
0x0000000180a28d05: cc                       int3     
0x0000000180a28d06: cc                       int3     
0x0000000180a28d07: cc                       int3     
0x0000000180a28d08: cc                       int3     
0x0000000180a28d09: cc                       int3     
0x0000000180a28d0a: cc                       int3     
0x0000000180a28d0b: cc                       int3     
0x0000000180a28d0c: cc                       int3     
0x0000000180a28d0d: cc                       int3     
0x0000000180a28d0e: cc                       int3     
0x0000000180a28d0f: cc                       int3     
0x0000000180a28d10: 4883c110                 add      rcx, 0x10
0x0000000180a28d14: e93719feff               jmp      0x180a0a650
0x0000000180a28d19: cc                       int3     
0x0000000180a28d1a: cc                       int3     
0x0000000180a28d1b: cc                       int3     
0x0000000180a28d1c: cc                       int3     
0x0000000180a28d1d: cc                       int3     
0x0000000180a28d1e: cc                       int3     
0x0000000180a28d1f: cc                       int3     
0x0000000180a28d20: 4883c110                 add      rcx, 0x10
0x0000000180a28d24: e9b717feff               jmp      0x180a0a4e0
0x0000000180a28d29: cc                       int3     
0x0000000180a28d2a: cc                       int3     
0x0000000180a28d2b: cc                       int3     
0x0000000180a28d2c: cc                       int3     
0x0000000180a28d2d: cc                       int3     
0x0000000180a28d2e: cc                       int3     
0x0000000180a28d2f: cc                       int3     
0x0000000180a28d30: 4883ec68                 sub      rsp, 0x68
0x0000000180a28d34: 488b0505982402           mov      rax, qword ptr [rip + 0x2249805]
0x0000000180a28d3b: 4833c4                   xor      rax, rsp
0x0000000180a28d3e: 4889442450               mov      qword ptr [rsp + 0x50], rax
0x0000000180a28d43: 488d054ec91801           lea      rax, [rip + 0x118c94e]
0x0000000180a28d4a: c744244013000000         mov      dword ptr [rsp + 0x40], 0x13
0x0000000180a28d52: 488d542420               lea      rdx, [rsp + 0x20]
0x0000000180a28d57: 4889442438               mov      qword ptr [rsp + 0x38], rax
```

#### Slot 2 (+0x10) @ `0x180a28eb0`

```
0x0000000180a28eb0: 4053                     push     rbx
0x0000000180a28eb2: 4883ec20                 sub      rsp, 0x20
0x0000000180a28eb6: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a28eb9: 33d2                     xor      edx, edx
0x0000000180a28ebb: 488bd9                   mov      rbx, rcx
0x0000000180a28ebe: ff5018                   call     qword ptr [rax + 0x18]
0x0000000180a28ec1: 488b0da08c3102           mov      rcx, qword ptr [rip + 0x2318ca0]
0x0000000180a28ec8: 488bd3                   mov      rdx, rbx
0x0000000180a28ecb: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a28ece: 4883c420                 add      rsp, 0x20
0x0000000180a28ed2: 5b                       pop      rbx
0x0000000180a28ed3: 48ff6030                 jmp      qword ptr [rax + 0x30]
0x0000000180a28ed7: cc                       int3     
0x0000000180a28ed8: cc                       int3     
0x0000000180a28ed9: cc                       int3     
0x0000000180a28eda: cc                       int3     
0x0000000180a28edb: cc                       int3     
0x0000000180a28edc: cc                       int3     
0x0000000180a28edd: cc                       int3     
0x0000000180a28ede: cc                       int3     
0x0000000180a28edf: cc                       int3     
0x0000000180a28ee0: 4c8bdc                   mov      r11, rsp
0x0000000180a28ee3: 49895b10                 mov      qword ptr [r11 + 0x10], rbx
0x0000000180a28ee7: 57                       push     rdi
0x0000000180a28ee8: 4881ec90000000           sub      rsp, 0x90
0x0000000180a28eef: 488b054a962402           mov      rax, qword ptr [rip + 0x224964a]
0x0000000180a28ef6: 4833c4                   xor      rax, rsp
0x0000000180a28ef9: 4889842480000000         mov      qword ptr [rsp + 0x80], rax
0x0000000180a28f01: 83794000                 cmp      dword ptr [rcx + 0x40], 0
0x0000000180a28f05: 488d15ccca1801           lea      rdx, [rip + 0x118cacc]
0x0000000180a28f0c: 498953c8                 mov      qword ptr [r11 - 0x38], rdx
```

#### Slot 3 (+0x18) @ `0x180a2b620`

```
0x0000000180a2b620: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a2b625: 57                       push     rdi
0x0000000180a2b626: 4883ec20                 sub      rsp, 0x20
0x0000000180a2b62a: 488bd9                   mov      rbx, rcx
0x0000000180a2b62d: 8bfa                     mov      edi, edx
0x0000000180a2b62f: 488b4910                 mov      rcx, qword ptr [rcx + 0x10]
0x0000000180a2b633: 4885c9                   test     rcx, rcx
0x0000000180a2b636: 741a                     je       0x180a2b652
0x0000000180a2b638: b8ffffffff               mov      eax, 0xffffffff
0x0000000180a2b63d: f00fc1410c               lock xadd dword ptr [rcx + 0xc], eax
0x0000000180a2b642: 83f801                   cmp      eax, 1
0x0000000180a2b645: 750b                     jne      0x180a2b652
0x0000000180a2b647: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a2b64a: ba01000000               mov      edx, 1
0x0000000180a2b64f: ff5008                   call     qword ptr [rax + 8]
0x0000000180a2b652: 488d0537941801           lea      rax, [rip + 0x1189437]
0x0000000180a2b659: 488903                   mov      qword ptr [rbx], rax
0x0000000180a2b65c: 40f6c701                 test     dil, 1
0x0000000180a2b660: 7410                     je       0x180a2b672
0x0000000180a2b662: 488b0dff643102           mov      rcx, qword ptr [rip + 0x23164ff]
0x0000000180a2b669: 488bd3                   mov      rdx, rbx
0x0000000180a2b66c: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a2b66f: ff5030                   call     qword ptr [rax + 0x30]
0x0000000180a2b672: 488bc3                   mov      rax, rbx
0x0000000180a2b675: 488b5c2430               mov      rbx, qword ptr [rsp + 0x30]
0x0000000180a2b67a: 4883c420                 add      rsp, 0x20
0x0000000180a2b67e: 5f                       pop      rdi
0x0000000180a2b67f: c3                       ret      
```

#### Slot 4 (+0x20) @ `0x181a6e1a8`

```
0x0000000181a6e1a8: ff2572a70000             jmp      qword ptr [rip + 0xa772]
0x0000000181a6e1ae: ff257ca70000             jmp      qword ptr [rip + 0xa77c]
0x0000000181a6e1b4: ff2586a70000             jmp      qword ptr [rip + 0xa786]
0x0000000181a6e1ba: ff2590a70000             jmp      qword ptr [rip + 0xa790]
0x0000000181a6e1c0: ff2592a70000             jmp      qword ptr [rip + 0xa792]
0x0000000181a6e1c6: ff2594a70000             jmp      qword ptr [rip + 0xa794]
0x0000000181a6e1cc: ff2596a70000             jmp      qword ptr [rip + 0xa796]
0x0000000181a6e1d2: ff2598a70000             jmp      qword ptr [rip + 0xa798]
0x0000000181a6e1d8: ff25b2a70000             jmp      qword ptr [rip + 0xa7b2]
0x0000000181a6e1de: ff25a4a70000             jmp      qword ptr [rip + 0xa7a4]
0x0000000181a6e1e4: ff258ea70000             jmp      qword ptr [rip + 0xa78e]
0x0000000181a6e1ea: ff25b8a70000             jmp      qword ptr [rip + 0xa7b8]
0x0000000181a6e1f0: ff25a2a70000             jmp      qword ptr [rip + 0xa7a2]
0x0000000181a6e1f6: ff2584a70000             jmp      qword ptr [rip + 0xa784]
0x0000000181a6e1fc: ff259eaa0000             jmp      qword ptr [rip + 0xaa9e]
0x0000000181a6e202: ff2548af0000             jmp      qword ptr [rip + 0xaf48]
```

#### Slot 5 (+0x28) @ `0x180a2d1b0`

```
0x0000000180a2d1b0: 488d4110                 lea      rax, [rcx + 0x10]
0x0000000180a2d1b4: c3                       ret      
0x0000000180a2d1b5: cc                       int3     
0x0000000180a2d1b6: cc                       int3     
0x0000000180a2d1b7: cc                       int3     
0x0000000180a2d1b8: cc                       int3     
0x0000000180a2d1b9: cc                       int3     
0x0000000180a2d1ba: cc                       int3     
0x0000000180a2d1bb: cc                       int3     
0x0000000180a2d1bc: cc                       int3     
0x0000000180a2d1bd: cc                       int3     
0x0000000180a2d1be: cc                       int3     
0x0000000180a2d1bf: cc                       int3     
0x0000000180a2d1c0: 4053                     push     rbx
0x0000000180a2d1c2: 4883ec20                 sub      rsp, 0x20
0x0000000180a2d1c6: 488b5148                 mov      rdx, qword ptr [rcx + 0x48]
0x0000000180a2d1ca: 488bd9                   mov      rbx, rcx
0x0000000180a2d1cd: 4885d2                   test     rdx, rdx
0x0000000180a2d1d0: 740d                     je       0x180a2d1df
0x0000000180a2d1d2: 488b0d8f493102           mov      rcx, qword ptr [rip + 0x231498f]
0x0000000180a2d1d9: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a2d1dc: ff5030                   call     qword ptr [rax + 0x30]
0x0000000180a2d1df: 488d4b10                 lea      rcx, [rbx + 0x10]
0x0000000180a2d1e3: 4883c420                 add      rsp, 0x20
0x0000000180a2d1e7: 5b                       pop      rbx
0x0000000180a2d1e8: e963170000               jmp      0x180a2e950
0x0000000180a2d1ed: cc                       int3     
0x0000000180a2d1ee: cc                       int3     
0x0000000180a2d1ef: cc                       int3     
0x0000000180a2d1f0: 488d05d9791801           lea      rax, [rip + 0x11879d9]
0x0000000180a2d1f7: 488901                   mov      qword ptr [rcx], rax
0x0000000180a2d1fa: b801000000               mov      eax, 1
0x0000000180a2d1ff: 8bd0                     mov      edx, eax
0x0000000180a2d201: f0480fc115565f2402       lock xadd qword ptr [rip + 0x2245f56], rdx
0x0000000180a2d20a: 4803d0                   add      rdx, rax
0x0000000180a2d20d: 7514                     jne      0x180a2d223
```

#### Slot 6 (+0x30) @ `0x180a28eb0`

```
0x0000000180a28eb0: 4053                     push     rbx
0x0000000180a28eb2: 4883ec20                 sub      rsp, 0x20
0x0000000180a28eb6: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a28eb9: 33d2                     xor      edx, edx
0x0000000180a28ebb: 488bd9                   mov      rbx, rcx
0x0000000180a28ebe: ff5018                   call     qword ptr [rax + 0x18]
0x0000000180a28ec1: 488b0da08c3102           mov      rcx, qword ptr [rip + 0x2318ca0]
0x0000000180a28ec8: 488bd3                   mov      rdx, rbx
0x0000000180a28ecb: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a28ece: 4883c420                 add      rsp, 0x20
0x0000000180a28ed2: 5b                       pop      rbx
0x0000000180a28ed3: 48ff6030                 jmp      qword ptr [rax + 0x30]
0x0000000180a28ed7: cc                       int3     
0x0000000180a28ed8: cc                       int3     
0x0000000180a28ed9: cc                       int3     
0x0000000180a28eda: cc                       int3     
0x0000000180a28edb: cc                       int3     
0x0000000180a28edc: cc                       int3     
0x0000000180a28edd: cc                       int3     
0x0000000180a28ede: cc                       int3     
0x0000000180a28edf: cc                       int3     
0x0000000180a28ee0: 4c8bdc                   mov      r11, rsp
0x0000000180a28ee3: 49895b10                 mov      qword ptr [r11 + 0x10], rbx
0x0000000180a28ee7: 57                       push     rdi
0x0000000180a28ee8: 4881ec90000000           sub      rsp, 0x90
0x0000000180a28eef: 488b054a962402           mov      rax, qword ptr [rip + 0x224964a]
0x0000000180a28ef6: 4833c4                   xor      rax, rsp
0x0000000180a28ef9: 4889842480000000         mov      qword ptr [rsp + 0x80], rax
0x0000000180a28f01: 83794000                 cmp      dword ptr [rcx + 0x40], 0
0x0000000180a28f05: 488d15ccca1801           lea      rdx, [rip + 0x118cacc]
0x0000000180a28f0c: 498953c8                 mov      qword ptr [r11 - 0x38], rdx
```

#### Slot 7 (+0x38) @ `0x180a35b20`

```
0x0000000180a35b20: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a35b25: 57                       push     rdi
0x0000000180a35b26: 4883ec20                 sub      rsp, 0x20
0x0000000180a35b2a: 8bda                     mov      ebx, edx
0x0000000180a35b2c: 488bf9                   mov      rdi, rcx
0x0000000180a35b2f: e82c000000               call     0x180a35b60
0x0000000180a35b34: f6c301                   test     bl, 1
0x0000000180a35b37: 7415                     je       0x180a35b4e
0x0000000180a35b39: 4885ff                   test     rdi, rdi
0x0000000180a35b3c: 7410                     je       0x180a35b4e
0x0000000180a35b3e: 488b0d23c03002           mov      rcx, qword ptr [rip + 0x230c023]
0x0000000180a35b45: 488bd7                   mov      rdx, rdi
0x0000000180a35b48: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a35b4b: ff5030                   call     qword ptr [rax + 0x30]
0x0000000180a35b4e: 488b5c2430               mov      rbx, qword ptr [rsp + 0x30]
0x0000000180a35b53: 488bc7                   mov      rax, rdi
0x0000000180a35b56: 4883c420                 add      rsp, 0x20
0x0000000180a35b5a: 5f                       pop      rdi
0x0000000180a35b5b: c3                       ret      
0x0000000180a35b5c: cc                       int3     
0x0000000180a35b5d: cc                       int3     
0x0000000180a35b5e: cc                       int3     
0x0000000180a35b5f: cc                       int3     
0x0000000180a35b60: 4053                     push     rbx
0x0000000180a35b62: 4883ec20                 sub      rsp, 0x20
0x0000000180a35b66: 4883793000               cmp      qword ptr [rcx + 0x30], 0
0x0000000180a35b6b: 488bd9                   mov      rbx, rcx
0x0000000180a35b6e: 7415                     je       0x180a35b85
0x0000000180a35b70: 488b4140                 mov      rax, qword ptr [rcx + 0x40]
0x0000000180a35b74: 4883c150                 add      rcx, 0x50
0x0000000180a35b78: 4885c0                   test     rax, rax
0x0000000180a35b7b: 480f45c8                 cmovne   rcx, rax
```

#### Slot 8 (+0x40) @ `0x180a35fb8`

```
0x0000000180a35fb8: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35fbc: 482bc8                   sub      rcx, rax
0x0000000180a35fbf: e91c78faff               jmp      0x1809dd7e0
0x0000000180a35fc4: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35fc8: 482bc8                   sub      rcx, rax
0x0000000180a35fcb: 4881e968010000           sub      rcx, 0x168
0x0000000180a35fd2: e989c9fdff               jmp      0x180a12960
0x0000000180a35fd7: cc                       int3     
0x0000000180a35fd8: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35fdc: 482bc8                   sub      rcx, rax
0x0000000180a35fdf: e9ec82faff               jmp      0x1809de2d0
0x0000000180a35fe4: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35fe8: 482bc8                   sub      rcx, rax
0x0000000180a35feb: e9a082faff               jmp      0x1809de290
0x0000000180a35ff0: 48895c2418               mov      qword ptr [rsp + 0x18], rbx
0x0000000180a35ff5: 57                       push     rdi
0x0000000180a35ff6: 4883ec20                 sub      rsp, 0x20
0x0000000180a35ffa: 84d2                     test     dl, dl
0x0000000180a35ffc: 488d05bdc91801           lea      rax, [rip + 0x118c9bd]
0x0000000180a36003: 488d3d860c1801           lea      rdi, [rip + 0x1180c86]
0x0000000180a3600a: 488bd9                   mov      rbx, rcx
0x0000000180a3600d: 480f45f8                 cmovne   rdi, rax
0x0000000180a36011: 33c0                     xor      eax, eax
0x0000000180a36013: 488901                   mov      qword ptr [rcx], rax
```

#### Slot 9 (+0x48) @ `0x180a35f4c`

```
0x0000000180a35f4c: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35f50: 482bc8                   sub      rcx, rax
0x0000000180a35f53: e9e87dfaff               jmp      0x1809ddd40
0x0000000180a35f58: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35f5c: 482bc8                   sub      rcx, rax
0x0000000180a35f5f: 4881e9a8030000           sub      rcx, 0x3a8
0x0000000180a35f66: e945ccfdff               jmp      0x180a12bb0
0x0000000180a35f6b: cc                       int3     
0x0000000180a35f6c: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35f70: 482bc8                   sub      rcx, rax
0x0000000180a35f73: e918cffdff               jmp      0x180a12e90
0x0000000180a35f78: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35f7c: 482bc8                   sub      rcx, rax
0x0000000180a35f7f: e99c4cfcff               jmp      0x1809fac20
0x0000000180a35f84: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35f88: 482bc8                   sub      rcx, rax
0x0000000180a35f8b: e930ccfdff               jmp      0x180a12bc0
0x0000000180a35f90: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35f94: 482bc8                   sub      rcx, rax
0x0000000180a35f97: 4881e968010000           sub      rcx, 0x168
0x0000000180a35f9e: e99dc7fdff               jmp      0x180a12740
0x0000000180a35fa3: cc                       int3     
0x0000000180a35fa4: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35fa8: 482bc8                   sub      rcx, rax
```

#### Slot 10 (+0x50) @ `0x180a35ecc`

```
0x0000000180a35ecc: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35ed0: 482bc8                   sub      rcx, rax
0x0000000180a35ed3: 4881e970010000           sub      rcx, 0x170
0x0000000180a35eda: e9f152faff               jmp      0x1809db1d0
0x0000000180a35edf: cc                       int3     
0x0000000180a35ee0: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35ee4: 482bc8                   sub      rcx, rax
0x0000000180a35ee7: 4881e970010000           sub      rcx, 0x170
0x0000000180a35eee: e9ddd0fdff               jmp      0x180a12fd0
0x0000000180a35ef3: cc                       int3     
0x0000000180a35ef4: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35ef8: 482bc8                   sub      rcx, rax
0x0000000180a35efb: 4881e968010000           sub      rcx, 0x168
0x0000000180a35f02: e979ccfdff               jmp      0x180a12b80
0x0000000180a35f07: cc                       int3     
0x0000000180a35f08: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35f0c: 482bc8                   sub      rcx, rax
0x0000000180a35f0f: e9aca8fcff               jmp      0x180a007c0
0x0000000180a35f14: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35f18: 482bc8                   sub      rcx, rax
0x0000000180a35f1b: e970abfbff               jmp      0x1809f0a90
0x0000000180a35f20: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a35f23: ffa0f0000000             jmp      qword ptr [rax + 0xf0]
0x0000000180a35f29: cc                       int3     
0x0000000180a35f2a: cc                       int3     
0x0000000180a35f2b: cc                       int3     
```

#### Slot 11 (+0x58) @ `0x180a35d7c`

```
0x0000000180a35d7c: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35d80: 482bc8                   sub      rcx, rax
0x0000000180a35d83: e98880faff               jmp      0x1809dde10
0x0000000180a35d88: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35d8c: 482bc8                   sub      rcx, rax
0x0000000180a35d8f: 4881e9a8030000           sub      rcx, 0x3a8
0x0000000180a35d96: e9a5c9fdff               jmp      0x180a12740
0x0000000180a35d9b: cc                       int3     
0x0000000180a35d9c: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35da0: 482bc8                   sub      rcx, rax
0x0000000180a35da3: e9884ffcff               jmp      0x1809fad30
0x0000000180a35da8: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35dac: 482bc8                   sub      rcx, rax
0x0000000180a35daf: e91cd2fdff               jmp      0x180a12fd0
0x0000000180a35db4: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35db8: 482bc8                   sub      rcx, rax
0x0000000180a35dbb: 4881e968010000           sub      rcx, 0x168
0x0000000180a35dc2: e9c9d0fdff               jmp      0x180a12e90
0x0000000180a35dc7: cc                       int3     
0x0000000180a35dc8: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35dcc: 482bc8                   sub      rcx, rax
0x0000000180a35dcf: 4881e970010000           sub      rcx, 0x170
0x0000000180a35dd6: e9a5cdfdff               jmp      0x180a12b80
0x0000000180a35ddb: cc                       int3     
```

#### Slot 12 (+0x60) @ `0x180a35fe4`

```
0x0000000180a35fe4: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35fe8: 482bc8                   sub      rcx, rax
0x0000000180a35feb: e9a082faff               jmp      0x1809de290
0x0000000180a35ff0: 48895c2418               mov      qword ptr [rsp + 0x18], rbx
0x0000000180a35ff5: 57                       push     rdi
0x0000000180a35ff6: 4883ec20                 sub      rsp, 0x20
0x0000000180a35ffa: 84d2                     test     dl, dl
0x0000000180a35ffc: 488d05bdc91801           lea      rax, [rip + 0x118c9bd]
0x0000000180a36003: 488d3d860c1801           lea      rdi, [rip + 0x1180c86]
0x0000000180a3600a: 488bd9                   mov      rbx, rcx
0x0000000180a3600d: 480f45f8                 cmovne   rdi, rax
0x0000000180a36011: 33c0                     xor      eax, eax
0x0000000180a36013: 488901                   mov      qword ptr [rcx], rax
0x0000000180a36016: 48894108                 mov      qword ptr [rcx + 8], rax
0x0000000180a3601a: 663907                   cmp      word ptr [rdi], ax
0x0000000180a3601d: 7457                     je       0x180a36076
0x0000000180a3601f: 48896c2430               mov      qword ptr [rsp + 0x30], rbp
0x0000000180a36024: 488bcf                   mov      rcx, rdi
0x0000000180a36027: 4889742438               mov      qword ptr [rsp + 0x38], rsi
0x0000000180a3602c: e80d820301               call     0x181a6e23e
0x0000000180a36031: 488be8                   mov      rbp, rax
0x0000000180a36034: 8d7001                   lea      esi, [rax + 1]
0x0000000180a36037: 85f6                     test     esi, esi
0x0000000180a36039: 7e0a                     jle      0x180a36045
0x0000000180a3603b: 8bd6                     mov      edx, esi
0x0000000180a3603d: 488bcb                   mov      rcx, rbx
```

#### Slot 13 (+0x68) @ `0x180a35fd8`

```
0x0000000180a35fd8: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35fdc: 482bc8                   sub      rcx, rax
0x0000000180a35fdf: e9ec82faff               jmp      0x1809de2d0
0x0000000180a35fe4: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35fe8: 482bc8                   sub      rcx, rax
0x0000000180a35feb: e9a082faff               jmp      0x1809de290
0x0000000180a35ff0: 48895c2418               mov      qword ptr [rsp + 0x18], rbx
0x0000000180a35ff5: 57                       push     rdi
0x0000000180a35ff6: 4883ec20                 sub      rsp, 0x20
0x0000000180a35ffa: 84d2                     test     dl, dl
0x0000000180a35ffc: 488d05bdc91801           lea      rax, [rip + 0x118c9bd]
0x0000000180a36003: 488d3d860c1801           lea      rdi, [rip + 0x1180c86]
0x0000000180a3600a: 488bd9                   mov      rbx, rcx
0x0000000180a3600d: 480f45f8                 cmovne   rdi, rax
0x0000000180a36011: 33c0                     xor      eax, eax
0x0000000180a36013: 488901                   mov      qword ptr [rcx], rax
0x0000000180a36016: 48894108                 mov      qword ptr [rcx + 8], rax
0x0000000180a3601a: 663907                   cmp      word ptr [rdi], ax
0x0000000180a3601d: 7457                     je       0x180a36076
0x0000000180a3601f: 48896c2430               mov      qword ptr [rsp + 0x30], rbp
0x0000000180a36024: 488bcf                   mov      rcx, rdi
0x0000000180a36027: 4889742438               mov      qword ptr [rsp + 0x38], rsi
0x0000000180a3602c: e80d820301               call     0x181a6e23e
0x0000000180a36031: 488be8                   mov      rbp, rax
0x0000000180a36034: 8d7001                   lea      esi, [rax + 1]
```

#### Slot 14 (+0x70) @ `0x180a35c24`

```
0x0000000180a35c24: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c28: 482bc8                   sub      rcx, rax
0x0000000180a35c2b: e9a055faff               jmp      0x1809db1d0
0x0000000180a35c30: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c34: 482bc8                   sub      rcx, rax
0x0000000180a35c37: 4881e970010000           sub      rcx, 0x170
0x0000000180a35c3e: e96dcffdff               jmp      0x180a12bb0
0x0000000180a35c43: cc                       int3     
0x0000000180a35c44: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c48: 482bc8                   sub      rcx, rax
0x0000000180a35c4b: 4881e9a8030000           sub      rcx, 0x3a8
0x0000000180a35c52: e969cffdff               jmp      0x180a12bc0
0x0000000180a35c57: cc                       int3     
0x0000000180a35c58: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c5c: 482bc8                   sub      rcx, rax
0x0000000180a35c5f: 4881e968010000           sub      rcx, 0x168
0x0000000180a35c66: e965d3fdff               jmp      0x180a12fd0
0x0000000180a35c6b: cc                       int3     
0x0000000180a35c6c: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c70: 482bc8                   sub      rcx, rax
0x0000000180a35c73: 4881e970010000           sub      rcx, 0x170
0x0000000180a35c7a: e911cffdff               jmp      0x180a12b90
0x0000000180a35c7f: cc                       int3     
0x0000000180a35c80: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
```

#### Slot 15 (+0x78) @ `0x180a35c24`

```
0x0000000180a35c24: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c28: 482bc8                   sub      rcx, rax
0x0000000180a35c2b: e9a055faff               jmp      0x1809db1d0
0x0000000180a35c30: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c34: 482bc8                   sub      rcx, rax
0x0000000180a35c37: 4881e970010000           sub      rcx, 0x170
0x0000000180a35c3e: e96dcffdff               jmp      0x180a12bb0
0x0000000180a35c43: cc                       int3     
0x0000000180a35c44: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c48: 482bc8                   sub      rcx, rax
0x0000000180a35c4b: 4881e9a8030000           sub      rcx, 0x3a8
0x0000000180a35c52: e969cffdff               jmp      0x180a12bc0
0x0000000180a35c57: cc                       int3     
0x0000000180a35c58: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c5c: 482bc8                   sub      rcx, rax
0x0000000180a35c5f: 4881e968010000           sub      rcx, 0x168
0x0000000180a35c66: e965d3fdff               jmp      0x180a12fd0
0x0000000180a35c6b: cc                       int3     
0x0000000180a35c6c: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c70: 482bc8                   sub      rcx, rax
0x0000000180a35c73: 4881e970010000           sub      rcx, 0x170
0x0000000180a35c7a: e911cffdff               jmp      0x180a12b90
0x0000000180a35c7f: cc                       int3     
0x0000000180a35c80: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
```

#### Slot 16 (+0x80) @ `0x180a35c80`

```
0x0000000180a35c80: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c84: 482bc8                   sub      rcx, rax
0x0000000180a35c87: e9e46efaff               jmp      0x1809dcb70
0x0000000180a35c8c: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c90: 482bc8                   sub      rcx, rax
0x0000000180a35c93: e9e8cefdff               jmp      0x180a12b80
0x0000000180a35c98: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35c9c: 482bc8                   sub      rcx, rax
0x0000000180a35c9f: e92cacfcff               jmp      0x180a008d0
0x0000000180a35ca4: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35ca8: 482bc8                   sub      rcx, rax
0x0000000180a35cab: e950f1fdff               jmp      0x180a14e00
0x0000000180a35cb0: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35cb4: 482bc8                   sub      rcx, rax
0x0000000180a35cb7: 4881e9a8030000           sub      rcx, 0x3a8
0x0000000180a35cbe: e91dcafdff               jmp      0x180a126e0
0x0000000180a35cc3: cc                       int3     
0x0000000180a35cc4: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35cc8: 482bc8                   sub      rcx, rax
0x0000000180a35ccb: e9e052fcff               jmp      0x1809fafb0
0x0000000180a35cd0: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
0x0000000180a35cd4: 482bc8                   sub      rcx, rax
0x0000000180a35cd7: e9d4cefdff               jmp      0x180a12bb0
0x0000000180a35cdc: 486341fc                 movsxd   rax, dword ptr [rcx - 4]
```

#### Slot 17 (+0x88) @ `0x1809db1d0`

```
0x00000001809db1d0: c20000                   ret      0
0x00000001809db1d3: cc                       int3     
0x00000001809db1d4: cc                       int3     
0x00000001809db1d5: cc                       int3     
0x00000001809db1d6: cc                       int3     
0x00000001809db1d7: cc                       int3     
0x00000001809db1d8: cc                       int3     
0x00000001809db1d9: cc                       int3     
0x00000001809db1da: cc                       int3     
0x00000001809db1db: cc                       int3     
0x00000001809db1dc: cc                       int3     
0x00000001809db1dd: cc                       int3     
0x00000001809db1de: cc                       int3     
0x00000001809db1df: cc                       int3     
0x00000001809db1e0: 4053                     push     rbx
0x00000001809db1e2: 4883ec20                 sub      rsp, 0x20
0x00000001809db1e6: 488d0553a81d01           lea      rax, [rip + 0x11da853]
0x00000001809db1ed: 488bd9                   mov      rbx, rcx
0x00000001809db1f0: 488901                   mov      qword ptr [rcx], rax
0x00000001809db1f3: f6c201                   test     dl, 1
0x00000001809db1f6: 7410                     je       0x1809db208
0x00000001809db1f8: 488b0d69693602           mov      rcx, qword ptr [rip + 0x2366969]
0x00000001809db1ff: 488bd3                   mov      rdx, rbx
0x00000001809db202: 488b01                   mov      rax, qword ptr [rcx]
0x00000001809db205: ff5030                   call     qword ptr [rax + 0x30]
0x00000001809db208: 488bc3                   mov      rax, rbx
0x00000001809db20b: 4883c420                 add      rsp, 0x20
0x00000001809db20f: 5b                       pop      rbx
0x00000001809db210: c3                       ret      
0x00000001809db211: cc                       int3     
0x00000001809db212: cc                       int3     
0x00000001809db213: cc                       int3     
0x00000001809db214: cc                       int3     
0x00000001809db215: cc                       int3     
0x00000001809db216: cc                       int3     
0x00000001809db217: cc                       int3     
0x00000001809db218: cc                       int3     
0x00000001809db219: cc                       int3     
0x00000001809db21a: cc                       int3     
0x00000001809db21b: cc                       int3     
0x00000001809db21c: cc                       int3     
0x00000001809db21d: cc                       int3     
0x00000001809db21e: cc                       int3     
0x00000001809db21f: cc                       int3     
0x00000001809db220: b905000000               mov      ecx, 5
0x00000001809db225: cd29                     int      0x29
0x00000001809db227: cc                       int3     
0x00000001809db228: cc                       int3     
0x00000001809db229: cc                       int3     
0x00000001809db22a: cc                       int3     
0x00000001809db22b: cc                       int3     
0x00000001809db22c: cc                       int3     
0x00000001809db22d: cc                       int3     
0x00000001809db22e: cc                       int3     
0x00000001809db22f: cc                       int3     
```

#### Slot 18 (+0x90) @ `0x1809db1d0`

```
0x00000001809db1d0: c20000                   ret      0
0x00000001809db1d3: cc                       int3     
0x00000001809db1d4: cc                       int3     
0x00000001809db1d5: cc                       int3     
0x00000001809db1d6: cc                       int3     
0x00000001809db1d7: cc                       int3     
0x00000001809db1d8: cc                       int3     
0x00000001809db1d9: cc                       int3     
0x00000001809db1da: cc                       int3     
0x00000001809db1db: cc                       int3     
0x00000001809db1dc: cc                       int3     
0x00000001809db1dd: cc                       int3     
0x00000001809db1de: cc                       int3     
0x00000001809db1df: cc                       int3     
0x00000001809db1e0: 4053                     push     rbx
0x00000001809db1e2: 4883ec20                 sub      rsp, 0x20
0x00000001809db1e6: 488d0553a81d01           lea      rax, [rip + 0x11da853]
0x00000001809db1ed: 488bd9                   mov      rbx, rcx
0x00000001809db1f0: 488901                   mov      qword ptr [rcx], rax
0x00000001809db1f3: f6c201                   test     dl, 1
0x00000001809db1f6: 7410                     je       0x1809db208
0x00000001809db1f8: 488b0d69693602           mov      rcx, qword ptr [rip + 0x2366969]
0x00000001809db1ff: 488bd3                   mov      rdx, rbx
0x00000001809db202: 488b01                   mov      rax, qword ptr [rcx]
0x00000001809db205: ff5030                   call     qword ptr [rax + 0x30]
0x00000001809db208: 488bc3                   mov      rax, rbx
0x00000001809db20b: 4883c420                 add      rsp, 0x20
0x00000001809db20f: 5b                       pop      rbx
0x00000001809db210: c3                       ret      
0x00000001809db211: cc                       int3     
0x00000001809db212: cc                       int3     
0x00000001809db213: cc                       int3     
0x00000001809db214: cc                       int3     
0x00000001809db215: cc                       int3     
0x00000001809db216: cc                       int3     
0x00000001809db217: cc                       int3     
0x00000001809db218: cc                       int3     
0x00000001809db219: cc                       int3     
0x00000001809db21a: cc                       int3     
0x00000001809db21b: cc                       int3     
0x00000001809db21c: cc                       int3     
0x00000001809db21d: cc                       int3     
0x00000001809db21e: cc                       int3     
0x00000001809db21f: cc                       int3     
0x00000001809db220: b905000000               mov      ecx, 5
0x00000001809db225: cd29                     int      0x29
0x00000001809db227: cc                       int3     
0x00000001809db228: cc                       int3     
0x00000001809db229: cc                       int3     
0x00000001809db22a: cc                       int3     
0x00000001809db22b: cc                       int3     
0x00000001809db22c: cc                       int3     
0x00000001809db22d: cc                       int3     
0x00000001809db22e: cc                       int3     
0x00000001809db22f: cc                       int3     
```

#### Slot 19 (+0x98) @ `0x1809db9b0`

```
0x00000001809db9b0: 488b11                   mov      rdx, qword ptr [rcx]
0x00000001809db9b3: 4885d2                   test     rdx, rdx
0x00000001809db9b6: 740e                     je       0x1809db9c6
0x00000001809db9b8: 488b0da9613602           mov      rcx, qword ptr [rip + 0x23661a9]
0x00000001809db9bf: 488b01                   mov      rax, qword ptr [rcx]
0x00000001809db9c2: 48ff6030                 jmp      qword ptr [rax + 0x30]
0x00000001809db9c6: c3                       ret      
0x00000001809db9c7: cc                       int3     
0x00000001809db9c8: cc                       int3     
0x00000001809db9c9: cc                       int3     
0x00000001809db9ca: cc                       int3     
0x00000001809db9cb: cc                       int3     
0x00000001809db9cc: cc                       int3     
0x00000001809db9cd: cc                       int3     
0x00000001809db9ce: cc                       int3     
0x00000001809db9cf: cc                       int3     
0x00000001809db9d0: 4533c0                   xor      r8d, r8d
0x00000001809db9d3: 4c8901                   mov      qword ptr [rcx], r8
0x00000001809db9d6: 488b02                   mov      rax, qword ptr [rdx]
0x00000001809db9d9: 488901                   mov      qword ptr [rcx], rax
0x00000001809db9dc: 4c8902                   mov      qword ptr [rdx], r8
0x00000001809db9df: 8b4208                   mov      eax, dword ptr [rdx + 8]
0x00000001809db9e2: 894108                   mov      dword ptr [rcx + 8], eax
0x00000001809db9e5: 8b420c                   mov      eax, dword ptr [rdx + 0xc]
0x00000001809db9e8: 89410c                   mov      dword ptr [rcx + 0xc], eax
0x00000001809db9eb: 488bc1                   mov      rax, rcx
0x00000001809db9ee: 4c894208                 mov      qword ptr [rdx + 8], r8
0x00000001809db9f2: c3                       ret      
0x00000001809db9f3: cc                       int3     
0x00000001809db9f4: cc                       int3     
0x00000001809db9f5: cc                       int3     
0x00000001809db9f6: cc                       int3     
0x00000001809db9f7: cc                       int3     
0x00000001809db9f8: cc                       int3     
0x00000001809db9f9: cc                       int3     
0x00000001809db9fa: cc                       int3     
0x00000001809db9fb: cc                       int3     
0x00000001809db9fc: cc                       int3     
0x00000001809db9fd: cc                       int3     
0x00000001809db9fe: cc                       int3     
0x00000001809db9ff: cc                       int3     
0x00000001809dba00: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x00000001809dba05: 57                       push     rdi
0x00000001809dba06: 4883ec20                 sub      rsp, 0x20
0x00000001809dba0a: 488bfa                   mov      rdi, rdx
0x00000001809dba0d: 488bd9                   mov      rbx, rcx
```

#### Slot 20 (+0xa0) @ `0x1809dc520`

```
0x00000001809dc520: 4053                     push     rbx
0x00000001809dc522: 4883ec20                 sub      rsp, 0x20
0x00000001809dc526: 488b5908                 mov      rbx, qword ptr [rcx + 8]
0x00000001809dc52a: 4885db                   test     rbx, rbx
0x00000001809dc52d: 7438                     je       0x1809dc567
0x00000001809dc52f: 48897c2430               mov      qword ptr [rsp + 0x30], rdi
0x00000001809dc534: bfffffffff               mov      edi, 0xffffffff
0x00000001809dc539: 8bc7                     mov      eax, edi
0x00000001809dc53b: f00fc14308               lock xadd dword ptr [rbx + 8], eax
0x00000001809dc540: 83f801                   cmp      eax, 1
0x00000001809dc543: 751d                     jne      0x1809dc562
0x00000001809dc545: 488b03                   mov      rax, qword ptr [rbx]
0x00000001809dc548: 488bcb                   mov      rcx, rbx
0x00000001809dc54b: ff10                     call     qword ptr [rax]
0x00000001809dc54d: f00fc17b0c               lock xadd dword ptr [rbx + 0xc], edi
0x00000001809dc552: 83ff01                   cmp      edi, 1
0x00000001809dc555: 750b                     jne      0x1809dc562
0x00000001809dc557: 488b03                   mov      rax, qword ptr [rbx]
0x00000001809dc55a: 8bd7                     mov      edx, edi
0x00000001809dc55c: 488bcb                   mov      rcx, rbx
0x00000001809dc55f: ff5008                   call     qword ptr [rax + 8]
0x00000001809dc562: 488b7c2430               mov      rdi, qword ptr [rsp + 0x30]
0x00000001809dc567: 4883c420                 add      rsp, 0x20
0x00000001809dc56b: 5b                       pop      rbx
0x00000001809dc56c: c3                       ret      
0x00000001809dc56d: cc                       int3     
0x00000001809dc56e: cc                       int3     
0x00000001809dc56f: cc                       int3     
0x00000001809dc570: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x00000001809dc575: 4889742410               mov      qword ptr [rsp + 0x10], rsi
0x00000001809dc57a: 57                       push     rdi
0x00000001809dc57b: 4883ec20                 sub      rsp, 0x20
```

#### Slot 21 (+0xa8) @ `0x1809db9b0`

```
0x00000001809db9b0: 488b11                   mov      rdx, qword ptr [rcx]
0x00000001809db9b3: 4885d2                   test     rdx, rdx
0x00000001809db9b6: 740e                     je       0x1809db9c6
0x00000001809db9b8: 488b0da9613602           mov      rcx, qword ptr [rip + 0x23661a9]
0x00000001809db9bf: 488b01                   mov      rax, qword ptr [rcx]
0x00000001809db9c2: 48ff6030                 jmp      qword ptr [rax + 0x30]
0x00000001809db9c6: c3                       ret      
0x00000001809db9c7: cc                       int3     
0x00000001809db9c8: cc                       int3     
0x00000001809db9c9: cc                       int3     
0x00000001809db9ca: cc                       int3     
0x00000001809db9cb: cc                       int3     
0x00000001809db9cc: cc                       int3     
0x00000001809db9cd: cc                       int3     
0x00000001809db9ce: cc                       int3     
0x00000001809db9cf: cc                       int3     
0x00000001809db9d0: 4533c0                   xor      r8d, r8d
0x00000001809db9d3: 4c8901                   mov      qword ptr [rcx], r8
0x00000001809db9d6: 488b02                   mov      rax, qword ptr [rdx]
0x00000001809db9d9: 488901                   mov      qword ptr [rcx], rax
0x00000001809db9dc: 4c8902                   mov      qword ptr [rdx], r8
0x00000001809db9df: 8b4208                   mov      eax, dword ptr [rdx + 8]
0x00000001809db9e2: 894108                   mov      dword ptr [rcx + 8], eax
0x00000001809db9e5: 8b420c                   mov      eax, dword ptr [rdx + 0xc]
0x00000001809db9e8: 89410c                   mov      dword ptr [rcx + 0xc], eax
0x00000001809db9eb: 488bc1                   mov      rax, rcx
0x00000001809db9ee: 4c894208                 mov      qword ptr [rdx + 8], r8
0x00000001809db9f2: c3                       ret      
0x00000001809db9f3: cc                       int3     
0x00000001809db9f4: cc                       int3     
0x00000001809db9f5: cc                       int3     
0x00000001809db9f6: cc                       int3     
0x00000001809db9f7: cc                       int3     
0x00000001809db9f8: cc                       int3     
0x00000001809db9f9: cc                       int3     
0x00000001809db9fa: cc                       int3     
0x00000001809db9fb: cc                       int3     
0x00000001809db9fc: cc                       int3     
0x00000001809db9fd: cc                       int3     
0x00000001809db9fe: cc                       int3     
0x00000001809db9ff: cc                       int3     
0x00000001809dba00: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x00000001809dba05: 57                       push     rdi
0x00000001809dba06: 4883ec20                 sub      rsp, 0x20
0x00000001809dba0a: 488bfa                   mov      rdi, rdx
0x00000001809dba0d: 488bd9                   mov      rbx, rcx
```

#### Slot 22 (+0xb0) @ `0x180a16370`

```
0x0000000180a16370: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a16375: 57                       push     rdi
0x0000000180a16376: 4883ec20                 sub      rsp, 0x20
0x0000000180a1637a: 488bf9                   mov      rdi, rcx
0x0000000180a1637d: 8bda                     mov      ebx, edx
0x0000000180a1637f: 4883c108                 add      rcx, 8
0x0000000180a16383: 488d15cefa1901           lea      rdx, [rip + 0x119face]
0x0000000180a1638a: 488b4710                 mov      rax, qword ptr [rdi + 0x10]
0x0000000180a1638e: ff14c2                   call     qword ptr [rdx + rax*8]
0x0000000180a16391: f6c301                   test     bl, 1
0x0000000180a16394: 7410                     je       0x180a163a6
0x0000000180a16396: 488b0dcbb73202           mov      rcx, qword ptr [rip + 0x232b7cb]
0x0000000180a1639d: 488bd7                   mov      rdx, rdi
0x0000000180a163a0: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a163a3: ff5030                   call     qword ptr [rax + 0x30]
0x0000000180a163a6: 488b5c2430               mov      rbx, qword ptr [rsp + 0x30]
0x0000000180a163ab: 488bc7                   mov      rax, rdi
0x0000000180a163ae: 4883c420                 add      rsp, 0x20
0x0000000180a163b2: 5f                       pop      rdi
0x0000000180a163b3: c3                       ret      
0x0000000180a163b4: cc                       int3     
0x0000000180a163b5: cc                       int3     
0x0000000180a163b6: cc                       int3     
0x0000000180a163b7: cc                       int3     
0x0000000180a163b8: cc                       int3     
0x0000000180a163b9: cc                       int3     
0x0000000180a163ba: cc                       int3     
0x0000000180a163bb: cc                       int3     
0x0000000180a163bc: cc                       int3     
0x0000000180a163bd: cc                       int3     
0x0000000180a163be: cc                       int3     
0x0000000180a163bf: cc                       int3     
0x0000000180a163c0: 48895c2410               mov      qword ptr [rsp + 0x10], rbx
0x0000000180a163c5: 57                       push     rdi
0x0000000180a163c6: 4883ec20                 sub      rsp, 0x20
0x0000000180a163ca: 488bda                   mov      rbx, rdx
0x0000000180a163cd: 488bf9                   mov      rdi, rcx
```

#### Slot 23 (+0xb8) @ `0x180a28d10`

```
0x0000000180a28d10: 4883c110                 add      rcx, 0x10
0x0000000180a28d14: e93719feff               jmp      0x180a0a650
0x0000000180a28d19: cc                       int3     
0x0000000180a28d1a: cc                       int3     
0x0000000180a28d1b: cc                       int3     
0x0000000180a28d1c: cc                       int3     
0x0000000180a28d1d: cc                       int3     
0x0000000180a28d1e: cc                       int3     
0x0000000180a28d1f: cc                       int3     
0x0000000180a28d20: 4883c110                 add      rcx, 0x10
0x0000000180a28d24: e9b717feff               jmp      0x180a0a4e0
0x0000000180a28d29: cc                       int3     
0x0000000180a28d2a: cc                       int3     
0x0000000180a28d2b: cc                       int3     
0x0000000180a28d2c: cc                       int3     
0x0000000180a28d2d: cc                       int3     
0x0000000180a28d2e: cc                       int3     
0x0000000180a28d2f: cc                       int3     
0x0000000180a28d30: 4883ec68                 sub      rsp, 0x68
0x0000000180a28d34: 488b0505982402           mov      rax, qword ptr [rip + 0x2249805]
0x0000000180a28d3b: 4833c4                   xor      rax, rsp
0x0000000180a28d3e: 4889442450               mov      qword ptr [rsp + 0x50], rax
0x0000000180a28d43: 488d054ec91801           lea      rax, [rip + 0x118c94e]
0x0000000180a28d4a: c744244013000000         mov      dword ptr [rsp + 0x40], 0x13
0x0000000180a28d52: 488d542420               lea      rdx, [rsp + 0x20]
0x0000000180a28d57: 4889442438               mov      qword ptr [rsp + 0x38], rax
0x0000000180a28d5c: 4889442420               mov      qword ptr [rsp + 0x20], rax
0x0000000180a28d61: 48c744244801000000       mov      qword ptr [rsp + 0x48], 1
```

#### Slot 24 (+0xc0) @ `0x1809dbeb0`

```
0x00000001809dbeb0: 4053                     push     rbx
0x00000001809dbeb2: 4883ec20                 sub      rsp, 0x20
0x00000001809dbeb6: 488d056b8d1d01           lea      rax, [rip + 0x11d8d6b]
0x00000001809dbebd: 488bd9                   mov      rbx, rcx
0x00000001809dbec0: 488901                   mov      qword ptr [rcx], rax
0x00000001809dbec3: f6c201                   test     dl, 1
0x00000001809dbec6: 7410                     je       0x1809dbed8
0x00000001809dbec8: 488b0d995c3602           mov      rcx, qword ptr [rip + 0x2365c99]
0x00000001809dbecf: 488bd3                   mov      rdx, rbx
0x00000001809dbed2: 488b01                   mov      rax, qword ptr [rcx]
0x00000001809dbed5: ff5030                   call     qword ptr [rax + 0x30]
0x00000001809dbed8: 488bc3                   mov      rax, rbx
0x00000001809dbedb: 4883c420                 add      rsp, 0x20
0x00000001809dbedf: 5b                       pop      rbx
0x00000001809dbee0: c3                       ret      
0x00000001809dbee1: cc                       int3     
0x00000001809dbee2: cc                       int3     
0x00000001809dbee3: cc                       int3     
0x00000001809dbee4: cc                       int3     
0x00000001809dbee5: cc                       int3     
0x00000001809dbee6: cc                       int3     
0x00000001809dbee7: cc                       int3     
0x00000001809dbee8: cc                       int3     
0x00000001809dbee9: cc                       int3     
0x00000001809dbeea: cc                       int3     
0x00000001809dbeeb: cc                       int3     
0x00000001809dbeec: cc                       int3     
0x00000001809dbeed: cc                       int3     
0x00000001809dbeee: cc                       int3     
0x00000001809dbeef: cc                       int3     
0x00000001809dbef0: 48894c2408               mov      qword ptr [rsp + 8], rcx
0x00000001809dbef5: 4889542410               mov      qword ptr [rsp + 0x10], rdx
0x00000001809dbefa: 4c89442418               mov      qword ptr [rsp + 0x18], r8
0x00000001809dbeff: 4c894c2420               mov      qword ptr [rsp + 0x20], r9
0x00000001809dbf04: c3                       ret      
0x00000001809dbf05: cc                       int3     
0x00000001809dbf06: cc                       int3     
0x00000001809dbf07: cc                       int3     
0x00000001809dbf08: cc                       int3     
0x00000001809dbf09: cc                       int3     
0x00000001809dbf0a: cc                       int3     
0x00000001809dbf0b: cc                       int3     
0x00000001809dbf0c: cc                       int3     
0x00000001809dbf0d: cc                       int3     
0x00000001809dbf0e: cc                       int3     
0x00000001809dbf0f: cc                       int3     
```

#### Slot 25 (+0xc8) @ `0x180a291a0`

```
0x0000000180a291a0: 4883c110                 add      rcx, 0x10
0x0000000180a291a4: e947570000               jmp      0x180a2e8f0
0x0000000180a291a9: cc                       int3     
0x0000000180a291aa: cc                       int3     
0x0000000180a291ab: cc                       int3     
0x0000000180a291ac: cc                       int3     
0x0000000180a291ad: cc                       int3     
0x0000000180a291ae: cc                       int3     
0x0000000180a291af: cc                       int3     
0x0000000180a291b0: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a291b5: 57                       push     rdi
0x0000000180a291b6: 4883ec20                 sub      rsp, 0x20
0x0000000180a291ba: 83790c00                 cmp      dword ptr [rcx + 0xc], 0
0x0000000180a291be: 488bd9                   mov      rbx, rcx
0x0000000180a291c1: 48637908                 movsxd   rdi, dword ptr [rcx + 8]
0x0000000180a291c5: 7411                     je       0x180a291d8
0x0000000180a291c7: 488d147f                 lea      rdx, [rdi + rdi*2]
0x0000000180a291cb: 48c1ea03                 shr      rdx, 3
0x0000000180a291cf: 4883c210                 add      rdx, 0x10
0x0000000180a291d3: 4803d7                   add      rdx, rdi
0x0000000180a291d6: eb0b                     jmp      0x180a291e3
0x0000000180a291d8: ba04000000               mov      edx, 4
0x0000000180a291dd: 3bfa                     cmp      edi, edx
0x0000000180a291df: 480f47d7                 cmova    rdx, rdi
0x0000000180a291e3: 4c8b0d7e893102           mov      r9, qword ptr [rip + 0x231897e]
0x0000000180a291ea: 488d0c92                 lea      rcx, [rdx + rdx*4]
0x0000000180a291ee: 48c1e104                 shl      rcx, 4
0x0000000180a291f2: 4d85c9                   test     r9, r9
0x0000000180a291f5: 7412                     je       0x180a29209
0x0000000180a291f7: 498b01                   mov      rax, qword ptr [r9]
0x0000000180a291fa: 488bd1                   mov      rdx, rcx
0x0000000180a291fd: 4533c0                   xor      r8d, r8d
```

#### Slot 26 (+0xd0) @ `0x1809dbeb0`

```
0x00000001809dbeb0: 4053                     push     rbx
0x00000001809dbeb2: 4883ec20                 sub      rsp, 0x20
0x00000001809dbeb6: 488d056b8d1d01           lea      rax, [rip + 0x11d8d6b]
0x00000001809dbebd: 488bd9                   mov      rbx, rcx
0x00000001809dbec0: 488901                   mov      qword ptr [rcx], rax
0x00000001809dbec3: f6c201                   test     dl, 1
0x00000001809dbec6: 7410                     je       0x1809dbed8
0x00000001809dbec8: 488b0d995c3602           mov      rcx, qword ptr [rip + 0x2365c99]
0x00000001809dbecf: 488bd3                   mov      rdx, rbx
0x00000001809dbed2: 488b01                   mov      rax, qword ptr [rcx]
0x00000001809dbed5: ff5030                   call     qword ptr [rax + 0x30]
0x00000001809dbed8: 488bc3                   mov      rax, rbx
0x00000001809dbedb: 4883c420                 add      rsp, 0x20
0x00000001809dbedf: 5b                       pop      rbx
0x00000001809dbee0: c3                       ret      
0x00000001809dbee1: cc                       int3     
0x00000001809dbee2: cc                       int3     
0x00000001809dbee3: cc                       int3     
0x00000001809dbee4: cc                       int3     
0x00000001809dbee5: cc                       int3     
0x00000001809dbee6: cc                       int3     
0x00000001809dbee7: cc                       int3     
0x00000001809dbee8: cc                       int3     
0x00000001809dbee9: cc                       int3     
0x00000001809dbeea: cc                       int3     
0x00000001809dbeeb: cc                       int3     
0x00000001809dbeec: cc                       int3     
0x00000001809dbeed: cc                       int3     
0x00000001809dbeee: cc                       int3     
0x00000001809dbeef: cc                       int3     
0x00000001809dbef0: 48894c2408               mov      qword ptr [rsp + 8], rcx
0x00000001809dbef5: 4889542410               mov      qword ptr [rsp + 0x10], rdx
0x00000001809dbefa: 4c89442418               mov      qword ptr [rsp + 0x18], r8
0x00000001809dbeff: 4c894c2420               mov      qword ptr [rsp + 0x20], r9
0x00000001809dbf04: c3                       ret      
0x00000001809dbf05: cc                       int3     
0x00000001809dbf06: cc                       int3     
0x00000001809dbf07: cc                       int3     
0x00000001809dbf08: cc                       int3     
0x00000001809dbf09: cc                       int3     
0x00000001809dbf0a: cc                       int3     
0x00000001809dbf0b: cc                       int3     
0x00000001809dbf0c: cc                       int3     
0x00000001809dbf0d: cc                       int3     
0x00000001809dbf0e: cc                       int3     
0x00000001809dbf0f: cc                       int3     
```

#### Slot 27 (+0xd8) @ `0x181a6e1a8`

```
0x0000000181a6e1a8: ff2572a70000             jmp      qword ptr [rip + 0xa772]
0x0000000181a6e1ae: ff257ca70000             jmp      qword ptr [rip + 0xa77c]
0x0000000181a6e1b4: ff2586a70000             jmp      qword ptr [rip + 0xa786]
0x0000000181a6e1ba: ff2590a70000             jmp      qword ptr [rip + 0xa790]
0x0000000181a6e1c0: ff2592a70000             jmp      qword ptr [rip + 0xa792]
0x0000000181a6e1c6: ff2594a70000             jmp      qword ptr [rip + 0xa794]
0x0000000181a6e1cc: ff2596a70000             jmp      qword ptr [rip + 0xa796]
0x0000000181a6e1d2: ff2598a70000             jmp      qword ptr [rip + 0xa798]
0x0000000181a6e1d8: ff25b2a70000             jmp      qword ptr [rip + 0xa7b2]
0x0000000181a6e1de: ff25a4a70000             jmp      qword ptr [rip + 0xa7a4]
0x0000000181a6e1e4: ff258ea70000             jmp      qword ptr [rip + 0xa78e]
0x0000000181a6e1ea: ff25b8a70000             jmp      qword ptr [rip + 0xa7b8]
0x0000000181a6e1f0: ff25a2a70000             jmp      qword ptr [rip + 0xa7a2]
0x0000000181a6e1f6: ff2584a70000             jmp      qword ptr [rip + 0xa784]
0x0000000181a6e1fc: ff259eaa0000             jmp      qword ptr [rip + 0xaa9e]
0x0000000181a6e202: ff2548af0000             jmp      qword ptr [rip + 0xaf48]
```

#### Slot 28 (+0xe0) @ `0x180a2d1b0`

```
0x0000000180a2d1b0: 488d4110                 lea      rax, [rcx + 0x10]
0x0000000180a2d1b4: c3                       ret      
0x0000000180a2d1b5: cc                       int3     
0x0000000180a2d1b6: cc                       int3     
0x0000000180a2d1b7: cc                       int3     
0x0000000180a2d1b8: cc                       int3     
0x0000000180a2d1b9: cc                       int3     
0x0000000180a2d1ba: cc                       int3     
0x0000000180a2d1bb: cc                       int3     
0x0000000180a2d1bc: cc                       int3     
0x0000000180a2d1bd: cc                       int3     
0x0000000180a2d1be: cc                       int3     
0x0000000180a2d1bf: cc                       int3     
0x0000000180a2d1c0: 4053                     push     rbx
0x0000000180a2d1c2: 4883ec20                 sub      rsp, 0x20
0x0000000180a2d1c6: 488b5148                 mov      rdx, qword ptr [rcx + 0x48]
0x0000000180a2d1ca: 488bd9                   mov      rbx, rcx
0x0000000180a2d1cd: 4885d2                   test     rdx, rdx
0x0000000180a2d1d0: 740d                     je       0x180a2d1df
0x0000000180a2d1d2: 488b0d8f493102           mov      rcx, qword ptr [rip + 0x231498f]
0x0000000180a2d1d9: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a2d1dc: ff5030                   call     qword ptr [rax + 0x30]
0x0000000180a2d1df: 488d4b10                 lea      rcx, [rbx + 0x10]
0x0000000180a2d1e3: 4883c420                 add      rsp, 0x20
0x0000000180a2d1e7: 5b                       pop      rbx
0x0000000180a2d1e8: e963170000               jmp      0x180a2e950
0x0000000180a2d1ed: cc                       int3     
0x0000000180a2d1ee: cc                       int3     
0x0000000180a2d1ef: cc                       int3     
0x0000000180a2d1f0: 488d05d9791801           lea      rax, [rip + 0x11879d9]
0x0000000180a2d1f7: 488901                   mov      qword ptr [rcx], rax
0x0000000180a2d1fa: b801000000               mov      eax, 1
0x0000000180a2d1ff: 8bd0                     mov      edx, eax
0x0000000180a2d201: f0480fc115565f2402       lock xadd qword ptr [rip + 0x2245f56], rdx
0x0000000180a2d20a: 4803d0                   add      rdx, rax
0x0000000180a2d20d: 7514                     jne      0x180a2d223
```

#### Slot 29 (+0xe8) @ `0x180a305b0`

```
0x0000000180a305b0: 4053                     push     rbx
0x0000000180a305b2: 4883ec20                 sub      rsp, 0x20
0x0000000180a305b6: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a305b9: 33d2                     xor      edx, edx
0x0000000180a305bb: 488bd9                   mov      rbx, rcx
0x0000000180a305be: ff5018                   call     qword ptr [rax + 0x18]
0x0000000180a305c1: 488b0da0153102           mov      rcx, qword ptr [rip + 0x23115a0]
0x0000000180a305c8: 488bd3                   mov      rdx, rbx
0x0000000180a305cb: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a305ce: 4883c420                 add      rsp, 0x20
0x0000000180a305d2: 5b                       pop      rbx
0x0000000180a305d3: 48ff6030                 jmp      qword ptr [rax + 0x30]
0x0000000180a305d7: cc                       int3     
0x0000000180a305d8: cc                       int3     
0x0000000180a305d9: cc                       int3     
0x0000000180a305da: cc                       int3     
0x0000000180a305db: cc                       int3     
0x0000000180a305dc: cc                       int3     
0x0000000180a305dd: cc                       int3     
0x0000000180a305de: cc                       int3     
0x0000000180a305df: cc                       int3     
0x0000000180a305e0: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a305e5: 4889742410               mov      qword ptr [rsp + 0x10], rsi
0x0000000180a305ea: 57                       push     rdi
0x0000000180a305eb: 4883ec20                 sub      rsp, 0x20
0x0000000180a305ef: 8b7908                   mov      edi, dword ptr [rcx + 8]
0x0000000180a305f2: 488bf1                   mov      rsi, rcx
0x0000000180a305f5: 488b19                   mov      rbx, qword ptr [rcx]
0x0000000180a305f8: 85ff                     test     edi, edi
0x0000000180a305fa: 7423                     je       0x180a3061f
0x0000000180a305fc: 0f1f4000                 nop      dword ptr [rax]
0x0000000180a30600: 488b5318                 mov      rdx, qword ptr [rbx + 0x18]
0x0000000180a30604: 4885d2                   test     rdx, rdx
0x0000000180a30607: 740d                     je       0x180a30616
0x0000000180a30609: 488b0d58153102           mov      rcx, qword ptr [rip + 0x2311558]
```

#### Slot 30 (+0xf0) @ `0x180a30a10`

```
0x0000000180a30a10: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a30a15: 57                       push     rdi
0x0000000180a30a16: 4883ec20                 sub      rsp, 0x20
0x0000000180a30a1a: 488bd9                   mov      rbx, rcx
0x0000000180a30a1d: 8bfa                     mov      edi, edx
0x0000000180a30a1f: 4883c158                 add      rcx, 0x58
0x0000000180a30a23: 488d15463f1801           lea      rdx, [rip + 0x1183f46]
0x0000000180a30a2a: 488b4368                 mov      rax, qword ptr [rbx + 0x68]
0x0000000180a30a2e: ff14c2                   call     qword ptr [rdx + rax*8]
0x0000000180a30a31: 48837b1000               cmp      qword ptr [rbx + 0x10], 0
0x0000000180a30a36: 7415                     je       0x180a30a4d
0x0000000180a30a38: 488b4320                 mov      rax, qword ptr [rbx + 0x20]
0x0000000180a30a3c: 488d4b30                 lea      rcx, [rbx + 0x30]
0x0000000180a30a40: 4885c0                   test     rax, rax
0x0000000180a30a43: 480f45c8                 cmovne   rcx, rax
0x0000000180a30a47: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a30a4a: ff5010                   call     qword ptr [rax + 0x10]
0x0000000180a30a4d: 488d055c411801           lea      rax, [rip + 0x118415c]
0x0000000180a30a54: 488903                   mov      qword ptr [rbx], rax
0x0000000180a30a57: 40f6c701                 test     dil, 1
0x0000000180a30a5b: 7410                     je       0x180a30a6d
0x0000000180a30a5d: 488b0d04113102           mov      rcx, qword ptr [rip + 0x2311104]
0x0000000180a30a64: 488bd3                   mov      rdx, rbx
0x0000000180a30a67: 488b01                   mov      rax, qword ptr [rcx]
0x0000000180a30a6a: ff5030                   call     qword ptr [rax + 0x30]
0x0000000180a30a6d: 488bc3                   mov      rax, rbx
```

#### Slot 31 (+0xf8) @ `0x180a28bb0`

```
0x0000000180a28bb0: e9bb260000               jmp      0x180a2b270
0x0000000180a28bb5: cc                       int3     
0x0000000180a28bb6: cc                       int3     
0x0000000180a28bb7: cc                       int3     
0x0000000180a28bb8: cc                       int3     
0x0000000180a28bb9: cc                       int3     
0x0000000180a28bba: cc                       int3     
0x0000000180a28bbb: cc                       int3     
0x0000000180a28bbc: cc                       int3     
0x0000000180a28bbd: cc                       int3     
0x0000000180a28bbe: cc                       int3     
0x0000000180a28bbf: cc                       int3     
0x0000000180a28bc0: 8b02                     mov      eax, dword ptr [rdx]
0x0000000180a28bc2: 8901                     mov      dword ptr [rcx], eax
0x0000000180a28bc4: c3                       ret      
0x0000000180a28bc5: cc                       int3     
0x0000000180a28bc6: cc                       int3     
0x0000000180a28bc7: cc                       int3     
0x0000000180a28bc8: cc                       int3     
0x0000000180a28bc9: cc                       int3     
0x0000000180a28bca: cc                       int3     
0x0000000180a28bcb: cc                       int3     
0x0000000180a28bcc: cc                       int3     
0x0000000180a28bcd: cc                       int3     
0x0000000180a28bce: cc                       int3     
0x0000000180a28bcf: cc                       int3     
0x0000000180a28bd0: 0fb602                   movzx    eax, byte ptr [rdx]
0x0000000180a28bd3: 8801                     mov      byte ptr [rcx], al
0x0000000180a28bd5: c3                       ret      
0x0000000180a28bd6: cc                       int3     
0x0000000180a28bd7: cc                       int3     
0x0000000180a28bd8: cc                       int3     
0x0000000180a28bd9: cc                       int3     
0x0000000180a28bda: cc                       int3     
0x0000000180a28bdb: cc                       int3     
0x0000000180a28bdc: cc                       int3     
0x0000000180a28bdd: cc                       int3     
0x0000000180a28bde: cc                       int3     
0x0000000180a28bdf: cc                       int3     
0x0000000180a28be0: 48895c2408               mov      qword ptr [rsp + 8], rbx
0x0000000180a28be5: 4889742410               mov      qword ptr [rsp + 0x10], rsi
0x0000000180a28bea: 57                       push     rdi
0x0000000180a28beb: 4883ec20                 sub      rsp, 0x20
0x0000000180a28bef: 33c0                     xor      eax, eax
0x0000000180a28bf1: 488bd9                   mov      rbx, rcx
0x0000000180a28bf4: 488901                   mov      qword ptr [rcx], rax
0x0000000180a28bf7: 48637a08                 movsxd   rdi, dword ptr [rdx + 8]
0x0000000180a28bfb: 488b32                   mov      rsi, qword ptr [rdx]
0x0000000180a28bfe: 897908                   mov      dword ptr [rcx + 8], edi
0x0000000180a28c01: 85ff                     test     edi, edi
0x0000000180a28c03: 7513                     jne      0x180a28c18
0x0000000180a28c05: 89410c                   mov      dword ptr [rcx + 0xc], eax
0x0000000180a28c08: 488b5c2430               mov      rbx, qword ptr [rsp + 0x30]
```

## 2. Readers of holder vtable `0x181bb55e8` — 51 sites

- Constructor (vtable install, write to `[reg+0]`): **51**
- Direct / indirect dispatcher (call through literal or forwarded ptr): **4**
- RTTI/type compare (`cmp` against literal): **0**
- Debug-log adjacent (sprintf/printf/OutputDebugString nearby): **0**
- Unclassified: **0**

### Per-site breakdown

| # | reader_va | insn | dest_reg | enclosing_fn | class | callback_invoke_va |
|---|-----------|------|----------|--------------|-------|--------------------|
| 1 | `0x180a2894e` | `488d0593cc1801           lea      rax, [rip + 0...` | rax | `0x180a28920` | constructor,direct-dispatcher | `0x180a289c5` |
| 2 | `0x180a289ce` | `488d0513cc1801           lea      rax, [rip + 0...` | rax | `0x180a289a0` | constructor |  |
| 3 | `0x180acfc89` | `488d0d58590e01           lea      rcx, [rip + 0...` | rcx | `0x180acfb6c` | constructor |  |
| 4 | `0x180ad35b3` | `488d0d2e200e01           lea      rcx, [rip + 0...` | rcx | `0x180ad31b3` | constructor |  |
| 5 | `0x180b214be` | `488d0523410901           lea      rax, [rip + 0...` | rax | `0x180b21490` | constructor |  |
| 6 | `0x180b2184e` | `488d05933d0901           lea      rax, [rip + 0...` | rax | `0x180b21820` | constructor |  |
| 7 | `0x180c1dcde` | `488d050379f900           lea      rax, [rip + 0...` | rax | `0x180c1dcb0` | constructor |  |
| 8 | `0x180c1dfde` | `488d050376f900           lea      rax, [rip + 0...` | rax | `0x180c1df50` | constructor |  |
| 9 | `0x180f9bbbe` | `488d05239ac100           lea      rax, [rip + 0...` | rax | `0x180f9bb90` | constructor |  |
| 10 | `0x180fb80de` | `488d0503d5bf00           lea      rax, [rip + 0...` | rax | `0x180fb80b0` | constructor |  |
| 11 | `0x180fb817e` | `488d0563d4bf00           lea      rax, [rip + 0...` | rax | `0x180fb8150` | constructor |  |
| 12 | `0x180fb821e` | `488d05c3d3bf00           lea      rax, [rip + 0...` | rax | `0x180fb8150` | constructor |  |
| 13 | `0x180fb82ae` | `488d0533d3bf00           lea      rax, [rip + 0...` | rax | `0x180fb8280` | constructor |  |
| 14 | `0x180fb834e` | `488d0593d2bf00           lea      rax, [rip + 0...` | rax | `0x180fb8320` | constructor |  |
| 15 | `0x180fec0bf` | `488d0d2295bc00           lea      rcx, [rip + 0...` | rcx | `0x180febf92` | constructor |  |
| 16 | `0x180feccba` | `488d0d2789bc00           lea      rcx, [rip + 0...` | rcx | `0x180fec940` | constructor |  |
| 17 | `0x180fed929` | `48488d0db77cbc00         lea      rcx, [rip + 0...` | rcx | `0x180fed529` | constructor |  |
| 18 | `0x180feed49` | `488d0d9868bc00           lea      rcx, [rip + 0...` | rcx | `0x180feec2e` | constructor |  |
| 19 | `0x180ff0226` | `488d0dbb53bc00           lea      rcx, [rip + 0...` | rcx | `0x180feff59` | constructor |  |
| 20 | `0x181016b2b` | `488d05b6eab900           lea      rax, [rip + 0...` | rax | `0x1810169ed` | constructor |  |
| 21 | `0x181016bd1` | `488d0510eab900           lea      rax, [rip + 0...` | rax | `0x1810169ed` | constructor |  |
| 22 | `0x181016d3c` | `488d05a5e8b900           lea      rax, [rip + 0...` | rax | `0x1810169ed` | constructor |  |
| 23 | `0x18106534e` | `488d059302b500           lea      rax, [rip + 0...` | rax | `0x181065320` | constructor |  |
| 24 | `0x18106598e` | `488d0553fcb400           lea      rax, [rip + 0...` | rax | `0x181065960` | constructor |  |
| 25 | `0x181099648` | `488d0d99bfb100           lea      rcx, [rip + 0...` | rcx | `0x1810995c8` | constructor |  |
| 26 | `0x18109a257` | `488d0d8ab3b100           lea      rcx, [rip + 0...` | rcx | `0x18109a1e3` | constructor |  |
| 27 | `0x1810fba71` | `40488d056f9bab00         lea      rax, [rip + 0...` | rax | `0x1810fb9e0` | constructor |  |
| 28 | `0x1810fd55e` | `488d058380ab00           lea      rax, [rip + 0...` | rax | `0x1810fd530` | constructor |  |
| 29 | `0x1810fd7ee` | `488d05f37dab00           lea      rax, [rip + 0...` | rax | `0x1810fd7c0` | constructor |  |
| 30 | `0x1811021c7` | `488d051a34ab00           lea      rax, [rip + 0...` | rax | `0x181102190` | constructor |  |
| 31 | `0x18115f93e` | `488d05a35ca500           lea      rax, [rip + 0...` | rax | `0x18115f910` | constructor |  |
| 32 | `0x1811f257e` | `488d0563309c00           lea      rax, [rip + 0...` | rax | `0x1811f2550` | constructor |  |
| 33 | `0x1812d6c11` | `488d05d0e98d00           lea      rax, [rip + 0...` | rax | `0x1812d6ba0` | constructor |  |
| 34 | `0x1812d6e4e` | `488d0593e78d00           lea      rax, [rip + 0...` | rax | `0x1812d6e20` | constructor |  |
| 35 | `0x1813b1b9e` | `488d05433a8000           lea      rax, [rip + 0...` | rax | `0x1813b1b70` | constructor |  |
| 36 | `0x1813b249e` | `488d0543318000           lea      rax, [rip + 0...` | rax | `0x1813b2470` | constructor |  |
| 37 | `0x1813e0836` | `488d0dab4d7d00           lea      rcx, [rip + 0...` | rcx | `0x1813e0436` | constructor |  |
| 38 | `0x18140dc85` | `488d0d5c797a00           lea      rcx, [rip + 0...` | rcx | `0x18140d885` | constructor |  |
| 39 | `0x18143a710` | `488d05d1ae7700           lea      rax, [rip + 0...` | rax | `0x18143a710` | constructor,direct-dispatcher | `0x18143a785` |
| 40 | `0x18143eacf` | `488d0d126b7700           lea      rcx, [rip + 0...` | rcx | `0x18143e6cf` | constructor |  |
| 41 | `0x18149257e` | `488d0563307200           lea      rax, [rip + 0...` | rax | `0x181492550` | constructor |  |
| 42 | `0x1814a4c1f` | `488d05c2097100           lea      rax, [rip + 0...` | rax | `0x1814a4b90` | constructor |  |
| 43 | `0x1814a4d6f` | `488d0572087100           lea      rax, [rip + 0...` | rax | `0x1814a4ce0` | constructor |  |
| 44 | `0x1814a4eb6` | `488d052b077100           lea      rax, [rip + 0...` | rax | `0x1814a4ea6` | constructor,direct-dispatcher | `0x1814a4f2e` |
| 45 | `0x1814a6e27` | `488d05bae77000           lea      rax, [rip + 0...` | rax | `0x1814a6df0` | constructor,direct-dispatcher | `0x1814a6ea3` |
| 46 | `0x18155a0e3` | `488d05feb46500           lea      rax, [rip + 0...` | rax | `0x18155a070` | constructor |  |
| 47 | `0x1815de449` | `488d0598715d00           lea      rax, [rip + 0...` | rax | `0x1815de3b0` | constructor |  |
| 48 | `0x1815f73be` | `488d0523e25b00           lea      rax, [rip + 0...` | rax | `0x1815f7390` | constructor |  |
| 49 | `0x1815f77de` | `488d0503de5b00           lea      rax, [rip + 0...` | rax | `0x1815f7710` | constructor |  |
| 50 | `0x1815f787e` | `488d0563dd5b00           lea      rax, [rip + 0...` | rax | `0x1815f7850` | constructor |  |
| 51 | `0x18166579e` | `488d0543fe5400           lea      rax, [rip + 0...` | rax | `0x181665770` | constructor |  |

## 3. Callback-invocation sites — full argument flow

4 readers exhibit a `call [reg+disp]` through the vtable literal within 128 bytes. For each, the trailing `arg_setup` lists the last 16 mov/lea instructions targeting rcx/rdx/r8/r9 — the four Win64 fastcall arg regs.

### Invoker 1 @ `0x180a2894e` -> call @ `0x180a289c5`

- Enclosing fn: `0x180a28920`
- Classification: constructor,direct-dispatcher

Arg setup (preceding writes to rcx/rdx/r8/r9):

```
0x0000000180a28930: 488b0d31923102           mov      rcx, qword ptr [rip + 0x2319231]
0x0000000180a28937: ba28000000               mov      edx, 0x28
0x0000000180a2893c: 41b808000000             mov      r8d, 8
0x0000000180a2894b: 4c8bc0                   mov      r8, rax
0x0000000180a28960: 488b4b10                 mov      rcx, qword ptr [rbx + 0x10]
0x0000000180a28971: 488b4b18                 mov      rcx, qword ptr [rbx + 0x18]
0x0000000180a28980: 488b4b20                 mov      rcx, qword ptr [rbx + 0x20]
```

### Invoker 2 @ `0x18143a710` -> call @ `0x18143a785`

- Enclosing fn: `0x18143a710`
- Classification: constructor,direct-dispatcher

Arg setup (preceding writes to rcx/rdx/r8/r9):

```
```

### Invoker 3 @ `0x1814a4eb6` -> call @ `0x1814a4f2e`

- Enclosing fn: `0x1814a4ea6`
- Classification: constructor,direct-dispatcher

Arg setup (preceding writes to rcx/rdx/r8/r9):

```
0x00000001814a4eae: 488bc8                   mov      rcx, rax
0x00000001814a4edc: 4c8d4c2420               lea      r9, [rsp + 0x20]
0x00000001814a4ee5: 4c8bc5                   mov      r8, rbp
0x00000001814a4eec: 488bd6                   mov      rdx, rsi
```

### Invoker 4 @ `0x1814a6e27` -> call @ `0x1814a6ea3`

- Enclosing fn: `0x1814a6df0`
- Classification: constructor,direct-dispatcher

Arg setup (preceding writes to rcx/rdx/r8/r9):

```
0x00000001814a6e05: 488b0d5cad8901           mov      rcx, qword ptr [rip + 0x189ad5c]
0x00000001814a6e0f: ba28000000               mov      edx, 0x28
0x00000001814a6e14: 41b808000000             mov      r8d, 8
0x00000001814a6e20: 488bd0                   mov      rdx, rax
```

## 4. Inferred OnClientActionRequired holder / action-struct shape

Offsets accessed via `[reg+disp]` within the enclosing fns of constructor + dispatcher readers:

| offset | access count | example |
|--------|--------------|---------|
| `0x0` | 753 | `@0x180a28942 mov rax, qword ptr [rcx]` |
| `0xa` | 4 | `@0x180ad3216 movups xmmword ptr [rcx + 0xa], xmm1` |
| `0xc` | 214 | `@0x180a2896d lock inc dword ptr [rcx + 0xc]` |
| `0xe` | 2 | `@0x1810fbc08 movsd qword ptr [rax + 0xe], xmm1` |
| `0xf` | 1 | `@0x18155a091 mov qword ptr [rbp + 0xf], rax` |
| `0x10` | 372 | `@0x180a28945 call qword ptr [rax + 0x10]` |
| `0x11` | 2 | `@0x1813b251a cmp byte ptr [rcx + 0x11], 0` |
| `0x12` | 2 | `@0x1813b2510 cmp byte ptr [rcx + 0x12], 0` |
| `0x14` | 4 | `@0x1813b24fa cmp byte ptr [rcx + 0x14], 0` |
| `0x18` | 148 | `@0x180a28971 mov rcx, qword ptr [rbx + 0x18]` |
| `0x1c` | 4 | `@0x180f9bd12 mov eax, dword ptr [rcx + 0x1c]` |
| `0x1e` | 1 | `@0x180feff93 movsd qword ptr [rax + 0x1e], xmm0` |
| `0x20` | 139 | `@0x180a28980 mov rcx, qword ptr [rbx + 0x20]` |
| `0x24` | 8 | `@0x180b219c7 mov dword ptr [rsi + 0x24], eax` |
| `0x28` | 75 | `@0x180a28a08 mov rcx, qword ptr [rbx + 0x28]` |
| `0x2e` | 1 | `@0x1813e04bf movsd qword ptr [rax + 0x2e], xmm1` |
| `0x30` | 111 | `@0x180a28a10 mov rcx, qword ptr [rbx + 0x30]` |
| `0x34` | 11 | `@0x180a28b5f mov ecx, dword ptr [rbx + 0x34]` |
| `0x38` | 46 | `@0x180c1dd24 mov rcx, qword ptr [rbx + 0x38]` |
| `0x3c` | 1 | `@0x1811f25cf mov ecx, dword ptr [rbx + 0x3c]` |
| `0x3e` | 2 | `@0x180ad31cb movsd qword ptr [rcx + 0x3e], xmm0` |
| `0x40` | 58 | `@0x180b21624 mov r8, qword ptr [rdi + 0x40]` |
| `0x44` | 5 | `@0x1810fd64d mov ecx, dword ptr [rdi + 0x44]` |
| `0x48` | 36 | `@0x180c1e031 movsd xmm1, qword ptr [rbx + 0x48]` |
| `0x4c` | 1 | `@0x1815f755e mov dword ptr [rbx + 0x4c], eax` |
| `0x50` | 19 | `@0x180c1dda2 mov r8, qword ptr [rdi + 0x50]` |
| `0x54` | 1 | `@0x1810fbbdf cmp eax, dword ptr [rbx + 0x54]` |
| `0x58` | 7 | `@0x180fb81d3 movsd xmm1, qword ptr [rbx + 0x58]` |
| `0x60` | 11 | `@0x180acfcec mov qword ptr [r15 + 0x60], rsi` |
| `0x68` | 13 | `@0x180acfcfc mov qword ptr [r15 + 0x68], rsi` |
| `0x70` | 3 | `@0x180acfd0c mov qword ptr [r15 + 0x70], rax` |
| `0x78` | 4 | `@0x1810fbb96 movups xmmword ptr [rbx + 0x78], xmm0` |
| `0x7f` | 1 | `@0x18155a0d8 mov rdx, qword ptr [rbp + 0x7f]` |
| `0x80` | 5 | `@0x180fecd37 mov qword ptr [rbx + 0x80], rax` |

- Max observed offset: `0x80`
- Holder alloc size from Stage 10: `0x28` (per `AddNotifyClientActionRequired` call to allocator)
- **Inferred struct size**: `0x88` bytes

### Proposed C layout

```c
struct ClientActionRequiredNotifyHolder {
    void*    vtable;              // +0x00  installed via LEA from 0x181bb55e8
    void*    manager_backref;     // +0x08  back-pointer to notify-manager singleton
    void*    client_data;         // +0x10  opaque arg passed back to user callback
    void*    user_callback;       // +0x18  OnClientActionRequired function pointer
    uint64_t notification_id;     // +0x20  returned to EOS_AntiCheatServer_AddNotify caller
};

// Action notification payload (passed to user_callback as 2nd arg):
struct EOS_AntiCheatCommon_OnClientActionRequiredCallbackInfo {
    void*                 ClientData;        // +0x00 echoed from holder.client_data
    EOS_ProductUserId     ClientHandle;      // +0x08 which client the action targets
    EOS_AntiCheatCommon_ClientAction   ClientAction;       // +0x10 enum (ban/kick/etc)
    EOS_AntiCheatCommon_ClientActionReason ActionReasonCode;  // +0x14 enum
    char*                 ActionReasonDetailsString;    // +0x18 heap string (optional)
};
```

The 0x28-byte holder is **the registration record** (keeps the user's callback+ctx). The second arg to the user callback is the EOS_AntiCheatCommon_OnClientActionRequired*CallbackInfo struct — that's the ban-notify payload the real UnprotectMessage/ReceiveMessage code path assembles after kernel-mode AC verifies the Ban blob.

## 5. Debug / log fingerprints near invocation sites

_No logger-import calls observed in windows around invocation sites (release-build EOSSDK strips libc fmt paths — any strings live in SDK's own internal logger which is not an IAT thunk)._

## 6. Synthesis — the OnClientActionRequired callback chain

1. Game code calls `EOS_AntiCheatServer_AddNotifyClientActionRequired(handle, opts, client_data, user_cb)` → trampolines into slot 0x10 impl at `0x180a28920`.
2. Impl allocates a 0x28-byte holder, installs vtable `0x181bb55e8` at holder[0], stores `user_cb`+`client_data`, registers the holder with the SDK-wide notify manager at `0x182d41b68`, returns the notification id.
3. When the AC verification path (originating in `EOS_AntiCheatServer_ReceiveMessageFromClient` / `UnprotectMessage`) determines a client needs enforcement, it looks up all holders with vtable `0x181bb55e8` and invokes `holder->vtable->slot_*(holder, &action_info)`.
4. The slot dispatches to the user's callback with the `OnClientActionRequiredCallbackInfo` payload above. The SDK receives the Ban/Kick/Trust/RemoveAllClients return out-of-band via `EOS_AntiCheatServer_RegisterClient`/`UnregisterClient` or by the game code calling back into the SDK.
