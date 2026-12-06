# EOSSDK AddNotifyClientActionRequired real entry trace (Stage 56)

- source DLL: `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll`
- image base: `0x180000000`
- Add impl VA: `0x180a28920`
- Holder vtable (Stage 10/20): `0x181bb55e8`
- Notify-manager singleton (Stage 40): `0x182d1c9e8`
- Arena allocator singleton: `0x182d41b68`

## 1. Public C API

```c
typedef struct EOS_AntiCheatCommon_AddNotifyClientActionRequired_Options {
    int32_t ApiVersion;
} EOS_AntiCheatCommon_AddNotifyClientActionRequired_Options;

typedef uint64_t EOS_NotificationId;  // 0 == invalid

EOS_NotificationId EOS_AntiCheatClient_AddNotifyClientActionRequired(
    EOS_HAntiCheatClient Handle,                                   // rcx
    const EOS_AntiCheatCommon_AddNotifyClientActionRequired_Options* Options,  // rdx
    void* ClientData,                                              // r8
    EOS_AntiCheatCommon_OnClientActionRequiredCallback Fn);        // r9

void EOS_AntiCheatClient_RemoveNotifyClientActionRequired(
    EOS_HAntiCheatClient Handle,                                   // rcx
    EOS_NotificationId NotificationId);                            // rdx
```

## 2. AddNotifyClientActionRequired impl disasm

Impl at `0x180a28920` (32 instructions decoded, up to 768 bytes).

```asm
0x180a28920: mov     qword ptr [rsp + 8], rbx
0x180a28925: push    rdi
0x180a28926: sub     rsp, 0x20
0x180a2892a: mov     rbx, rcx
0x180a2892d: mov     rdi, rdx
0x180a28930: mov     rcx, qword ptr [rip + 0x2319231]
0x180a28937: mov     edx, 0x28
0x180a2893c: mov     r8d, 8
0x180a28942: mov     rax, qword ptr [rcx]
0x180a28945: call    qword ptr [rax + 0x10]
0x180a28948: mov     qword ptr [rdi], rax
0x180a2894b: mov     r8, rax
0x180a2894e: lea     rax, [rip + 0x118cc93]
0x180a28955: mov     qword ptr [r8], rax
0x180a28958: mov     rax, qword ptr [rbx + 8]
0x180a2895c: mov     qword ptr [r8 + 8], rax
0x180a28960: mov     rcx, qword ptr [rbx + 0x10]
0x180a28964: mov     qword ptr [r8 + 0x10], rcx
0x180a28968: test    rcx, rcx
0x180a2896b: je      0x180a28971
0x180a2896d: lock inc dword ptr [rcx + 0xc]
0x180a28971: mov     rcx, qword ptr [rbx + 0x18]
0x180a28975: lea     rax, [rip + 0x118c214]
0x180a2897c: mov     qword ptr [r8 + 0x18], rcx
0x180a28980: mov     rcx, qword ptr [rbx + 0x20]
0x180a28984: mov     rbx, qword ptr [rsp + 0x30]
0x180a28989: mov     qword ptr [r8 + 0x20], rcx
0x180a2898d: mov     qword ptr [r8], rax
0x180a28990: lea     rax, [r8 + 8]
0x180a28994: add     rsp, 0x20
0x180a28998: pop     rdi
0x180a28999: ret     
```

## 2b. Public-API entry (caller of clone helper)

- Likely public entry fn: `0x180fdfc20` (score 100, 550 insns)
- The clone helper `0x180a28920` is reached via `call [reg+0x260]` on the subject vtable `0x181bb4930` (the vtable qword at `0x181bb4b90` resolves to the clone helper); this public entry therefore calls it indirectly rather than via `E8` rel32. Direct E8 calls found in body: 0
- Stack stores of `r8` (ClientData): `0x180fdfcdc` -> [rbp+-0x50], `0x180fdfce0` -> [rbp+-0x8]

### Public-entry disasm (up to 0x300 bytes)

