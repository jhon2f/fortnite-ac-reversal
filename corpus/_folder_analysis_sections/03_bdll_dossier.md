# Section 03: b.dll (EasyAntiCheat.packed) — the BDLL

This section consolidates every byte-verified finding on `EasyAntiCheat.packed (1).dll` (the **BDLL** / `b.dll`) — a 36 MB x86-64 VMProtect-packed scanner DLL loaded by the EAC service. The DLL has **zero IAT imports** and reaches every kernel API through 106 direct `syscall` sites, each with per-site XOR-obfuscated SSN computation. Below are the fingerprint, syscall architecture, dispatcher mesh, VMENTER/VMEXIT anatomy, and the functional carvings of its biggest VMP handlers.

---

## Binary fingerprint & VMP structure

- **Image name**: `EasyAntiCheat_EOS.dll` (a.k.a. `EasyAntiCheat.packed (1).dll`)
- **Architecture**: AMD64 / x86-64 PE
- **ImageBase**: `0x180000000`
- **Executable sections**:
  - `.text` @ `0x180001000` — the "native" surface, 1597 native-classified functions (of 2894 total)
  - *(unnamed)* VMP blob @ `0x180390000` — the VMProtect vm/handler region; most syscall sites live here
- **Function count**: 2894 total; 1597 native (non-VMP, non-obf); 1297 orphan/VMP-indirect
- **Native instruction mix (1597 fns aggregated)**: `mov=61,764 (39.4%)`, `xor=12,184 (7.78%)`, `movabs=9,289 (5.93%)`, `add=9,092`, `imul=8,947`, `cmp=8,918`, `sub=7,043`, `lea=6,185`, `pop=5,992`, `push=5,757`, `shr=5,155`, `jmp=1,827`, `je=1,645`, `call=1,617`
- **VMP VM structure** (byte-verified):
  - **Dispatcher base**: `0x17fffb669`
  - **Chain-walking formula**: `next_VA = K3 + K1 + VIP + 0x17FFFB669`
  - **Primary VMENTER sites**: `5025` (via dispatcher `0x180390136`) + `1093` via `0x1803902dd` = **6118 total**
  - **Step-1 unique VM opcodes**: `2758`
  - **Step-2 unique handlers (real VM ops)**: `5183`
  - **Total unique VM-opcode handlers**: `7941` — classification coverage **99.9%**
  - Total VM-handler instructions byte-verified: **1,538,581**
- **VM operation frequency (step-1 + step-2 aggregate, sorted)**: SUB=6133, XOR=4065, ADD=4011, MUL=3853, AND=3750, COMPARE=3234, SHIFT=3022, MEM_DEREF=924, PUSHFQ=587, CAS128=554, CMOV=509, OR=441, NEG=179, SYSCALL=152, CAS64=102, XCHG=95, CAS32=31, ROTATE=20, NOT=19, IN=16, CAS8=15, OUT=12, CPUID=10, PURE_CTRL=5, RDTSC=4, DIV=2
- **VM instruction tag frequency (per-insn, byte-verified)**: MOV=405,370 (26.35%), XOR=180,084 (11.70%), LOAD_IMM64=155,845 (10.13%), SHIFT=149,885 (9.74%), IMUL=121,575 (7.90%), ADD=95,465, AND=62,138, SUB=59,662, LOAD_SLOT=41,401, LEA=39,878, CMP=34,069, JMP=30,603, OR=29,037, CALL=25,163, SETE=19,448, STORE_SLOT=18,317, SETA=12,005, MOVZX=9,824, ADC=7,537, SETNE=5,619, JMP_REG_EXIT=4,562, CMOV=2,321, LOCK CMPXCHG16B=299, PRIV_SYSCALL=100, PAUSE=103, INT=75
- **Top step-1 op combinations**: `SUB,AND`:2367; `SYSCALL,SUB,AND`:114; `SUB,AND,MEM_DEREF`:62; `XCHG,SUB,AND`:47; `CTRL_FLOW`:45; `SUB,XOR,AND`:27

---

## 106 direct syscall sites + 55 unique XOR constants + SSN resolution

### Headline counts

- **`0F 05` syscall sites in `.text`**: `106`
- **`0F 05` syscall sites in VMP blob @ `0x180390000`**: `131`
- **Total `0F 05` sites across image**: `237` (reference number from catalog scan is **265** including `sysenter`/`int 2e` variants: 3 `sysenter` `0F 34`, 8 `int 2E` legacy sites)
- **61 of 106** `.text` syscalls carry the standard `mov r10, ???; syscall` prologue; the other 45 are embedded in larger VMP-mutated routines where `r10` setup happens earlier
- **55 unique XOR constants** reused across sites — the fingerprint of EAC's per-site SSN obfuscation

### Why direct syscalls matter

BDLL has **zero IAT** (no imports at all — not via Import Directory, Delay Import, or IAT). It never calls `ntdll!NtDeviceIoControlFile` through a function pointer. Instead each site:

1. Computes the syscall ID at runtime (XOR-obfuscated per site)
2. Loads it into `eax`
3. Sets `r10 = rcx` (Windows x64 syscall ABI — `syscall` clobbers `rcx` with return address)
4. Executes `syscall`

The direct-syscall pattern **bypasses user-mode hooks on `ntdll!Nt*` / `Zw*` stubs**. Standard Frida `Interceptor.attach("NtXxx")` misses every one of these 106 call sites. Interception requires Frida Stalker or hypervisor EPT hook on `0x0F 05` at these VAs.

### Syscall-site pattern taxonomy

**Pattern A — "obfuscated ID via XOR chain" (majority):**

```asm
xor eax, ecx                  ; mix in runtime-dependent value
xor eax, 0x<PER-SITE-CONST>   ; final XOR → the syscall ID
mov r10, 0xffffffffffffffff   ; marker value (or r10 = real arg)
mov edx, <arg>
syscall
```

Canonical example at `0x180027410`:
```asm
0x1800273eb: imul   ecx, esi, 0xc2957e66
0x1800273f1: xor    ecx, 0xc183ecff
0x1800273f7: imul   ecx, ebx
0x1800273fa: imul   eax, esi, 0x978a3752
0x180027400: xor    eax, ecx
0x180027402: xor    eax, 0xc13e8e7d
0x180027407: mov    r10, 0xffffffffffffffff
0x18002740e: mov    edx, ebp
0x180027410: syscall
```

**Pattern B — "ID from frame/arg" (minority):**

Example at `0x1800272f7`:
```asm
0x1800272ec: xor    ebp, [rsp + 0x34]   ; load encrypted ID from stack
0x1800272f0: mov    eax, ebp
0x1800272f2: mov    r10, r14
0x1800272f5: xor    edx, edx
0x1800272f7: syscall
```

### Top-20 most-reused per-site XOR constants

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

Interpretation: the top-2 (9 uses each) are site-group leaders — most likely 9 code paths converging on one hot `Nt*` target apiece. 55 unique constants → up to 55 distinct `Nt*` syscalls across the image — matches the behavior profile of an in-process anti-cheat (process enum, memory query, module walk, handle enum, token query, section map, event signal, etc.).

### Syscall sites (partial catalog, byte-verified)

Catalog from `BDLL_SYSCALL_SITES_CONSTANTS.md`, per-site IMUL constants / XOR constants:

