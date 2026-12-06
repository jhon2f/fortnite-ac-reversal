# b.dll — new confirmed anchors from workflow #2, deep disasm

Each entry: first 150 instructions of a confirmed semantic cluster rep.

---

## `0x1800f4d14` — Localization .cfg loader (21,850B)

- Strings: `W:EasyAntiCheat\Localization\` `W:*.cfg` `W:No localization directory specified` `A:en_us` `W:.cfg` `A:en_us` `W:File not found '` `W:Expected '{' at position %i` 

```asm
0x1800f4d14  4157                push r15
0x1800f4d16  4156                push r14
0x1800f4d18  4155                push r13
0x1800f4d1a  4154                push r12
0x1800f4d1c  56                  push rsi
0x1800f4d1d  57                  push rdi
0x1800f4d1e  55                  push rbp
0x1800f4d1f  53                  push rbx
0x1800f4d20  4881ecc8050000      sub rsp, 0x5c8
0x1800f4d27  4c898c24a8000000    mov qword ptr [rsp + 0xa8], r9
0x1800f4d2f  4c89c7              mov rdi, r8
0x1800f4d32  4989d4              mov r12, rdx
0x1800f4d35  49c1e411            shl r12, 0x11
0x1800f4d39  4909cc              or r12, rcx
0x1800f4d3c  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1800f4d46  4c89e2              mov rdx, r12
0x1800f4d49  480fafd0            imul rdx, rax
0x1800f4d4d  4989d5              mov r13, rdx
0x1800f4d50  49c1ed20            shr r13, 0x20
0x1800f4d54  4889d1              mov rcx, rdx
0x1800f4d57  48c1e93c            shr rcx, 0x3c
0x1800f4d5b  49d3ed              shr r13, cl
0x1800f4d5e  4931d5              xor r13, rdx
0x1800f4d61  4c0fafe8            imul r13, rax
0x1800f4d65  4d31e5              xor r13, r12
0x1800f4d68  48b83775fd990501fc9c  movabs rax, 0x9cfc010599fd7537
0x1800f4d72  490fafc5            imul rax, r13
0x1800f4d76  48bbecdbfb5c81d5860d  movabs rbx, 0xd86d5815cfbdbec
0x1800f4d80  4831c3              xor rbx, rax
0x1800f4d83  49bfbcd6a79eeebd5151  movabs r15, 0x5151bdee9ea7d6bc
0x1800f4d8d  48bd6daede6b97869108  movabs rbp, 0x89186976bdeae6d
0x1800f4d97  488db424a8010000    lea rsi, [rsp + 0x1a8]
0x1800f4d9f  4889f1              mov rcx, rsi
0x1800f4da2  31d2                xor edx, edx
0x1800f4da4  4989d8              mov r8, rbx
0x1800f4da7  e824d81900          call 0x1802925d0
0x1800f4dac  48b81982ebb4a4c01028  movabs rax, 0x2810c0a4b4eb8219
0x1800f4db6  490fafc5            imul rax, r13
0x1800f4dba  48b9cb5d080057ca8d15  movabs rcx, 0x158dca5700085dcb
0x1800f4dc4  4831c1              xor rcx, rax
0x1800f4dc7  48894c2450          mov qword ptr [rsp + 0x50], rcx
0x1800f4dcc  48894e18            mov qword ptr [rsi + 0x18], rcx
0x1800f4dd0  4c8db42448020000    lea r14, [rsp + 0x248]
0x1800f4dd8  4c89f1              mov rcx, r14
0x1800f4ddb  31d2                xor edx, edx
0x1800f4ddd  4989d8              mov r8, rbx
0x1800f4de0  e8ebd71900          call 0x1802925d0
0x1800f4de5  48b8323c0482cd9cf9fc  movabs rax, 0xfcf99ccd82043c32
0x1800f4def  490fafc5            imul rax, r13
0x1800f4df3  48be975bca9c283ef49f  movabs rsi, 0x9ff43e289cca5b97
0x1800f4dfd  4831c6              xor rsi, rax
0x1800f4e00  4c89b424c0000000    mov qword ptr [rsp + 0xc0], r14
0x1800f4e08  49897618            mov qword ptr [r14 + 0x18], rsi
0x1800f4e0c  4c8db42428020000    lea r14, [rsp + 0x228]
0x1800f4e14  4c89f1              mov rcx, r14
0x1800f4e17  31d2                xor edx, edx
0x1800f4e19  4989d8              mov r8, rbx
0x1800f4e1c  e8afd71900          call 0x1802925d0
0x1800f4e21  49897618            mov qword ptr [r14 + 0x18], rsi
0x1800f4e25  4c8db42480020000    lea r14, [rsp + 0x280]
0x1800f4e2d  4c89f1              mov rcx, r14
0x1800f4e30  31d2                xor edx, edx
0x1800f4e32  48899c24a0000000    mov qword ptr [rsp + 0xa0], rbx
0x1800f4e3a  4989d8              mov r8, rbx
0x1800f4e3d  e88ed71900          call 0x1802925d0
0x1800f4e42  4889742460          mov qword ptr [rsp + 0x60], rsi
0x1800f4e47  49897618            mov qword ptr [r14 + 0x18], rsi
0x1800f4e4b  4885ff              test rdi, rdi
0x1800f4e4e  4c89642468          mov qword ptr [rsp + 0x68], r12
0x1800f4e53  4c896c2470          mov qword ptr [rsp + 0x70], r13
0x1800f4e58  0f843d010000        je 0x1800f4f9b
0x1800f4e5e  488b9c2430060000    mov rbx, qword ptr [rsp + 0x630]
0x1800f4e66  4889f9              mov rcx, rdi
0x1800f4e69  e802db1900          call 0x180292970
0x1800f4e6e  4c89e9              mov rcx, r13
0x1800f4e71  48baaf8686cf55793886  movabs rdx, 0x86387955cf8686af
0x1800f4e7b  480fafca            imul rcx, rdx
0x1800f4e7f  4d89e6              mov r14, r12
0x1800f4e82  4931ee              xor r14, rbp
0x1800f4e85  4931ce              xor r14, rcx
0x1800f4e88  4c89ee              mov rsi, r13
0x1800f4e8b  490faff7            imul rsi, r15
0x1800f4e8f  4c8b15ca492000      mov r10, qword ptr [rip + 0x2049ca]
0x1800f4e96  4929f2              sub r10, rsi
0x1800f4e99  4c8d8c2448020000    lea r9, [rsp + 0x248]
0x1800f4ea1  4c89f1              mov rcx, r14
0x1800f4ea4  4889fa              mov rdx, rdi
0x1800f4ea7  4989c0              mov r8, rax
0x1800f4eaa  41ffd2              call r10
0x1800f4ead  4885db              test rbx, rbx
0x1800f4eb0  7426                je 0x1800f4ed8
0x1800f4eb2  4889d9              mov rcx, rbx
0x1800f4eb5  e8b6da1900          call 0x180292970
0x1800f4eba  4c8b159f492000      mov r10, qword ptr [rip + 0x20499f]
0x1800f4ec1  4929f2              sub r10, rsi
0x1800f4ec4  4c8d8c2428020000    lea r9, [rsp + 0x228]
0x1800f4ecc  4c89f1              mov rcx, r14
0x1800f4ecf  4889da              mov rdx, rbx
0x1800f4ed2  4989c0              mov r8, rax
0x1800f4ed5  41ffd2              call r10
0x1800f4ed8  48bbfe5bea63992727d7  movabs rbx, 0xd727279963ea5bfe
0x1800f4ee2  48bddbae3dedbd4d3827  movabs rbp, 0x27384dbded3daedb
0x1800f4eec  49bfbc981a279b325b03  movabs r15, 0x35b329b271a98bc
0x1800f4ef6  488bb424a8000000    mov rsi, qword ptr [rsp + 0xa8]
0x1800f4efe  488b06              mov rax, qword ptr [rsi]
0x1800f4f01  48b9ba87abe02454cc41  movabs rcx, 0x41cc5424e0ab87ba
0x1800f4f0b  490fafcd            imul rcx, r13
0x1800f4f0f  49b83a9028d5f7442ea5  movabs r8, 0xa52e44f7d528903a
0x1800f4f19  4931c8              xor r8, rcx
0x1800f4f1c  488dbc2408010000    lea rdi, [rsp + 0x108]
0x1800f4f24  4889f1              mov rcx, rsi
0x1800f4f27  4889fa              mov rdx, rdi
0x1800f4f2a  ff5040              call qword ptr [rax + 0x40]
0x1800f4f2d  48b82a733f48f188443d  movabs rax, 0x3d4488f1483f732a
0x1800f4f37  490fafc5            imul rax, r13
0x1800f4f3b  48b9d0d347cfec0ed3ff  movabs rcx, 0xffd30eeccf47d3d0
0x1800f4f45  4c31e1              xor rcx, r12
0x1800f4f48  4831c1              xor rcx, rax
0x1800f4f4b  490fafdd            imul rbx, r13
0x1800f4f4f  488b0512492000      mov rax, qword ptr [rip + 0x204912]
0x1800f4f56  48899c24c8000000    mov qword ptr [rsp + 0xc8], rbx
0x1800f4f5e  4829d8              sub rax, rbx
0x1800f4f61  4c8d742478          lea r14, [rsp + 0x78]
0x1800f4f66  48898c24d0000000    mov qword ptr [rsp + 0xd0], rcx
0x1800f4f6e  4c89f2              mov rdx, r14
0x1800f4f71  4989f8              mov r8, rdi
0x1800f4f74  ffd0                call rax
0x1800f4f76  488b8eb0180000      mov rcx, qword ptr [rsi + 0x18b0]
0x1800f4f7d  488b5c2450          mov rbx, qword ptr [rsp + 0x50]
0x1800f4f82  48399eb8180000      cmp qword ptr [rsi + 0x18b8], rbx
0x1800f4f89  0f861c090000        jbe 0x1800f58ab
0x1800f4f8f  4c8b8ea0180000      mov r9, qword ptr [rsi + 0x18a0]
0x1800f4f96  e917090000          jmp 0x1800f58b2
0x1800f4f9b  4c89ef              mov rdi, r13
0x1800f4f9e  49bdadc0a1da41821aa2  movabs r13, 0xa21a8241daa1c0ad
0x1800f4fa8  31db                xor ebx, ebx
0x1800f4faa  48899c2458020000    mov qword ptr [rsp + 0x258], rbx
0x1800f4fb2  889c2448020000      mov byte ptr [rsp + 0x248], bl
0x1800f4fb9  48899c2438020000    mov qword ptr [rsp + 0x238], rbx
0x1800f4fc1  889c2428020000      mov byte ptr [rsp + 0x228], bl
0x1800f4fc8  48b8aebd2aed9e85833a  movabs rax, 0x3a83859eed2abdae
0x1800f4fd2  480fafc7            imul rax, rdi
0x1800f4fd6  48bdfce6af8fac875849  movabs rbp, 0x495887ac8fafe6fc
0x1800f4fe0  4831c5              xor rbp, rax
0x1800f4fe3  488db42470040000    lea rsi, [rsp + 0x470]
0x1800f4feb  4889f1              mov rcx, rsi
0x1800f4fee  31d2                xor edx, edx
0x1800f4ff0  4989e8              mov r8, rbp
0x1800f4ff3  e8d8d51900          call 0x1802925d0
0x1800f4ff8  48b80fc023e82eb4c023  movabs rax, 0x23c0b42ee823c00f
... +262 more insns elided
```

---

## `0x1801090e0` — EOS-protocol message framer (10,660B)

- Strings: `A:MessageTooSmallA` `A:MMCorruptedData` `A:MessageTooLarge` `A:MessageTooSmallB` `A:CorruptedData` `A:MessageTooSmallC` 

```asm
0x1801090e0  4157                push r15
0x1801090e2  4156                push r14
0x1801090e4  4155                push r13
0x1801090e6  4154                push r12
0x1801090e8  56                  push rsi
0x1801090e9  57                  push rdi
0x1801090ea  55                  push rbp
0x1801090eb  53                  push rbx
0x1801090ec  4881ec38050000      sub rsp, 0x538
0x1801090f3  0f29b42420050000    movaps xmmword ptr [rsp + 0x520], xmm6
0x1801090fb  4889c8              mov rax, rcx
0x1801090fe  49b9eb113113bb49d094  movabs r9, 0x94d049bb133111eb
0x180109108  4989d2              mov r10, rdx
0x18010910b  4d0fafd1            imul r10, r9
0x18010910f  4d89d0              mov r8, r10
0x180109112  49c1e820            shr r8, 0x20
0x180109116  4c89d1              mov rcx, r10
0x180109119  48c1e93c            shr rcx, 0x3c
0x18010911d  49d3e8              shr r8, cl
0x180109120  4d31d0              xor r8, r10
0x180109123  4d0fafc1            imul r8, r9
0x180109127  4931d0              xor r8, rdx
0x18010912a  4569f858cc52c5      imul r15d, r8d, 0xc552cc58
0x180109131  4181f70abf814f      xor r15d, 0x4f81bf0a
0x180109138  4885c0              test rax, rax
0x18010913b  0f8424290000        je 0x18010ba65
0x180109141  488b7008            mov rsi, qword ptr [rax + 8]
0x180109145  4885f6              test rsi, rsi
0x180109148  0f8417290000        je 0x18010ba65
0x18010914e  448b6804            mov r13d, dword ptr [rax + 4]
0x180109152  4d85ed              test r13, r13
0x180109155  0f840a290000        je 0x18010ba65
0x18010915b  48b8ced933207a0e4ab7  movabs rax, 0xb74a0e7a2033d9ce
0x180109165  490fafc0            imul rax, r8
0x180109169  488b0d387c1f00      mov rcx, qword ptr [rip + 0x1f7c38]
0x180109170  48f7d8              neg rax
0x180109173  4569c8cfdbd8cc      imul r9d, r8d, 0xccd8dbcf
0x18010917a  4181f19d112400      xor r9d, 0x24119d
0x180109181  44030c01            add r9d, dword ptr [rcx + rax]
0x180109185  4169c0cce1453b      imul eax, r8d, 0x3b45e1cc
0x18010918c  357efc1239          xor eax, 0x3912fc7e
0x180109191  4139c1              cmp r9d, eax
0x180109194  7313                jae 0x1801091a9
0x180109196  4569f83424b6b7      imul r15d, r8d, 0xb7b62434
0x18010919d  4181f76192e853      xor r15d, 0x53e89261
0x1801091a4  e9bc280000          jmp 0x18010ba65
0x1801091a9  48b84b1cb0f58a77ed92  movabs rax, 0x92ed778af5b01c4b
0x1801091b3  490fafc0            imul rax, r8
0x1801091b7  488b0df27b1f00      mov rcx, qword ptr [rip + 0x1f7bf2]
0x1801091be  48f7d8              neg rax
0x1801091c1  488b0401            mov rax, qword ptr [rcx + rax]
0x1801091c5  4889442440          mov qword ptr [rsp + 0x40], rax
0x1801091ca  48b80250838a752277a3  movabs rax, 0xa37722758a835002
0x1801091d4  490fafc0            imul rax, r8
0x1801091d8  49b9472acae314656d46  movabs r9, 0x466d6514e3ca2a47
0x1801091e2  4931d1              xor r9, rdx
0x1801091e5  4931c1              xor r9, rax
0x1801091e8  4c898c2438030000    mov qword ptr [rsp + 0x338], r9
0x1801091f0  48b80d2cdc514f438490  movabs rax, 0x9084434f51dc2c0d
0x1801091fa  490fafc0            imul rax, r8
0x1801091fe  49b9272b6c5e786b4725  movabs r9, 0x25476b785e6c2b27
0x180109208  4931d1              xor r9, rdx
0x18010920b  4931c1              xor r9, rax
0x18010920e  4c894c2470          mov qword ptr [rsp + 0x70], r9
0x180109213  48b872aa3b08ec59978f  movabs rax, 0x8f9759ec083baa72
0x18010921d  490fafc0            imul rax, r8
0x180109221  49b9569df925c6d0829f  movabs r9, 0x9f82d0c625f99d56
0x18010922b  4931c1              xor r9, rax
0x18010922e  4c898c2448010000    mov qword ptr [rsp + 0x148], r9
0x180109236  48b87e5c4511f2157ea1  movabs rax, 0xa17e15f211455c7e
0x180109240  490fafc0            imul rax, r8
0x180109244  49b9e5ab53a27a287ec0  movabs r9, 0xc07e287aa253abe5
0x18010924e  4931c1              xor r9, rax
0x180109251  4c898c24c0020000    mov qword ptr [rsp + 0x2c0], r9
0x180109259  48b8bd3dacbaf6691ce6  movabs rax, 0xe61c69f6baac3dbd
0x180109263  490fafc0            imul rax, r8
0x180109267  49b9932c832f9baf5d39  movabs r9, 0x395daf9b2f832c93
0x180109271  4931c1              xor r9, rax
0x180109274  4c898c24b8020000    mov qword ptr [rsp + 0x2b8], r9
0x18010927c  48b8045e8758a6fe7c60  movabs rax, 0x607cfea658875e04
0x180109286  490fafc0            imul rax, r8
0x18010928a  49b9814ed04244ec4f9a  movabs r9, 0x9a4fec4442d04e81
0x180109294  4931c1              xor r9, rax
0x180109297  4c894c2450          mov qword ptr [rsp + 0x50], r9
0x18010929c  48b8086e26d228b01c0b  movabs rax, 0xb1cb028d2266e08
0x1801092a6  490fafc0            imul rax, r8
0x1801092aa  49b904dd4543e994058e  movabs r9, 0x8e0594e94345dd04
0x1801092b4  4931c1              xor r9, rax
0x1801092b7  4c898c24b0020000    mov qword ptr [rsp + 0x2b0], r9
0x1801092bf  48b84df3d98c9d420b2f  movabs rax, 0x2f0b429d8cd9f34d
0x1801092c9  490fafc0            imul rax, r8
0x1801092cd  49b9dfa88cfbcc5a681b  movabs r9, 0x1b685accfb8ca8df
0x1801092d7  4931c1              xor r9, rax
0x1801092da  4c898c2478010000    mov qword ptr [rsp + 0x178], r9
0x1801092e2  48b8d9c11d4cdf98a101  movabs rax, 0x1a198df4c1dc1d9
0x1801092ec  490fafc0            imul rax, r8
0x1801092f0  49b95a1537cf043b9cc1  movabs r9, 0xc19c3b04cf37155a
0x1801092fa  4931d1              xor r9, rdx
0x1801092fd  4931c1              xor r9, rax
0x180109300  4c898c2478020000    mov qword ptr [rsp + 0x278], r9
0x180109308  48b80e8149c135bc87ba  movabs rax, 0xba87bc35c149810e
0x180109312  490fafc0            imul rax, r8
0x180109316  49b9f3b1a3e7c948022f  movabs r9, 0x2f0248c9e7a3b1f3
0x180109320  4931d1              xor r9, rdx
0x180109323  4931c1              xor r9, rax
0x180109326  4c894c2460          mov qword ptr [rsp + 0x60], r9
0x18010932b  48b8bc0dad81435cf115  movabs rax, 0x15f15c4381ad0dbc
0x180109335  490fafc0            imul rax, r8
0x180109339  49b9e049fe43c1ef24b1  movabs r9, 0xb124efc143fe49e0
0x180109343  4931c1              xor r9, rax
0x180109346  4c898c2450040000    mov qword ptr [rsp + 0x450], r9
0x18010934e  48b8558514f775cd8d44  movabs rax, 0x448dcd75f7148555
0x180109358  490fafc0            imul rax, r8
0x18010935c  48b9c84bc437f24e991e  movabs rcx, 0x1e994ef237c44bc8
0x180109366  4831c1              xor rcx, rax
0x180109369  48898c2488010000    mov qword ptr [rsp + 0x188], rcx
0x180109371  48b83102c5b1e8a77886  movabs rax, 0x8678a7e8b1c50231
0x18010937b  490fafc0            imul rax, r8
0x18010937f  49badd9eff5457346351  movabs r10, 0x5163345754ff9edd
0x180109389  4931d2              xor r10, rdx
0x18010938c  4931c2              xor r10, rax
0x18010938f  4c89942490020000    mov qword ptr [rsp + 0x290], r10
0x180109397  48b859f9f304f8d47333  movabs rax, 0x3373d4f804f3f959
0x1801093a1  490fafc0            imul rax, r8
0x1801093a5  49ba5fcd9ba1a2341fff  movabs r10, 0xff1f34a2a19bcd5f
0x1801093af  4931c2              xor r10, rax
0x1801093b2  4c89942498000000    mov qword ptr [rsp + 0x98], r10
0x1801093ba  48b837766991738e13fd  movabs rax, 0xfd138e7391697637
0x1801093c4  490fafc0            imul rax, r8
0x1801093c8  49ba47a716df8da45638  movabs r10, 0x3856a48ddf16a747
0x1801093d2  4931c2              xor r10, rax
0x1801093d5  4c89942490000000    mov qword ptr [rsp + 0x90], r10
0x1801093dd  48b8e0b341d310660331  movabs rax, 0x31036610d341b3e0
0x1801093e7  490fafc0            imul rax, r8
0x1801093eb  49ba050cd0b4f3f85b5c  movabs r10, 0x5c5bf8f3b4d00c05
0x1801093f5  4931c2              xor r10, rax
0x1801093f8  4c89942460020000    mov qword ptr [rsp + 0x260], r10
0x180109400  48b84bce42c74cce8dcd  movabs rax, 0xcd8dce4cc742ce4b
0x18010940a  490fafc0            imul rax, r8
0x18010940e  49bae44c4aea95f739f1  movabs r10, 0xf139f795ea4a4ce4
0x180109418  4931d2              xor r10, rdx
0x18010941b  4931c2              xor r10, rax
0x18010941e  4c89942458020000    mov qword ptr [rsp + 0x258], r10
0x180109426  48b8ad28c15259c473bc  movabs rax, 0xbc73c45952c128ad
0x180109430  490fafc0            imul rax, r8
0x180109434  49ba37d388d3469efb55  movabs r10, 0x55fb9e46d388d337
0x18010943e  4931c2              xor r10, rax
0x180109441  4c899424f8030000    mov qword ptr [rsp + 0x3f8], r10
0x180109449  48b8307bf0b4157a0a0d  movabs rax, 0xd0a7a15b4f07b30
0x180109453  490fafc0            imul rax, r8
... +176 more insns elided
```

---

## `0x1801119a4` — Obfuscated string table decryptor (14,274B)

- Strings: `A::??28/>?83>:/([` `A:30$?%829Q` `A:YROLRH^HBH;` `A:FDQDI\VQWPVQ%` `A:>295<>6.]` `A:$5.47>g$/"&34G` `A:6+<7& ;208S` `A:[RE^UX\IN=` 

```asm
0x1801119a4  4157                push r15
0x1801119a6  4156                push r14
0x1801119a8  4155                push r13
0x1801119aa  4154                push r12
0x1801119ac  56                  push rsi
0x1801119ad  57                  push rdi
0x1801119ae  55                  push rbp
0x1801119af  53                  push rbx
0x1801119b0  4881ec78010000      sub rsp, 0x178
0x1801119b7  4989cf              mov r15, rcx
0x1801119ba  48be8401bcc001a5f2b4  movabs rsi, 0xb4f2a501c0bc0184
0x1801119c4  49b9c8fb0bdc7f862b8c  movabs r9, 0x8c2b867fdc0bfbc8
0x1801119ce  48bba413117f70510968  movabs rbx, 0x680951707f1113a4
0x1801119d8  49ba334e61ceda495844  movabs r10, 0x445849dace614e33
0x1801119e2  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x1801119ec  4989c8              mov r8, rcx
0x1801119ef  4c0fafc0            imul r8, rax
0x1801119f3  4d89c3              mov r11, r8
0x1801119f6  49c1eb20            shr r11, 0x20
0x1801119fa  4c89c1              mov rcx, r8
0x1801119fd  48c1e93c            shr rcx, 0x3c
0x180111a01  49d3eb              shr r11, cl
0x180111a04  49bdda7a01ac67b3223d  movabs r13, 0x3d22b367ac017ada
0x180111a0e  4d31c3              xor r11, r8
0x180111a11  4c0fafd8            imul r11, rax
0x180111a15  4d31fb              xor r11, r15
0x180111a18  4169c35976597f      imul eax, r11d, 0x7f597659
0x180111a1f  89c7                mov edi, eax
0x180111a21  81f70a762a9d        xor edi, 0x9d2a760a
0x180111a27  48b93b7399bf764df416  movabs rcx, 0x16f44d76bf99733b
0x180111a31  4c895c2440          mov qword ptr [rsp + 0x40], r11
0x180111a36  490fafcb            imul rcx, r11
0x180111a3a  4c8b1d57f51e00      mov r11, qword ptr [rip + 0x1ef557]
0x180111a41  48f7d9              neg rcx
0x180111a44  4189f8              mov r8d, edi
0x180111a47  f0450fc1040b        lock xadd dword ptr [r11 + rcx], r8d
0x180111a4d  4585c0              test r8d, r8d
0x180111a50  742c                je 0x180111a7e
0x180111a52  480faf742440        imul rsi, qword ptr [rsp + 0x40]
0x180111a58  488b0d41f51e00      mov rcx, qword ptr [rip + 0x1ef541]
0x180111a5f  48f7de              neg rsi
0x180111a62  8b0c31              mov ecx, dword ptr [rcx + rsi]
0x180111a65  31c1                xor ecx, eax
0x180111a67  81f90a762a9d        cmp ecx, 0x9d2a760a
0x180111a6d  0f8489360000        je 0x1801150fc
0x180111a73  f390                pause 
0x180111a75  488b0d24f51e00      mov rcx, qword ptr [rip + 0x1ef524]
0x180111a7c  ebe4                jmp 0x180111a62
0x180111a7e  89bc24bc000000      mov dword ptr [rsp + 0xbc], edi
0x180111a85  4889942470010000    mov qword ptr [rsp + 0x170], rdx
0x180111a8d  48bacc2e1f3b571f91dd  movabs rdx, 0xdd911f573b1f2ecc
0x180111a97  49b8ebb1f0bacc9f58bf  movabs r8, 0xbf589fccbaf0b1eb
0x180111aa1  48b9cc830de2c1410f4f  movabs rcx, 0x4f0f41c1e20d83cc
0x180111aab  4c8b5c2440          mov r11, qword ptr [rsp + 0x40]
0x180111ab0  4d89dd              mov r13, r11
0x180111ab3  4d0fafea            imul r13, r10
0x180111ab7  488b05eaf41e00      mov rax, qword ptr [rip + 0x1ef4ea]
0x180111abe  4c89ac2430010000    mov qword ptr [rsp + 0x130], r13
0x180111ac6  49f7dd              neg r13
0x180111ac9  4a8b3428            mov rsi, qword ptr [rax + r13]
0x180111acd  4d89da              mov r10, r11
0x180111ad0  4d0fafd1            imul r10, r9
0x180111ad4  488b05d5f41e00      mov rax, qword ptr [rip + 0x1ef4d5]
0x180111adb  4c89942440010000    mov qword ptr [rsp + 0x140], r10
0x180111ae3  49f7da              neg r10
0x180111ae6  4a8b1c10            mov rbx, qword ptr [rax + r10]
0x180111aea  4839de              cmp rsi, rbx
0x180111aed  4c899424a0000000    mov qword ptr [rsp + 0xa0], r10
0x180111af5  7457                je 0x180111b4e
0x180111af7  4c8b4c2440          mov r9, qword ptr [rsp + 0x40]
0x180111afc  4c89c8              mov rax, r9
0x180111aff  490fafc0            imul rax, r8
0x180111b03  4c89ff              mov rdi, r15
0x180111b06  4831cf              xor rdi, rcx
0x180111b09  4831c7              xor rdi, rax
0x180111b0c  4c89c8              mov rax, r9
0x180111b0f  480fafc2            imul rax, rdx
0x180111b13  4c8b355e861e00      mov r14, qword ptr [rip + 0x1e865e]
0x180111b1a  4929c6              sub r14, rax
0x180111b1d  488d4e08            lea rcx, [rsi + 8]
0x180111b21  4889fa              mov rdx, rdi
0x180111b24  41ffd6              call r14
0x180111b27  4883c620            add rsi, 0x20
0x180111b2b  4839de              cmp rsi, rbx
0x180111b2e  75ed                jne 0x180111b1d
0x180111b30  488b0571f41e00      mov rax, qword ptr [rip + 0x1ef471]
0x180111b37  4a8b0428            mov rax, qword ptr [rax + r13]
0x180111b3b  488b0d6ef41e00      mov rcx, qword ptr [rip + 0x1ef46e]
0x180111b42  4c8b9424a0000000    mov r10, qword ptr [rsp + 0xa0]
0x180111b4a  4a890411            mov qword ptr [rcx + r10], rax
0x180111b4e  4c89ac2438010000    mov qword ptr [rsp + 0x138], r13
0x180111b56  48b9f6523c5302436b30  movabs rcx, 0x306b4302533c52f6
0x180111b60  48b8e8c7cdb064458f91  movabs rax, 0x918f4564b0cdc7e8
0x180111b6a  4c8b642440          mov r12, qword ptr [rsp + 0x40]
0x180111b6f  490fafc4            imul rax, r12
0x180111b73  48bfdaaaea8cc0ed90d1  movabs rdi, 0xd190edc08ceaaada
0x180111b7d  4c31ff              xor rdi, r15
0x180111b80  4831c7              xor rdi, rax
0x180111b83  89f8                mov eax, edi
0x180111b85  25ff030000          and eax, 0x3ff
0x180111b8a  4989c0              mov r8, rax
0x180111b8d  4889442450          mov qword ptr [rsp + 0x50], rax
0x180111b92  48c1ef0a            shr rdi, 0xa
0x180111b96  488d1543d51d00      lea rdx, [rip + 0x1dd543]
0x180111b9d  89d0                mov eax, edx
0x180111b9f  83e07f              and eax, 0x7f
0x180111ba2  48c1ea07            shr rdx, 7
0x180111ba6  490fafcc            imul rcx, r12
0x180111baa  48894c2460          mov qword ptr [rsp + 0x60], rcx
0x180111baf  4c8b15ca851e00      mov r10, qword ptr [rip + 0x1e85ca]
0x180111bb6  4929ca              sub r10, rcx
0x180111bb9  48bb9dd3cdfe53f3ab5d  movabs rbx, 0x5dabf353fecdd39d
0x180111bc3  4c89fe              mov rsi, r15
0x180111bc6  49bf90481d81cb167d40  movabs r15, 0x407d16cb811d4890
0x180111bd0  48bdb00516441f21522c  movabs rbp, 0x2c52211f441605b0
0x180111bda  488d0defd41d00      lea rcx, [rip + 0x1dd4ef]
0x180111be1  48897c2430          mov qword ptr [rsp + 0x30], rdi
0x180111be6  4889442420          mov qword ptr [rsp + 0x20], rax
0x180111beb  4c89442428          mov qword ptr [rsp + 0x28], r8
0x180111bf0  4c8d2df1de2000      lea r13, [rip + 0x20def1]
0x180111bf7  41b839ced200        mov r8d, 0xd2ce39
0x180111bfd  4d89e9              mov r9, r13
0x180111c00  41ffd2              call r10
0x180111c03  48b8a7a9a298d53380ad  movabs rax, 0xad8033d598a2a9a7
0x180111c0d  490fafc4            imul rax, r12
0x180111c11  49bebdf4951f20d12165  movabs r14, 0x6521d1201f95f4bd
0x180111c1b  4931f6              xor r14, rsi
0x180111c1e  4931c6              xor r14, rax
0x180111c21  4d89e9              mov r9, r13
0x180111c24  4c89ca              mov rdx, r9
0x180111c27  48b8ffffffffffff0f00  movabs rax, 0xfffffffffffff
0x180111c31  4821c2              and rdx, rax
0x180111c34  49c1e934            shr r9, 0x34
0x180111c38  490fafdc            imul rbx, r12
0x180111c3c  488b0545851e00      mov rax, qword ptr [rip + 0x1e8545]
0x180111c43  4829d8              sub rax, rbx
0x180111c46  488d0da3d41d00      lea rcx, [rip + 0x1dd4a3]
0x180111c4d  48894c2428          mov qword ptr [rsp + 0x28], rcx
0x180111c52  4c89742420          mov qword ptr [rsp + 0x20], r14
0x180111c57  b906000000          mov ecx, 6
0x180111c5c  41b88751d300        mov r8d, 0xd35187
0x180111c62  ffd0                call rax
0x180111c64  4d89e9              mov r9, r13
0x180111c67  4c89ca              mov rdx, r9
0x180111c6a  48b8ffffffffffff0f00  movabs rax, 0xfffffffffffff
0x180111c74  4821c2              and rdx, rax
0x180111c77  49c1e934            shr r9, 0x34
0x180111c7b  488b0506851e00      mov rax, qword ptr [rip + 0x1e8506]
0x180111c82  48899c2428010000    mov qword ptr [rsp + 0x128], rbx
0x180111c8a  4829d8              sub rax, rbx
... +249 more insns elided
```

---

## `0x18009e832` — VMP VM interpreter loop (14,441B)


```asm
0x18009e832  4157                push r15
0x18009e834  4156                push r14
0x18009e836  4155                push r13
0x18009e838  4154                push r12
0x18009e83a  56                  push rsi
0x18009e83b  57                  push rdi
0x18009e83c  55                  push rbp
0x18009e83d  53                  push rbx
0x18009e83e  4881eca8000000      sub rsp, 0xa8
0x18009e845  0f29b42490000000    movaps xmmword ptr [rsp + 0x90], xmm6
0x18009e84d  4c89cb              mov rbx, r9
0x18009e850  4989d3              mov r11, rdx
0x18009e853  4889ce              mov rsi, rcx
0x18009e856  48b8eb113113bb49d094  movabs rax, 0x94d049bb133111eb
0x18009e860  4c89ca              mov rdx, r9
0x18009e863  480fafd0            imul rdx, rax
0x18009e867  4989d6              mov r14, rdx
0x18009e86a  49c1ee20            shr r14, 0x20
0x18009e86e  4889d1              mov rcx, rdx
0x18009e871  48c1e93c            shr rcx, 0x3c
0x18009e875  49d3ee              shr r14, cl
0x18009e878  4931d6              xor r14, rdx
0x18009e87b  4c0faff0            imul r14, rax
0x18009e87f  48c1e611            shl rsi, 0x11
0x18009e883  480bb42410010000    or rsi, qword ptr [rsp + 0x110]
0x18009e88b  4d31ce              xor r14, r9
0x18009e88e  4c8d7e08            lea r15, [rsi + 8]
0x18009e892  410fb70b            movzx ecx, word ptr [r11]
0x18009e896  4169c64bd8ffff      imul eax, r14d, 0xffffd84b
0x18009e89d  0fb7c0              movzx eax, ax
0x18009e8a0  35c66a0000          xor eax, 0x6ac6
0x18009e8a5  21c8                and eax, ecx
0x18009e8a7  4489f5              mov ebp, r14d
0x18009e8aa  40c0e505            shl bpl, 5
0x18009e8ae  89ef                mov edi, ebp
0x18009e8b0  4080f761            xor dil, 0x61
0x18009e8b4  3db3010000          cmp eax, 0x1b3
0x18009e8b9  7e72                jle 0x18009e92d
0x18009e8bb  3d96020000          cmp eax, 0x296
0x18009e8c0  0f8e37010000        jle 0x18009e9fd
0x18009e8c6  3d1a030000          cmp eax, 0x31a
0x18009e8cb  0f8f6b020000        jg 0x18009eb3c
0x18009e8d1  0569fdffff          add eax, 0xfffffd69
0x18009e8d6  83f872              cmp eax, 0x72
0x18009e8d9  0f8752270000        ja 0x1800a1031
0x18009e8df  488d0db2462600      lea rcx, [rip + 0x2646b2]
0x18009e8e6  48630481            movsxd rax, dword ptr [rcx + rax*4]
0x18009e8ea  4801c8              add rax, rcx
0x18009e8ed  ffe0                jmp rax
0x18009e8ef  418a5302            mov dl, byte ptr [r11 + 2]
0x18009e8f3  450fb6c6            movzx r8d, r14b
0x18009e8f7  416bc09c            imul eax, r8d, -0x64
0x18009e8fb  89c1                mov ecx, eax
0x18009e8fd  80f1b6              xor cl, 0xb6
0x18009e900  d2ea                shr dl, cl
0x18009e902  4c8d4e40            lea r9, [rsi + 0x40]
0x18009e906  416bc8d2            imul ecx, r8d, -0x2e
0x18009e90a  80f105              xor cl, 5
0x18009e90d  20d1                and cl, dl
0x18009e90f  0f848a060000        je 0x18009ef9f
0x18009e915  0fb6d1              movzx edx, cl
0x18009e918  83fa01              cmp edx, 1
0x18009e91b  0f8596060000        jne 0x18009efb7
0x18009e921  488d0d28f11800      lea rcx, [rip + 0x18f128]
0x18009e928  e9a3360000          jmp 0x1800a1fd0
0x18009e92d  3d15010000          cmp eax, 0x115
0x18009e932  7f5e                jg 0x18009e992
0x18009e934  8d48f9              lea ecx, [rax - 7]
0x18009e937  83f972              cmp ecx, 0x72
0x18009e93a  0f87fa020000        ja 0x18009ec3a
0x18009e940  488d0579422600      lea rax, [rip + 0x264279]
0x18009e947  48630c88            movsxd rcx, dword ptr [rax + rcx*4]
0x18009e94b  4801c1              add rcx, rax
0x18009e94e  ffe1                jmp rcx
0x18009e950  4c8d4e40            lea r9, [rsi + 0x40]
0x18009e954  418a5302            mov dl, byte ptr [r11 + 2]
0x18009e958  450fb6d6            movzx r10d, r14b
0x18009e95c  416bc29c            imul eax, r10d, -0x64
0x18009e960  89c1                mov ecx, eax
0x18009e962  80f1b6              xor cl, 0xb6
0x18009e965  d2ea                shr dl, cl
0x18009e967  4c8d4638            lea r8, [rsi + 0x38]
0x18009e96b  416bcad2            imul ecx, r10d, -0x2e
0x18009e96f  80f105              xor cl, 5
0x18009e972  20d1                and cl, dl
0x18009e974  0f846c060000        je 0x18009efe6
0x18009e97a  0fb6d1              movzx edx, cl
0x18009e97d  83fa01              cmp edx, 1
0x18009e980  0f856c060000        jne 0x18009eff2
0x18009e986  488d0d53e81800      lea rcx, [rip + 0x18e853]
0x18009e98d  e90c110000          jmp 0x18009fa9e
0x18009e992  3d8b010000          cmp eax, 0x18b
0x18009e997  0f8f2a020000        jg 0x18009ebc7
0x18009e99d  05eafeffff          add eax, 0xfffffeea
0x18009e9a2  83f82e              cmp eax, 0x2e
0x18009e9a5  0f8786260000        ja 0x1800a1031
0x18009e9ab  488d0df6432600      lea rcx, [rip + 0x2643f6]
0x18009e9b2  48630481            movsxd rax, dword ptr [rcx + rax*4]
0x18009e9b6  4801c8              add rax, rcx
0x18009e9b9  ffe0                jmp rax
0x18009e9bb  4c8d4e40            lea r9, [rsi + 0x40]
0x18009e9bf  418a5302            mov dl, byte ptr [r11 + 2]
0x18009e9c3  450fb6d6            movzx r10d, r14b
0x18009e9c7  416bc29c            imul eax, r10d, -0x64
0x18009e9cb  89c1                mov ecx, eax
0x18009e9cd  80f1b6              xor cl, 0xb6
0x18009e9d0  d2ea                shr dl, cl
0x18009e9d2  4c8d4618            lea r8, [rsi + 0x18]
0x18009e9d6  416bcad2            imul ecx, r10d, -0x2e
0x18009e9da  80f105              xor cl, 5
0x18009e9dd  20d1                and cl, dl
0x18009e9df  0f845d060000        je 0x18009f042
0x18009e9e5  0fb6d1              movzx edx, cl
0x18009e9e8  83fa01              cmp edx, 1
0x18009e9eb  0f85f4060000        jne 0x18009f0e5
0x18009e9f1  488d0d98eb1800      lea rcx, [rip + 0x18eb98]
0x18009e9f8  e9a1100000          jmp 0x18009fa9e
0x18009e9fd  3d01020000          cmp eax, 0x201
0x18009ea02  0f8fb6000000        jg 0x18009eabe
0x18009ea08  054cfeffff          add eax, 0xfffffe4c
0x18009ea0d  83f83b              cmp eax, 0x3b
0x18009ea10  0f871b260000        ja 0x1800a1031
0x18009ea16  488d0d47442600      lea rcx, [rip + 0x264447]
0x18009ea1d  48630481            movsxd rax, dword ptr [rcx + rax*4]
0x18009ea21  4801c8              add rax, rcx
0x18009ea24  ffe0                jmp rax
0x18009ea26  48b81ce076b866729daf  movabs rax, 0xaf9d7266b876e01c
0x18009ea30  490fafc6            imul rax, r14
0x18009ea34  49b9ef0faf02dcc0b51d  movabs r9, 0x1db5c0dc02af0fef
0x18009ea3e  4931d9              xor r9, rbx
0x18009ea41  4931c1              xor r9, rax
0x18009ea44  4169d60ef3c093      imul edx, r14d, 0x93c0f30e
0x18009ea4b  81f29b85b8fc        xor edx, 0xfcb8859b
0x18009ea51  48b828e4219cab306ffb  movabs rax, 0xfb6f30ab9c21e428
0x18009ea5b  490fafc6            imul rax, r14
0x18009ea5f  4c8b15229e2500      mov r10, qword ptr [rip + 0x259e22]
0x18009ea66  4929c2              sub r10, rax
0x18009ea69  4c89d9              mov rcx, r11
0x18009ea6c  4989f0              mov r8, rsi
0x18009ea6f  4d89df              mov r15, r11
0x18009ea72  41ffd2              call r10
0x18009ea75  48b80377b7e9088beef2  movabs rax, 0xf2ee8b08e9b77703
0x18009ea7f  490fafc6            imul rax, r14
0x18009ea83  48b98583eb3bd6f2566f  movabs rcx, 0x6f56f2d63beb8385
0x18009ea8d  4831d9              xor rcx, rbx
0x18009ea90  4831c1              xor rcx, rax
0x18009ea93  48b8985d7db01fc8b14f  movabs rax, 0x4fb1c81fb07d5d98
0x18009ea9d  490fafc6            imul rax, r14
0x18009eaa1  4c8b05f89d2500      mov r8, qword ptr [rip + 0x259df8]
0x18009eaa8  4929c0              sub r8, rax
... +311 more insns elided
```

---

## `0x180283a80` — Block-cipher / hash state transform (5,341B)


```asm
0x180283a80  48895c2408          mov qword ptr [rsp + 8], rbx
0x180283a85  48896c2410          mov qword ptr [rsp + 0x10], rbp
0x180283a8a  4889742418          mov qword ptr [rsp + 0x18], rsi
0x180283a8f  57                  push rdi
0x180283a90  4154                push r12
0x180283a92  4155                push r13
0x180283a94  4156                push r14
0x180283a96  4157                push r15
0x180283a98  4881ec80000000      sub rsp, 0x80
0x180283a9f  488b8424d8000000    mov rax, qword ptr [rsp + 0xd8]
0x180283aa7  4d8bd1              mov r10, r9
0x180283aaa  0fb67a07            movzx edi, byte ptr [rdx + 7]
0x180283aae  4c8bc9              mov r9, rcx
0x180283ab1  0fb6720b            movzx esi, byte ptr [rdx + 0xb]
0x180283ab5  440fb67a0f          movzx r15d, byte ptr [rdx + 0xf]
0x180283aba  440fb66213          movzx r12d, byte ptr [rdx + 0x13]
0x180283abf  0fb65a17            movzx ebx, byte ptr [rdx + 0x17]
0x180283ac3  0fb66a1b            movzx ebp, byte ptr [rdx + 0x1b]
0x180283ac7  4889442470          mov qword ptr [rsp + 0x70], rax
0x180283acc  0fb64202            movzx eax, byte ptr [rdx + 2]
0x180283ad0  450fb6d8            movzx r11d, r8b
0x180283ad4  440fb64203          movzx r8d, byte ptr [rdx + 3]
0x180283ad9  41c1e008            shl r8d, 8
0x180283add  440bc0              or r8d, eax
0x180283ae0  c1e708              shl edi, 8
0x180283ae3  0fb64201            movzx eax, byte ptr [rdx + 1]
0x180283ae7  c1e608              shl esi, 8
0x180283aea  41c1e708            shl r15d, 8
0x180283aee  41c1e408            shl r12d, 8
0x180283af2  c1e308              shl ebx, 8
0x180283af5  41c1e008            shl r8d, 8
0x180283af9  440bc0              or r8d, eax
0x180283afc  c1e508              shl ebp, 8
0x180283aff  0fb602              movzx eax, byte ptr [rdx]
0x180283b02  41c1e008            shl r8d, 8
0x180283b06  440bc0              or r8d, eax
0x180283b09  48894c2478          mov qword ptr [rsp + 0x78], rcx
0x180283b0e  0fb64206            movzx eax, byte ptr [rdx + 6]
0x180283b12  0bf8                or edi, eax
0x180283b14  4489442450          mov dword ptr [rsp + 0x50], r8d
0x180283b19  0fb64205            movzx eax, byte ptr [rdx + 5]
0x180283b1d  c1e708              shl edi, 8
0x180283b20  0bf8                or edi, eax
0x180283b22  0fb64204            movzx eax, byte ptr [rdx + 4]
0x180283b26  c1e708              shl edi, 8
0x180283b29  0bf8                or edi, eax
0x180283b2b  0fb6420a            movzx eax, byte ptr [rdx + 0xa]
0x180283b2f  0bf0                or esi, eax
0x180283b31  897c2454            mov dword ptr [rsp + 0x54], edi
0x180283b35  0fb64209            movzx eax, byte ptr [rdx + 9]
0x180283b39  c1e608              shl esi, 8
0x180283b3c  0bf0                or esi, eax
0x180283b3e  0fb64208            movzx eax, byte ptr [rdx + 8]
0x180283b42  c1e608              shl esi, 8
0x180283b45  0bf0                or esi, eax
0x180283b47  0fb6420e            movzx eax, byte ptr [rdx + 0xe]
0x180283b4b  440bf8              or r15d, eax
0x180283b4e  89742460            mov dword ptr [rsp + 0x60], esi
0x180283b52  0fb6420d            movzx eax, byte ptr [rdx + 0xd]
0x180283b56  41c1e708            shl r15d, 8
0x180283b5a  440bf8              or r15d, eax
0x180283b5d  0fb6420c            movzx eax, byte ptr [rdx + 0xc]
0x180283b61  41c1e708            shl r15d, 8
0x180283b65  440bf8              or r15d, eax
0x180283b68  0fb64212            movzx eax, byte ptr [rdx + 0x12]
0x180283b6c  440be0              or r12d, eax
0x180283b6f  44897c2464          mov dword ptr [rsp + 0x64], r15d
0x180283b74  0fb64211            movzx eax, byte ptr [rdx + 0x11]
0x180283b78  41c1e408            shl r12d, 8
0x180283b7c  440be0              or r12d, eax
0x180283b7f  0fb64210            movzx eax, byte ptr [rdx + 0x10]
0x180283b83  41c1e408            shl r12d, 8
0x180283b87  440be0              or r12d, eax
0x180283b8a  0fb64216            movzx eax, byte ptr [rdx + 0x16]
0x180283b8e  0bd8                or ebx, eax
0x180283b90  4489642468          mov dword ptr [rsp + 0x68], r12d
0x180283b95  0fb64215            movzx eax, byte ptr [rdx + 0x15]
0x180283b99  c1e308              shl ebx, 8
0x180283b9c  0bd8                or ebx, eax
0x180283b9e  0fb64214            movzx eax, byte ptr [rdx + 0x14]
0x180283ba2  c1e308              shl ebx, 8
0x180283ba5  0bd8                or ebx, eax
0x180283ba7  0fb6421a            movzx eax, byte ptr [rdx + 0x1a]
0x180283bab  0be8                or ebp, eax
0x180283bad  895c244c            mov dword ptr [rsp + 0x4c], ebx
0x180283bb1  0fb64219            movzx eax, byte ptr [rdx + 0x19]
0x180283bb5  c1e508              shl ebp, 8
0x180283bb8  0be8                or ebp, eax
0x180283bba  0fb64218            movzx eax, byte ptr [rdx + 0x18]
0x180283bbe  c1e508              shl ebp, 8
0x180283bc1  0fb64a1f            movzx ecx, byte ptr [rdx + 0x1f]
0x180283bc5  0be8                or ebp, eax
0x180283bc7  c1e108              shl ecx, 8
0x180283bca  0fb6421e            movzx eax, byte ptr [rdx + 0x1e]
0x180283bce  0bc8                or ecx, eax
0x180283bd0  440fb66a27          movzx r13d, byte ptr [rdx + 0x27]
0x180283bd5  c1e108              shl ecx, 8
0x180283bd8  0fb6421d            movzx eax, byte ptr [rdx + 0x1d]
0x180283bdc  0bc8                or ecx, eax
0x180283bde  41c1e508            shl r13d, 8
0x180283be2  c1e108              shl ecx, 8
0x180283be5  0fb6421c            movzx eax, byte ptr [rdx + 0x1c]
0x180283be9  0bc8                or ecx, eax
0x180283beb  896c245c            mov dword ptr [rsp + 0x5c], ebp
0x180283bef  894c2440            mov dword ptr [rsp + 0x40], ecx
0x180283bf3  0fb64222            movzx eax, byte ptr [rdx + 0x22]
0x180283bf7  0fb64a23            movzx ecx, byte ptr [rdx + 0x23]
0x180283bfb  c1e108              shl ecx, 8
0x180283bfe  0bc8                or ecx, eax
0x180283c00  0fb64221            movzx eax, byte ptr [rdx + 0x21]
0x180283c04  c1e108              shl ecx, 8
0x180283c07  0bc8                or ecx, eax
0x180283c09  0fb64220            movzx eax, byte ptr [rdx + 0x20]
0x180283c0d  c1e108              shl ecx, 8
0x180283c10  0bc8                or ecx, eax
0x180283c12  0fb64226            movzx eax, byte ptr [rdx + 0x26]
0x180283c16  894c2430            mov dword ptr [rsp + 0x30], ecx
0x180283c1a  440be8              or r13d, eax
0x180283c1d  0fb64225            movzx eax, byte ptr [rdx + 0x25]
0x180283c21  0fb64a2b            movzx ecx, byte ptr [rdx + 0x2b]
0x180283c25  c1e108              shl ecx, 8
0x180283c28  41c1e508            shl r13d, 8
0x180283c2c  440be8              or r13d, eax
0x180283c2f  0fb64224            movzx eax, byte ptr [rdx + 0x24]
0x180283c33  41c1e508            shl r13d, 8
0x180283c37  440be8              or r13d, eax
0x180283c3a  0fb6422a            movzx eax, byte ptr [rdx + 0x2a]
0x180283c3e  0bc8                or ecx, eax
0x180283c40  44896c2458          mov dword ptr [rsp + 0x58], r13d
0x180283c45  0fb64229            movzx eax, byte ptr [rdx + 0x29]
0x180283c49  c1e108              shl ecx, 8
0x180283c4c  0bc8                or ecx, eax
0x180283c4e  0fb64228            movzx eax, byte ptr [rdx + 0x28]
0x180283c52  c1e108              shl ecx, 8
0x180283c55  0bc8                or ecx, eax
0x180283c57  0fb6422e            movzx eax, byte ptr [rdx + 0x2e]
0x180283c5b  894c2438            mov dword ptr [rsp + 0x38], ecx
0x180283c5f  0fb64a2f            movzx ecx, byte ptr [rdx + 0x2f]
0x180283c63  c1e108              shl ecx, 8
0x180283c66  0bc8                or ecx, eax
0x180283c68  0fb6422d            movzx eax, byte ptr [rdx + 0x2d]
0x180283c6c  c1e108              shl ecx, 8
0x180283c6f  0bc8                or ecx, eax
0x180283c71  0fb6422c            movzx eax, byte ptr [rdx + 0x2c]
0x180283c75  c1e108              shl ecx, 8
0x180283c78  0bc8                or ecx, eax
0x180283c7a  0fb64232            movzx eax, byte ptr [rdx + 0x32]
0x180283c7e  894c2428            mov dword ptr [rsp + 0x28], ecx
0x180283c82  0fb64a33            movzx ecx, byte ptr [rdx + 0x33]
0x180283c86  c1e108              shl ecx, 8
... +440 more insns elided
```

---