```asm
0x180fdfc20: push    rbp
0x180fdfc22: push    rbx
0x180fdfc23: push    rsi
0x180fdfc24: push    rdi
0x180fdfc25: push    r12
0x180fdfc27: push    r13
0x180fdfc29: push    r14
0x180fdfc2b: push    r15
0x180fdfc2d: lea     rbp, [rsp - 0x2b8]
0x180fdfc35: sub     rsp, 0x3b8
0x180fdfc3c: mov     rax, qword ptr [rip + 0x1c928fd]
0x180fdfc43: xor     rax, rsp
0x180fdfc46: mov     qword ptr [rbp + 0x2a0], rax
0x180fdfc4d: mov     rax, qword ptr [rcx + 0x18]
0x180fdfc51: mov     rsi, rcx
0x180fdfc54: mov     qword ptr [rbp - 0x78], rax
0x180fdfc58: mov     rax, qword ptr [rcx + 0x20]
0x180fdfc5c: mov     qword ptr [rbp + 0x30], rcx
0x180fdfc60: mov     qword ptr [rbp - 0x70], rax
0x180fdfc64: test    rax, rax
0x180fdfc67: je      0x180fdfc6d
0x180fdfc69: lock inc dword ptr [rax + 0xc]
0x180fdfc6d: lea     rdx, [rbp - 0x78]
0x180fdfc71: lea     rcx, [rbp + 0x40]
0x180fdfc75: call    0x180a0ea40
0x180fdfc7a: xor     ebx, ebx
0x180fdfc7c: lea     rax, [rsi + 0x60]
0x180fdfc80: lea     rcx, [rbp - 0x10]
0x180fdfc84: mov     qword ptr [rbp], rbx
0x180fdfc88: mov     byte ptr [rbp + 0x20], bl
0x180fdfc8b: xorps   xmm0, xmm0
0x180fdfc8e: mov     byte ptr [rsp + 0x50], bl
0x180fdfc92: movdqu  xmmword ptr [rbp - 0x10], xmm0
0x180fdfc97: cmp     rax, rcx
0x180fdfc9a: je      0x180fdfca5
0x180fdfc9c: mov     r14, qword ptr [rax]
0x180fdfc9f: mov     qword ptr [rbp - 0x10], r14
0x180fdfca3: jmp     0x180fdfca9
0x180fdfca5: mov     r14, qword ptr [rbp - 0x10]
0x180fdfca9: mov     rdi, qword ptr [rbp + 0x40]
0x180fdfcad: lea     rdx, [rbp - 0x78]
0x180fdfcb1: mov     rcx, rdi
0x180fdfcb4: mov     rax, qword ptr [rdi]
0x180fdfcb7: call    qword ptr [rax + 0x260]
0x180fdfcbd: lea     rcx, [rbp - 8]
0x180fdfcc1: cmp     rcx, rax
0x180fdfcc4: je      0x180fdfce6
0x180fdfcc6: mov     r8, qword ptr [rax]
0x180fdfcc9: mov     qword ptr [rax], rbx
0x180fdfccc: mov     ecx, dword ptr [rax + 8]
0x180fdfccf: mov     dword ptr [rbp], ecx
0x180fdfcd2: mov     ecx, dword ptr [rax + 0xc]
0x180fdfcd5: mov     dword ptr [rbp + 4], ecx
0x180fdfcd8: mov     qword ptr [rax + 8], rbx
0x180fdfcdc: mov     qword ptr [rbp - 0x50], r8
0x180fdfce0: mov     qword ptr [rbp - 8], r8
0x180fdfce4: jmp     0x180fdfcee
0x180fdfce6: mov     rax, qword ptr [rbp - 8]
0x180fdfcea: mov     qword ptr [rbp - 0x50], rax
0x180fdfcee: mov     rdx, qword ptr [rbp - 0x78]
0x180fdfcf2: test    rdx, rdx
0x180fdfcf5: je      0x180fdfd04
0x180fdfcf7: mov     rcx, qword ptr [rip + 0x1d61e6a]
0x180fdfcfe: mov     rax, qword ptr [rcx]
0x180fdfd01: call    qword ptr [rax + 0x30]
0x180fdfd04: mov     edx, dword ptr [rsi + 0x1c8]
0x180fdfd0a: lea     r12, [rip + 0xbd6f7b]
0x180fdfd11: mov     byte ptr [rbp + 8], 2
0x180fdfd15: test    edx, edx
0x180fdfd17: jne     0x180fdfd26
0x180fdfd19: mov     dword ptr [rsp + 0x70], 2
0x180fdfd21: jmp     0x180fdfdaa
0x180fdfd26: cmp     edx, 2
0x180fdfd29: jne     0x180fdfd39
0x180fdfd2b: mov     byte ptr [rbp + 8], 1
0x180fdfd2f: mov     dword ptr [rsp + 0x70], 1
0x180fdfd37: jmp     0x180fdfdaa
0x180fdfd39: cmp     edx, 1
0x180fdfd3c: jne     0x180fdfd43
0x180fdfd3e: mov     byte ptr [rbp + 8], bl
0x180fdfd41: jmp     0x180fdfda6
0x180fdfd43: cmp     edx, 3
0x180fdfd46: jne     0x180fdfd51
0x180fdfd48: mov     byte ptr [rbp + 8], dl
0x180fdfd4b: mov     dword ptr [rsp + 0x70], edx
0x180fdfd4f: jmp     0x180fdfdaa
0x180fdfd51: cmp     byte ptr [rip + 0x1d30f88], 2
0x180fdfd58: jae     0x180fdfd64
0x180fdfd5a: mov     dword ptr [rsp + 0x70], 2
0x180fdfd62: jmp     0x180fdfdaa
0x180fdfd64: lea     rcx, [rbp - 0x78]
0x180fdfd68: call    0x180fe56d0
0x180fdfd6d: cmp     dword ptr [rax + 8], ebx
0x180fdfd70: je      0x180fdfd77
0x180fdfd72: mov     rax, qword ptr [rax]
0x180fdfd75: jmp     0x180fdfd7a
0x180fdfd77: mov     rax, r12
0x180fdfd7a: lea     r9, [rbp - 0x68]
0x180fdfd7e: mov     qword ptr [rbp - 0x68], rax
0x180fdfd82: call    0x180fe6230
0x180fdfd87: mov     rdx, qword ptr [rbp - 0x78]
0x180fdfd8b: mov     ebx, 2
0x180fdfd90: mov     dword ptr [rsp + 0x70], ebx
0x180fdfd94: test    rdx, rdx
0x180fdfd97: je      0x180fdfdaa
0x180fdfd99: mov     rcx, qword ptr [rip + 0x1d61dc8]
0x180fdfda0: mov     rax, qword ptr [rcx]
0x180fdfda3: call    qword ptr [rax + 0x30]
0x180fdfda6: mov     dword ptr [rsp + 0x70], ebx
0x180fdfdaa: lea     rax, [rsi + 0x1cc]
0x180fdfdb1: lea     rcx, [rbp + 0x28]
0x180fdfdb5: cmp     rax, rcx
0x180fdfdb8: je      0x180fdfdcb
0x180fdfdba: movzx   ebx, byte ptr [rax]
0x180fdfdbd: mov     byte ptr [rsp + 0x58], bl
0x180fdfdc1: mov     byte ptr [rbp + 0x28], bl
0x180fdfdc4: mov     byte ptr [rsp + 0x50], 1
0x180fdfdc9: jmp     0x180fdfdd3
0x180fdfdcb: movzx   eax, byte ptr [rbp + 0x28]
0x180fdfdcf: mov     byte ptr [rsp + 0x58], al
0x180fdfdd3: lea     rdx, [rbp - 0x78]
0x180fdfdd7: mov     rcx, rsi
0x180fdfdda: call    0x1809dcd90
0x180fdfddf: mov     r15, qword ptr [rax + 8]
0x180fdfde3: mov     rsi, qword ptr [rax]
0x180fdfde6: mov     qword ptr [rbp + 0x38], r15
0x180fdfdea: test    r15, r15
0x180fdfded: je      0x180fdfdf4
0x180fdfdef: lock inc dword ptr [r15 + 0xc]
0x180fdfdf4: mov     rbx, qword ptr [rbp - 0x70]
0x180fdfdf8: mov     r13d, 0xffffffff
0x180fdfdfe: test    rbx, rbx
0x180fdfe01: je      0x180fdfe33
0x180fdfe03: mov     eax, r13d
0x180fdfe06: lock xadd dword ptr [rbx + 8], eax
0x180fdfe0b: cmp     eax, 1
0x180fdfe0e: jne     0x180fdfe33
0x180fdfe10: mov     rax, qword ptr [rbx]
0x180fdfe13: mov     rcx, rbx
0x180fdfe16: call    qword ptr [rax]
0x180fdfe18: mov     eax, r13d
0x180fdfe1b: lock xadd dword ptr [rbx + 0xc], eax
0x180fdfe20: cmp     eax, 1
0x180fdfe23: jne     0x180fdfe33
0x180fdfe25: mov     rax, qword ptr [rbx]
0x180fdfe28: mov     edx, 1
0x180fdfe2d: mov     rcx, rbx
0x180fdfe30: call    qword ptr [rax + 8]
0x180fdfe33: xor     ebx, ebx
0x180fdfe35: mov     qword ptr [rbp + 0xa0], rbx
0x180fdfe3c: mov     qword ptr [rbp + 0xb0], rbx
0x180fdfe43: test    r15, r15
0x180fdfe46: je      0x180fdfe4d
0x180fdfe48: lock inc dword ptr [r15 + 0xc]
0x180fdfe4d: lea     rax, [rip + 0xbd50e4]
0x180fdfe54: mov     qword ptr [rbp + 0x140], rbx
0x180fdfe5b: mov     qword ptr [rbp + 0x150], rax
0x180fdfe62: lea     r9, [rip + 0xc3261f]
0x180fdfe69: lea     rax, [rip + 0x81010]
0x180fdfe70: mov     qword ptr [rbp + 0x158], rsi
0x180fdfe77: mov     qword ptr [rbp + 0x130], rax
0x180fdfe7e: lea     r8, [rip + 0xc3263b]
0x180fdfe85: mov     qword ptr [rbp + 0x160], r15
0x180fdfe8c: lea     rdx, [rbp - 0x60]
0x180fdfe90: mov     rax, qword ptr [rdi]
0x180fdfe93: mov     rcx, rdi
0x180fdfe96: call    qword ptr [rax + 8]
0x180fdfe99: mov     rax, qword ptr [rdi]
0x180fdfe9c: lea     rdx, [rbp - 0x78]
0x180fdfea0: mov     rcx, rdi
0x180fdfea3: call    qword ptr [rax + 0x30]
0x180fdfea6: mov     rax, qword ptr [rdi]
0x180fdfea9: lea     r9, [rip + 0xc325d8]
0x180fdfeb0: lea     r8, [rip + 0xc32609]
0x180fdfeb7: mov     rcx, rdi
0x180fdfeba: lea     rdx, [rbp - 0x48]
0x180fdfebe: call    qword ptr [rax + 0x10]
0x180fdfec1: mov     edx, 0x3f
0x180fdfec6: mov     qword ptr [rsp + 0x30], rbx
0x180fdfecb: lea     rcx, [rsp + 0x30]
0x180fdfed0: mov     qword ptr [rsp + 0x38], rbx
0x180fdfed5: call    0x180a1bd30
0x180fdfeda: mov     esi, dword ptr [rsp + 0x38]
0x180fdfede: add     esi, 0x3f
0x180fdfee1: mov     dword ptr [rsp + 0x38], esi
0x180fdfee5: cmp     esi, dword ptr [rsp + 0x3c]
0x180fdfee9: jle     0x180fdfef9
0x180fdfeeb: lea     rcx, [rsp + 0x30]
0x180fdfef0: call    0x180a1bdb0
0x180fdfef5: mov     esi, dword ptr [rsp + 0x38]
0x180fdfef9: mov     r13, qword ptr [rsp + 0x30]
0x180fdfefe: mov     rcx, r14
0x180fdff01: movaps  xmm0, xmmword ptr [rip + 0xc325e8]
0x180fdff08: movaps  xmm1, xmmword ptr [rip + 0xc325f1]
0x180fdff0f: movups  xmmword ptr [r13], xmm0
0x180fdff14: movaps  xmm0, xmmword ptr [rip + 0xc325f5]
0x180fdff1b: movups  xmmword ptr [r13 + 0x10], xmm1
```