| Site VA | IMUL constants | XOR constants |
|---|---|---|
| `0x18001916b` | *(none inline — VMP-mutated preamble)* | *(none inline)* |
| `0x1800272f7` | *(none — stack-loaded)* | *(none inline)* |
| `0x180027410` | `0xc2957e66, 0x978a3752` | `0xc183ecff, 0xc13e8e7d` |
| `0x180027578` | `0xc2957e66, 0x978a3752` | `0xc183ecff, 0xc13e8e7d` |
| `0x180029638` | *(none inline)* | *(none inline)* |
| `0x18003bb0d` | *(none inline)* | *(none inline)* |
| `0x18003bb15` | `0x9da01b0c, 0x9ff548e6` | `0x53224cc1, 0xe1050f5c` |
| `0x1800438c9` | `0xc61eedbd, 0x10e5bc74` | `0x49c08da6, 0x3687cb5f` |
| `0x180043979` | *(none inline)* | *(none inline)* |
| `0x180043ede` | `0x15b6ec0b` | `0x891753f7` |
| `0x1800441fa` | `0x2cfcfac8` | `0x73c3b79f` |
| `0x1800443da` | `0xfb20a437, 0x206232df` | `0xfb87fe21, 0x1aa03be2` |
| `0x180074cba` | `0x54f4366e` | `0x3b3b8163` |
| `0x18008db82` | *(none inline)* | *(none inline)* |
| `0x18008dde6` | `0xe454bf63, 0xa492cefa` | `0x432d5944, 0x150c62b5` |
| `0x18008e768` | `0xcc74c649, 0xa1b6ff0b` | `0xfa2598, 0x2bc54cb8` |
| `0x18008f334..0x18008fa31` (7 sites cluster) | `0xcc74c649, 0xa1b6ff0b` | `0xfa2598, 0x2bc54cb8` |
| `0x1800f47b2` | `0xe0368c0c` | `0x723eb66c, 0x56a453e9` |
| `0x180177d15` | `0x8a1f5c30, 0xa6827ad9` | `0x50961737, 0xc75c9d37` |
| `0x1801979b3` | `0xda682a9f, 0x1e06c549` | `0x691e17ab, 0x3daa1c21` |
| `0x180198c07` | `0x553a3109, 0x27483bcf, 0xd7a45e5c` | `0xfc2163c5, 0x3748a51f, 0xce378d63` |
| `0x180198d75` | `0xc4868bc5, 0x3273fe1e` | `0x4d9d60e8, 0x327f758b` |
| `0x180199367` | `0x9b579b87` | `0xde8229f1` |
| `0x18019941f` | `0xb5176ebe, 0x22e00dcd` | `0x423e8de5, 0x73f33535` |
| `0x1801999a1` | `0x93550564, 0xff1d035d, 0xdeed3bf5` | `0xb32a8a81, 0x7774cc47, 0xa693de84` |
| `0x180199c61` | `0x2198f894` | `0x53a63343` |
| `0x180199f86` | `0xdac89196, 0xc9748d7f, 0x7c27c27, 0x599d16f` | `0xe9e378b9, 0xe134a059, 0xc3a6c1a5, 0x1e318572` |
| `0x18019a5ab` | `0xf74327d8, 0x599d16f` | `0xcffb8f13, 0x7c16db68, 0x1e318572` |
| `0x18019a653` | `0x889c84aa` | `0xcffb8f13, 0x98de6772` |
| `0x18019a9f7` | `0x6542634b, 0xadd97457, 0x5096ca9` | `0x8cccdce6, 0x682fd360, 0xd23d49d5` |
| `0x18019b959` | `0x4eff5941, 0x2976e691, 0xa6d37666` | `0x432baf39, 0x6a6d7b3a, 0x5fc1114e` |
| `0x18019bca8` | `0x97d85d25, 0x2dc03fa5, 0xdc44cc31` | `0xe99bf72f, 0x84c25c65, 0x65054b5c` |
| `0x18019bedb` | `0xc4027d82, 0x7b47f81f, 0xdc44cc31` | `0x2ad47027, 0x9f800761, 0x65054b5c` |
| `0x18019c106` | `0x3d2d90b5, 0x1a35b612` | `0x449b7a93, 0xbe075d23` |
| `0x18019c1af` | `0x771ad4d5, 0xa1dccb47` | `0x4460f3cd, 0x2cb73d82` |
| `0x18019c4fd` | `0x9acc7839, 0xd89bf850, 0x68b1397f` | `0xee05535, 0xc9a57dd3, 0x6db5c3a4` |
| `0x18019c6cc` | `0xbae93a99, 0x5f3067a2, 0x93cbdd57` | `0x3b7851ef, 0xa132c109, 0xd17cf974` |
| `0x18019d01d` | `0xb59a3a98, 0xa0ff6add` | `0x2b73a48f, 0x2b330549` |
| `0x18019d2bd` | `0x4bee21c6` | `0xc043be60` |
| `0x18019d441` | `0xf3755be1, 0xda46866` | `0xdba80b36, 0x9a3b4985` |
| `0x18019d81d` | `0xcf5f05da, 0xdb17b29` | `0x3fc2d501, 0x9bc715ac` |
| `0x18019d98d` | `0xecf084ab, 0xf769f5f, 0xb71e9c1d, 0xecd7d56b` | `0xbdba7b73, 0x8aed6b61, 0x1f8a5931, 0x5438289f` |
| `0x18019db10` | `0x2fb77d9a, 0x545698c6, 0x6dcb34df` | `0x5b58b1d7, 0xc5e04, 0x187e130d` |
| `0x18019e568` | *(none inline)* | `0x6755654b` |
| `0x18019f321` | `0x9d5be1ac, 0x3c189ab1` | `0x4e64ccd5, 0xa2d9af34` |
| `0x1801a1fad` | `0x48f7bcb4, 0x9f61f292` | `0xb5d64339, 0xb680305a` |
| `0x1801a216c` | `0xe36c82e6, 0xd0916943, 0x12a7aeb2` | `0x3b973e65, 0xafe5aa26, 0x6811f592` |
| `0x1801a24c1` | `0x51d8afb3, 0x690140a3` | `0x8353cd6f, 0xc737d5c4` |
| `0x1801a27f5` | `0x33dc8b9e, 0x41bfdc8f, 0xec4f5648` | `0xd1248b53, 0xc4b0e45, 0xdffe9460` |
| `0x1801a2c3f` | `0xb8d04412, 0x12b7baa8` | `0xd6513ac3, 0x7e84dedc` |
| `0x1801a34db` | `0x528cfc4a, 0xdbd0a642` | `0x780609b7, 0x42378fcc` |
| `0x1801a362f` | `0x8242416f, 0x2f3db748` | `0x9189da1a, 0x1cc32ddd` |
| `0x1801ab3fe` | `0xfbabc63, 0x977b2d76, 0x4b` | `0xb6c17b04, 0xa10c3c0e, 0xd6` |
| `0x1801ab8e3` | `0x11debe2d, 0x78aab6d2` | `0x9fab3136, 0x7a055fc8` |
| `0x1801ab98c` | `0x15c9bede, 0xd946eb96` | `0x377238f9, 0x807ac53a` |
| `0x1801aba20` | `0x20460ee6, 0xb5b5d2a3` | `0x9088e8b, 0x41cbea46` |
| `0x1801abb5a` | `0xf7544644, 0x85913c9f` | `0xb47865fd, 0x6044608a` |
| `0x1801ac06d` | `0x1f3881cc, 0x7944aa` | `0xb13496c1, 0x182466b3` |
| `0x1801cf3df` | `0xdc7c51e7, 0x5924cc54` | `0x273cfb19, 0x15118ead` |
| `0x1801f7187` | `0x305fea7a, 0xd3302ad6, 0xa0683ad9` | `0xed9b7c03, 0xb53a2679, 0x2b7e075` |
| `0x180212b90..0x1802131a8` (5 sites cluster) | `0xbe8c0797, 0x9bd3372c` | `0x794f783, 0x16a35115` |

Full byte-verified JSON catalog at `extract/bdll_syscalls_resolved.json`.

### Static resolution limits

- **Unicorn emulation** of each site in isolation: 24 of 106 sites resolved to a non-trivial `rax`. The other 82 rely on upstream state (per-session service key / nonce).
- **Resolved IDs (24 sites)** include encrypted values like `0x7e84dedc`, `0x3daa1c21`, `0xcffb8f13`, `0x5b20b0f2`, `0x6a6d7b3a` — none match known Win 22H2 SSNs; these are the encrypted IDs and need the EAC session context (service key, per-session nonce) to decrypt.

### Dynamic resolution (byte-verified at `0x180027410`)

```asm
0x1800273eb: imul   ecx, esi, 0xc2957e66
0x1800273f1: xor    ecx, 0xc183ecff
0x1800273f7: imul   ecx, ebx
0x1800273fa: imul   eax, esi, 0x978a3752
0x180027400: xor    eax, ecx
0x180027402: xor    eax, 0xc13e8e7d
; syscall @ 0x180027410 (with computed eax)
```

Emulation table (`BDLL_SYSCALL_DYNAMIC_EMU.md`):

| `esi` input | `ebx` input | Computed SSN (`eax`) |
|---|---|---|
| `0x12345678` | `0x0001` | `0x3ffb9b22` |
| `0x12345678` | `0x0100` | `0x7b56db0d` |
| `0x12345678` | `0xffff` | `0x515564dc` |
| `0xdeadbeef` | `0x0001` | `0xf1715636` |
| `0xdeadbeef` | `0x0100` | `0x81e5caf3` |
| `0xdeadbeef` | `0xffff` | `0xd74ba9c8` |
| `0x55667788` | `0x0001` | `0x12bd7322` |
| `0x55667788` | `0x0100` | `0x9792c0ed` |
| `0x55667788` | `0xffff` | `0x62958cdc` |
| `0x41424344` | `0x0001` | `0xcefe0052` |
| `0x41424344` | `0x0100` | `0xd6c24eb5` |
| `0x41424344` | `0xffff` | `0x5f3affac` |

Arithmetic is deterministic — once `esi` and `ebx` runtime values are known the final SSN is exactly computable. The constant-fold symbolic exec recovers at least one concrete SSN: site `0x18008dd0b` resolves to **`0x0` → `NtAccessCheck`** (every other site remains symbolic because its stack-slot / register dependency exceeds the 0x100-byte backward window).

### Sections per exec section

| section | sites |
|---|---:|
| `unnamed@180390000` | 131 |
| `.text` | 106 |

Resolution method distribution: all **237** = `runtime_computed` (no preceding `mov eax, imm32` in 0x600-byte window).

### Reproducibility

```python
import re
raw = open('EasyAntiCheat_EOS.dll','rb').read()
syscalls = [m.start() for m in re.finditer(b'\x0f\x05', raw)]
assert len(syscalls) == 265
```

---

## Syscall hash scheme

The initial hypothesis of "one custom API hash across the DLL" is **false**. Byte-verified evidence:

- There is **no single custom hash function**. Each of the ~265 syscall sites uses **per-site obfuscated SSN computation** with unique arithmetic constants.
- Testing 100+ community hash algorithms (FNV1a, djb2, smix, xxHash64, MurmurHash variants) against common API names (`NtCreateFile`, `NtAllocateVirtualMemory`, etc.) with seed=0 yielded **zero** matches as 8-byte constants in BDLL.
- The input to the arithmetic is **not** the API name string — it is a per-call-site unique value `V` embedded at compile time; the arithmetic transforms `V` into the correct SSN.

### Architecture (reconstructed)

```
compile time:
  for each Nt* API b.dll wants to call:
    1. Pick random 32-bit constants C1..C4 for this site
    2. Compute input value V such that
       ((V * C1) ^ C2) * prev_val  XOR  (V * C3)  XOR  C4  == actual_SSN
    3. Embed V and C1..C4 at the call-site
    4. syscall uses whatever eax = post-arithmetic

runtime:
  at each call site:
    1. Load V into esi (from prior hash-lookup for API name)
    2. Execute arithmetic → eax = correct SSN
    3. syscall
```

The hash-lookup for `V` uses the **xxHash64** at `0x18023f0a0` (see below) — NOT for API name hashing but for hash-table lookup by memory region. The lookup table entries contain the `V` values keyed into the arithmetic.

### Resolution strategies

- **Dynamic emulation** (unicorn, controlled inputs): fastest and most practical.
- **Constant-folding** (static per site + known Windows SSN table): recovered **1 site** (`0x18008dd0b` → `NtAccessCheck`) out of 237 under 0x100-byte window.
- **Hook + log** (`syscall` entry, log (`RIP`, `eax`)): produces the mapping call-site → SSN → API name directly.

### Why this defeats signature matching

- Can't pattern-match `get_syscall_ssn()` — no single function
- Can't grep for `_NtCreateFile` — API name never appears in BDLL
- Can't match standard hash constants — each site uses random constants
- Can't dump a static SSN table — SSNs are computed per site

---

## SSN signature clusters

Stage 35 groups the 237 syscall sites by XOR-constant signature, ranks each group's top-3 `Nt*` candidates by Windows-kernel-ABI fingerprint (reg loads of `r10/rdx/r8/r9`, stack-arg count, `memcpy`/zeroing/RIP-relative markers).

- **Signature groups**: `94`
- **Groups with a non-zero candidate match**: `83`
- **Unique top-candidate APIs**: `6` — `NtRaiseException`, `NtContinue`, `NtClose`, `NtAllocateVirtualMemory`, `NtFreeVirtualMemory`, `NtProtectVirtualMemory`
- **Largest group**: `129 sites` — key: `<none>` (XOR constants elided by folding), representative site `0x18001916b`
- **Most common top candidate**: `NtRaiseException`

### Capability summary by top candidate per group

| `Nt*` API | groups | capability |
|---|---:|---|
| `NtRaiseException` | 39 | exception dispatch (VMP SEH scaffold) |
| `NtContinue` | 19 | context resume |
| `NtClose` | 11 | handle close |
| `NtAllocateVirtualMemory` | 7 | memory allocation |
| `NtFreeVirtualMemory` | 5 | memory free |
| `NtProtectVirtualMemory` | 2 | memory permission change (shellcode staging) |

### Selected representative groups (byte-verified disassembly snippets)

**group `<none>` (129 sites, representative `0x18001916b`)** — arg regs `r10,rdx,r8`:
```asm
    shr r13, cl
    mov rdi, rdx
    xor r13, r8
    imul r13, rax
    xor r13, rbx
    movabs rax, 0x212a4d240e22fee9
    imul rax, r13
    movabs r14, 0x50f21640993cbc9
    xor r14, rax
    mov rcx, rdx
    xor edx, edx
    mov r8, r14
    syscall
```

