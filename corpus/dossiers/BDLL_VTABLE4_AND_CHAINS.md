# bdll Vtable Entry #4 + VMP Chain Targets

## vtable ord3 entry #4 (non-MACHFRAME)

- VA: `0x18022de00`
- File offset: `0x22d200`
- Host section: `.text`

```asm
0x18022de00  4883ec38                  sub      rsp, 0x38
0x18022de04  48894c2420                mov      qword ptr [rsp + 0x20], rcx
0x18022de09  4889542428                mov      qword ptr [rsp + 0x28], rdx
0x18022de0e  4c89442430                mov      qword ptr [rsp + 0x30], r8
0x18022de13  e809b2ffff                call     0x180229021
0x18022de18  488b4c2420                mov      rcx, qword ptr [rsp + 0x20]
0x18022de1d  488b542428                mov      rdx, qword ptr [rsp + 0x28]
0x18022de22  4c8b442430                mov      r8, qword ptr [rsp + 0x30]
0x18022de27  4883c438                  add      rsp, 0x38
0x18022de2b  ffe0                      jmp      rax
0x18022de2d  0f1f00                    nop      dword ptr [rax]
0x18022de30  4881ecb8000000            sub      rsp, 0xb8
0x18022de37  48890424                  mov      qword ptr [rsp], rax
0x18022de3b  48894c2408                mov      qword ptr [rsp + 8], rcx
0x18022de40  4889542410                mov      qword ptr [rsp + 0x10], rdx
0x18022de45  48896c2418                mov      qword ptr [rsp + 0x18], rbp
0x18022de4a  4c89442420                mov      qword ptr [rsp + 0x20], r8
0x18022de4f  4c894c2428                mov      qword ptr [rsp + 0x28], r9
0x18022de54  4c89542430                mov      qword ptr [rsp + 0x30], r10
0x18022de59  4c895c2438                mov      qword ptr [rsp + 0x38], r11
0x18022de5e  4889742440                mov      qword ptr [rsp + 0x40], rsi
0x18022de63  48897c2448                mov      qword ptr [rsp + 0x48], rdi
0x18022de68  48895c2450                mov      qword ptr [rsp + 0x50], rbx
0x18022de6d  0f11442458                movups   xmmword ptr [rsp + 0x58], xmm0
0x18022de72  0f114c2468                movups   xmmword ptr [rsp + 0x68], xmm1
0x18022de77  0f11542478                movups   xmmword ptr [rsp + 0x78], xmm2
0x18022de7c  0f119c2488000000          movups   xmmword ptr [rsp + 0x88], xmm3
0x18022de84  0f11a42498000000          movups   xmmword ptr [rsp + 0x98], xmm4
0x18022de8c  0f11ac24a8000000          movups   xmmword ptr [rsp + 0xa8], xmm5
0x18022de94  488bcc                    mov      rcx, rsp
0x18022de97  488bec                    mov      rbp, rsp
0x18022de9a  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x18022de9e  4883ec20                  sub      rsp, 0x20
0x18022dea2  e8a9b1ffff                call     0x180229050
0x18022dea7  488be5                    mov      rsp, rbp
0x18022deaa  488b4c2408                mov      rcx, qword ptr [rsp + 8]
0x18022deaf  488b542410                mov      rdx, qword ptr [rsp + 0x10]
0x18022deb4  488b6c2418                mov      rbp, qword ptr [rsp + 0x18]
0x18022deb9  4c8b442420                mov      r8, qword ptr [rsp + 0x20]
0x18022debe  4c8b4c2428                mov      r9, qword ptr [rsp + 0x28]
```

## VMP chain target from dispatcher #1 (DR0 path dest)

- VA: `0x1803d5cb4`
- File offset: `0x35bcb4`
- Host section: `(unnamed)`

