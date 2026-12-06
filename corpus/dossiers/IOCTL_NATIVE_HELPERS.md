# EAC Driver — Native Helpers Used by IOCTL Handlers

**Date:** 2026-12-05
**Source:** direct capstone disassembly of `EasyAntiCheat_EOS.sys`.

## Helper map

| VA | Function | Evidence |
|---|---|---|
| `0x14027BF40` | `memmove` | Byte/word/qword copy loop; called by multiple handlers. |
| `0x14027C200` | `memset` | Zero/fill helper used across dispatcher and handlers. |
| `0x14027BE40` | `memcmp` | Compares two buffers; returns 0 on equality. |
| `0x140248220` | `SafeDispatch_PreserveFlags` | Saves/restores flags around `call rcx`. |
| `0x1402482A0` | `SafeDispatch_UserCallback` | Saves full integer/XMM context, invokes callback, restores state. |

## Disassembly evidence

### `0x14027BE40` — memcmp

```asm
sub rdx, rcx
cmp r8, 8
jb  short_tail
...
mov al, [rcx]
cmp al, [rcx+rdx]
jne mismatch
...
xor rax, rax
ret
```

### `0x140248220` — flags-preserving indirect call

```asm
mov r10, [rsp+0x28]
mov r11, [rsp+0x30]
push rbx
mov rbx, rdx
push qword ptr [rbx]
popfq
call rcx
pushfq
pop qword ptr [rbx]
pop rbx
cld
ret
```

### `0x1402482A0` — full-context user callback dispatcher

- Saves `xmm4..xmm15` and all nonvolatile integer registers.
- Copies 0x100 bytes of stack arguments with `memmove`.
- Restores the register file from the supplied context record.
- Calls `[rsp+0x108]` (callback pointer).
- Saves the resulting context back to the record.

## Significance

- The IOCTL handlers use these helpers for memory copies, comparisons, and controlled invocation of user-mode callbacks.
- `SafeDispatch_UserCallback` is the likely bridge for EAC's usermode callback IOCTLs (`0x22E01B`, `0x22E01F`).
- These helpers are native and can be hooked in a research driver to observe high-level operations without lifting the surrounding VMP code.

## Output

- `extract/ioctl_helper_disasm.txt` — raw disassembly.