**group `0x794f783__0x16a35115` (5 sites, rep `0x180212b90`)** — `NtRaiseException` (score 12.10):
```asm
    imul ecx, r13d, 0xbe8c0797
    xor ecx, 0x794f783
    imul ecx, ebx
    imul eax, r13d, 0x9bd3372c
    xor eax, ecx
    xor eax, 0x16a35115
    mov r10, 0xffffffffffffffff
    mov edx, esi
    syscall
```

**group `0xfa2598__0x2bc54cb8__0x74ee48ae` (4 sites, rep `0x18008e768`)** — `NtContinue`:
```asm
    and al, 0x68
    mov rcx, rsi
    mov rdx, qword ptr [rsp + 0x38]
    call rax
    imul ecx, r14d, 0xcc74c649
    xor ecx, 0xfa2598
    imul ecx, ebx
    imul eax, r14d, 0xa1b6ff0b
    xor eax, ecx
    xor eax, 0x2bc54cb8
    mov r10, 0xffffffffffffffff
    mov edx, edi
    syscall
```

**group `0x1` (3 sites, rep `0x180240ff0`)** — `NtFreeVirtualMemory`/`NtOpenProcess`/`NtOpenThread`, 4 reg args:
```asm
    mov rcx, qword ptr [rsp + 0xc8]
    mov r8d, 0x810
    mov rdx, qword ptr [rsp + 0xc0]
    call 0x180291f30
    mov r9, rbx
    mov r8, rsi
    mov rdx, r12
    mov rcx, rdi
    syscall
```

### VMP SEH trampoline fingerprint

Groups whose top candidate is `NtRaiseException` + `NtWaitForSingleObject` / `NtContinue` scorer tie, with identical `r10,rdx,r8` / 3-reg / 0-stack fingerprint: these are **VMP SEH trampolines**, not real `NtRaiseException` calls.

- **VMP-SEH-trampoline-like groups**: `39`
- **Sites inside those groups**: `174`
- The dominant `<none>` group (129 sites, no XOR-constant signature) is almost certainly the central VMP SSN dispatcher trampoline; its members cluster densely in VMP-injected RVAs above `0x390000`.

---

## SEH router

Stage 64 deep-carve of the **VMP-SEH router** at `0x18008ccd2`:

- **`.pdata` RUNTIME_FUNCTION**: `(576722, 588354)`
- **Function size**: `0x2d70` = `11,632` bytes
- **Total insns decoded**: `2253`
- **Internal syscall sites**: `15`
- **Functional (Stage 53-tagged) syscalls**: `7`
- **Direct `E8` near-call callers of entry**: `0`
- **`E9` tail-call callers of entry**: `0`
- **qword-pointer references (`.rdata`/`.data`/`.pdata`)**: `0`
- **Internal E9 flattening jumps within fn body**: `15`

### Prolog / frame layout

Callee-saved push chain (first 8 pushes): `r15, r14, r13, r12, rsi, rdi, rbp, rbx` (classic VMP shape). First `ret` at `0x18008d024`.

Early identity chain (byte-verified):
```asm
0x18008ccde  mov  eax, 0x1198
0x18008cce3  call 0x18022b500          ; stack adjust
0x18008cce8  sub  rsp, rax
0x18008ccf7  movabs rdx, 0x94d049bb133111eb   ; the bdll "identity multiplier"
```

### Internal syscall sites in the router (15 total)

| idx | VA | functional? | key reg setup |
|---:|---|---|---|
| 0 | `0x18008db82` | scaffold | `r8=[rsp+0x50]; rcx=[rsp+0xe0]; rdx=[rsp+0x38]; eax=r14d` |
| 1 | `0x18008dc36` | scaffold | `rcx=[rsp+0xe0]; rdx=[rsp+0x38]; eax=esi; r10=lea [rsp+0xc0]` |
| 2 | `0x18008dd0b` | scaffold | `rdx=[rsp+0x38]; r8=[rsp+0x50]; rcx=r14; eax=ebx` |
| 3 | `0x18008dde6` | scaffold | `rax=[rip+0x26a6c2]; xor 0x150c62b5` |
| 4 | `0x18008de9d` | scaffold | `rax=[rip+0x26a612]; xor 0x150c62b5` |
| 5 | `0x18008e649` | scaffold | `rcx=rdi; rdx=[rsp+0x38]; r8=[rsp+0x50]; eax=ebx; r10=rsi` |
| 6 | `0x18008e768` | **FUNC** | `rax=[rip+0x269d46]; xor 0x2bc54cb8; r10=-1` |
| 7 | `0x18008f219` | scaffold | `r8=[rip+0x26928f]; xor 0x2bc54cb8; r10=-1` |
| 8 | `0x18008f334` | **FUNC** | `rax=[rip+0x26917a]; xor 0x2bc54cb8; r10=-1` |
| 9 | `0x18008f44f` | **FUNC** | `rax=[rip+0x26905d]; xor 0x2bc54cb8; r10=-1` |
| 10 | `0x18008f56c` | **FUNC** | `rax=[rip+0x268f42]; xor 0x2bc54cb8; r10=-1` |
| 11 | `0x18008f6d9` | scaffold | `r8=[rip+0x268dcf]; xor 0x2bc54cb8; r10=-1` |
| 12 | `0x18008f7f6` | **FUNC** | `rax=[rip+0x268cb8]; xor 0x2bc54cb8; r10=-1` |
| 13 | `0x18008f913` | **FUNC** | `rax=[rip+0x268b9b]; xor 0x2bc54cb8; r10=-1` |
| 14 | `0x18008fa31` | **FUNC** | `rax=[rip+0x268a7b]; xor 0x2bc54cb8; r10=-1` |

### Raise/Continue pairing

Each functional `NtContinue` is paired with the nearest preceding syscall site (<0x200 bytes):

| continue_site | nearest preceding | distance |
|---|---|---:|
| `0x18008e768` | `0x18008e649` | `0x11f` |
| `0x18008f334` | `0x18008f219` | `0x11b` |
| `0x18008f44f` | `0x18008f334` | `0x11b` |
| `0x18008f56c` | `0x18008f44f` | `0x11d` |
| `0x18008f7f6` | `0x18008f6d9` | `0x11d` |
| `0x18008f913` | `0x18008f7f6` | `0x11d` |
| `0x18008fa31` | `0x18008f913` | `0x11e` |

### Semantic verdict

> VMP VM-bytecode executor / self-dispatched SEH router — fn has zero direct `E8`/`E9`/qword/movabs references anywhere in the image; it is reached ONLY through indirect VMP-VM dispatch (or via a `.pdata`-registered SEH frame unwind), and is entirely driven by its own 11.6 KB of internal control-flow-flattened basic blocks (15 internal `E9` jumps) plus the 7 raise/continue syscall gadgets.

The 7 raise/continue pairs form a **chained SEH-based CFF gadget**: `NtRaiseException` throws a controlled exception → caught by the fn's own `.pdata` RUNTIME_FUNCTION handler → falls through into `NtContinue(CONTEXT, FALSE)` restoring a doctored CONTEXT. Classic VMP SEH-based control-flow-flattening.

### Internal control-flow-flattening E9 jumps (sample)

| from_va | to_va | +offset |
|---|---|---:|
| `0x18008cd98` | `0x18008d00e` | `+0x33c` |
| `0x18008d392` | `0x18008d4cf` | `+0x7fd` |
| `0x18008d4ac` | `0x18008cd95` | `+0xc3` |
| `0x18008d4c3` | `0x18008d777` | `+0xaa5` |
| `0x18008d645` | `0x18008d772` | `+0xaa0` |
| `0x18008dae0` | `0x18008dded` | `+0x111b` |
| `0x18008dbac` | `0x18008dc64` | `+0xf92` |
| `0x18008dd2d` | `0x18008f460` | `+0x278e` |
| `0x18008dd39` | `0x18008dac3` | `+0xdf1` |
| `0x18008dde8` | `0x18008cd95` | `+0xc3` |

---

## Mach-frame sites

Byte-verified `UWOP_PUSH_MACHFRAME` sites: **3** total.

### Site 1: `0x18022dda0..0x18022ddaf` (15 bytes)

- UnwindData RVA: `0x304d98` (file offset `0x303d98`)
- UNWIND_INFO: version=1, flags=0x0, prolog size=4, count of codes=40
- UNWIND_CODE ends: `[39] offs=0x00 op=10 info=0x0 PUSH_MACHFRAME machine_frame_type=0 (0=w/o errcode)`
- First insns:
```asm
0x18022dda0  sub  rsp, 0x20
0x18022dda4  call 0x180228f6e           ; → trap dispatcher
0x18022dda9  add  rsp, 0x20
0x18022ddad  jmp  rax
```

### Site 2: `0x18022ddb0..0x18022ddbf` (15 bytes)

- UnwindData RVA: `0x304dec` (file offset `0x303dec`)
- UNWIND_INFO: version=1, prolog size=4, count=3
- First insns:
```asm
0x18022ddb0  sub  rsp, 0x20
0x18022ddb4  call 0x180228f9a           ; → trap dispatcher (CR access path)
0x18022ddb9  add  rsp, 0x20
0x18022ddbd  jmp  rax
```

### Site 3: `0x18022ddc0..0x18022ddc8` (8 bytes)

- UnwindData RVA: `0x304df8` (file offset `0x303df8`)
- UNWIND_INFO: prolog size=0, count=39
- First insns:
```asm
0x18022ddc0  cld      
0x18022ddc1  call 0x180228ff5           ; → trap dispatcher (RAX stash path)
0x18022ddc6  jmp  rax
```

All three MACHFRAME trampolines are tiny stubs whose only purpose is to call into one of the trap dispatchers at `0x180228f6e / 0x180228f9a / 0x180228ff5` and tail-jump to the returned `rax`.

---

## Handler double-write pattern

BDLL's VMP handler template is **different from the kernel driver's**:

- **Driver**: single K2 added to `old_VIP` and stored in one slot
- **BDLL**: TWO keys per handler:
  - `K2a`: stored DIRECTLY as literal to **slot A**
  - `K2b`: added to `old_VIP` and stored to **slot B**

This gives BDLL handlers **4 keys per instruction** (`K1, K2a, K2b, K3`) versus the driver's 3 keys (`K1, K2, K3`). The double-store template is one of BDLL's structural signatures distinguishing it from the sibling driver.

*(Aggregate match stats were empty in `BDLL_HANDLER_DOUBLE_WRITE.md` — pattern definition preserved; counts to be recovered from a later pass.)*

---

## VTable4 structure

Non-MACHFRAME vtable ord-3 entry #4 lives at **`0x18022de00`** (file offset `0x22d200`, `.text`). It is the normal (non-trap) entry point used from the ord-3 call shim.