```asm
0x1803d5cb4  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x1803d5cbc  e875a4fbff                call     0x180390136
0x1803d5cc1  48b88b0131e88a33b560      movabs   rax, 0x60b5338ae831018b
0x1803d5ccb  49890424                  mov      qword ptr [r12], rax
0x1803d5ccf  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x1803d5cd3  4883ec08                  sub      rsp, 8
0x1803d5cd7  e9b4a0ad00                jmp      0x180eafd90
0x1803d5cdc  e9394fe5ff                jmp      0x18022ac1a
0x1803d5ce1  e9e8a0ad00                jmp      0x180eafdce
0x1803d5ce6  4c89e4                    mov      rsp, r12
0x1803d5ce9  e84ba3fbff                call     0x180390039
0x1803d5cee  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x1803d5cf6  e8ecb5dcff                call     0x1801a12e7
0x1803d5cfb  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x1803d5d03  e82ea4fbff                call     0x180390136
0x1803d5d08  48b8abd9b0b9f170891a      movabs   rax, 0x1a8970f1b9b0d9ab
0x1803d5d12  49890424                  mov      qword ptr [r12], rax
0x1803d5d16  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x1803d5d1a  4883ec08                  sub      rsp, 8
0x1803d5d1e  e9eb75e300                jmp      0x18120d30e
0x1803d5d23  e9e4a0ad00                jmp      0x180eafe0c
0x1803d5d28  4c89e4                    mov      rsp, r12
0x1803d5d2b  e809a3fbff                call     0x180390039
0x1803d5d30  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x1803d5d38  e8c749c6ff                call     0x18003a704
0x1803d5d3d  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x1803d5d45  e8eca3fbff                call     0x180390136
0x1803d5d4a  48b81670c42f357f3be9      movabs   rax, 0xe93b7f352fc47016
0x1803d5d54  49890424                  mov      qword ptr [r12], rax
0x1803d5d58  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x1803d5d5c  4883ec08                  sub      rsp, 8
0x1803d5d60  e92f419d00                jmp      0x180da9e94
0x1803d5d65  4c89e4                    mov      rsp, r12
0x1803d5d68  e8cca2fbff                call     0x180390039
0x1803d5d6d  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x1803d5d75  ffd0                      call     rax
0x1803d5d77  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x1803d5d7f  e8b2a3fbff                call     0x180390136
0x1803d5d84  48b8df9a574510bd8933      movabs   rax, 0x3389bd1045579adf
0x1803d5d8e  49890424                  mov      qword ptr [r12], rax
```

## VMP chain target from dispatcher #2 (CR access path dest)

- VA: `0x18039e0d2`
- File offset: `0x3240d2`
- Host section: `(unnamed)`

```asm
0x18039e0d2  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x18039e0da  e85720ffff                call     0x180390136
0x18039e0df  48b82e88c67fd4429083      movabs   rax, 0x839042d47fc6882e
0x18039e0e9  49890424                  mov      qword ptr [r12], rax
0x18039e0ed  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x18039e0f1  4883ec08                  sub      rsp, 8
0x18039e0f5  e97a3edaff                jmp      0x180141f74
0x18039e0fa  e9b33edaff                jmp      0x180141fb2
0x18039e0ff  e9ec3edaff                jmp      0x180141ff0
0x18039e104  e9253fdaff                jmp      0x18014202e
0x18039e109  e9b2232600                jmp      0x1806004c0
0x18039e10e  498bac24a0010000          mov      rbp, qword ptr [r12 + 0x1a0]
0x18039e116  498b842470010000          mov      rax, qword ptr [r12 + 0x170]
0x18039e11e  498b9c24f0000000          mov      rbx, qword ptr [r12 + 0xf0]
0x18039e126  498b4c2478                mov      rcx, qword ptr [r12 + 0x78]
0x18039e12b  498b942480000000          mov      rdx, qword ptr [r12 + 0x80]
0x18039e133  498bb42498010000          mov      rsi, qword ptr [r12 + 0x198]
0x18039e13b  f0480fc70e                lock cmpxchg16b xmmword ptr [rsi]
0x18039e140  4989842498010000          mov      qword ptr [r12 + 0x198], rax
0x18039e148  49899424a0010000          mov      qword ptr [r12 + 0x1a0], rdx
0x18039e150  9c                        pushfq   
0x18039e151  5f                        pop      rdi
0x18039e152  4989bc24a8010000          mov      qword ptr [r12 + 0x1a8], rdi
0x18039e15a  ffe5                      jmp      rbp
0x18039e15c  e91d3fdaff                jmp      0x18014207e
0x18039e161  e90b54daff                jmp      0x180143571
0x18039e166  e94454daff                jmp      0x1801435af
0x18039e16b  4c89e4                    mov      rsp, r12
0x18039e16e  e89222ffff                call     0x180390405
0x18039e173  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x18039e17b  c3                        ret      
0x18039e17c  e99b2f2600                jmp      0x18060111c
0x18039e181  e96754daff                jmp      0x1801435ed
0x18039e186  e9a054daff                jmp      0x18014362b
0x18039e18b  e9d954daff                jmp      0x180143669
0x18039e190  4c89e4                    mov      rsp, r12
0x18039e193  e8a11effff                call     0x180390039
0x18039e198  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x18039e1a0  e8eb73d8ff                call     0x180125590
0x18039e1a5  488da42440feffff          lea      rsp, [rsp - 0x1c0]
```

