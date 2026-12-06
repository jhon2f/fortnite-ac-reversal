# EAC Driver — VMENTER pre-call pattern taxonomy

Across 12,056 VMENTER sites, what instructions precede each `call 0x14038d063/0x14038d2b0`?

**368 distinct pre-call patterns.**

---

## #1: 10925 sites (90.6%)

Pattern: `add -> push -> and -> lea`

Sample site: `0x14038d290`

```asm
0x14038d270  0100            add dword ptr [rax], eax
0x14038d272  00c3            add bl, al
0x14038d274  4c89e4          mov rsp, r12
0x14038d277  e812ffffff      call 0x14038d18e
0x14038d27c  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x14038d284  ff542408        call qword ptr [rsp + 8]
0x14038d288  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14038d290  e8cefdffff      call 0x14038d063 <-- VMENTER
0x14038d295  48b861fdc7c8fd88b50c  movabs rax, 0xcb588fdc8c7fd61
```

---

## #2: 311 sites (2.6%)

Pattern: `sub -> jmp -> lea`

Sample site: `0x14038d948`

```asm
0x14038d928  0819            or byte ptr [rcx], bl
0x14038d92a  e8d9185c24      call 0x16494f208
0x14038d92f  49890424        mov qword ptr [r12], rax
0x14038d933  4883e4f0        and rsp, 0xfffffffffffffff0
0x14038d937  4883ec08        sub rsp, 8
0x14038d93b  e9951b0002      jmp 0x14238f4d5
0x14038d940  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14038d948  e816f7ffff      call 0x14038d063 <-- VMENTER
0x14038d94d  48b85403578d33546bc1  movabs rax, 0xc16b54338d570354
```

---

## #3: 148 sites (1.2%)

Pattern: ``

Sample site: `0x14038e653`

```asm
0x14038e633  24a0            and al, 0xa0
0x14038e635  0100            add dword ptr [rax], eax
0x14038e637  00ff            add bh, bh
0x14038e639  e548            in eax, 0x48
0x14038e63b  c7c301000000    mov ebx, 1
0x14038e641  e9e2ffffff      jmp 0x14038e628
0x14038e646  e93d08c8ff      jmp 0x14000ee88
0x14038e64b  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14038e653  e858ecffff      call 0x14038d2b0 <-- VMENTER
0x14038e658  4883e4f0        and rsp, 0xfffffffffffffff0
0x14038e65c  4883ec08        sub rsp, 8
```

---

## #4: 64 sites (0.5%)

Pattern: `add -> add -> loop`

Sample site: `0x14038f8c3`

```asm
0x14038f8a3  0000            add byte ptr [rax], al
0x14038f8a5  49898424a0010000  mov qword ptr [r12 + 0x1a0], rax
0x14038f8ad  ffe5            jmp rbp
0x14038f8af  48c7c301000000  mov rbx, 1
0x14038f8b6  e9e2ffffff      jmp 0x14038f89d
0x14038f8bb  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14038f8c3  e89bd7ffff      call 0x14038d063 <-- VMENTER
0x14038f8c8  48b8cd99fa4599fe33f9  movabs rax, 0xf933fe9945fa99cd
```

---

## #5: 33 sites (0.3%)

Pattern: `add -> add`

Sample site: `0x1403950da`

```asm
0x1403950ba  31db            xor ebx, ebx
0x1403950bc  49899c249c010000  mov qword ptr [r12 + 0x19c], rbx
0x1403950c4  ffe5            jmp rbp
0x1403950c6  48c7c301000000  mov rbx, 1
0x1403950cd  e9eaffffff      jmp 0x1403950bc
0x1403950d2  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403950da  e8847fffff      call 0x14038d063 <-- VMENTER
0x1403950df  48b80bc918d64bf36d39  movabs rax, 0x396df34bd618c90b
```

---

## #6: 29 sites (0.2%)

Pattern: `lea -> ret -> lea`

Sample site: `0x140394603`

```asm
0x1403945e3  e0ff            loopne 0x1403945e4
0x1403945e5  e9dbe6caff      jmp 0x140042cc5
0x1403945ea  4c89e4          mov rsp, r12
0x1403945ed  e89c8bffff      call 0x14038d18e
0x1403945f2  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x1403945fa  c3              ret 
0x1403945fb  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x140394603  e85b8affff      call 0x14038d063 <-- VMENTER
0x140394608  48b8282542332d9cd091  movabs rax, 0x91d09c2d33422528
```

