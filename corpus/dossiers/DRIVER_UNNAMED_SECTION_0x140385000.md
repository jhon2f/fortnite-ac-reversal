# Driver — unnamed executable section at `0x140385000` (31744 bytes)

This section was identified by workflow #3 as `eac_obf_indirect_call_trampoline_block` — a 31 KB block of call-site trampolines used by EAC's control-flow-flattening obfuscator.

**Byte-verified from pefile:**
- VA: 0x140385000
- Size: 0x7c00 (31744) bytes
- Characteristics: 0x68000020 (code+read+execute)
- Raw file offset: 0x332c00

## First 100 instructions

```asm
0x140385000  25a8415948          and eax, 0x485941a8
0x140385005  8b0dc5f6faff        mov ecx, dword ptr [rip - 0x5093b]
0x14038500b  4989c9              mov r9, rcx
0x14038500e  4d21f9              and r9, r15
0x140385011  48c1e930            shr rcx, 0x30
0x140385015  488b15bcf6faff      mov rdx, qword ptr [rip - 0x50944]
0x14038501c  48894c2418          mov qword ptr [rsp + 0x18], rcx
0x140385021  488d0d47afdcff      lea rcx, [rip - 0x2350b9]
0x140385028  48874c2418          xchg qword ptr [rsp + 0x18], rcx
0x14038502d  4989f8              mov r8, rdi
0x140385030  ff542418            call qword ptr [rsp + 0x18]
0x140385034  480fafc5            imul rax, rbp
0x140385038  b902000000          mov ecx, 2
0x14038503d  4c31e8              xor rax, r13
0x140385040  48894c2408          mov qword ptr [rsp + 8], rcx
0x140385045  4889c1              mov rcx, rax
0x140385048  48874c2408          xchg qword ptr [rsp + 8], rcx
0x14038504d  ff542408            call qword ptr [rsp + 8]
0x140385051  4151                push r9
0x140385053  49b972dbf2f4ffffffff  movabs r9, 0xfffffffff4f2db72
0x14038505d  49bef32df3f4ffffffff  movabs r14, 0xfffffffff4f32df3
0x140385067  ffcb                dec ebx
0x140385069  4d0f44ce            cmove r9, r14
0x14038506d  e9af1a0000          jmp 0x140386b21
0x140385072  3036                xor byte ptr [rsi], dh
0x140385074  4155                push r13
0x140385076  4c8d2d1b3d9206      lea r13, [rip + 0x6923d1b]
0x14038507d  4f8d242c            lea r12, [r12 + r13]
0x140385081  415d                pop r13
0x140385083  41ffe4              jmp r12
0x140385086  4159                pop r9
0x140385088  49becfccf2f4ffffffff  movabs r14, 0xfffffffff4f2cccf
0x140385092  41803c2400          cmp byte ptr [r12], 0
0x140385097  4151                push r9
0x140385099  49b91ebaf2f4ffffffff  movabs r9, 0xfffffffff4f2ba1e
0x1403850a3  4d0f45ce            cmovne r9, r14
0x1403850a7  e9751a0000          jmp 0x140386b21
0x1403850ac  d7                  xlatb 
0x1403850ad  50                  push rax
0x1403850ae  4159                pop r9
0x1403850b0  498b442408          mov rax, qword ptr [r12 + 8]
0x1403850b5  c6400248            mov byte ptr [rax + 2], 0x48
0x1403850b9  f0830c2400          lock or dword ptr [rsp], 0
0x1403850be  4151                push r9
0x1403850c0  49b97da7cbf4ffffffff  movabs r9, 0xfffffffff4cba77d
0x1403850ca  e9521a0000          jmp 0x140386b21
0x1403850cf  e403                in al, 3
0x1403850d1  4159                pop r9
0x1403850d3  41803c2400          cmp byte ptr [r12], 0
0x1403850d8  4151                push r9
0x1403850da  49be879bc5f4ffffffff  movabs r14, 0xfffffffff4c59b87
0x1403850e4  49b94cbcf2f4ffffffff  movabs r9, 0xfffffffff4f2bc4c
0x1403850ee  4d0f45ce            cmovne r9, r14
0x1403850f2  e92a1a0000          jmp 0x140386b21
0x1403850f7  5b                  pop rbx
0x1403850f8  53                  push rbx
0x1403850f9  48bbdcac3bffffffffff  movabs rbx, 0xffffffffff3bacdc
0x140385103  48c7c6ffffffff      mov rsi, 0xffffffffffffffff
0x14038510a  e9b24c0000          jmp 0x140389dc1
0x14038510f  df5d55              fistp word ptr [rbp + 0x55]
0x140385112  48bda39a92f6ffffffff  movabs rbp, 0xfffffffff6929aa3
0x14038511c  49bc9a8d92f6ffffffff  movabs r12, 0xfffffffff6928d9a
0x140385126  39d8                cmp eax, ebx
0x140385128  490f4fec            cmovg rbp, r12
0x14038512c  e9c0c7e9ff          jmp 0x1402218f1
0x140385131  415b                pop r11
0x140385133  48f7c407000000      test rsp, 7
0x14038513a  480f45e2            cmovne rsp, rdx
0x14038513e  4157                push r15
0x140385140  4156                push r14
0x140385142  4989d6              mov r14, rdx
0x140385145  4155                push r13
0x140385147  4154                push r12
0x140385149  56                  push rsi
0x14038514a  49bcc3f16a463adc1a38  movabs r12, 0x381adc3a466af1c3
0x140385154  4989cf              mov r15, rcx
0x140385157  49bd553f3d56c379079a  movabs r13, 0x9a0779c3563d3f55
0x140385161  57                  push rdi
0x140385162  55                  push rbp
0x140385163  53                  push rbx
0x140385164  48bbd3f2ec6bb8a72809  movabs rbx, 0x928a7b86becf2d3
0x14038516e  4881ec58010000      sub rsp, 0x158
0x140385175  488d842450010000    lea rax, [rsp + 0x150]
0x14038517d  4c89c5              mov rbp, r8
0x140385180  48bfffffffffffff0000  movabs rdi, 0xffffffffffff
0x14038518a  4c898c24c8000000    mov qword ptr [rsp + 0xc8], r9
0x140385192  48c700d6a1ac0e      mov qword ptr [rax], 0xeaca1d6
0x140385199  488905782bffff      mov qword ptr [rip - 0xd488], rax
0x1403851a0  488b0d718ffaff      mov rcx, qword ptr [rip - 0x5708f]
0x1403851a7  4989c9              mov r9, rcx
0x1403851aa  488b156f8ffaff      mov rdx, qword ptr [rip - 0x57091]
0x1403851b1  4921f9              and r9, rdi
0x1403851b4  48c1e930            shr rcx, 0x30
0x1403851b8  48896c2408          mov qword ptr [rsp + 8], rbp
0x1403851bd  488d2dabaddcff      lea rbp, [rip - 0x235255]
0x1403851c4  48876c2408          xchg qword ptr [rsp + 8], rbp
0x1403851c9  49b8d010705c51f60e6e  movabs r8, 0x6e0ef6515c7010d0
0x1403851d3  ff542408            call qword ptr [rsp + 8]
0x1403851d7  48b9a9544cb06136e6ed  movabs rcx, 0xede63661b04c54a9
0x1403851e1  480fafc8            imul rcx, rax
```