```asm
0x18022de00  sub   rsp, 0x38
0x18022de04  mov   [rsp+0x20], rcx
0x18022de09  mov   [rsp+0x28], rdx
0x18022de0e  mov   [rsp+0x30], r8
0x18022de13  call  0x180229021          ; → vtable[3] call-shim dispatcher
0x18022de18  mov   rcx, [rsp+0x20]
0x18022de1d  mov   rdx, [rsp+0x28]
0x18022de22  mov   r8, [rsp+0x30]
0x18022de27  add   rsp, 0x38
0x18022de2b  jmp   rax                  ; tail into VMP chain
```

Followed at `0x18022de30` by the **full-context save/restore shell** that spills all GPRs + xmm0-xmm5 to `[rsp+...0xa8]` before calling `0x180229050` — the ord-2 full-context dispatcher.

### VMP chain targets from vtable dispatchers (byte-verified heads)

- **Dispatcher #1 DR0 path dest** → `0x1803d5cb4`:
  ```asm
  0x1803d5cb4  lea    rsp, [rsp - 0x1c0]
  0x1803d5cbc  call   0x180390136              ; VMP enter helper
  0x1803d5cc1  movabs rax, 0x60b5338ae831018b  ; chain seed
  0x1803d5ccb  mov    [r12], rax
  0x1803d5ccf  and    rsp, 0xfffffffffffffff0
  0x1803d5cd3  sub    rsp, 8
  0x1803d5cd7  jmp    0x180eafd90
  ...
  ```

- **Dispatcher #2 CR-access path dest** → `0x18039e0d2`:
  - Seed: `0x839042d47fc6882e`
  - Uses `lock cmpxchg16b xmmword ptr [rsi]` at `0x18039e13b` — CAS128 inline

- **Dispatcher #3 RAX-stash path dest** → `0x1803a0690`:
  - Seed: `0xea830f84e7608f04`
  - Classic BDLL chain shape: enter-helper → movabs seed → `and rsp, ~0xF` → inline `jmp` to another chain block

---

## xxhash64 confirmed implementation

**Location**: `0x18023f0a0..0x18023f1xx` — xxHash64 full implementation.

### Byte-verified constants (standard xxHash64 primes)

```asm
0x18023f0c1: movabs r11, 0x60ea27eeadc0b5d6    ; = PRIME64_1 + PRIME64_2 (seed=0 init, v1)
0x18023f0d0: movabs rbp, 0xc2b2ae3d27d4eb4f    ; = PRIME64_2
0x18023f0e5: movabs rdi, 0x61c8864e7a143579    ; = -PRIME64_1 mod 2^64 (v4 init)
0x18023f0f2: movabs r14, 0x9e3779b185ebca87    ; = PRIME64_1
```

Mathematical verification:
- `PRIME64_1 + PRIME64_2 = 0x9E3779B185EBCA87 + 0xC2B2AE3D27D4EB4F = 0x160EA27EEADC0B5D6`
  - Lower 64 bits: **`0x60EA27EEADC0B5D6`** ✓
- `0 − PRIME64_1 mod 2^64 = 0x61C8864E7A143579` ✓

Seed=0 accumulator init values:
- `v1 = seed + PRIME64_1 + PRIME64_2 = 0x60EA27EEADC0B5D6`
- `v2 = seed + PRIME64_2           = 0xC2B2AE3D27D4EB4F`
- `v3 = seed                        = 0x0`
- `v4 = seed - PRIME64_1            = 0x61C8864E7A143579`

### Function signature (inferred)

```c
uint64_t xxHash64(const void* data, size_t length, uint64_t seed /* always 0 */);
```

Register ABI: `rcx = data, rdx = length, r8 = seed`.

### Direct callers — purpose: hash-table lookup of memory regions

Byte-verified callers: `0x1802803dd` and `0x180281072`.

Context pattern at each:
```asm
sub   rcx, <offset>              ; adjust data pointer
xor   r8d, r8d                    ; seed = 0
mov   rdx, <length_reg>          ; length
mov   rcx, rbx                    ; data
call  0x18023f0a0                 ; → xxHash64
lea   edx, [<tbl_size> - 1]      ; mask = N - 1 (power-of-2 table size)
and   edx, eax                    ; index = hash & mask (low 32 bits only)
```

The hash-table being indexed is at `[rsi + 8]` (first caller) and `[r15 + 0x24c]` (second caller) — both context-struct fields pointing to hash-bucket arrays.

### Semantic

**Memory region fingerprinting** — likely code-integrity checks (hash `.text` pages, lookup expected hash in reference table, detect modifications). **NOT** API-name hashing; the custom per-site arithmetic handles SSN resolution.

---

## Crypto candidate functions

**463** functions in BDLL show heavy `xor + imul` (candidate hash/cipher cores). Top table head (size, xor count, imul count, movabs count):

| VA | size | xor | imul | movabs |
|---|---:|---:|---:|---:|
| `0x18009e832` | 14441 | 444 | 305 | 287 |
| `0x18008ccd2` | 11632 | 334 | 314 | 311 |
| `0x1800f4d14` | 21850 | 319 | 257 | 388 |
| `0x1800508bf` | 13808 | 334 | 231 | 295 |
| `0x180067050` | 7184  | 306 | 205 | 187 |
| `0x180211396` | 7715  | 261 | 204 | 182 |
| `0x180089f19` | 8354  | 246 | 217 | 298 |
| `0x18006093e` | 17264 | 263 | 167 | 193 |
| `0x1801ede68` | 19151 | 238 | 173 | 187 |
| `0x1800a7792` | 13100 | 241 | 169 | 221 |
| `0x18017cb02` | 16819 | 226 | 155 | 138 |
| `0x1801fbe32` | 11171 | 214 | 165 | 242 |
| `0x18003d106` | 11972 | 223 | 150 | 204 |
| `0x1800a25a2` | 13322 | 189 | 148 | 202 |
| `0x180002e6a` | 9750  | 193 | 141 | 215 |
| `0x1801119a4` | 14274 | 150 | 156 | 248 |
| `0x1801ce236` | 4528  | 169 | 119 | 118 |
| `0x1801cc138` | 7040  | 150 | 136 | 219 |
| `0x1802168be` | 4637  | 157 | 122 | 122 |
| `0x180175e39` | 3711  | 209 | 69  | 0   |
| `0x1800ac576` | 105038| 52  | 192 | 231 |
| `0x1801090e0` | 10660 | 147 | 92  | 106 |

Plus a large lower band of 2.3–2.4 KB fns at `0x18015351c..0x18016b634` (86+ fns all sized ~2340 B with xor=65 imul=54 movabs~82) — a **table of near-identical sibling routines**, likely a per-slot/per-channel cipher ladder (AES round variant or stream-cipher tap bank generated by macro expansion).

### 463 total crypto candidates — full count flagged in BDLL_CRYPTO_CANDIDATE_FNS.md

Full list shows ~360 more below the top ~100 head.

---

## Capability map (enumeration, memory read, module scan, etc.)

Stage 44 capability assignment by top candidate per group:

| category | groups | sites | share of sites |
|---|---:|---:|---:|
| `EXCEPTION_HANDLING` | 58 | 197 | 83.5% |
| `MEMORY_MANIPULATION` | 14 | 17 | 7.2% |
| `HANDLE_OP` | 11 | 11 | 4.7% |
| `UNKNOWN` | 11 | 11 | 4.7% |

### Any-of-top-3 (loose) upper-bound coverage

| category | groups | sites |
|---|---:|---:|
| `EXCEPTION_HANDLING` | 69 | 208 |
| `SYNC` | 69 | 208 |
| `PROCESS_INTROSPECTION` | 26 | 33 |
| `MEMORY_MANIPULATION` | 18 | 21 |
| `HANDLE_OP` | 11 | 11 |
| `FILE_IO` | 9 | 9 |
| `UNKNOWN` | 11 | 11 |

### Functional (non-SEH) syscall detection map (Stage 53)

Of the 62 non-SEH functional syscalls:

| detection_category | sites | share |
|---|---:|---:|
| `exception_scaffold` | 22 | 35.5% |
| `memory_inspect` | 16 | 25.8% |
| `handle_op` | 11 | 17.7% |
| `unlinked` | 11 | 17.7% |
| `path_probe` | 2 | 3.2% |

**Known detection VAs (hardest primary evidence)**:
- `0x18022b994` — CPUID fingerprint
- `0x18009fe53` — `sidt + rdtscp` VM probe
- `0x1800cd583` — SysWOW64 probe (anchored in fn `0x1800cd334`)

### Per-fn capability top entries