---

## #7: 13 sites (0.1%)

Pattern: `add -> ret -> jmp -> lea`

Sample site: `0x1403a836e`

```asm
0x1403a834e  d3ff            sar edi, cl
0x1403a8350  4c89e4          mov rsp, r12
0x1403a8353  e8364efeff      call 0x14038d18e
0x1403a8358  488da424c0010000  lea rsp, [rsp + 0x1c0]
0x1403a8360  c3              ret 
0x1403a8361  e9a545d3ff      jmp 0x1400dc90b
0x1403a8366  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403a836e  e8f04cfeff      call 0x14038d063 <-- VMENTER
0x1403a8373  48b85a16993b7d69443f  movabs rax, 0x3f44697d3b99165a
```

---

## #8: 10 sites (0.1%)

Pattern: `mov -> mov -> movsb -> and`

Sample site: `0x1403960cb`

```asm
0x1403960ab  2448            and al, 0x48
0x1403960ad  83e4f0          and esp, 0xfffffff0
0x1403960b0  4883ec08        sub rsp, 8
0x1403960b4  e9d4201a01      jmp 0x14153818d
0x1403960b9  e982bdcbff      jmp 0x140051e40
0x1403960be  e9bebdcbff      jmp 0x140051e81
0x1403960c3  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403960cb  e8e071ffff      call 0x14038d2b0 <-- VMENTER
0x1403960d0  4883e4f0        and rsp, 0xfffffffffffffff0
0x1403960d4  4883ec08        sub rsp, 8
```

---

## #9: 10 sites (0.1%)

Pattern: `movabs -> lea`

Sample site: `0x14039845c`

```asm
0x14039843c  ee              out dx, al
0x14039843d  7da7            jge 0x1403983e6
0x14039843f  01e9            add ecx, ebp
0x140398441  b995ccffe9      mov ecx, 0xe9ffcc95
0x140398446  f5              cmc 
0x140398447  95              xchg ebp, eax
0x140398448  cc              int3 
```

---

## #10: 9 sites (0.1%)

Pattern: `mov -> add -> in -> lea`

Sample site: `0x14039c09f`

```asm
0x14039c07f  98              cwde 
0x14039c080  0100            add dword ptr [rax], eax
0x14039c082  004989          add byte ptr [rcx - 0x77], cl
0x14039c085  94              xchg esp, eax
0x14039c086  24a0            and al, 0xa0
0x14039c088  0100            add dword ptr [rax], eax
0x14039c08a  009c5f4989bc24  add byte ptr [rdi + rbx*2 + 0x24bc8949], bl
0x14039c091  a801            test al, 1
0x14039c093  0000            add byte ptr [rax], al
0x14039c095  ffe5            jmp rbp
0x14039c097  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14039c09f  e80c12ffff      call 0x14038d2b0 <-- VMENTER
0x14039c0a4  4883e4f0        and rsp, 0xfffffffffffffff0
0x14039c0a8  4883ec08        sub rsp, 8
```

---

## #11: 6 sites (0.0%)

Pattern: `pop -> add -> movsb -> and`

Sample site: `0x1403b31ca`

```asm
0x1403b31aa  ee              out dx, al
0x1403b31ab  93              xchg ebx, eax
0x1403b31ac  49890424        mov qword ptr [r12], rax
0x1403b31b0  4883e4f0        and rsp, 0xfffffffffffffff0
0x1403b31b4  4883ec08        sub rsp, 8
0x1403b31b8  e9cc48f200      jmp 0x1412d7a89
0x1403b31bd  e98a075a00      jmp 0x14095394c
0x1403b31c2  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403b31ca  e8949efdff      call 0x14038d063 <-- VMENTER
0x1403b31cf  48b8c1f3b2d2e5b7b385  movabs rax, 0x85b3b7e5d2b2f3c1
```

---

## #12: 6 sites (0.0%)

Pattern: `xchg -> add -> movsb -> and`

Sample site: `0x1403cbd45`

