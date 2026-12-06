# EAC Driver — FLT Pre-Operation Dispatcher Deep Carve

**Stage 59.**  Dispatcher targeted by `FLT_OPERATION_REGISTRATION` for
both `IRP_MJ_CREATE` (0x00) and `IRP_MJ_SET_INFORMATION` (0x06).
Entry: jmp-stub at `0x14024809a` → `0x1403f55b7` (VMP exec blob,
0x14038d000+).  VMENTER selector key per Stage 55:
`0x3d3d0f6b58975be`.

## 1. Jmp-stub resolution

```
0x14024809a:  e9 18 d5 1a 00            jmp 0x1403f55b7
```

Resolved jmp target: `0x1403f55b7` — MATCHES Stage-55 claim.

## 2. Dispatcher disassembly (0x1403f55b7, up to 0x800 bytes)

**Total instructions decoded:** 382

```
0x1403f55b7:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f55bf:  e8 9f 7a f9 ff            call 0x14038d063
0x1403f55c4:  48 b8 c5 c9 bb ca 68 cc 4a 37  movabs rax, 0x374acc68cabbc9c5
0x1403f55ce:  49 89 04 24               mov qword ptr [r12], rax
0x1403f55d2:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f55d6:  48 83 ec 08               sub rsp, 8
0x1403f55da:  e9 ce ce e7 00            jmp 0x1412724ad
0x1403f55df:  e9 0a cf e7 00            jmp 0x1412724ee
0x1403f55e4:  e9 85 cf e7 00            jmp 0x14127256e
0x1403f55e9:  4c 89 e4                  mov rsp, r12
0x1403f55ec:  e8 9d 7b f9 ff            call 0x14038d18e
0x1403f55f1:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f55f9:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f55fd:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5605:  e8 59 7a f9 ff            call 0x14038d063
0x1403f560a:  48 b8 e0 6f 14 68 1f 99 91 e8  movabs rax, 0xe891991f68146fe0
0x1403f5614:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5618:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f561c:  48 83 ec 08               sub rsp, 8
0x1403f5620:  e9 22 98 c1 ff            jmp 0x14000ee47
0x1403f5625:  4c 89 e4                  mov rsp, r12
0x1403f5628:  e8 61 7b f9 ff            call 0x14038d18e
0x1403f562d:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5635:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5639:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5641:  e8 1d 7a f9 ff            call 0x14038d063
0x1403f5646:  48 b8 10 17 33 e6 84 74 94 e4  movabs rax, 0xe4947484e6331710
0x1403f5650:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5654:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5658:  48 83 ec 08               sub rsp, 8
0x1403f565c:  e9 aa bc bc 00            jmp 0x140fc130b
0x1403f5661:  4c 89 e4                  mov rsp, r12
0x1403f5664:  e8 25 7b f9 ff            call 0x14038d18e
0x1403f5669:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5671:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5675:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f567d:  e8 e1 79 f9 ff            call 0x14038d063
0x1403f5682:  48 b8 05 26 c4 03 2a fb c1 c1  movabs rax, 0xc1c1fb2a03c42605
0x1403f568c:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5690:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5694:  48 83 ec 08               sub rsp, 8
0x1403f5698:  e9 1e 5e d2 ff            jmp 0x14011b4bb
0x1403f569d:  e9 1f cf e7 00            jmp 0x1412725c1
0x1403f56a2:  4c 89 e4                  mov rsp, r12
0x1403f56a5:  e8 e4 7a f9 ff            call 0x14038d18e
0x1403f56aa:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f56b2:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f56b6:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f56be:  e8 a0 79 f9 ff            call 0x14038d063
0x1403f56c3:  48 b8 1c 38 d6 17 22 cb 3e 27  movabs rax, 0x273ecb2217d6381c
0x1403f56cd:  49 89 04 24               mov qword ptr [r12], rax
0x1403f56d1:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f56d5:  48 83 ec 08               sub rsp, 8
0x1403f56d9:  e9 3d ef cd ff            jmp 0x1400d461b
0x1403f56de:  e9 1f cf e7 00            jmp 0x141272602
0x1403f56e3:  49 8b ac 24 98 01 00 00   mov rbp, qword ptr [r12 + 0x198]
0x1403f56eb:  0f 21 38                  mov rax, dr7
0x1403f56ee:  49 89 84 24 98 01 00 00   mov qword ptr [r12 + 0x198], rax
0x1403f56f6:  ff e5                     jmp rbp
0x1403f56f8:  e9 cb db e7 00            jmp 0x1412732c8
0x1403f56fd:  e9 9a 1c e5 ff            jmp 0x14024739c
0x1403f5702:  e9 0a dc e7 00            jmp 0x141273311
0x1403f5707:  e9 ce dc e7 00            jmp 0x1412733da
0x1403f570c:  e9 1c dd e7 00            jmp 0x14127342d
0x1403f5711:  e9 58 dd e7 00            jmp 0x14127346e
0x1403f5716:  e9 cd dd e7 00            jmp 0x1412734e8
0x1403f571b:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5723:  e8 88 7b f9 ff            call 0x14038d2b0
0x1403f5728:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f572c:  48 83 ec 08               sub rsp, 8
0x1403f5730:  e9 93 1c e5 ff            jmp 0x1402473c8
0x1403f5735:  4c 89 e4                  mov rsp, r12
0x1403f5738:  e8 51 7a f9 ff            call 0x14038d18e
0x1403f573d:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5745:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5749:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5751:  e8 0d 79 f9 ff            call 0x14038d063
0x1403f5756:  48 b8 ce bd 9e 06 bb 55 29 2a  movabs rax, 0x2a2955bb069ebdce
0x1403f5760:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5764:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5768:  48 83 ec 08               sub rsp, 8
0x1403f576c:  e9 12 32 e7 01            jmp 0x142268983
0x1403f5771:  e9 b3 dd e7 00            jmp 0x141273529
0x1403f5776:  e9 f8 dd e7 00            jmp 0x141273573
0x1403f577b:  e9 c4 f3 e7 00            jmp 0x141274b44
0x1403f5780:  49 8b ac 24 98 01 00 00   mov rbp, qword ptr [r12 + 0x198]
0x1403f5788:  49 8b 84 24 f0 00 00 00   mov rax, qword ptr [r12 + 0xf0]
0x1403f5790:  0f 23 38                  mov dr7, rax
0x1403f5793:  ff e5                     jmp rbp
0x1403f5795:  e9 f9 f3 e7 00            jmp 0x141274b93
0x1403f579a:  4c 89 e4                  mov rsp, r12
0x1403f579d:  e8 36 7c f9 ff            call 0x14038d3d8
0x1403f57a2:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f57aa:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f57ae:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f57b6:  e8 f5 7a f9 ff            call 0x14038d2b0
0x1403f57bb:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f57bf:  48 83 ec 08               sub rsp, 8
0x1403f57c3:  e9 f8 2b 69 02            jmp 0x142a883c0
0x1403f57c8:  4c 89 e4                  mov rsp, r12
0x1403f57cb:  e8 08 7c f9 ff            call 0x14038d3d8
0x1403f57d0:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f57d8:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f57dc:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f57e4:  e8 c7 7a f9 ff            call 0x14038d2b0
0x1403f57e9:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f57ed:  48 83 ec 08               sub rsp, 8
0x1403f57f1:  e9 e5 2f c9 ff            jmp 0x1400887db
0x1403f57f6:  e9 e3 f3 e7 00            jmp 0x141274bde
0x1403f57fb:  e9 16 01 e8 00            jmp 0x141275916
0x1403f5800:  49 8b ac 24 90 01 00 00   mov rbp, qword ptr [r12 + 0x190]
0x1403f5808:  49 8b 84 24 18 01 00 00   mov rax, qword ptr [r12 + 0x118]
0x1403f5810:  8b 00                     mov eax, dword ptr [rax]
0x1403f5812:  41 89 84 24 90 01 00 00   mov dword ptr [r12 + 0x190], eax
0x1403f581a:  48 31 db                  xor rbx, rbx
0x1403f581d:  49 89 9c 24 9c 01 00 00   mov qword ptr [r12 + 0x19c], rbx
0x1403f5825:  49 89 84 24 94 01 00 00   mov qword ptr [r12 + 0x194], rax
0x1403f582d:  ff e5                     jmp rbp
0x1403f582f:  48 c7 c3 01 00 00 00      mov rbx, 1
0x1403f5836:  e9 e2 ff ff ff            jmp 0x1403f581d
0x1403f583b:  4c 89 e4                  mov rsp, r12
0x1403f583e:  e8 4b 79 f9 ff            call 0x14038d18e
0x1403f5843:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f584b:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f584f:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5857:  e8 07 78 f9 ff            call 0x14038d063
0x1403f585c:  48 b8 c7 a8 bb fb 1d 70 89 b3  movabs rax, 0xb389701dfbbba8c7
0x1403f5866:  49 89 04 24               mov qword ptr [r12], rax
0x1403f586a:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f586e:  48 83 ec 08               sub rsp, 8
0x1403f5872:  e9 cb ac d4 01            jmp 0x142140542
0x1403f5877:  e9 11 01 e8 00            jmp 0x14127598d
0x1403f587c:  4c 89 e4                  mov rsp, r12
0x1403f587f:  e8 0a 79 f9 ff            call 0x14038d18e
0x1403f5884:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f588c:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5890:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5898:  e8 c6 77 f9 ff            call 0x14038d063
0x1403f589d:  48 b8 b3 b7 2e 95 d8 04 7a 95  movabs rax, 0x957a04d8952eb7b3
0x1403f58a7:  49 89 04 24               mov qword ptr [r12], rax
0x1403f58ab:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f58af:  48 83 ec 08               sub rsp, 8
0x1403f58b3:  e9 53 ec 9d 01            jmp 0x141dd450b
0x1403f58b8:  49 8b ac 24 a8 01 00 00   mov rbp, qword ptr [r12 + 0x1a8]
0x1403f58c0:  49 8b 84 24 98 01 00 00   mov rax, qword ptr [r12 + 0x198]
0x1403f58c8:  49 8b 9c 24 a0 01 00 00   mov rbx, qword ptr [r12 + 0x1a0]
0x1403f58d0:  48 89 18                  mov qword ptr [rax], rbx
0x1403f58d3:  48 31 db                  xor rbx, rbx
0x1403f58d6:  49 89 9c 24 a0 01 00 00   mov qword ptr [r12 + 0x1a0], rbx
0x1403f58de:  49 89 84 24 98 01 00 00   mov qword ptr [r12 + 0x198], rax
0x1403f58e6:  ff e5                     jmp rbp
0x1403f58e8:  48 c7 c3 01 00 00 00      mov rbx, 1
0x1403f58ef:  e9 e2 ff ff ff            jmp 0x1403f58d6
0x1403f58f4:  e9 40 26 e8 00            jmp 0x141277f39
0x1403f58f9:  4c 89 e4                  mov rsp, r12
0x1403f58fc:  e8 d7 7a f9 ff            call 0x14038d3d8
0x1403f5901:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5909:  c3                        ret 
0x1403f590a:  4c 89 e4                  mov rsp, r12
0x1403f590d:  e8 c6 7a f9 ff            call 0x14038d3d8
0x1403f5912:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f591a:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f591e:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5926:  e8 85 79 f9 ff            call 0x14038d2b0
0x1403f592b:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f592f:  48 83 ec 08               sub rsp, 8
0x1403f5933:  e9 9e 17 07 02            jmp 0x1424670d6
0x1403f5938:  4c 89 e4                  mov rsp, r12
0x1403f593b:  e8 4e 78 f9 ff            call 0x14038d18e
0x1403f5940:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5948:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f594c:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5954:  e8 0a 77 f9 ff            call 0x14038d063
0x1403f5959:  48 b8 30 a4 69 50 d3 af f1 02  movabs rax, 0x2f1afd35069a430
0x1403f5963:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5967:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f596b:  48 83 ec 08               sub rsp, 8
0x1403f596f:  e9 42 ce 2d 02            jmp 0x1426d27b6
0x1403f5974:  e9 01 26 e8 00            jmp 0x141277f7a
0x1403f5979:  e9 6b 33 e8 00            jmp 0x141278ce9
0x1403f597e:  e9 f3 49 e8 00            jmp 0x14127a376
0x1403f5983:  4c 89 e4                  mov rsp, r12
0x1403f5986:  e8 03 78 f9 ff            call 0x14038d18e
0x1403f598b:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5993:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5997:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f599f:  e8 bf 76 f9 ff            call 0x14038d063
0x1403f59a4:  48 b8 86 3b 9e 55 c3 7b 2f f9  movabs rax, 0xf92f7bc3559e3b86
0x1403f59ae:  49 89 04 24               mov qword ptr [r12], rax
0x1403f59b2:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f59b6:  48 83 ec 08               sub rsp, 8
0x1403f59ba:  e9 e5 20 a0 01            jmp 0x141df7aa4
0x1403f59bf:  e9 f3 49 e8 00            jmp 0x14127a3b7
0x1403f59c4:  e9 2f 4a e8 00            jmp 0x14127a3f8
0x1403f59c9:  e9 88 6a e8 00            jmp 0x14127c456
0x1403f59ce:  e9 9b 79 e8 00            jmp 0x14127d36e
0x1403f59d3:  e9 5e 8c e8 00            jmp 0x14127e636
0x1403f59d8:  e9 d0 8c e8 00            jmp 0x14127e6ad
0x1403f59dd:  e9 0c 8d e8 00            jmp 0x14127e6ee
0x1403f59e2:  e9 48 8d e8 00            jmp 0x14127e72f
0x1403f59e7:  e9 84 8d e8 00            jmp 0x14127e770
0x1403f59ec:  e9 bb 9c e8 00            jmp 0x14127f6ac
0x1403f59f1:  49 8b ac 24 90 01 00 00   mov rbp, qword ptr [r12 + 0x190]
0x1403f59f9:  49 8b 04 24               mov rax, qword ptr [r12]
0x1403f59fd:  48 8b 00                  mov rax, qword ptr [rax]
0x1403f5a00:  49 89 84 24 90 01 00 00   mov qword ptr [r12 + 0x190], rax
0x1403f5a08:  48 31 db                  xor rbx, rbx
0x1403f5a0b:  49 89 9c 24 a0 01 00 00   mov qword ptr [r12 + 0x1a0], rbx
0x1403f5a13:  49 89 84 24 98 01 00 00   mov qword ptr [r12 + 0x198], rax
0x1403f5a1b:  ff e5                     jmp rbp
0x1403f5a1d:  48 c7 c3 01 00 00 00      mov rbx, 1
0x1403f5a24:  e9 e2 ff ff ff            jmp 0x1403f5a0b
0x1403f5a29:  e9 f5 9c e8 00            jmp 0x14127f723
0x1403f5a2e:  e9 4f af e8 00            jmp 0x141280982
0x1403f5a33:  4c 89 e4                  mov rsp, r12
0x1403f5a36:  e8 9d 79 f9 ff            call 0x14038d3d8
0x1403f5a3b:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5a43:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5a47:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5a4f:  e8 5c 78 f9 ff            call 0x14038d2b0
0x1403f5a54:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5a58:  48 83 ec 08               sub rsp, 8
0x1403f5a5c:  e9 2b d1 de ff            jmp 0x1401e2b8c
0x1403f5a61:  e9 5d af e8 00            jmp 0x1412809c3
0x1403f5a66:  e9 b8 d2 e8 00            jmp 0x141282d23
0x1403f5a6b:  4c 89 e4                  mov rsp, r12
0x1403f5a6e:  e8 65 79 f9 ff            call 0x14038d3d8
0x1403f5a73:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5a7b:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5a7f:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5a87:  e8 24 78 f9 ff            call 0x14038d2b0
0x1403f5a8c:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5a90:  48 83 ec 08               sub rsp, 8
0x1403f5a94:  e9 c5 d2 88 01            jmp 0x141c82d5e
0x1403f5a99:  4c 89 e4                  mov rsp, r12
0x1403f5a9c:  e8 ed 76 f9 ff            call 0x14038d18e
0x1403f5aa1:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5aa9:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5aad:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5ab5:  e8 a9 75 f9 ff            call 0x14038d063
0x1403f5aba:  48 b8 aa 67 e8 64 75 8f 66 0e  movabs rax, 0xe668f7564e867aa
0x1403f5ac4:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5ac8:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5acc:  48 83 ec 08               sub rsp, 8
0x1403f5ad0:  e9 57 40 e0 00            jmp 0x1411f9b2c
0x1403f5ad5:  e9 8a d2 e8 00            jmp 0x141282d64
0x1403f5ada:  e9 0b d3 e8 00            jmp 0x141282dea
0x1403f5adf:  4c 89 e4                  mov rsp, r12
0x1403f5ae2:  e8 f1 78 f9 ff            call 0x14038d3d8
0x1403f5ae7:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5aef:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5af3:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5afb:  e8 b0 77 f9 ff            call 0x14038d2b0
0x1403f5b00:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5b04:  48 83 ec 08               sub rsp, 8
0x1403f5b08:  e9 14 d9 d9 ff            jmp 0x140193421
0x1403f5b0d:  e9 2c d3 e8 00            jmp 0x141282e3e
0x1403f5b12:  e9 68 d3 e8 00            jmp 0x141282e7f
0x1403f5b17:  e9 a4 d3 e8 00            jmp 0x141282ec0
0x1403f5b1c:  e9 53 d4 e8 00            jmp 0x141282f74
0x1403f5b21:  4c 89 e4                  mov rsp, r12
0x1403f5b24:  e8 65 76 f9 ff            call 0x14038d18e
0x1403f5b29:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5b31:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5b35:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5b3d:  e8 21 75 f9 ff            call 0x14038d063
0x1403f5b42:  48 b8 1d 44 90 c5 78 fa 8c 0b  movabs rax, 0xb8cfa78c590441d
0x1403f5b4c:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5b50:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5b54:  48 83 ec 08               sub rsp, 8
0x1403f5b58:  e9 c2 6e de ff            jmp 0x1401dca1f
0x1403f5b5d:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5b65:  e8 f9 74 f9 ff            call 0x14038d063
0x1403f5b6a:  48 b8 ba 76 77 7c cc 9e be 3f  movabs rax, 0x3fbe9ecc7c7776ba
0x1403f5b74:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5b78:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5b7c:  48 83 ec 08               sub rsp, 8
0x1403f5b80:  e9 5f d4 e8 00            jmp 0x141282fe4
0x1403f5b85:  e9 ad d4 e8 00            jmp 0x141283037
0x1403f5b8a:  e9 e9 d4 e8 00            jmp 0x141283078
0x1403f5b8f:  e9 25 d5 e8 00            jmp 0x1412830b9
0x1403f5b94:  4c 89 e4                  mov rsp, r12
0x1403f5b97:  e8 f2 75 f9 ff            call 0x14038d18e
0x1403f5b9c:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5ba4:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5ba8:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5bb0:  e8 ae 74 f9 ff            call 0x14038d063
0x1403f5bb5:  48 b8 f6 b0 7e 4f 29 2d cc 8a  movabs rax, 0x8acc2d294f7eb0f6
0x1403f5bbf:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5bc3:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5bc7:  48 83 ec 08               sub rsp, 8
0x1403f5bcb:  e9 19 88 dc ff            jmp 0x1401be3e9
0x1403f5bd0:  4c 89 e4                  mov rsp, r12
0x1403f5bd3:  e8 00 78 f9 ff            call 0x14038d3d8
0x1403f5bd8:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5be0:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5be4:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5bec:  e8 bf 76 f9 ff            call 0x14038d2b0
0x1403f5bf1:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5bf5:  48 83 ec 08               sub rsp, 8
0x1403f5bf9:  e9 22 25 d6 00            jmp 0x141158120
0x1403f5bfe:  e9 f2 e3 e8 00            jmp 0x141283ff5
0x1403f5c03:  4c 89 e4                  mov rsp, r12
0x1403f5c06:  e8 83 75 f9 ff            call 0x14038d18e
0x1403f5c0b:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5c13:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5c17:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5c1f:  e8 3f 74 f9 ff            call 0x14038d063
0x1403f5c24:  48 b8 26 95 0c 88 52 59 f9 08  movabs rax, 0x8f95952880c9526
0x1403f5c2e:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5c32:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5c36:  48 83 ec 08               sub rsp, 8
0x1403f5c3a:  e9 46 f6 d3 01            jmp 0x142135285
0x1403f5c3f:  e9 30 e4 e8 00            jmp 0x141284074
0x1403f5c44:  4c 89 e4                  mov rsp, r12
0x1403f5c47:  e8 42 75 f9 ff            call 0x14038d18e
0x1403f5c4c:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5c54:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5c58:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5c60:  e8 fe 73 f9 ff            call 0x14038d063
0x1403f5c65:  48 b8 21 13 a7 cf 54 07 2b 20  movabs rax, 0x202b0754cfa71321
0x1403f5c6f:  49 89 04 24               mov qword ptr [r12], rax
0x1403f5c73:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5c77:  48 83 ec 08               sub rsp, 8
0x1403f5c7b:  e9 ff 50 35 01            jmp 0x14174ad7f
0x1403f5c80:  49 8b ac 24 98 01 00 00   mov rbp, qword ptr [r12 + 0x198]
0x1403f5c88:  49 8b 84 24 90 01 00 00   mov rax, qword ptr [r12 + 0x190]
0x1403f5c90:  48 8b 00                  mov rax, qword ptr [rax]
0x1403f5c93:  49 89 84 24 90 01 00 00   mov qword ptr [r12 + 0x190], rax
0x1403f5c9b:  48 31 db                  xor rbx, rbx
0x1403f5c9e:  49 89 9c 24 a0 01 00 00   mov qword ptr [r12 + 0x1a0], rbx
0x1403f5ca6:  49 89 84 24 98 01 00 00   mov qword ptr [r12 + 0x198], rax
0x1403f5cae:  ff e5                     jmp rbp
0x1403f5cb0:  48 c7 c3 01 00 00 00      mov rbx, 1
0x1403f5cb7:  e9 e2 ff ff ff            jmp 0x1403f5c9e
0x1403f5cbc:  e9 97 17 e5 ff            jmp 0x140247458
0x1403f5cc1:  49 8b ac 24 98 01 00 00   mov rbp, qword ptr [r12 + 0x198]
0x1403f5cc9:  49 8b 84 24 90 01 00 00   mov rax, qword ptr [r12 + 0x190]
0x1403f5cd1:  8a 00                     mov al, byte ptr [rax]
0x1403f5cd3:  41 88 84 24 90 01 00 00   mov byte ptr [r12 + 0x190], al
0x1403f5cdb:  48 31 db                  xor rbx, rbx
0x1403f5cde:  49 89 9c 24 99 01 00 00   mov qword ptr [r12 + 0x199], rbx
0x1403f5ce6:  49 89 84 24 91 01 00 00   mov qword ptr [r12 + 0x191], rax
0x1403f5cee:  ff e5                     jmp rbp
0x1403f5cf0:  48 c7 c3 01 00 00 00      mov rbx, 1
0x1403f5cf7:  e9 e2 ff ff ff            jmp 0x1403f5cde
0x1403f5cfc:  49 8b ac 24 98 01 00 00   mov rbp, qword ptr [r12 + 0x198]
0x1403f5d04:  49 8b 84 24 90 01 00 00   mov rax, qword ptr [r12 + 0x190]
0x1403f5d0c:  48 8b 00                  mov rax, qword ptr [rax]
0x1403f5d0f:  49 89 84 24 90 01 00 00   mov qword ptr [r12 + 0x190], rax
0x1403f5d17:  48 31 db                  xor rbx, rbx
0x1403f5d1a:  49 89 9c 24 a0 01 00 00   mov qword ptr [r12 + 0x1a0], rbx
0x1403f5d22:  49 89 84 24 98 01 00 00   mov qword ptr [r12 + 0x198], rax
0x1403f5d2a:  ff e5                     jmp rbp
0x1403f5d2c:  48 c7 c3 01 00 00 00      mov rbx, 1
0x1403f5d33:  e9 e2 ff ff ff            jmp 0x1403f5d1a
0x1403f5d38:  e9 76 e3 e8 00            jmp 0x1412840b3
0x1403f5d3d:  e9 bf e3 e8 00            jmp 0x141284101
0x1403f5d42:  4c 89 e4                  mov rsp, r12
0x1403f5d45:  e8 8e 76 f9 ff            call 0x14038d3d8
0x1403f5d4a:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5d52:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5d56:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5d5e:  e8 4d 75 f9 ff            call 0x14038d2b0
0x1403f5d63:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5d67:  48 83 ec 08               sub rsp, 8
0x1403f5d6b:  e9 ab 15 e4 ff            jmp 0x14023731b
0x1403f5d70:  4c 89 e4                  mov rsp, r12
0x1403f5d73:  e8 16 74 f9 ff            call 0x14038d18e
0x1403f5d78:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5d80:  c3                        ret 
0x1403f5d81:  4c 89 e4                  mov rsp, r12
0x1403f5d84:  e8 4f 76 f9 ff            call 0x14038d3d8
0x1403f5d89:  48 8d a4 24 c0 01 00 00   lea rsp, [rsp + 0x1c0]
0x1403f5d91:  ff 54 24 08               call qword ptr [rsp + 8]
0x1403f5d95:  48 8d a4 24 40 fe ff ff   lea rsp, [rsp - 0x1c0]
0x1403f5d9d:  e8 0e 75 f9 ff            call 0x14038d2b0
0x1403f5da2:  48 83 e4 f0               and rsp, 0xfffffffffffffff0
0x1403f5da6:  48 83 ec 08               sub rsp, 8
0x1403f5daa:  e9 fd 46 6b 01            jmp 0x141aaa4ac
0x1403f5daf:  e9 a0 e3 e8 00            jmp 0x141284154
0x1403f5db4:  4c 89 e4                  mov rsp, r12
```