| fn (VA) | sites | distinct caps | capability mix | top APIs |
|---|---:|---:|---|---|
| `0x18008ccd2` | 14 | 1 | EXCEPTION_HANDLING:14 | NtRaiseException:7, NtContinue:7 |
| `0x180211396` | 5 | 1 | EXCEPTION_HANDLING:5 | NtRaiseException:5 |
| `0x180199dad` | 4 | 2 | HANDLE_OP:2, EXCEPTION_HANDLING:2 | NtClose:2, NtRaiseException:2 |
| `0x18019dc0c` | 3 | 3 | EXCEPTION_HANDLING:1, MEMORY_MANIPULATION:1, HANDLE_OP:1 | NtRaiseException/NtAllocateVirtualMemory/NtClose |
| `0x18002701c` | 3 | 1 | EXCEPTION_HANDLING:3 | NtContinue:2, NtRaiseException:1 |
| `0x18019a83b` | 3 | 1 | MEMORY_MANIPULATION:3 | NtFreeVirtualMemory:3 |
| `0x1801ab64e` | 3 | 1 | EXCEPTION_HANDLING:3 | NtRaiseException:2, NtContinue:1 |
| `0x18003b9d6` | 2 | 1 | EXCEPTION_HANDLING:2 | NtContinue:2 |
| `0x180043702` | 2 | 1 | EXCEPTION_HANDLING:2 | NtContinue:2 |
| `0x1801a2aac` | 2 | 1 | MEMORY_MANIPULATION:2 | NtAllocateVirtualMemory:1, NtProtectVirtualMemory:1 |
| `0x1800cc5a1` | 1 | 1 | MEMORY_MANIPULATION:1 | NtAllocateVirtualMemory |
| `0x1800cd334` | 1 | 1 | PATH_PROBE | NtContinue (SysWOW64 probe) |
| `0x180126771` | 1 | 1 | PATH_PROBE | `\\?\` path construction |
| `0x180240c90` | 1 | 1 | MEMORY_MANIPULATION:1 | NtFreeVirtualMemory |

---

## Global vs normal vs trap dispatchers

### Global dispatcher scan (3006 dispatcher-shaped entries)

Clustered into 137 contiguous tables (entries within 0x80 bytes). Top tables:

| table # | span | count | section |
|---:|---|---:|---|
| 25 | `0x18022a75e..0x18022afac` | **34** | `.text` |
| 18 | `0x18022959c..0x180229c4a` | **31** | `.text` |
| 16 | `0x180228ccc..0x18022937c` | **27** | `.text` |
| 39 | `0x1805318a6..0x180531b68` | 13 | (unnamed) |
| 19 | `0x180229cf2..0x180229f61` | 11 | `.text` |
| 14 | `0x18022879c..0x1802289e4` | 10 | `.text` |
| 26 | `0x18022b030..0x18022b218` | 9  | `.text` |
| 15 | `0x180228a6d..0x180228c2a` | 8  | `.text` |
| 23 | `0x18022a450..0x18022a61e` | 8  | `.text` |

Jump-target region distribution top-5 (1 MB buckets):

| region | count |
|---|---:|
| `0x180300000..0x1803fffff` | 326 |
| `0x1ca200000..0x1ca2fffff` | 112 |
| `0x1c9700000..0x1c97fffff` | 93  |
| `0x1c9300000..0x1c93fffff` | 87  |
| `0x1ca300000..0x1ca3fffff` | 78  |

### Normal-path dispatchers (2 total)

- **`0x180229021`** — vtable[3] call-shim dispatcher (file `0x228421`)
- **`0x180229050`** — ord-2 full-context dispatcher (file `0x228450`)

Both tail-jump to a VMP chain entry via `jmp rax` after computing `rax = <imm> + [r12 + 0x48]`.

### Trap-resume dispatchers (3 total — called by MACHFRAME trampolines)

- **`0x180228f6e`** (file offset `0x22836e`) → tail `jmp 0x1803d5cb4`
  ```asm
  0x180228f6e  jmp   0x1803d5cb4
  0x180228f73  mov   eax, 0x3d550c
  0x180228f78  add   rax, [r12 + 0x48]
  0x180228f7d  jmp   rax
  ```

- **`0x180228f9a`** (file offset `0x22839a`) → tail `jmp 0x18039e0d2`
  - Writes CR-access-shape state: `[r12+0x70] = [rax+0x48]`, `[r12+0x78] = 0x1027`, then `jmp rcx`
  - Uses `lea rcx, [rax + 0x3de7cc]` as the next-handler key

- **`0x180228ff5`** (file offset `0x2283f5`) → tail `jmp 0x1803a0690`
  - Writes RAX-stash state: `[r12+0xc0] = [[rcx+0x88]]`

### Dispatcher-table region enumeration (`0x180228f00..0x180229400`)

19 dispatcher-entry candidates — selected rows:

| # | VA | jmp -> | subtype | dispatch +offset | ctx reads |
|---:|---|---|---|---|---|
| 4 | `0x180228fc6` | `0x1803a044f` | `0x-c8` | `+0x3982d9` | `rax, [r12+0x48]` |
| 6 | `0x180229021` | `0x1803cc472` | `0x30` | `+0x3a1504` | `rax, [r12+0x48]` |
| 7 | `0x180229050` | `0x1803e70e5` | - | `+0x2f8` | `rax, [r12]` |
| 8 | `0x180229080` | `0x18039095a` | `0x-88` | `+0x3982d9` | `rax, [r12+0x48]` |
| 9 | `0x1802290b6` | `0x1803a60c3` | - | `+0x30` | writes `[rax+0x30]=rdx` + reads `[r12+0xb8]`,`[r12+0xf0]`,`[r12+0x130]` |
| 14 | `0x180229246` | `0x1803e3e9c` | `0x-88` | `+0x3982d9` | `rax, [r12+0x190]`, `rax, [r12+0x48]` |

---

## Dispatcher tables

Top-10 largest tables with full jump-target enumeration preserved in the source doc; representative Table 1 (`0x18022a75e..0x18022afac`, 34 entries) targets lie in `0x1803xxxxx..0x18040xxxx`:

| # | VA | jmp -> |
|---:|---|---|
| 1 | `0x18022a75e` | `0x1803c561c` |
| 2 | `0x18022a78d` | `0x1803b8b2b` |
| 3 | `0x18022a7c2` | `0x1803ebd8b` |
| 4 | `0x18022a806` | `0x18039f13e` |
| 5 | `0x18022a83c` | `0x1803b10b6` |
| 6 | `0x18022a878` | `0x180395815` |
| 7 | `0x18022a8a7` | `0x18039bbd5` |
| 8 | `0x18022a90f` | `0x1803a7da1` |
| ...  | ... | ... |
| 28 | `0x18022adfb` | `0x18040b623` |
| 29 | `0x18022ae40` | `0x180409b62` |
| 30 | `0x18022ae80` | `0x1803ec246` |
| 31 | `0x18022aee4` | `0x1803d4142` |
| 32 | `0x18022af19` | `0x1803f38c0` |
| 33 | `0x18022af48` | `0x1803de675` |
| 34 | `0x18022afac` | `0x1803f3646` |

The 27-entry table `0x180228ccc..0x18022937c` contains the MACHFRAME/trap dispatchers and the normal-path dispatchers at indices 10 (0x180228f6e), 11 (0x180228f9a), 13 (0x180228ff5), 14 (0x180229021), 15 (0x180229050), 16 (0x180229080), 17 (0x1802290b6).

---

## Strings & IAT fns

- **Functions with BOTH string refs AND IAT imports**: **0** (confirms zero-IAT architecture)
- **ASCII strings (6+ chars)**: `7467`
- **Wide UTF-16LE strings (6+ chars)**: `40`
- **Unique strings referenced by functions**: `96`

### Notable wide strings (UTF-16LE)

- `CSFalconService.exe` — CrowdStrike Falcon process match
- `Config file data empty`, `Config parsing error`
- `CrowdStrike`
- `EAC_LAUNCHERDIR`
- `EasyAntiCheat/Certificates/`
- `EasyAntiCheat\Localization\`
- `Expected '=' at position %i`, `Expected '{' at position %i`, `Expected an expression at position %i`
- `File not found '`
- `McSvHost.exe` — McAfee process match
- `MsMpeng.exe` — Windows Defender process match
- `No localization directory specified`
- `OriginalFilename`
- `SteamPath`
- `SysWOW64`, `System32`
- `U82W_ERROR`
- `Windows Defender`
- `\Binaries\Win64\`
- `\\?\GLOBALROOT\Device\`
- `\mswsock.dll`
- `_PRE.exe`
- Suspicious-DLL list referenced from `0x1801cf9c0`: `apphelp.dll`, `bassmidi.dll`, `bassmididrv.dll`, `dnsapi.dll`, `imm32.dll`, `ntdll.dll`, `physxupdateloader.dll`, `scrobj.dll`, `user32.dll`, `ws2_32.dll`
- Localization CFGs: `en_us.cfg`, `es_es.cfg`, `zh_tw.cfg`
- `game.bin`
- `%04d-%02d-%02d` / `%04u-%02u-%02u %02u:%02u:%02u` — date/time fmt

### Notable ASCII strings with function anchors

- `A:HTTP/`, `A:content-length`, `A:0123456789` → `0x180002e6a` (HTTP response framer)
- `A:GET ` → `0x1801a608a`
- `A:POST ` → `0x1801a6d24`
- `A:x86-32`, `A:x86-64`, `A:ARM64`, `A:Unknown`, `A:%u.%u %s (Build %u.%u)` → `0x18006093e` (arch/OS fingerprint)
- `A:Identifier syntax error: expected "<section>.<key>"`, `A:Section not found '`, `A:{%u}`, `A:Key not found '` → `0x18001283e` (INI parser)
- `A:%llu` → `0x18002f69b`
- `A:%d.%d.%d.%d` → `0x180175725` (IPv4 format)
- `A:\u%04X` → `0x18000ec9a` (unicode escape builder)
- game error strings (all at `0x1800fb2d2`):
  - `Easy Anti-Cheat service is unavailable` / `game_error.error_service_unavailable`
  - `Easy Anti-Cheat Hash Catalogue not found` / `game_error.error_catalogue_not_found`
  - `Corrupted memory` / `game_error.error_corrupted_memory`
  - `Missing required file` / `game_error.error_file_not_found`
  - `Internal anti-cheat error` / `game_error.error_violation`
  - `EAC index certificate revoked` / `game_error.error_certificate_revoked`
  - `Untrusted system file` / `game_error.error_system_version`
  - `Cannot run under Virtual Machine.` / `game_error.error_virtual`
  - `Forbidden module` / `game_error.error_module_forbidden`
  - `Forbidden tool` / `game_error.error_tool_forbidden`
- Protocol/network error strings at `0x18010851e`: `Corrupted packet flow`, `game_error.error_corrupted_network`
- `A:01DB42` → `0x180105598` (potential build id or test token)
- EOS message framer tokens at `0x1801090e0`:
  - `MessageTooSmallA`, `MessageTooSmallB`, `MessageTooSmallC`
  - `MessageTooLarge`
  - `MMCorruptedData`, `CorruptedData`
- Obfuscated-string-table entries (all at `0x1801119a4`):
  - `:??28/>?83>:/([`, `30$?%829Q`, `YROLRH^HBH;`, `FDQDI\VQWPVQ%`
  - `>295<>6.]`, `$5.47>g$/"&34G`, `6+<7& ;208S`, `[RE^UX\IN=`
  - `:&+>"/&:/8J`, `!>%#"6;63!69#602W`, `6 3, 9A`, `(>=M`, `UXYR7`, `` `>*,N ``
  - `s@WQ@]vMDA@W%`, `7;8;&Et`, `fwjq}}` v2 ``, `gUYDXQFg@U@Q4`
- cert file-exts: `W:.cer` → `0x1800927ba`, `0x180226ca2`
- `W:.pak`, `W:.sig` → `0x180177ec2`

### "Functions with BOTH string refs AND IAT imports"

**0 functions** — confirms BDLL's zero-IAT architecture: nothing to find.

---

## VMENTER catalog

- **Total VMENTER sites**: `6118`
- **Via dispatcher `0x180390136`** (the main VMP enter helper): `5025`
- **Via dispatcher `0x1803902dd`** (secondary): `1093`
- Every chain starts with a seed `movabs rax, imm64` immediately following the enter helper call.

### Representative seed sites (first 50 of 5025)

| Caller VA | Seed |
|---|---|
| `0x180390274` | `0xcde4d5eaba48beb3` |
| `0x180390532` | `0x25821d3629f511eb` |
| `0x1803905ff` | `0x6bf2e028ff00bbcc` |
| `0x180390643` | `0xdc4e4934960a88f6` |
| `0x180390685` | `0xe34dd75805c96f3f` |
| `0x1803906db` | `0xce180bf9093de06`  |
| `0x180390718` | `0x482f125bbfe08919` |
| `0x180390755` | `0x8851b7d04565fc1b` |
| `0x180390792` | `0xb8d4479f15fa513a` |
| `0x1803907cf` | `0x3505598417e027d`  |
| `0x18039080d` | `0xc75e9dd534c002bb` |
| `0x1803908db` | `0xc5de2092862d2a25` |
| `0x18039092d` | `0xe5ae1f2d80ec034e` |
| `0x18039095a` | `0x44122b16c31c5f99` |
| `0x180390997` | `0x23688b102052f116` |
| `0x1803909bf` | `0x906dc8946cbd6cf1` |
| `0x1803909fc` | `0xc052fa219d0bfad3` |
| `0x180390a95` | `0x92d95acd543e33f5` |
| `0x180390ad9` | `0x34145157cf78b1e7` |
| `0x180390b16` | `0x16e63143f42acb8f` |
| `0x180390b94` | `0xcad6eba932fa2c9b` |
| `0x180390cbb` | `0x1fc6dd1d98f0045a` |
| `0x180390cf8` | `0x3057d35a96651e73` |
| `0x180390d35` | `0xd06e4476d9c51877` |
| `0x180390d86` | `0x485575e4866ebebf` |
| `0x180390dcf` | `0xbc4a88bbeb8861f8` |
| `0x180390e0c` | `0x3c30387123026b26` |
| `0x180390e53` | `0xc1c5c0732c5d7ef6` |
| `0x180390f28` | `0xdf6c3a064d4739c5` |
| `0x180390fed` | `0x95edcce33109276f` |
| `0x180391034` | `0x9a2c0cf16484c1e7` |
| `0x18039108f` | `0xc0686fb64cf4fc98` |
| `0x18039110f` | `0x24f80364cf17235e` |
| `0x180391151` | `0x6eb9333086a8280b` |
| `0x1803911e2` | `0x829b7343e7a48a62` |
| `0x180391224` | `0x435fb49b209ec4a7` |
| `0x1803912ba` | `0x937d162981b37a2d` |
| `0x1803912f7` | `0x3441952015757bd1` |
| `0x180391343` | `0x50b865b75960537b` |
| `0x180391392` | `0xbe334c8f64f3919`  |
| `0x1803913cf` | `0x11be5b13c7a44569` |
| `0x18039142f` | `0xa675c8d7b3ae9fed` |
| `0x18039151c` | `0x72e7eb1a4b9fc4f8` |
| `0x18039161c` | `0xc9fc9e2400955b9c` |
| `0x18039165e` | `0xe4ab9649c276ddd8` |
| `0x1803916a0` | `0x9c298411e0fcc142` |
| `0x180391720` | `0xf585f9b014e49fb6` |
| `0x18039175a` | `0x6441ddea8b4076a6` |
| `0x180391797` | `0x89c7dc44ad1852b2` |
| `0x1803917d1` | `0xb20ce22a2830c256` |

(The full catalog at `BDLL_VMENTER_CATALOG.md` lists all 6118 entries with their byte-verified movabs seeds.)

### Chain execution summary (`BDLL_ALL_CHAINS_EXECUTED.md`)

- **Chains run**: `5025`
- **Natural VMEXIT**: `4741 (94.3%)`
- **Hit limit (20,000-insn cap)**: `284`
- **Total instructions**: `17,003,696`
- **Total transitions**: `11,907`
- **Wall time**: `227.3s`

Natural-exit length stats: min `263`, max `19,975`, median `1,585`, mean `2,472`.

### Hash hypothesis verification (`BDLL_ALL_HASH_VERIFIED.md`)

Each chain tested as `seed S → out A`, `seed S → out A2`, `seed S^1 → out B`:

- Deterministic (A == A2): **5024 / 5025 (100.0%)**
- Sensitive (A != B): **4985 / 5025 (99.2%)**
- Hash-like (BOTH): **4984 / 5025 (99.2%)**

### Semantic classification (`BDLL_ALL_CHAINS_SEMANTIC.md`)

| Class | Count | % |
|---|---:|---:|
| HASH_FUNCTION | 5020 | 99.9% |
| ARITHMETIC | 5 | 0.1% |

Chain segments observed (from `BDLL_ALL_WALKTHROUGHS.md`): `[DISPATCH(11..17)]`, `[HASH(N)]`, `[EXIT(34)]`, `[ARITH(N)]`, `[MIXED(N)]`. Typical pure chain: `[DISPATCH(11)] [HASH(989)]`. Mixed chains interleave `HASH → DISPATCH → HASH` demonstrating state resumption through VMP exit/entry.

### Manual verdict distribution (`BDLL_ALL_CHAINS_MANUAL_INTERPRETATIONS.md`)

Two dominant verdicts across 4741 natural-exit chains:
- **HASH_STEP** — pure context hash, output is a stable `rax` (e.g., `0x85d4f994c6dc578e`, `0x8645b6902a4d7798`)
- **MEM_HASH_SCAN** — reads external memory then hashes (byte-verified counts e.g., "reads 57 bytes external, hash→0xe3e226ec1045d966")

Sample manual verdicts:
- Chain 1 `0x1803ef619`: seed `0x9f1e060073625ca9` → `0x85d4f994c6dc578e`, 263 insns, imul=30 xor=36 shr=30 — HASH_STEP
- Chain 15 `0x1803a0074`: seed `0xe1156e37dd677071` → `0xe3e226ec1045d966`, 495 insns, 57R/29W — MEM_HASH_SCAN
- Chain 30 `0x1803d5d3d`: seed `0xe93b7f352fc47016` → `0x38eb66b4231093ae`, 541 insns, 60R/30W — MEM_HASH_SCAN

---

## VMP enter/exit gateways

The entire VMP forest in BDLL converges on **two tiny helpers** at the top of the VMP section:

### VMP enter helper — `0x180390136` (file offset `0x316136`, unnamed section)

Byte-verified prologue (spills FULL GPR + xmm0..xmm15 context to `[rsp+0x10 .. rsp+0x198]`):

```asm
0x180390136  mov    [rsp+0x10], rdi
0x18039013b  push   rax
0x18039013c  pushfq   
0x18039013d  pop    rax
0x18039013e  mov    [rsp+0x20], rax
0x180390143  pop    rax
0x180390144  movups [rsp+0x20], xmm2
0x180390149  movups [rsp+0x30], xmm3
0x18039014e  mov    [rsp+0x40], r8
0x180390153  movups [rsp+0x48], xmm11
0x180390159  call   0x180390247            ; sub-helper (sets [rsp+0x70] = key-adjusted ptr)
...
0x180390241  lea    r12, [rsp+8]           ; r12 → VM context base
0x180390246  ret
```

Sub-helper at `0x180390247`:
```asm
0x180390247  push   rax
0x180390248  push   rbx
0x180390249  mov    rax, 0xffffffffffc6b50b
0x180390250  mov    rbx, [rsp+0x10]
0x180390255  lea    rbx, [rbx+rax]
0x180390259  mov    [rsp+0x70], rbx
0x18039025e  pop    rbx
0x18039025f  pop    rax
0x180390260  ret
```

### VMP exit helper — `0x180390039` (file offset `0x316039`, unnamed section)

Byte-verified epilogue (restores GPR + xmm registers from the matching slots):

```asm
0x180390039  mov    rdi, [rsp+0x10]
0x18039003e  movups xmm2, [rsp+0x20]
0x180390043  movups xmm3, [rsp+0x30]
0x180390048  mov    r8, [rsp+0x40]
0x18039004d  movups xmm11, [rsp+0x48]
0x180390053  movups xmm8, [rsp+0x60]
0x180390059  movups xmm7, [rsp+0x70]
0x18039005e  mov    rcx, [rsp+0x80]
0x180390066  mov    rdx, [rsp+0x88]
0x18039006e  mov    r11, [rsp+0x90]
0x180390076  movups xmm10, [rsp+0x98]
0x18039007f  mov    r15, [rsp+0xa8]
0x180390087  movups xmm13, [rsp+0xb0]
0x180390090  mov    r14, [rsp+0xc0]
0x180390098  mov    r9, [rsp+0xd0]
0x1803900a0  movups xmm14, [rsp+0xd8]
0x1803900a9  movups xmm4, [rsp+0xe8]
0x1803900b1  mov    rbx, [rsp+0xf8]
0x1803900b9  mov    r12, [rsp+0x100]
0x1803900c1  movups xmm15, [rsp+0x108]
0x1803900ca  movups xmm5, [rsp+0x118]
0x1803900d2  mov    rsi, [rsp+0x128]
0x1803900da  movups xmm9, [rsp+0x130]
0x1803900e3  mov    r13, [rsp+0x140]
0x1803900eb  movups xmm1, [rsp+0x148]
0x1803900f3  movups xmm6, [rsp+0x158]
0x1803900fb  movups xmm12, [rsp+0x168]
0x180390104  mov    rax, [rsp+0x178]
0x18039010c  mov    rbp, [rsp+0x180]
0x180390114  movups xmm0, [rsp+0x188]
0x18039011c  mov    r10, [rsp+0x198]
0x180390124  ret
```

Note the sub-helper call at `0x180390159` adjusts `[rsp+0x70]` with `mov rax, 0xffffffffffc6b50b; lea rbx, [rbx+rax]` — the bias constant `0xffc6b50b` is the entry-key applied to the saved RDI.

### Enter / exit are inseparable from every VMP chain

Byte-verified canonical chain shape (sampled from `0x18039028f` cluster):
```asm
0x180390271  call   r10                          ; exit helper is reached via "call r10"...
0x180390274  lea    rsp, [rsp - 0x1c0]
0x18039027c  call   0x180390136                  ; VMP enter
0x180390281  movabs rax, 0xcde4d5eaba48beb3      ; chain seed
0x18039028b  mov    [r12], rax
0x18039028f  and    rsp, 0xfffffffffffffff0
0x180390293  sub    rsp, 8
0x180390297  jmp    0x181724c19                  ; indirect handler jump
...
0x1803902a1  mov    rbp, [r12+0x198]
0x1803902a9  mov    rax, [r12+0x190]
0x1803902b1  mov    rax, [rax]
0x1803902b4  mov    [r12+0x190], rax
0x1803902bc  xor    rbx, rbx
0x1803902bf  mov    [r12+0x1a0], rbx
0x1803902c7  mov    [r12+0x198], rax
0x1803902cf  jmp    rbp                          ; → next handler
```

This shape repeats at every one of the 6118 VMENTER sites — "lea rsp,−0x1c0 → call enter → movabs seed → `and rsp,~0xF` → next-handler jmp" with symmetric `mov rsp, r12 → call 0x180390039 → lea rsp,+0x1c0` on exit.

---

## Walkthroughs (notable long VMP handlers)

### `0x1800f4d14` — Localization `.cfg` loader (21,850 B)

Strings referenced (byte-verified):
- `W:EasyAntiCheat\Localization\`, `W:*.cfg`, `W:No localization directory specified`
- `W:File not found '`, `W:Expected '{' at position %i`, `W:Expected an expression at position %i`, `W:Expected '=' at position %i`
- `W:Config file data empty`, `W:Config parsing error`
- `A:en_us`, `W:.cfg`

Prolog (byte-verified):
```asm
0x1800f4d14  push r15; push r14; push r13; push r12; push rsi; push rdi; push rbp; push rbx
0x1800f4d20  sub  rsp, 0x5c8
0x1800f4d27  mov  [rsp+0xa8], r9
0x1800f4d2f  mov  rdi, r8
0x1800f4d32  mov  r12, rdx
0x1800f4d35  shl  r12, 0x11
0x1800f4d39  or   r12, rcx                      ; compose {rdx,rcx} → r12
0x1800f4d3c  movabs rax, 0x94d049bb133111eb    ; the bdll "identity multiplier"
0x1800f4d46  mov  rdx, r12
0x1800f4d49  imul rdx, rax
0x1800f4d4d  mov  r13, rdx; shr r13, 0x20; mov rcx, rdx; shr rcx, 0x3c
0x1800f4d5b  shr  r13, cl
0x1800f4d5e  xor  r13, rdx; imul r13, rax; xor r13, r12
...
```

Signature: 47 direct calls, 96 indirect calls, 14 unique string refs — the central localization loader orchestrating `find *.cfg`, config-file parsing (expects `{` / `=` / expression), and localization-pack installation.

### `0x1801090e0` — EOS protocol framer (10,660 B)

Strings referenced:
- `A:MessageTooSmallA`, `A:MessageTooSmallB`, `A:MessageTooSmallC`
- `A:MessageTooLarge`
- `A:MMCorruptedData`, `A:CorruptedData`

Prolog:
```asm
0x1801090e0  push r15; push r14; push r13; push r12; push rsi; push rdi; push rbp; push rbx
0x1801090ec  sub  rsp, 0x538
0x1801090f3  movaps [rsp+0x520], xmm6
0x1801090fb  mov  rax, rcx
0x1801090fe  movabs r9, 0x94d049bb133111eb
0x180109108  mov  r10, rdx
...
0x180109138  test rax, rax
0x18010913b  je   0x18010ba65                   ; null msg → error path
0x180109141  mov  rsi, [rax + 8]
0x180109145  test rsi, rsi
0x180109148  je   0x18010ba65
0x18010914e  mov  r13d, [rax + 4]
0x180109152  test r13, r13
0x180109155  je   0x18010ba65
```

Subsequent body is a long sequence of `movabs rax, imm64; imul rax, r8; movabs r9, imm64; xor r9, {rax,rdx}; mov [rsp+off], r9` — the obfuscated construction of a per-message dispatch vector for frame-class checks (TooSmallA/B/C, TooLarge, CorruptedData, MMCorruptedData).

### `0x1801119a4` — Obfuscated string-table decryptor (14,274 B)

Strings referenced (ciphertext fragments, all stored in `.rdata`):
- `A::??28/>?83>:/([`, `A:30$?%829Q`, `A:YROLRH^HBH;`, `A:FDQDI\VQWPVQ%`
- `A:>295<>6.]`, `A:$5.47>g$/"&34G`, `A:6+<7& ;208S`, `A:[RE^UX\IN=`
- `A::&+>"/&:/8J`, `A:!>%#"6;63!69#602W`, `A:6 3, 9A`, `A:(>=M`
- `A:UXYR7`, `` A:`>*,N ``, `A:s@WQ@]vMDA@W%`, `A:7;8;&Et`
- `` A:fwjq}}`v2 ``, `A:gUYDXQFg@U@Q4`