```asm
0x1403cbd25  2448            and al, 0x48
0x1403cbd27  83e4f0          and esp, 0xfffffff0
0x1403cbd2a  4883ec08        sub rsp, 8
0x1403cbd2e  e91b206101      jmp 0x1419ddd4e
0x1403cbd33  e953d39100      jmp 0x140ce908b
0x1403cbd38  e982e39100      jmp 0x140cea0bf
0x1403cbd3d  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403cbd45  e81913fcff      call 0x14038d063 <-- VMENTER
0x1403cbd4a  48b84692120a812ab8b4  movabs rax, 0xb4b82a810a129246
```

---

## #13: 6 sites (0.0%)

Pattern: `mov -> add -> movsb -> and`

Sample site: `0x1403eb86c`

```asm
0x1403eb84c  4883ec08        sub rsp, 8
0x1403eb850  e95b87f201      jmp 0x142313fb0
0x1403eb855  e9beafd100      jmp 0x141106818
0x1403eb85a  e90cb0d100      jmp 0x14110686b
0x1403eb85f  e95ab0d100      jmp 0x1411068be
0x1403eb864  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403eb86c  e8f217faff      call 0x14038d063 <-- VMENTER
0x1403eb871  48b8ef772f13c1cf563d  movabs rax, 0x3d56cfc1132f77ef
```

---

## #14: 5 sites (0.0%)

Pattern: `sbb`

Sample site: `0x14038e7f1`

```asm
0x14038e7d1  2448            and al, 0x48
0x14038e7d3  83e4f0          and esp, 0xfffffff0
0x14038e7d6  4883ec08        sub rsp, 8
0x14038e7da  e9cf17ebff      jmp 0x14023ffae
0x14038e7df  e9951ac8ff      jmp 0x140010279
0x14038e7e4  e9041bc8ff      jmp 0x1400102ed
0x14038e7e9  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14038e7f1  e8baeaffff      call 0x14038d2b0 <-- VMENTER
0x14038e7f6  4883e4f0        and rsp, 0xfffffffffffffff0
0x14038e7fa  4883ec08        sub rsp, 8
```

---

## #15: 5 sites (0.0%)

Pattern: `mov -> jmp -> lea`

Sample site: `0x140396a1f`

```asm
0x1403969ff  2448            and al, 0x48
0x140396a01  83e4f0          and esp, 0xfffffff0
0x140396a04  4883ec08        sub rsp, 8
0x140396a08  e9036c2702      jmp 0x14260d610
0x140396a0d  e976c6c7ff      jmp 0x140013088
0x140396a12  e95c3fccff      jmp 0x14005a973
0x140396a17  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x140396a1f  e83f66ffff      call 0x14038d063 <-- VMENTER
0x140396a24  48b8210be88a680ea001  movabs rax, 0x1a00e688ae80b21
```

---

## #16: 5 sites (0.0%)

Pattern: `cmp -> add -> movsb -> and`

Sample site: `0x140398ecf`

```asm
0x140398eaf  899424a0010000  mov dword ptr [rsp + 0x1a0], edx
0x140398eb6  9c              pushfq 
0x140398eb7  5f              pop rdi
0x140398eb8  4989bc24a8010000  mov qword ptr [r12 + 0x1a8], rdi
0x140398ec0  ffe5            jmp rbp
0x140398ec2  e93a4d2100      jmp 0x1405adc01
0x140398ec7  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x140398ecf  e8dc43ffff      call 0x14038d2b0 <-- VMENTER
0x140398ed4  4883e4f0        and rsp, 0xfffffffffffffff0
0x140398ed8  4883ec08        sub rsp, 8
```

---

## #17: 5 sites (0.0%)

Pattern: `rol -> add -> and -> lea`

Sample site: `0x14039f2d7`

```asm
0x14039f2b7  ff9bcfff4c89    call ptr [rbx - 0x76b30031]
0x14039f2bd  e4e8            in al, 0xe8
0x14039f2bf  cb              retf 
0x14039f2c0  defe            fdivp st(6)
0x14039f2c2  ff488d          dec dword ptr [rax - 0x73]
0x14039f2c5  a4              movsb byte ptr [rdi], byte ptr [rsi]
0x14039f2c6  24c0            and al, 0xc0
0x14039f2c8  0100            add dword ptr [rax], eax
0x14039f2ca  00ff            add bh, bh
0x14039f2cc  642408          and al, 8
0x14039f2cf  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14039f2d7  e887ddfeff      call 0x14038d063 <-- VMENTER
0x14039f2dc  48b83d0ed108dc16a138  movabs rax, 0x38a116dc08d10e3d
```

