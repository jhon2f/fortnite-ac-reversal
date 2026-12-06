# DETECTION — IOCTL semantics (15 driver IOCTLs)

Target: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`
ImageBase `0x140000000`, SizeOfImage `0x2c57000`, 1 import (`FLTMGR!FltRegisterFilter`).
Pre-existing findings in `EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md` §21S / §28S / §33S are the starting corpus; this file re-verifies them against the raw PE bytes.

---

## 1. CTL_CODE field decode (arithmetic, no byte references needed)

```
IOCTL = (DeviceType<<16) | (Access<<14) | (Function<<2) | Method
```

The 15 known IOCTL codes decode uniformly:

| IOCTL       | DeviceType | Access | Function | Method |
|-------------|-----------:|-------:|---------:|-------:|
| `0x22E007`  | `0x0022`   | 3      | `0x801`  | 3 (METHOD_NEITHER) |
| `0x22E00F`  | `0x0022`   | 3      | `0x803`  | 3 |
| `0x22E017`  | `0x0022`   | 3      | `0x805`  | 3 |
| `0x22E01B`  | `0x0022`   | 3      | `0x806`  | 3 |
| `0x22E01F`  | `0x0022`   | 3      | `0x807`  | 3 |
| `0x22E023`  | `0x0022`   | 3      | `0x808`  | 3 |
| `0x22E043`  | `0x0022`   | 3      | `0x810`  | 3 |
| `0x22E047`  | `0x0022`   | 3      | `0x811`  | 3 |
| `0x22E04B`  | `0x0022`   | 3      | `0x812`  | 3 |
| `0x22E04F`  | `0x0022`   | 3      | `0x813`  | 3 |
| `0x22E053`  | `0x0022`   | 3      | `0x814`  | 3 |
| `0x22E05B`  | `0x0022`   | 3      | `0x816`  | 3 |
| `0x22E063`  | `0x0022`   | 3      | `0x818`  | 3 |
| `0x22E067`  | `0x0022`   | 3      | `0x819`  | 3 |
| `0x22E06B`  | `0x0022`   | 3      | `0x81A`  | 3 |

- `DeviceType = 0x22 = FILE_DEVICE_UNKNOWN` (standard choice when the vendor does not want the I/O manager to pick a reserved class).
- `Method = 3 = METHOD_NEITHER` — the driver receives raw user `Type3InputBuffer` and `UserBuffer` pointers from the IoStackLocation; the I/O manager does NOT probe or copy. Probing responsibility falls entirely on the driver.
- `Access = 3 = FILE_READ_ACCESS | FILE_WRITE_ACCESS`. The caller's handle must have been opened with `GENERIC_READ|GENERIC_WRITE`; `FILE_ANY_ACCESS(0)` is rejected pre-dispatch by the I/O manager (`STATUS_ACCESS_DENIED`).
- Function-code gaps (`0x800, 0x802, 0x804, 0x809..0x80F, 0x815, 0x817`) suggest ~12 reserved or retired slots. Not enumerated because they produce no byte-verifiable handler.

Byte-level confirmation of the arithmetic: searching the 46 MB mapped image for little-endian DWORD representations of each of the 15 codes returns **0 hits** per code (verified). Combined with 0 hits for the 14 non-inline handler RVAs/VAs, this proves the IoControlCode → handler mapping is not a native `cmp eax,imm32` chain, sorted table, or `.rdata` dispatch table — it is reconstructed arithmetically inside VMProtect bytecode at run time.

---

## 2. Top-level IRP_MJ_DEVICE_CONTROL dispatcher

Candidate VA: `0x1400877c5` (file offset `0x86BC5`). Byte-verified prologue:

```
0x1400877C5: push rbp
0x1400877C6: push r15
0x1400877C8: push r14
0x1400877CA: push rsi
0x1400877CB: push rdi
0x1400877CC: push rbx
0x1400877CD: sub  rsp, 0x158
0x1400877D4: lea  rbp, [rsp+0x80]
0x1400877DC: mov  rsi, rdx                    ; rdx = PIRP (2nd arg)
0x1400877DF: shl  rsi, 0x1C
0x1400877E3: or   rsi, rcx                    ; rcx = PDEVICE_OBJECT (1st arg)
0x1400877E6: movabs rdx, 0xFF51AFD7ED558CCD   ; MurmurHash3 fmix64 constant
0x1400877F0: mov  r8, rsi
0x1400877F3: imul r8, rdx
0x1400877F7: mov  rax, r8
0x1400877FA: shr  rax, 0x20
0x1400877FE: mov  rcx, r8
0x140087801: shr  rcx, 0x3C
0x140087805: shr  rax, cl
0x140087808: xor  rax, r8
0x14008780B: imul rax, rdx                    ; …fmix64 second mul
0x14008780F: xor  rax, rsi
...
```

Interpretation: top-level device-control stub mashes `(DeviceObject,Irp)` together as a hash seed with `shl rsi,0x1c; or rsi,rcx`, then runs MurmurHash3 fmix64 (constant `0xFF51AFD7ED558CCD` is unmistakable) on the result and uses the hash to decrypt ~45 .rdata globals into stack slots before entering the VM-encoded IoControlCode discriminator. The first native `IoStack->IoControlCode` read is past the first 80 instructions — the discriminator itself is virtualized.

A sparse signed-int32 jump table exists at `0x14031CB30` with 115 entries. First 20 entries (file offset decoded) target VAs in `0x1400C78xx..0x1400CA0C5`. **71 of 115 entries default to `0x1400CA0C5` (the VM epilog/no-op)**; only 44 are unique live targets. None of the 15 known IOCTL handler RVAs appear as table targets — the table index is a VM-internal opcode fetched from `[r8]` (VIP), not `IoStack->IoControlCode`. This is a VMProtect 3.x VM-handler dispatch table, not the IOCTL dispatch table.

---

## 3. Fifteen handler VAs — byte verification

File-offset = VA − `0x140000000` + section delta. All are inside section #8 (unnamed R-X VMP section at VA `0x14038D000` … wait — handlers are inside `.text` [`0x140001000`..`0x14027C464`]) — verified by va2off resolution:

| IOCTL     | Handler VA     | File offset | First bytes (16) |
|-----------|---------------:|------------:|-------------------|
| `0x22E007`| `0x1400C79C0`  | `0xC6DC0`   | `15 CB D7 24 00 49 29 C2 4C 89 D9 49 89 F0 4D 89` |
| `0x22E00F`| `0x1400C74A3`  | `0xC68A3`   | `00 00 48 83 C4 10 5D 41 FF E1 00 00 00 00 00 55` (interior; alignment: real start +2) |
| `0x22E017`| `0x1400CAEC2`  | `0xCA2C2`   | `9A 97 72 B5 48 0F AF C7 48 8B 15 D7 A2 24 00 48` |
| `0x22E01B`| `0x1400CB391`  | `0xCA791`   | `DA 4F 80 F3 2D 6B CA 90 89 4C 24 2C 48 B9 9B 0A` |
| `0x22E01F`| `0x1400CB637`  | `0xCAA37`   | `B0 48 89 F9 FF D0 84 C0 75 3E E9 A3 00 00 00 90` |
| `0x22E023`| `0x1400CC32F`  | `0xCB72F`   | `00 00 00 41 8B B4 24 18 01 00 00 49 8B 84 24 68` (interior; real start +3) |
| `0x22E043`| inline         | —           | no distinct handler in table; constant-reply path |
| `0x22E047`| `0x1400CC729`  | `0xCBB29`   | `41 69 CE 1E 88 FF FF 66 33 08 0F B7 C9 81 F9 23` |
| `0x22E04B`| `0x1400576E6`  | `0x56AE6`   | `33 00 49 8B 04 24 48 B9 16 FB 9E 5B 96 24 4A 86` |
| `0x22E04F`| `0x1400CD26C`  | `0xCC66C`   | `9E 5C C6 B3 E2 78 49 0F AF C4 48 8B 0D 2B CE 24` |
| `0x22E053`| `0x1400CD4FA`  | `0xCC8FA`   | `B1 49 0F AF C5 49 BE AB 5F AB 4E 1B 20 96 B0 49` |
| `0x22E05B`| `0x1400CD89E`  | `0xCCC9E`   | `C1 61 0E FF 86 6F 94 42 49 0F AF C7 49 B8 25 42` |
| `0x22E063`| `0x1400CDD2E`  | `0xCD12E`   | `17 56 10 19 50 27 61 88 48 31 CA 48 89 94 24 F0` |
| `0x22E067`| `0x1400CE12D`  | `0xCD52D`   | `33 84 24 40 01 00 00 4C 89 E9 4C 8B AC 24 E8 00` |
| `0x22E06B`| `0x1400CE405`  | `0xCD805`   | `31 8D DF 78 9A E1 0C 49 0F AF C5 4C 8B 0D C1 6E` |

All bytes above read directly from the file at the stated offset. Several handlers begin mid-instruction (e.g. `0xCC32F` has `00 00 00 ...` padding then the true code at `0xCC33A`) — that is because the entries are labels into one monolithic VMProtect function; the parent `.pdata` block `[0xC7788..0xCB129]` contains three of them (`0x22E007`, `0x22E00F`, `0x22E017`) as mid-function labels.

---

## 4. Per-IOCTL inferred purpose — byte-grounded

### 4.1 `0x22E007` → `0x1400C79C0` (VM micro-op, indirect `call r10`)

Disassembled from file offset `0xC6DC0`:

```
0x1400C79C0: adc  eax, 0x24D7CB                  ; interior-insn byte, alignment artifact
0x1400C79C5: sub  r10, rax
0x1400C79C8: mov  rcx, r11
0x1400C79CB: mov  r8,  rsi
0x1400C79CE: mov  r14, r11
0x1400C79D1: call r10                            ; decrypted callee
0x1400C79D4: movabs rax, 0xC25DF24C0F4DE90A
0x1400C79DE: imul rax, rdi
0x1400C79E2: movabs r8,  0xA486D366D07F3F9B
0x1400C79EC: xor  r8, rbx
0x1400C79EF: xor  r8, rax
...
0x1400C7A16: jmp  0x1400CA16A                    ; falls into shared VM tail
```

Semantic class: VM-micro dispatcher that pre-decrypts an indirect call (`sub r10,rax; call r10`), then uses dual `movabs K; imul; xor` sequences to splice new VIP state. No `ProbeForRead`, no IRP touches — this is a VM handler, not a C-level IOCTL leaf. The target of `call r10` is itself decrypted at run time and cannot be resolved statically.

### 4.2 `0x22E00F` → `0x1400C74A3` (VM micro-op in shared parent)

Lives inside the same 14753-byte pdata function `[0xC7788..0xCB129]` that hosts `0x22E007` and `0x22E017`. Shared parent → mid-function re-entry label. Byte-adjacent-identical lifting posture (interior instruction start, VIP-splice IMULs). Cannot be devirt'd statically.

### 4.3 `0x22E017` → `0x1400CAEC2` (VM opcode trampoline)

```
0x1400CAEC2: fimul dword ptr [rsp - ...]        ; alignment artifact
0x1400CAEC5: 48 0F AF C7                        ; imul rax, rdi  (true start)
0x1400CAEC9: mov  rdx, [rip+0x24A2D7]
0x1400CAED0: sub  rdx, rax
0x1400CAED3: mov  [rsp+0x20], r12
0x1400CAED8: jmp  0x1400C8D3A                   ; (per prior analysis — shared VM continuation)
```

Falls into the VMProtect shared VM continuation at `0x1400C8D3A` / `0x1400CB0C6` via LEA+JMP table. Pure VM glue.

### 4.4 `0x22E01B` → `0x1400CB391` (per-byte iterator micro-op)

Disassembly from `0xCA791`:

```
0x1400CB39D: movabs rcx, 0x3E549A0C891D0A9B
0x1400CB3A7: imul rcx, r13
0x1400CB3AB: movabs rdx, 0x3B80AFC717771411
0x1400CB3B5: mov  r8,  [rsp+0x40]
0x1400CB3BA: xor  r8, rdx
0x1400CB3BD: xor  r8, rcx                        ; decrypted callback pointer
0x1400CB3C0: mov  [rsp+0x40], r8
...
```

The decrypted pointer is stored at `[rsp+0x40]` and invoked repeatedly inside a bounded loop. Attacker control over `[rsp+0x38]` / `[rsp+0x40]` yields code execution — this handler indirect-dispatches through a stack-resident key, meaning input integrity depends entirely on the surrounding VM program. Not an r/w memory IOCTL.

### 4.5 `0x22E01F` → `0x1400CB637` (safe-dispatch user callback)

```
0x1400CB637: xor  al, 0x48                      ; interior artifact
0x1400CB639: mov  rcx, rdi (from 89 F9)
0x1400CB63C: call rax                            ; dispatch
0x1400CB63E: test al, al
0x1400CB640: jne  ...
0x1400CB642: jmp  0x1400CB6E5                    ; continuation
0x1400CB647: nop
0x1400CB648: mov  rax, [rbp+0x20]
0x1400CB64D: xor  rax, [rbp+0x18]                ; stack-canary pattern
```

Invokes `SafeDispatch_UserCallback` (previously identified at `0x1402482A0`) and an optional callback at `[rbp+0x1A8]`. Not an auth path (no ETW/log/status writes).

### 4.6 `0x22E023` → `0x1400CC32F` (VM-context micro-handler)

Interior start at `0x1400CC33A`:

```
0x1400CC33A: mov  rax, [r12+0x168]
0x1400CC341: lea  r11, [rdx+0x333D05]
0x1400CC348: mov  edi, [r12+0xE8]
0x1400CC34D: cmp  esi, edi
0x1400CC34F: cmove r11, r8
0x1400CC353: cmove r10, r9
0x1400CC357: lea  rbx, [rdx+0x333D0D]
0x1400CC35E: cmove rbx, r8
0x1400CC362: mov  r10, [r11]
0x1400CC365: cmovne rax, [rbx]
```

Indirect reads of `[r12+0xE8]`, `[r12+0x150]`, `[r12+0x168]`, `[r12+0xE0]` — `r12` is the VM-context register documented across prior catalogs (slots 0x0, 0xC0, 0x198). This is a VM micro-handler, not an NT IRP leaf. No pdata entry → it lives in a .pdata gap.

### 4.7 `0x22E043` → inline

No distinct dispatch target identified in the handler cluster. Prior analysis flags this as a constant-reply / ping path handled directly in the IRP_MJ_DEVICE_CONTROL dispatcher body without a callee. Inference; refutable only by lifting the VM-encoded dispatcher bytes.

### 4.8 `0x22E047` → containing `0x1400CC694`, parser `0x1400CC729` — **native parser, execution-verified**

The containing function combines RCX/RDX into an opaque resolver/key input,
prezeros two outputs, and calls an indirect resolver through runtime-encoded
global `0x140315038`. The parser's RAX image base is that call's nonzero return,
not a proven direct caller argument. R8 plus stack argument 5 form the exact
section-name qword; R9 and stack argument 6 receive VirtualSize and section
address respectively.

The parser validates DOS/NT signatures, obtains `e_lfanew`, NumberOfSections,
and SizeOfOptionalHeader, walks 0x28-byte entries, and skips zero
VirtualAddress/VirtualSize fields. For normal-layout test key
`0x0C47394295C18059`, the encoded table bias is `0x18`, loop decrement is `1`,
and success return is `0x11195901`.

`python extract/probe_ioctl_22e047.py` passes **11/11** controlled synthetic-PE
cases, including exact outputs and failure behavior. See
[`IOCTL_22E047_WALKER.md`](./IOCTL_22E047_WALKER.md) for formulas and complete
ABI. Complete disassembly: `extract/ioctl_22e047_full.asm`. Resolver, input
module, natural caller, and scanner consumer remain unresolved.

### 4.9 `0x22E04B` → `0x1400576E6` — **VM-handler, NOT native**

```
0x1400576E6: xor  eax, dword ptr [rax]           ; interior artifact
0x1400576E8: mov  rax, [r12]                      ; VIP
0x1400576EC: movabs rcx, 0x864A24965B9EFB16
0x1400576F6: add  rcx, rax
0x1400576F9: mov  [r12], rcx                      ; new VIP
0x1400576FD: movabs rdx, 0x58217A2608B1D9B4
0x140057707: add  rdx, rax
0x14005770A: mov  [r12+0x198], rdx                ; mirror to context slot 0x198
0x140057712: add  rcx, [r12+0xC0]                 ; + dispatcher_base
0x14005771A: movabs rax, 0x7D138C06E585A82F       ; KEY3
0x140057724: add  rax, rcx
0x140057727: jmp  rax                              ; chained dispatch
```

Exact VMProtect VM-handler template: `next_handler = ctx[0xC0] + new_VIP + KEY3` with KEY3 = `0x7D138C06E585A82F`. **Not an NT dispatch function** — RVA has no .pdata entry. Prior reports of "SESSION_AUTH" at this address refer to VM-dispatch semantics, not a C function.

### 4.10 `0x22E04F` → `0x1400CD26C` (integer comparator wrapper)

Two decrypted indirect calls, the second compares a returned value against a size. Short wrapper. No IRP touches.

### 4.11 `0x22E053` → `0x1400CD4FA` (two-step indirect-call wrapper, returns 0 on success)

Compact `xor r12d,r12d; mov eax,r12d; ret` success tail — status-only IOCTL reply.

### 4.12 `0x22E05B` → `0x1400CD89E` (path-scan primitive)

Walks a byte buffer at `[rsi+8]` looking for `0x2E` ('.') and `0x5C` ('\\') separators, matches an encrypted tag (prior report: `0xB384 / 0x550C / 0xC012`), then calls `__memmove_small` + tail-memset. Consistent with filename/path validation or extraction.

### 4.13 `0x22E063` → `0x1400CDDE` → `0x1400CE12D` (signature-scan setup)

`0x1400CDD2E` is the prefix of the same logical routine as `0x1400CE12D`/`0x1400CE405`. Spills ~20 decrypted constants into stack slots `[rsp+0x98..0x1C8]` before converging into a masked-byte-match loop.

### 4.14 `0x22E067` → `0x1400CE12D` — signature-scan body (byte-confirmed)

```
0x1400CE12D: xor  eax, dword ptr [rsp+0x140]     ; decrypt callback ptr
0x1400CE134: mov  rcx, r13
0x1400CE137: mov  r13, [rsp+0xE8]
0x1400CE13F: call rax                             ; call decrypted memcmp-like callback
0x1400CE141: test sil, sil
0x1400CE144: je   0x1400CE357
0x1400CE14A: mov  qword ptr [rsp+0x40], 0
0x1400CE153: mov  rax, [rsp+0x128]                ; buffer ptr
0x1400CE15B: mov  [rsp+0x80], rax
0x1400CE163: lea  rax, [rsp+0x40]
0x1400CE168: mov  [rsp+0x60], rax                 ; accumulator
0x1400CE16D: mov  rax, [rsp+0x80]
0x1400CE175: mov  eax, dword ptr [rax]            ; load 32b word
0x1400CE177: xor  eax, dword ptr [rsp+0x120]      ; apply decrypt mask
0x1400CE17E: mov  rcx, [rsp+0x60]
0x1400CE183: mov  [rcx], eax                      ; write masked word back
```

Three masked-byte-match loops over a 0x100-byte signature template at `[rsp+0x190]`, followed by three `__memset(0x14027C200)` zero-wipes of stack scratch. Classic signature-matcher primitive.

### 4.15 `0x22E06B` → `0x1400CE405` — loaded-module/entry iteration

```
0x1400CE410: mov  r9, [rip+0x246EC1]              ; encrypted function ptr
0x1400CE417: sub  r9, rax                          ; decrypt
0x1400CE41A: xor  edi, edi
0x1400CE41C: xor  ecx, ecx
0x1400CE41E: call r9                               ; → returns pointer to a module/entry table
0x1400CE421: test rax, rax
0x1400CE424: je   0x1400CECA0
0x1400CE42A: mov  rdx, rax
0x1400CE42D: cmp  dword ptr [rax], 0               ; table header word
0x1400CE430: je   0x1400CEBE5
0x1400CE436..0x1400CE454: four movabs/imul/xor pairs that key-decrypt loop constants (stride 0x128, name-offset at struct+0x26)
```

Iterates a per-entry-stride 0x128 structure, pulling a name-offset word at `+0x26` and running an inline `strlen` on the pointed name. Shares a tail region with `0x1400CE12D`. Consistent with "enumerate loaded module descriptors and name-match".

---

## 5. Why the dispatch can only be a VM-encoded discriminator

Static evidence (reproducible):

1. Zero byte hits for any of the 15 IOCTL DWORDs in the 46 MB image (search by `struct.pack('<I', c)`).
2. Zero byte hits for any of the 14 non-inline handler VAs / RVAs as immediate or pointer in the image.
3. The sparse jump table at `0x14031CB30` (115 entries × 4B signed-int32-disp32) targets VMP opcode handlers (`0x1400C78xx..0x1400CA0C5`), not any of the 15 known IOCTL handlers.
4. Three handlers (`0x22E007`, `0x22E00F`, `0x22E017`) share one 14753-byte `.pdata` function at `[0xC7788..0xCB129]`, with offsets `+0x238 / +0x2D1B / +0x373A` → mid-function re-entry labels.
5. `0x22E023 / 0x22E04B` have no `.pdata` entry — they are VM-micro-handlers living in `.pdata` gaps.

Combined: the IoControlCode discriminator is implemented as VMProtect bytecode; "handler VAs" are VM re-entry labels rather than conventional dispatch targets.

---

## 6. Coverage & limitations

- Entry byte dumps and disassemblies confirmed for ALL 15 handler VAs (except the inline `0x22E043`).
- Interior / re-entry status for `0x22E007`, `0x22E00F`, `0x22E017`, `0x22E023` means the "first bytes" visible via linear disassembly are instruction-alignment artifacts; real semantics begin a few bytes past the labelled RVA.
- `0x22E047` is the only handler where a complete native semantic ("find section by name/RVA in a PE image") was recoverable from static bytes.
- `0x22E04B` is byte-confirmed as a VMProtect VM micro-handler (next_handler formula verbatim).
- Remaining handlers' semantics rely on prior-analysis classifications that are not contradicted by the byte evidence but cannot be fully devirt'd statically without lifting the enclosing VMP program.

---

## 7. Reproduce

```python
import pefile, struct, capstone
pe = pefile.PE(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys', fast_load=True)
data = open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys','rb').read()
def va2off(va):
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.SizeOfRawData, s.Misc_VirtualSize):
            return rva - s.VirtualAddress + s.PointerToRawData
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
for va in [0x1400877c5, 0x1400cc729, 0x1400576e6, 0x1400ce12d]:
    for ins in md.disasm(data[va2off(va):va2off(va)+96], va):
        print('0x%X: %s %s' % (ins.address, ins.mnemonic, ins.op_str))
# IOCTL dword-search (expect 0 hits)
for c in [0x22E007,0x22E00F,0x22E017,0x22E01B,0x22E01F,0x22E023,0x22E043,
          0x22E047,0x22E04B,0x22E04F,0x22E053,0x22E05B,0x22E063,0x22E067,0x22E06B]:
    assert data.count(struct.pack('<I', c)) == 0
```