Prolog:
```asm
0x1801119a4  push r15..push rbx; sub rsp, 0x178
0x1801119b7  mov  r15, rcx
0x1801119ba  movabs rsi, 0xb4f2a501c0bc0184
0x1801119c4  movabs r9,  0x8c2b867fdc0bfbc8
0x1801119ce  movabs rbx, 0x680951707f1113a4
0x1801119d8  movabs r10, 0x445849dace614e33
0x1801119e2  movabs rax, 0x94d049bb133111eb
0x1801119ec  mov  r8, rcx
0x1801119ef  imul r8, rax
...
0x180111a18  imul eax, r11d, 0x7f597659
0x180111a1f  mov  edi, eax
0x180111a21  xor  edi, 0x9d2a760a
0x180111a27  movabs rcx, 0x16f44d76bf99733b
...
0x180111a47  lock xadd dword ptr [r11 + rcx], r8d     ; interlocked init-guard pattern
0x180111a4d  test r8d, r8d
0x180111a50  je   0x180111a7e                          ; first-init path
0x180111a52  imul rsi, [rsp+0x40]
...
0x180111a6d  je   0x1801150fc                          ; already-initialized fastpath
0x180111a73  pause
0x180111a75  mov  rcx, [rip+0x1ef524]
0x180111a7c  jmp  0x180111a62                          ; busy-wait loop
```