## 3. MajorFunction / switch structure

No plain `cmp reg, imm8` majorfn-comparison sites were visible
in the first 0x800 bytes.  Either the dispatcher is VMP-wrapped
and performs the majorfn test inside a decrypted inner block,
or it uses an indirect table (`movzx reg, byte[rcx+0x10..+0x14]`
→ jmp table) that we need to chase through the devirt output.

Branches recorded in dispatcher head:
- Total branches: 83
- Conditional: 0
- Unconditional: 83

## 4. Field-access patterns

### Data (rcx) — byte loads
(none)

### Data (rcx) — qword loads
(none)

### FltObjects (rdx) — byte loads
(none)

### FltObjects (rdx) — qword loads
(none)

**Totals — Data (rcx) field touches:** 0  ·  **FltObjects (rdx) field touches:** 0

## 5. Return-code distribution

No `ret` sites within the first 0x800 bytes had a decodable
eax write — consistent with a VMP VMENTER whose returns are
expressed as writes to VM-register memory, not native `ret`.

## 6. String / memcmp evidence (file-path comparisons)

No native `cmps*` / `scas*` string-compare instructions appear
in the first 0x800 bytes.  File-name blacklisting (if any) is
either lifted into VMP bytecode or deferred to a sub-dispatcher.

## 7. Dispatcher structural classification

Evidence summary:
- Instructions decoded: 382
- Conditional branches: 0
- Unconditional branches: 83
- Call sites (direct): 51
- majorfn-shaped `cmp reg, imm≤0x20` sites: 0
- rcx-based field touches (Data): 0
- rdx-based field touches (FltObjects): 0
- `ret` sites: 2

The dispatcher head touches **neither** rcx nor rdx with native
`[reg+off]` loads — i.e. 0x1403f55b7 is a pure VMP VMENTER:
the first native instructions push the VM context, load the
bytecode pointer / key, and jump into the interpreter.  The
switch on `MajorFunction`, the FltObjects reads, and the
eventual FLT_PREOP_* return are **all** expressed as VMP
opcodes, which is why Stage 55's Stage-55-reported decrypted
key (0x3d3d0f6b58975be) was necessary to carve this chain.

Classification: **VMP-wrapped unified pre-op**; the per-IRP_MJ
logic lives inside the VM bytecode (see `DEVIRT_CHAIN_1403f55b7.md`
for the devirtualised form).