---

## #18: 5 sites (0.0%)

Pattern: `xor -> jmp -> lea`

Sample site: `0x1403ad0ee`

```asm
0x1403ad0ce  ff4883          dec dword ptr [rax - 0x7d]
0x1403ad0d1  e4f0            in al, 0xf0
0x1403ad0d3  4883ec08        sub rsp, 8
0x1403ad0d7  e996f8c100      jmp 0x140fcc972
0x1403ad0dc  e9fc324b00      jmp 0x1408603dd
0x1403ad0e1  e904c0d5ff      jmp 0x1401090ea
0x1403ad0e6  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403ad0ee  e8bd01feff      call 0x14038d2b0 <-- VMENTER
0x1403ad0f3  4883e4f0        and rsp, 0xfffffffffffffff0
0x1403ad0f7  4883ec08        sub rsp, 8
```

---

## #19: 5 sites (0.0%)

Pattern: `mov`

Sample site: `0x1403c3c41`

```asm
0x1403c3c21  4883ec08        sub rsp, 8
0x1403c3c25  e9c5536002      jmp 0x1429c8fef
0x1403c3c2a  e9bc38daff      jmp 0x1401674eb
0x1403c3c2f  e94fb3ddff      jmp 0x14019ef83
0x1403c3c34  e9b0b3ddff      jmp 0x14019efe9
0x1403c3c39  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403c3c41  e86a96fcff      call 0x14038d2b0 <-- VMENTER
0x1403c3c46  4883e4f0        and rsp, 0xfffffffffffffff0
0x1403c3c4a  4883ec08        sub rsp, 8
```

---

## #20: 5 sites (0.0%)

Pattern: `and -> add -> movsb -> and`

Sample site: `0x1403ec0e9`

```asm
0x1403ec0c9  a002d300e9dc02d300  movabs al, byte ptr [0xd302dce900d302]
0x1403ec0d2  e92018d300      jmp 0x14111d8f7
0x1403ec0d7  e95c22d300      jmp 0x14111e338
0x1403ec0dc  e99822d300      jmp 0x14111e379
0x1403ec0e1  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403ec0e9  e8750ffaff      call 0x14038d063 <-- VMENTER
0x1403ec0ee  48b8e120bdf66442b57c  movabs rax, 0x7cb54264f6bd20e1
```

---

## #21: 5 sites (0.0%)

Pattern: `sbb -> jmp -> lea`

Sample site: `0x140410120`

```asm
0x140410100  ff4883          dec dword ptr [rax - 0x7d]
0x140410103  e4f0            in al, 0xf0
0x140410105  4883ec08        sub rsp, 8
0x140410109  e953182401      jmp 0x141651961
0x14041010e  e979182401      jmp 0x14165198c
0x140410113  e9b5182401      jmp 0x1416519cd
0x140410118  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x140410120  e83ecff7ff      call 0x14038d063 <-- VMENTER
0x140410125  48b8a1ba77ece1db1a08  movabs rax, 0x81adbe1ec77baa1
```

---

## #22: 5 sites (0.0%)

Pattern: `sub -> add -> movsb -> and`

Sample site: `0x14045a2fd`

```asm
0x14045a2dd  ff4883          dec dword ptr [rax - 0x7d]
0x14045a2e0  e4f0            in al, 0xf0
0x14045a2e2  4883ec08        sub rsp, 8
0x14045a2e6  e915f32a01      jmp 0x141709600
0x14045a2eb  e9952adb01      jmp 0x14220cd85
0x14045a2f0  e99f2adb01      jmp 0x14220cd94
0x14045a2f5  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14045a2fd  e8612df3ff      call 0x14038d063 <-- VMENTER
0x14045a302  48b8d2d6b248f6eaca8a  movabs rax, 0x8acaeaf648b2d6d2
```

---

## #23: 4 sites (0.0%)

Pattern: `sub`

Sample site: `0x14039a0dd`

```asm
0x14039a0bd  de06            fiadd word ptr [rsi]
0x14039a0bf  49890424        mov qword ptr [r12], rax
0x14039a0c3  4883e4f0        and rsp, 0xfffffffffffffff0
0x14039a0c7  4883ec08        sub rsp, 8
0x14039a0cb  e93b29d5ff      jmp 0x1400eca0b
0x14039a0d0  e9c7812300      jmp 0x1405d229c
0x14039a0d5  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14039a0dd  e8812fffff      call 0x14038d063 <-- VMENTER
0x14039a0e2  48b8d0775beb15356af4  movabs rax, 0xf46a3515eb5b77d0
```