The function uses `lock xadd` to one-time-initialize the string-table decrypt key, spin-waits on `pause` while another thread does the init, then applies a chain of `movabs K; imul rbx/r12, K; neg; sub rax, rbx` to form per-slot plaintext pointers, finally dereferences the decrypted base (`rax = qword ptr [rax + r13]` where `r13` is the slot index × stride).

### `0x18009e832` — VMP VM interpreter loop (14,441 B)

Prolog: classic 8-GPR push + `sub rsp, 0xa8` + `movaps [rsp+0x90], xmm6`.

The function is a **dispatch table of opcode ranges** keyed off `movzx ecx, word ptr [r11]` (fetch VIP word), masked and compared against three tier thresholds (`0x1b3`, `0x296`, `0x31a`):

```asm
0x18009e892  movzx ecx, word ptr [r11]
0x18009e896  imul  eax, r14d, 0xffffd84b
0x18009e89d  movzx eax, ax
0x18009e8a0  xor   eax, 0x6ac6
0x18009e8a5  and   eax, ecx
0x18009e8a7  mov   ebp, r14d
0x18009e8aa  shl   bpl, 5
0x18009e8ae  mov   edi, ebp
0x18009e8b0  xor   dil, 0x61
0x18009e8b4  cmp   eax, 0x1b3
0x18009e8b9  jle   0x18009e92d
0x18009e8bb  cmp   eax, 0x296
0x18009e8c0  jle   0x18009e9fd
0x18009e8c6  cmp   eax, 0x31a
0x18009e8cb  jg    0x18009eb3c
0x18009e8d1  add   eax, 0xfffffd69
0x18009e8d6  cmp   eax, 0x72
0x18009e8d9  ja    0x1800a1031
0x18009e8df  lea   rcx, [rip+0x2646b2]
0x18009e8e6  movsxd rax, [rcx+rax*4]
0x18009e8ea  add   rax, rcx
0x18009e8ed  jmp   rax
```

This is the **VM dispatcher core** — three-tier bucketed jump via `lea + movsxd + add + jmp rax` using a 4-byte relative offset table at `rip+0x2646b2`. Each hot path (e.g., `0x18009e8ef`, `0x18009e950`, `0x18009e9bb`) decodes an opcode byte, computes `[rsi + 0x40]`, `[rsi + 0x38]`, `[rsi + 0x18]` addresses for the virtual registers, performs ranged flag tests, and tail-calls the handler.

### `0x1800ac576` — mega handler (105,038 B)

The single largest function in BDLL: `xor=52, imul=192, movabs=231`. Only 1 outgoing call despite being 105 KB. Orphan (zero static callers) — reached only through VMP indirect dispatch. Low xor:movabs ratio but massive `movabs imm64` count suggests this is a **giant decrypted blob of baked constants** — likely the compile-time-expanded version of the VM interpreter at `0x18009e832` with every handler inlined. Full disasm not inlined here.

### `0x180283a80` — Block cipher / hash state transform (5,341 B)

Prolog shows the **classic AES/ChaCha/Noekeon byte-wise state load**:

```asm
0x180283a80  mov [rsp+8], rbx
0x180283a85  mov [rsp+0x10], rbp
0x180283a8a  mov [rsp+0x18], rsi
0x180283a8f  push rdi; push r12; push r13; push r14; push r15
0x180283a98  sub rsp, 0x80
0x180283a9f  mov rax, [rsp+0xd8]
0x180283aa7  mov r10, r9
0x180283aaa  movzx edi, byte ptr [rdx + 7]       ; load state[7]
0x180283ab1  movzx esi, byte ptr [rdx + 0xb]     ; load state[11]
0x180283ab5  movzx r15d, byte ptr [rdx + 0xf]    ; load state[15]
0x180283aba  movzx r12d, byte ptr [rdx + 0x13]   ; load state[19]
0x180283abf  movzx ebx, byte ptr [rdx + 0x17]    ; load state[23]
0x180283ac3  movzx ebp, byte ptr [rdx + 0x1b]    ; load state[27]
...
0x180283b02  shl r8d, 8; or r8d, eax             ; 4-byte word assembly MSB→LSB
```

Byte-wise little/big-endian **32-bit word assembly** from a 48-byte state buffer at `[rdx]`. Reads columns `0,4,8,12,16,20,24,28,32,36,40,44` and other interleaved indices — matches **AES key-schedule input layout** or a 384-bit block cipher state load. Over 440 more insns elided in the full dump at the handler body.

---

## Chain interpretations + hash-verifications

### Chain executed stats

| metric | value |
|---|---|
| Chains run | 5025 |
| Natural VMEXIT | 4741 (94.3%) |
| Hit limit | 284 |
| Total instructions | 17,003,696 |
| Total transitions | 11,907 |
| Wall time | 227.3 s |
| Median chain length | 1,585 insns |
| Max chain length | 19,975 insns |

### Hash-verification

- Deterministic (A == A2): **5024 / 5025** — 100%
- Sensitive (A != B): **4985 / 5025** — 99.2%
- Hash-like (BOTH): **4984 / 5025** — 99.2%

### Semantic class distribution

- `HASH_FUNCTION`: 5020 (99.9%)
- `ARITHMETIC`: 5 (0.1%)

### Representative byte-verified chain summaries

| chain | seed | out | insns | imul/xor/shr | class |
|---|---|---|---:|---|---|
| `0x180390274` | `0xcde4d5eaba48beb3` | `0xb729ac2afae2d7a7` | 1000 (truncated) | 244/215/150 | HASH_FUNCTION |
| `0x180390532` | `0x25821d3629f511eb` | `0xd64630c6c9e71191` | 821 (natural) | 87/90/63 | HASH_FUNCTION |
| `0x180390685` | `0xe34dd75805c96f3f` | — | 2000 | 191/187/164 | HASH_FUNCTION |
| `0x180390fed` | `0x95edcce33109276f` | `0xbf2d692b780bdf5d` | 2000 | 1/11/1 | **ARITHMETIC** (one of 5) |
| `0x18039095a` | `0x44122b16c31c5f99` | `0x10` | 1000 | — | HASH_FUNCTION — ends `0x10` (status constant) |
| `0x1803916a0` | `0x9c298411e0fcc142` | `0x0` | 1000 | — | HASH_FUNCTION → HASH(304) tail |
| `0x1803925ed` | `0xfb49c90f6936b` | `0xc83564c5bcb1870b` | 899 | — | HASH_FUNCTION |
| `0x180391c8e` | `0xb4ff508199d862bd` | `0xc157f1552039c65f` | 1000 | — | HASH_FUNCTION |