## VMP chain target from dispatcher #3 (RAX stash path dest)

- VA: `0x1803a0690`
- File offset: `0x326690`
- Host section: `(unnamed)`

```asm
0x1803a0690  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x1803a0698  e899fafeff                call     0x180390136
0x1803a069d  48b8048f60e7840f83ea      movabs   rax, 0xea830f84e7608f04
0x1803a06a7  49890424                  mov      qword ptr [r12], rax
0x1803a06ab  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x1803a06af  4883ec08                  sub      rsp, 8
0x1803a06b3  e9a706ddff                jmp      0x180170d5f
0x1803a06b8  4c89e4                    mov      rsp, r12
0x1803a06bb  e879f9feff                call     0x180390039
0x1803a06c0  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x1803a06c8  e8a71fe0ff                call     0x1801a2674
0x1803a06cd  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x1803a06d5  e85cfafeff                call     0x180390136
0x1803a06da  48b8962bc965f7c53f34      movabs   rax, 0x343fc5f765c92b96
0x1803a06e4  49890424                  mov      qword ptr [r12], rax
0x1803a06e8  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x1803a06ec  4883ec08                  sub      rsp, 8
0x1803a06f0  e963558000                jmp      0x180ba5c58
0x1803a06f5  4c89e4                    mov      rsp, r12
0x1803a06f8  e83cf9feff                call     0x180390039
0x1803a06fd  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x1803a0705  e88653deff                call     0x180185a90
0x1803a070a  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x1803a0712  e81ffafeff                call     0x180390136
0x1803a0717  48b85308da05da6df663      movabs   rax, 0x63f66dda05da0853
0x1803a0721  49890424                  mov      qword ptr [r12], rax
0x1803a0725  4883e4f0                  and      rsp, 0xfffffffffffffff0
0x1803a0729  4883ec08                  sub      rsp, 8
0x1803a072d  e9a32d1001                jmp      0x1814a34d5
0x1803a0732  e96606ddff                jmp      0x180170d9d
0x1803a0737  e9dd8c2900                jmp      0x180639419
0x1803a073c  e9c5a42900                jmp      0x18063ac06
0x1803a0741  4c89e4                    mov      rsp, r12
0x1803a0744  e8f0f8feff                call     0x180390039
0x1803a0749  488da424c0010000          lea      rsp, [rsp + 0x1c0]
0x1803a0751  e8d9a4dfff                call     0x18019ac2f
0x1803a0756  488da42440feffff          lea      rsp, [rsp - 0x1c0]
0x1803a075e  e8d3f9feff                call     0x180390136
0x1803a0763  48b8cf9ffdf14d8e6396      movabs   rax, 0x96638e4df1fd9fcf
0x1803a076d  49890424                  mov      qword ptr [r12], rax
```