---

## #24: 4 sites (0.0%)

Pattern: `in`

Sample site: `0x1403c448f`

```asm
0x1403c446f  8e8a49890424    mov cs, word ptr [rdx + 0x24048949]
0x1403c4475  4883e4f0        and rsp, 0xfffffffffffffff0
0x1403c4479  4883ec08        sub rsp, 8
0x1403c447d  e9fae4d2ff      jmp 0x1400f297c
0x1403c4482  e96431daff      jmp 0x1401675eb
0x1403c4487  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403c448f  e8cf8bfcff      call 0x14038d063 <-- VMENTER
0x1403c4494  48b8159e749b78553fea  movabs rax, 0xea3f55789b749e15
```

---

## #25: 4 sites (0.0%)

Pattern: `adc -> jmp -> lea`

Sample site: `0x1403cf44b`

```asm
```

---

## #26: 4 sites (0.0%)

Pattern: `add -> add -> in -> lea`

Sample site: `0x1403de41d`

```asm
```

---

## #27: 4 sites (0.0%)

Pattern: `cmp -> jmp -> lea`

Sample site: `0x1403f5592`

```asm
```

---

## #28: 4 sites (0.0%)

Pattern: `mov -> int -> jmp -> lea`

Sample site: `0x140412e25`

```asm
0x140412e05  ec              in al, dx
0x140412e06  08e9            or cl, ch
0x140412e08  1818            sbb byte ptr [rax], bl
0x140412e0a  b300            mov bl, 0
0x140412e0c  498bac2498010000  mov rbp, qword ptr [r12 + 0x198]
0x140412e14  498b442408      mov rax, qword ptr [r12 + 8]
0x140412e19  cd29            int 0x29
0x140412e1b  ffe5            jmp rbp
0x140412e1d  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x140412e25  e839a2f7ff      call 0x14038d063 <-- VMENTER
0x140412e2a  48b8aa878f9009aa1c56  movabs rax, 0x561caa09908f87aa
```

---

## #29: 3 sites (0.0%)

Pattern: `cmp`

Sample site: `0x14038f42a`

```asm
0x14038f40a  2448            and al, 0x48
0x14038f40c  83e4f0          and esp, 0xfffffff0
0x14038f40f  4883ec08        sub rsp, 8
0x14038f413  e9d7e9d501      jmp 0x1420eddef
0x14038f418  e9d43ac8ff      jmp 0x140012ef1
0x14038f41d  e9413bc8ff      jmp 0x140012f63
0x14038f422  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x14038f42a  e834dcffff      call 0x14038d063 <-- VMENTER
0x14038f42f  48b8532af4a0f0545e48  movabs rax, 0x485e54f0a0f42a53
```

---

## #30: 3 sites (0.0%)

Pattern: `mov -> dec -> movsb -> and`

Sample site: `0x140393d59`

```asm
0x140393d39  93              xchg ebx, eax
0x140393d3a  93              xchg ebx, eax
0x140393d3b  caffe9          retf 0xe9ff
0x140393d3e  cf              iretd 
0x140393d3f  93              xchg ebx, eax
0x140393d40  caffe9          retf 0xe9ff
```

---

## #31: 3 sites (0.0%)

Pattern: `retf`

Sample site: `0x1403954b9`

```asm
0x140395499  ffe5            jmp rbp
0x14039549b  48c7c301000000  mov rbx, 1
0x1403954a2  e9e2ffffff      jmp 0x140395489
0x1403954a7  e90745cbff      jmp 0x1400499b3
0x1403954ac  e979871a00      jmp 0x14053dc2a
0x1403954b1  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403954b9  e8a57bffff      call 0x14038d063 <-- VMENTER
0x1403954be  48b8f57ee178d1564a93  movabs rax, 0x934a56d178e17ef5
```

---

## #32: 3 sites (0.0%)

Pattern: `pop -> retf`

Sample site: `0x140395759`