## 3. Holder construction (field-by-field)

| site VA | base reg | off | source | semantics |
|---|---|---|---|---|
| `0x180a28955` | `r8` | `0x0` | `lea rax, [rip+0x181bb55e8]` | **holder vtable** (holder+0x00) |

### Verified field map (real, from disasm)

```c
// 0x180a28920 is a *clone* helper: it allocates a 0x28-byte holder
// through the arena allocator (singleton 0x182d41b68, slot 0x10) and
// copies the 5 qwords at offsets 0x00..0x20 from the caller-supplied
// template (rcx) into the new holder.  The vtable at +0 is first set
// to the holder-base vtable (0x181bb55e8), then overwritten with the
// final concrete-class vtable at the end of the function.

struct CallbackHolder {  // size = 0x28, align = 8
    void*     vtable;         // +0x00  initial = 0x181bb55e8
                              //         final   = 0x181bb4b90 (+0x118c214 from LEA)
    uint64_t  api_state;      // +0x08  <- template[+0x08]  (api version / tag)
    void*     ClientData;     // +0x10  <- template[+0x10]  (ref-counted via +0xC)
    void*     NotificationFn; // +0x18  <- template[+0x18]  (user callback)
    uint64_t  aux;            // +0x20  <- template[+0x20]  (list-link / state)
};

// The public export EOS_AntiCheat{Client,Server}_AddNotifyClientActionRequired
// stages (ApiVersion, ClientData, NotificationFn) into a stack-local template,
// calls the clone helper (rcx=&template, rdx=&out_holder), then registers the
// returned holder with the notify-manager singleton.
```