### Manual verdict categories (from `BDLL_ALL_CHAINS_MANUAL_INTERPRETATIONS.md`)

- **HASH_STEP** — pure context hash, output is a stable 64-bit value
- **MEM_HASH_SCAN** — reads N external bytes (usually 40-60), then hashes to produce a 64-bit digest — these are the **memory integrity scanners**: given a seed indicating which region to hash, they walk the region and produce a per-region fingerprint. Example: `0x1803a0074` seed `0xe1156e37dd677071` reads 57 bytes external → `0xe3e226ec1045d966`; `0x1803d5d3d` seed `0xe93b7f352fc47016` reads 60 bytes external → `0x38eb66b4231093ae`.

The MEM_HASH_SCAN verdict is the direct evidence that **BDLL continuously fingerprints target memory regions** and the chain-output values are the expected hashes (keyed by seed) that get compared against a reference table (likely under the xxHash64 lookup discussed earlier, at `[rsi + 8]` or `[r15 + 0x24c]`).

---

## Heavy indirect & orphan functions

### Heavy indirect fns (indirect-call count > 5)

**352 fns** fit the profile — prime scanner-dispatcher candidates. Top entries:

| VA | size | indirect | direct | strings |
|---|---:|---:|---:|---|
| `0x1801119a4` | 14,274 | 168 | 16 | obf-string-table decryptor |
| `0x1800508bf` | 13,808 | 105 | 88 | `W:ntdll.dll` |
| `0x18013206c` | 9,645  | 100 | 17 | — |
| `0x1800f4d14` | 21,850 | 96  | 47 | localization strings |
| `0x1801d461e` | 6,292  | 96  | 7  | — |
| `0x18006093e` | 17,264 | 90  | 77 | `A:x86-32`, `A:x86-64`, `A:ARM64` |
| `0x18008ccd2` | 11,632 | 75  | 18 | (SEH router) |
| `0x180002e6a` | 9,750  | 73  | 29 | `A:HTTP/`, `A:0123456789`, `A:content-length` |
| `0x1800a7792` | 13,100 | 72  | 32 | — |
| `0x180135891` | 6,085  | 71  | 7  | — |
| `0x1801fbe32` | 11,171 | 69  | 30 | — |
| `0x1801ede68` | 19,151 | 63  | 16 | — |
| `0x18003d106` | 11,972 | 62  | 36 | — |
| `0x1801090e0` | 10,660 | 62  | 27 | `A:MessageTooSmallA`,`A:MMCorruptedData`,`A:MessageTooLarge` |
| `0x180126f55` | 8,008  | 61  | 8  | — |
| `0x180137c3f` | 5,542  | 60  | 13 | — |
| `0x1800a25a2` | 13,322 | 56  | 29 | — |
| `0x1801cc138` | 7,040  | 39  | 14 | `W:base`, `W:.bin` |
| `0x1801cf9c0` | 6,463  | 37  | 19 | `apphelp.dll`, `imm32.dll`, `ws2_32.dll`, etc. |
| `0x18001283e` | 4,177  | 33  | 14 | INI-parser error strings |
| `0x1801a6d24` | 4,844  | 32  | 19 | `A:POST ` |
| `0x1801a608a` | 3,225  | 22  | 11 | `A:GET ` |

And a **massive sibling block**: 86+ near-identical ~2340-byte fns at `0x18015351c..0x18016b634`, each with 22 indirect/0 direct calls — the "cipher ladder" / per-slot handler array.

### Orphan fns (0 static callers, size > 500 B)

**769 orphans** — reached only via VMP indirect dispatch or as entry points. Top entries by size:

| VA | size | out-calls | strings |
|---|---:|---:|---|
| `0x1800ac576` | 105,038 | 1 | — (the mega handler) |
| `0x1800f4d14` | 21,850  | 47 | localization strings (14 unique) |
| `0x1801ede68` | 19,151  | 16 | — |
| `0x18006093e` | 17,264  | 77 | arch/OS strings (5) |
| `0x18017cb02` | 16,819  | 17 | — |
| `0x18009e832` | 14,441  | 11 | — (VM interpreter) |
| `0x1801119a4` | 14,274  | 16 | obf-string-table (18) |
| `0x1800508bf` | 13,808  | 88 | `ntdll.dll` |
| `0x1800a25a2` | 13,322  | 29 | — |
| `0x1800a7792` | 13,100  | 32 | — |
| `0x18003d106` | 11,972  | 36 | — |
| `0x18008ccd2` | 11,632  | 18 | — (SEH router) |
| `0x1801fbe32` | 11,171  | 30 | — |
| `0x1801090e0` | 10,660  | 27 | EOS framer strings (6) |
| `0x180002e6a` | 9,750   | 29 | HTTP strings (4) |
| `0x18013206c` | 9,645   | 17 | — |
| `0x180089f19` | 8,354   | 2  | — |
| `0x180126f55` | 8,008   | 8  | — |
| `0x180211396` | 7,715   | 29 | — |
| `0x180067050` | 7,184   | 31 | — |
| `0x1801cc138` | 7,040   | 14 | `W:base`, `W:.bin`, `W:game.bin` (6) |
| `0x1801cf9c0` | 6,463   | 19 | suspicious DLL names (8) |
| `0x18020b772` | 5,527   | 10 | — |
| `0x18006500c` | 5,341   | 33 | — (block cipher state transform at 0x180283a80 is also orphan) |
| `0x1800fb2d2` | 3,494   | 21 | game error strings (33 — the complete error taxonomy) |
| `0x1801a6d24` | 4,844   | 19 | `A:POST ` |
| `0x1801a608a` | 3,225   | 11 | `A:GET ` |
| `0x180105598` | 3,273   | 1  | `A:01DB42` |

### Native (non-VMP, non-obf) native-FN list stats

- Total native functions: **1597 / 2894**
- Native fn mnemonic distribution: see Binary fingerprint section above
- Native top-50 fns by size are deeply disassembled in `BDLL_NATIVE_FNS_DEEP.md` — none exceed 6 KB

Top-50 head (fn @ 0x18023d2dd, 5830 B, 1615 insns, 0 direct / 0 indirect / 0 callers — classic VMP native stub) starts:

```asm
0x18023d2dd  mov  [rsp+0x40], rbx
0x18023d2e2  mov  eax, ecx
0x18023d2e4  imul rax, rdi
0x18023d2e8  mov  [rsp+0x38], rbp
0x18023d2ed  shr  rax, 3
0x18023d2f1  add  rax, 8
0x18023d2f5  mov  [rsp+0x30], rsi
0x18023d2fa  mov  [rsp+0x20], r13
0x18023d2ff  cmp  rdx, rax
0x18023d302  jb   0x18023e6dc
0x18023d308  cmp  ecx, 0xb
0x18023d30b  ja   0x18023e6dc
0x18023d311  add  ecx, -6
0x18023d314  cmp  ecx, 5
0x18023d317  ja   0x18023e2ce
0x18023d31d  lea  rdx, [rip - 0x23d324]
0x18023d324  mov  ecx, [rdx + rcx*4 + 0x23e9d4]
0x18023d32b  add  rcx, rdx
0x18023d32e  jmp  rcx                           ; multi-way dispatch with 6 entries
```

---

## Cross-referenced key constants (byte-verified)

- **Identity multiplier (appears throughout VMP chains)**: `0x94d049bb133111eb`
- **xxHash64 primes**: `0x9e3779b185ebca87` (P1), `0xc2b2ae3d27d4eb4f` (P2), `0x60ea27eeadc0b5d6` (v1 at seed=0), `0x61c8864e7a143579` (v4 at seed=0)
- **Enter-helper offset bias**: `0xffffffffffc6b50b`
- **Hottest per-site syscall XOR constants**: `0xfa2598` (9×), `0x2bc54cb8` (9×), `0x794f783` (5×), `0x16a35115` (5×)
- **MACHFRAME trampoline VAs**: `0x18022dda0`, `0x18022ddb0`, `0x18022ddc0`
- **Trap dispatcher VAs**: `0x180228f6e`, `0x180228f9a`, `0x180228ff5`
- **Normal dispatcher VAs**: `0x180229021`, `0x180229050`
- **VMP enter / exit VAs**: `0x180390136` / `0x180390039`
- **Dispatch chain targets from vtable paths**: `0x1803d5cb4`, `0x18039e0d2`, `0x1803a0690`
- **VTable ord-3 entry #4**: `0x18022de00` (+ full-context shell at `0x18022de30`)
- **xxHash64 implementation**: `0x18023f0a0`
- **xxHash64 direct callers**: `0x1802803dd`, `0x180281072`
- **Known detection anchors**: `0x18022b994` CPUID fingerprint, `0x18009fe53` `sidt+rdtscp` VM probe, `0x1800cd583` SysWOW64 probe

---

## Semantic verdict

BDLL is a **dispatcher-dense, VMP-saturated scanner engine** with:

1. **Zero IAT imports** — all kernel work runs through 106 (`.text`) + 131 (VMP) = 237 direct `syscall` sites, each with per-site XOR-obfuscated SSN computation using 55 unique constants.
2. **Two primary gateways** — `0x180390136` (enter, 5025 chains) and `0x180390039` (exit) — bracket every VMP operation with full GPR + xmm0..xmm15 save/restore to `[rsp+0x10..0x198]`.
3. **99.9% of chains are hash-like** (deterministic + sensitive): BDLL's VMP machinery is a giant *memory-fingerprinting / integrity-check* engine driven by seeds and memory regions.
4. **The functional work is concentrated in a small set of giant orphan functions** reached only through indirect dispatch: localization loader (`0x1800f4d14`), EOS framer (`0x1801090e0`), obf-string decryptor (`0x1801119a4`), VM interpreter (`0x18009e832`), the 105 KB mega handler (`0x1800ac576`), a 48-byte-state block cipher (`0x180283a80`), and the SEH router (`0x18008ccd2`).
5. **SEH-based CFF**: raise/continue pairs stitch basic blocks together by going through the kernel — the capability-map upper bound of 83.5% exception-handling syscalls is explained by the VMP SEH trampoline fingerprint (174 sites across 39 groups).
6. **xxHash64 at `0x18023f0a0`** (standard primes, byte-verified) is used for **memory region fingerprinting / integrity-table lookup** — NOT for API-name hashing.
7. **Capability profile**: process introspection + memory inspection + handle ops + exception-scaffold. Known detection vectors: CPUID fingerprint (`0x18022b994`), VM probe (`0x18009fe53`), SysWOW64 probe (`0x1800cd583`).
8. **String surface** includes CrowdStrike/Falcon service name, Windows Defender/McAfee process names, suspicious DLL names, localization pack names, EOS protocol error tokens, and the complete `game_error.*` error taxonomy.

Interception requires **Frida Stalker** (sees raw insns, not import calls), **HyperDbg `!epthook2`** on each of 237 `0x0F 05` VAs, or **kernel-side NT-dispatcher hook + log** (RIP, eax) pairs.