```asm
0x140395739  ff4883          dec dword ptr [rax - 0x7d]
0x14039573c  e4f0            in al, 0xf0
0x14039573e  4883ec08        sub rsp, 8
0x140395742  e97b69f901      jmp 0x14232c0c2
0x140395747  e9d358cbff      jmp 0x14004b01f
0x14039574c  e9e9d51a00      jmp 0x140542d3a
0x140395751  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x140395759  e8527bffff      call 0x14038d2b0 <-- VMENTER
0x14039575e  4883e4f0        and rsp, 0xfffffffffffffff0
0x140395762  4883ec08        sub rsp, 8
```

---

## #33: 3 sites (0.0%)

Pattern: `sar -> jmp -> lea`

Sample site: `0x1403a31db`

```asm
0x1403a31bb  0100            add dword ptr [rax], eax
0x1403a31bd  0000            add byte ptr [rax], al
0x1403a31bf  e9e2ffffff      jmp 0x1403a31a6
0x1403a31c4  e97944d1ff      jmp 0x1400b7642
0x1403a31c9  e9e444d1ff      jmp 0x1400b76b2
0x1403a31ce  e92045d1ff      jmp 0x1400b76f3
0x1403a31d3  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403a31db  e8839efeff      call 0x14038d063 <-- VMENTER
0x1403a31e0  48b8094601ee354c7e05  movabs rax, 0x57e4c35ee014609
```

---

## #34: 3 sites (0.0%)

Pattern: `push -> add -> movsb -> and`

Sample site: `0x1403b050f`

```asm
0x1403b04ef  655a            pop rdx
0x1403b04f1  51              push rcx
0x1403b04f2  00e9            add cl, ch
0x1403b04f4  98              cwde 
0x1403b04f5  7cd2            jl 0x1403b04c9
```

---

## #35: 3 sites (0.0%)

Pattern: `add -> or -> movsb -> and`

Sample site: `0x1403bc694`

```asm
```

---

## #36: 3 sites (0.0%)

Pattern: `sub -> sub -> movsb -> and`

Sample site: `0x1403c1dc9`

```asm
0x1403c1da9  4883ec08        sub rsp, 8
0x1403c1dad  e915414901      jmp 0x141855ec7
0x1403c1db2  e9242dddff      jmp 0x140194adb
0x1403c1db7  e95f2dddff      jmp 0x140194b1b
0x1403c1dbc  e99b2dddff      jmp 0x140194b5c
0x1403c1dc1  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403c1dc9  e895b2fcff      call 0x14038d063 <-- VMENTER
0x1403c1dce  48b86603c28aa626a457  movabs rax, 0x57a426a68ac20366
```

---

## #37: 3 sites (0.0%)

Pattern: `and`

Sample site: `0x1403d37b4`

```asm
0x1403d3794  2c93            sub al, 0x93
0x1403d3796  49890424        mov qword ptr [r12], rax
0x1403d379a  4883e4f0        and rsp, 0xfffffffffffffff0
0x1403d379e  4883ec08        sub rsp, 8
0x1403d37a2  e9e623d7ff      jmp 0x140145b8d
0x1403d37a7  e9efffe4ff      jmp 0x14022379b
0x1403d37ac  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403d37b4  e8aa98fbff      call 0x14038d063 <-- VMENTER
0x1403d37b9  48b8e2e991306749a443  movabs rax, 0x43a449673091e9e2
```

---

## #38: 3 sites (0.0%)

Pattern: `shl -> jmp -> lea`

Sample site: `0x1403eec00`

```asm
```

---

## #39: 3 sites (0.0%)

Pattern: `stc -> add -> movsb -> and`

Sample site: `0x1403fe186`

```asm
0x1403fe166  2448            and al, 0x48
0x1403fe168  83e4f0          and esp, 0xfffffff0
0x1403fe16b  4883ec08        sub rsp, 8
0x1403fe16f  e93fd2c4ff      jmp 0x14004b3b3
0x1403fe174  e95e50f900      jmp 0x1413931d7
0x1403fe179  e9a850f900      jmp 0x141393226
0x1403fe17e  488da42440feffff  lea rsp, [rsp - 0x1c0]
0x1403fe186  e8d8eef8ff      call 0x14038d063 <-- VMENTER
0x1403fe18b  48b8d62003a9893e41c5  movabs rax, 0xc5413e89a90320d6
```

---

## #40: 3 sites (0.0%)

Pattern: `rol -> jmp -> lea`

Sample site: `0x140400048`

```asm
```

---