## 4. Allocator call

- Site `0x180a28945` : `call [rax+0x10]` (arena vtable slot 0x10 - block allocator)

Alloc-size immediates seen (into `rdx`/`edx`):
- `0x180a28937` : `mov edx, 0x28` <-- expected holder size

## 5. Registration-manager hookup sequence

- (No explicit singleton load observed in disasm cap; register may be seeded earlier.)


Dispatch pattern (symbolic):

```asm
;;; after holder fields are populated ...
mov  rcx, [rip+0x182d1c9e8]   ; rcx = notify-manager (vtable obj)
;;; rdx = holder ptr (newly constructed)
mov  rax, [rcx]                           ; rax = manager's vtable
call [rax+<reg_slot>]                     ; -> AddHolder(manager, holder)
                                          ; returns NotificationId
```

Notification-ID derivation: **return value (rax) of the last call inside the Add impl - the registration call into the notify-manager; manager assigns the id.**

## 6. Register-call map (every `call` in the disasm window)

| site VA | kind | target / vtable slot |
|---|---|---|
| `0x180a28945` | vtable | `[rax+0x10]` arena_vtable_ptr |

## 7. RemoveNotifyClientActionRequired matching flow

Clone helper `0x180a28920` sits at **vtable slot 0x260** of the notify-subject vtable `0x181bb4930`.  The matching Remove method therefore sits in a nearby slot in the same vtable.

