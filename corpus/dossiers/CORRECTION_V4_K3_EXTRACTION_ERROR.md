# Correction V4 — K3 extraction has a data integrity error

Byte-verified via raw PE bytes.

## The error

In `extract/primary_handler_full_keys.json`:
- Entry for handler `0x141faf5a5`:
  - `k3` recorded as `0xd0e899d0ba13a537`
  - **Raw bytes at the K3 slot (file offset 0x1f5cdd7) are `da 0a f1 d2 13 e9 66 5c`**
  - Correct K3 = `0x5c66e913d2f10ada`

## Reproduction

```python
import pefile
P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys'
pe = pefile.PE(P); raw = open(P,'rb').read()
IB = pe.OPTIONAL_HEADER.ImageBase
def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
off = va_to_off(0x141faf5a5)
# Handler body: K3 is 8 bytes starting at off+52 (after mov->movabs->add pattern)
k3 = int.from_bytes(raw[off+52:off+60], 'little')
assert k3 == 0x5c66e913d2f10ada
```

## Impact

- The 9,064-entry JSON has at least 1 known K3 error
- The actual number of unique K3 opcodes may be slightly different
  than the reported 4,877
- All structural claims (two dispatchers, VM context layout, handler
  template, bit distribution) remain valid — those were
  independently verified
- K3 group sizes in `VMP_K3_OPCODE_FREQUENCY.md` may have minor
  inaccuracies at the edges (handlers moving between groups due to
  K3 correction)

## Likely cause

The extraction script likely used a tighter capstone range or missed
one `movabs` instance in a specific handler variant. The error is a
single-handler slip, not a systematic pattern error.

## Recommended fix

Re-run K3 extraction with strict byte-offset arithmetic:

```python
# Per handler:
# body[0:4]   = 49 8B 04 24   (mov rax, [r12])
# body[4:14]  = 48 B9 <K1>    (movabs rcx, imm64)
# body[14:17] = 48 01 C1      (add rcx, rax)
# body[17:21] = 49 89 0C 24   (mov [r12], rcx)
# body[21:31] = 48 BA <K2>    (movabs rdx, imm64)
# body[31:34] = 48 01 C2      (add rdx, rax)
# body[34:42] = 49 89 94 24 98 01 00 00  (mov [r12+0x198], rdx)
# body[42:50] = 49 03 8C 24 C0 00 00 00  (add rcx, [r12+0xc0])
# body[50:60] = 48 B8 <K3>    (movabs rax, imm64)
# body[60:63] = 48 01 C8      (add rax, rcx)
# body[63:65] = FF E0         (jmp rax)
#
# K3 extraction: bytes[52:60] after the 48 B8 opcode
```

The deterministic byte offsets above correctly extract K3 for
standard (65-byte) primary handlers.