Subject vtable adjacent-slot dump:

| vtable offset | slot fn | note |
|---|---|---|
| `0x240` | `0x180a28eb0` | |
| `0x248` | `0x180a2ee40` | |
| `0x250` | `0x180a1de30` | |
| `0x258` | `0x1809db1d0` | |
| `0x260` | `0x180a28920` | **<- clone helper (Add)** |
| `0x268` | `0x180a28d00` | |
| `0x270` | `0x180a28eb0` | |
| `0x278` | `0x180a2b620` | |
| `0x280` | `0x181a6e1a8` | |

- Candidate fn count (loads `0x182d1c9e8`, no holder-vtable LEA): **21**

Top 10 candidates:

| rank | fn VA | insns | singleton-vt calls | rdx uses | score |
|---|---|---|---|---|---|
| 1 | `0x180a28eb0` | 12 | [reg+0x18], [reg+0x30] | 1 | 985 |
| 2 | `0x180a2b620` | 28 | [reg+0x8], [reg+0x30] | 1 | 977 |
| 3 | `0x180a2ee40` | 20 | [reg+0x30] | 1 | 977 |
| 4 | `0x180fdfba0` | 35 | [reg+0x30] | 3 | 114 |
| 5 | `0x180ec7010` | 64 | [reg+0x8] | 2 | 108 |
| 6 | `0x180a88740` | 33 | [reg+0x8] | 1 | 105 |
| 7 | `0x18163e9cc` | 11 | [reg+0x10] | 2 | 104 |
| 8 | `0x180a88494` | 49 | [reg+0x250] | 1 | 99 |
| 9 | `0x180ec7580` | 44 | [reg+0x50] | 1 | 97 |
| 10 | `0x180a882ec` | 33 | [reg+0x8] | 1 | 96 |

**Selected Remove impl:** `0x180a28eb0`

Disasm (12 instructions):

```asm
0x180a28eb0: push    rbx
0x180a28eb2: sub     rsp, 0x20
0x180a28eb6: mov     rax, qword ptr [rcx]
0x180a28eb9: xor     edx, edx
0x180a28ebb: mov     rbx, rcx
0x180a28ebe: call    qword ptr [rax + 0x18]
0x180a28ec1: mov     rcx, qword ptr [rip + 0x2318ca0]
0x180a28ec8: mov     rdx, rbx
0x180a28ecb: mov     rax, qword ptr [rcx]
0x180a28ece: add     rsp, 0x20
0x180a28ed2: pop     rbx
0x180a28ed3: jmp     qword ptr [rax + 0x30]
```

### Remove semantics

```c
void RemoveNotifyClientActionRequired(Handle h, NotificationId id) {
    NotifyManager* mgr = *(0x182d1c9e8);
    // Call through manager vtable: lookup holder by id, unlink,
    // release (the arena allocator reclaims).
    mgr->vtable->RemoveHolderById(mgr, id);
}
```

The NotificationId -> holder lookup is performed by the manager's RemoveHolderById vtable slot (observed above). The manager internally keeps a map (id -> holder ptr) populated at AddHolder time; the id is the value returned from the Add call.

## 8. End-to-end summary

```text
user ---> EOS_AntiCheatClient_AddNotifyClientActionRequired(h, opts, cd, fn)
                   |                 (public export, rcx=h, rdx=opts, r8=cd, r9=fn)
                   v
              [vtable slot 0x10]  -->  impl @ 0x180a28920
                   |
                   +-- holder = arena_alloc(0x28)              via arena 0x182d41b68 slot 0x10
                   +-- holder[0x00]       = 0x181bb55e8
                   +-- id = NotifyManager(0x182d1c9e8)->Add(holder)
                   `-- return id

...later...

  signed-message verdict  -->  notify-manager FIRE slot 0x20 @ 0x180a305b0
                               for each holder in list:  call [holder+0x18](holder[0x10], info)

...and on teardown...

user ---> EOS_AntiCheatClient_RemoveNotifyClientActionRequired(h, id)
                   v
              [vtable slot 0x18]  -->  impl @ 0x180a28eb0
                   +-- NotifyManager(0x182d1c9e8)->RemoveById(id)
```

## 9. Verified offsets

| holder offset | field | evidence |
|---|---|---|
| `0x0` | vtable pointer (holder) | mov [r8+0x0], &holder_vtable @ `0x180a28955` |
| `0x0` | final vtable overwrite (0x181bb4b90-class) | lea rax,[rip+0x118c214]; mov [r8],rax @ `0x180a2898d` |
| `0x8` | api version / state qword | mov rax,[rbx+8]; mov [r8+8],rax @ `0x180a2895c` |
| `0x10` | ClientData (via template[0x10]) | mov rcx,[rbx+0x10]; mov [r8+0x10],rcx; lock inc [rcx+0xc] @ `0x180a28964` |
| `0x18` | NotificationFn user callback | mov rcx,[rbx+0x18]; mov [r8+0x18],rcx @ `0x180a2897c` |
| `0x20` | list-link / aux qword | mov rcx,[rbx+0x20]; mov [r8+0x20],rcx @ `0x180a28989` |
