# Devirtualized pseudocode — chain bdll_1803ff2e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ff2e6` |
| seed | `0x41926010780d95a1` |
| insns_emulated | `4000` |
| expected_insns | `4445` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180a313e5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3384 |
| raw mem_writes | 3755 |
| stmts after lifting | 7139 |
| constant-only writes before fold | 5956 |
| constant-only writes after fold  | 5956 |
| byte-stores coalesced | 457 |
| stmts killed by DCE | 4476 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fea50
   rip = 0x180a313ec
```

## CSE common sub-expressions

```
    t1 = -(v10862)
    t2 = (v10889 - v10862)
    t3 = (v12110 - v12118)
    t4 = (v12130 + v12118)
    t5 = (v12142 + v12134)
    t6 = -(v12134)
    t7 = (v12184 + v12144)
    t8 = (v12216 - v12218)
    t9 = (v12220 - v12209)
   t10 = (v12238 + v12236)
   t11 = (v12312 + v12298)
   t12 = (v12341 - v12339)
   t13 = (v12360 + v12339)
   t14 = (v12549 - v12443)
   t15 = (v12004 - v12443)
   t16 = (v12443 + v12565)
   t17 = (v12569 - v12565)
   t18 = (v12600 + v12577)
   t19 = extract<63:56>(v2059)
   t20 = extract<55:48>(v2059)
   t21 = extract<47:40>(v2059)
   t22 = extract<39:32>(v2059)
   t23 = extract<31:24>(v2059)
   t24 = extract<23:16>(v2059)
   t25 = extract<15:8>(v2059)
   t26 = extract<63:56>(v2050)
   t27 = extract<55:48>(v2050)
   t28 = extract<47:40>(v2050)
   t29 = extract<39:32>(v2050)
   t30 = extract<31:24>(v2050)
   t31 = extract<23:16>(v2050)
   t32 = extract<15:8>(v2050)
   t33 = extract<63:56>(v2056)
   t34 = extract<55:48>(v2056)
   t35 = extract<47:40>(v2056)
   t36 = extract<39:32>(v2056)
   t37 = extract<31:24>(v2056)
   t38 = extract<23:16>(v2056)
   t39 = extract<15:8>(v2056)
   t40 = extract<63:56>(v2048)
   t41 = extract<55:48>(v2048)
   t42 = extract<47:40>(v2048)
   t43 = extract<39:32>(v2048)
   t44 = extract<31:24>(v2048)
   t45 = extract<23:16>(v2048)
   t46 = extract<15:8>(v2048)
   t47 = extract<63:56>(v2049)
   t48 = extract<55:48>(v2049)
   t49 = extract<47:40>(v2049)
   t50 = extract<39:32>(v2049)
   t51 = extract<31:24>(v2049)
   t52 = extract<23:16>(v2049)
   t53 = extract<15:8>(v2049)
   t54 = extract<63:56>(v2055)
   t55 = extract<55:48>(v2055)
   t56 = extract<47:40>(v2055)
   t57 = extract<39:32>(v2055)
   t58 = extract<31:24>(v2055)
   t59 = extract<23:16>(v2055)
   t60 = extract<15:8>(v2055)
   t61 = extract<63:56>(v2054)
   t62 = extract<55:48>(v2054)
   t63 = extract<47:40>(v2054)
   t64 = extract<39:32>(v2054)
   t65 = extract<31:24>(v2054)
   t66 = extract<23:16>(v2054)
   t67 = extract<15:8>(v2054)
   t68 = extract<63:56>(v2051)
   t69 = extract<55:48>(v2051)
   t70 = extract<47:40>(v2051)
   t71 = extract<39:32>(v2051)
   t72 = extract<31:24>(v2051)
   t73 = extract<23:16>(v2051)
   t74 = extract<15:8>(v2051)
   t75 = extract<63:56>(v2247)
   t76 = extract<55:48>(v2247)
   t77 = extract<47:40>(v2247)
   t78 = extract<39:32>(v2247)
   t79 = extract<31:24>(v2247)
   t80 = extract<23:16>(v2247)
   t81 = extract<15:8>(v2247)
   t82 = extract<63:56>(v2058)
   t83 = extract<55:48>(v2058)
   t84 = extract<47:40>(v2058)
   t85 = extract<39:32>(v2058)
   t86 = extract<31:24>(v2058)
   t87 = extract<23:16>(v2058)
   t88 = extract<15:8>(v2058)
   t89 = extract<63:56>(v2053)
   t90 = extract<55:48>(v2053)
   t91 = extract<47:40>(v2053)
   t92 = extract<39:32>(v2053)
   t93 = extract<31:24>(v2053)
   t94 = extract<23:16>(v2053)
   t95 = extract<15:8>(v2053)
   t96 = extract<63:56>(v2057)
   t97 = extract<55:48>(v2057)
   t98 = extract<47:40>(v2057)
   t99 = extract<39:32>(v2057)
  t100 = extract<31:24>(v2057)
  t101 = extract<23:16>(v2057)
  t102 = extract<15:8>(v2057)
  t103 = extract<63:56>(v3650)
  t104 = extract<55:48>(v3650)
  t105 = extract<47:40>(v3650)
  t106 = extract<39:32>(v3650)
  t107 = extract<31:24>(v3650)
  t108 = extract<23:16>(v3650)
  t109 = extract<15:8>(v3650)
  t110 = extract<63:56>(v3663)
  t111 = extract<55:48>(v3663)
  t112 = extract<47:40>(v3663)
  t113 = extract<39:32>(v3663)
  t114 = extract<31:24>(v3663)
  t115 = extract<23:16>(v3663)
  t116 = extract<15:8>(v3663)
  t117 = extract<63:56>(v3691)
  t118 = extract<55:48>(v3691)
  t119 = extract<47:40>(v3691)
  t120 = extract<39:32>(v3691)
  t121 = extract<31:24>(v3691)
  t122 = extract<23:16>(v3691)
  t123 = extract<15:8>(v3691)
  t124 = extract<63:56>(v3704)
  t125 = extract<55:48>(v3704)
  t126 = extract<47:40>(v3704)
  t127 = extract<39:32>(v3704)
  t128 = extract<31:24>(v3704)
  t129 = extract<23:16>(v3704)
  t130 = extract<15:8>(v3704)
  t131 = extract<63:56>(v3717)
  t132 = extract<55:48>(v3717)
  t133 = extract<47:40>(v3717)
  t134 = extract<39:32>(v3717)
  t135 = extract<31:24>(v3717)
  t136 = extract<23:16>(v3717)
  t137 = extract<15:8>(v3717)
  t138 = extract<63:56>(v3730)
  t139 = extract<55:48>(v3730)
  t140 = extract<47:40>(v3730)
  t141 = extract<39:32>(v3730)
  t142 = extract<31:24>(v3730)
  t143 = extract<23:16>(v3730)
  t144 = extract<15:8>(v3730)
  t145 = extract<63:56>(v3743)
  t146 = extract<55:48>(v3743)
  t147 = extract<47:40>(v3743)
  t148 = extract<39:32>(v3743)
  t149 = extract<31:24>(v3743)
  t150 = extract<23:16>(v3743)
  t151 = extract<15:8>(v3743)
  t152 = extract<63:56>(v3756)
  t153 = extract<55:48>(v3756)
  t154 = extract<47:40>(v3756)
  t155 = extract<39:32>(v3756)
  t156 = extract<31:24>(v3756)
  t157 = extract<23:16>(v3756)
  t158 = extract<15:8>(v3756)
  t159 = extract<63:56>(v3769)
  t160 = extract<55:48>(v3769)
  t161 = extract<47:40>(v3769)
  t162 = extract<39:32>(v3769)
  t163 = extract<31:24>(v3769)
  t164 = extract<23:16>(v3769)
  t165 = extract<15:8>(v3769)
  t166 = extract<63:56>(v10872)
  t167 = extract<55:48>(v10872)
  t168 = extract<47:40>(v10872)
  t169 = extract<39:32>(v10872)
  t170 = extract<31:24>(v10872)
  t171 = extract<23:16>(v10872)
  t172 = extract<15:8>(v10872)
  t173 = extract<63:56>(v10891)
  t174 = extract<55:48>(v10891)
  t175 = extract<47:40>(v10891)
  t176 = extract<39:32>(v10891)
  t177 = extract<31:24>(v10891)
  t178 = extract<23:16>(v10891)
  t179 = extract<15:8>(v10891)
  t180 = extract<63:56>(v12188)
  t181 = extract<55:48>(v12188)
  t182 = extract<47:40>(v12188)
  t183 = extract<39:32>(v12188)
  t184 = extract<31:24>(v12188)
  t185 = extract<23:16>(v12188)
  t186 = extract<15:8>(v12188)
  t187 = extract<63:56>(v12320)
  t188 = extract<55:48>(v12320)
  t189 = extract<47:40>(v12320)
  t190 = extract<39:32>(v12320)
  t191 = extract<31:24>(v12320)
  t192 = extract<23:16>(v12320)
  t193 = extract<15:8>(v12320)
  t194 = extract<63:56>(v12604)
  t195 = extract<55:48>(v12604)
  t196 = extract<47:40>(v12604)
  t197 = extract<39:32>(v12604)
  t198 = extract<31:24>(v12604)
  t199 = extract<23:16>(v12604)
  t200 = extract<15:8>(v12604)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18095603e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a2d414: mov rbp, rsp
    rbp = v2770;

    // 0x180a2d417: sub rsp, 0x3e0
    rsp = 0x7fff001fea50;

    // 0x180a2d425: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180a2d42d: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180a2d435: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180a2d44a: mov r8, rax
    r8 = v2809;

    // 0x180a2d44d: xor r8, rdi
    r8 = v2811;

    // 0x180a2d454: mov rcx, r8
    rcx = v2822;

    // 0x180a2d45b: mov rsi, r8
    rsi = v2822;

    // 0x180a2d483: mov r8, rax
    r8 = v2809;

    // 0x180a2d486: xor r8, r9
    r8 = v2871;

    // 0x180a2d48d: mov rcx, r8
    rcx = v2882;

    // 0x180a2d494: mov rdi, r8
    rdi = v2882;

    // 0x180a2d4b2: mov r9, rax
    r9 = v2809;

    // 0x180a2d4b5: xor r9, r8
    r9 = v2929;

    // 0x180a2d4bc: mov rcx, r9
    rcx = v2940;

    // 0x180a2d4c3: mov r10, r9
    r10 = v2940;

    // 0x180a2d4e7: mov rdi, rcx
    rdi = v2987;

    // 0x180a2d514: or rcx, r11
    rcx = v2971;

    // 0x180a2d525: mov r11, rax
    r11 = v2809;

    // 0x180a2d528: xor r11, r10
    r11 = v3052;

    // 0x180a2d52f: mov rcx, r11
    rcx = v3063;

    // 0x180a2d536: mov r14, r11
    r14 = v3063;

    // 0x180a2d56d: imul rcx, rsi
    rcx = v3131;

    // 0x180a2d571: mov r14, rsi
    r14 = v3144;

    // 0x180a2d5cb: imul r8, r9
    r8 = v3257;

    // 0x180a2d5d9: mov r10, r15
    r10 = v2805;

    // 0x180a2d5dc: xor r10, r9
    r10 = v3285;

    // 0x180a2d5e3: mov rcx, r10
    rcx = v3296;

    // 0x180a2d5ea: mov rbx, r10
    rbx = v3296;

    // 0x180a2d608: mov r9, r15
    r9 = v2805;

    // 0x180a2d60b: xor r9, r8
    r9 = v3344;

    // 0x180a2d612: mov rcx, r9
    rcx = v3355;

    // 0x180a2d619: mov r10, r9
    r10 = v3355;

    // 0x180a2d644: mov r10, r15
    r10 = v2805;

    // 0x180a2d64e: xor r10, r9
    r10 = v3411;

    // 0x180a2d655: mov rcx, r10
    rcx = v3433;

    // 0x180a2d65c: mov r11, r10
    r11 = v3433;

    // 0x180a2d670: mov r12, rbx
    r12 = v3340;

    // 0x180a2d699: mov r9, r15
    r9 = v2805;

    // 0x180a2d69c: xor r9, r8
    r9 = v3518;

    // 0x180a2d6a3: mov rcx, r9
    rcx = v3529;

    // 0x180a2d6aa: mov r10, r9
    r10 = v3529;

    // 0x180a2d6df: mov r12, qword ptr [rbp - 0x230]
    r12 = v2673;

    // 0x180a2d6fd: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180a2d709: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180a2d714: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180a2d720: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180a2d73a: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180a2d743: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180a2d752: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180a2d761: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180a2d770: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180a2d77f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180a2d78e: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180a2d7d3: mov r9, qword ptr [rbp - 8]
    r9 = v2807;

    // 0x180a2d7ee: imul r8, r14
    r8 = v3850;

    // 0x180a2d7fb: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v3226;

    // 0x180a2d802: imul rdx, r14
    rdx = v3864;

    // 0x180a2d824: mov rdx, r13
    rdx = v2803;

    // 0x180a2d827: mov rsi, r13
    rsi = v2803;

    // 0x180a2d884: mov rsi, rax
    rsi = v2809;

    // 0x180a2d887: xor rsi, r9
    rsi = v4034;

    // 0x180a2d88e: mov rcx, rsi
    rcx = v4045;

    // 0x180a2d895: mov r8, rsi
    r8 = v4045;

    // 0x180a2d8ac: mov r11, rax
    r11 = v2809;

    // 0x180a2d8af: xor r11, r10
    r11 = v4081;

    // 0x180a2d8b6: mov rcx, r11
    rcx = v4092;

    // 0x180a2d8bd: mov rsi, r11
    rsi = v4092;

    // 0x180a2d8df: mov rbx, rax
    rbx = v2809;

    // 0x180a2d8e2: xor rbx, r11
    rbx = v4143;

    // 0x180a2d8e9: mov rcx, rbx
    rcx = v4154;

    // 0x180a2d8f0: mov r10, rbx
    r10 = v4154;

    // 0x180a2d91b: xor rax, r11
    rax = v4210;

    // 0x180a2d922: mov rcx, rax
    rcx = v4219;

    // 0x180a2d929: mov r8, rax
    r8 = v4219;

    // 0x180a2d94a: imul rdx, r14
    rdx = v3978;

    // 0x180a2d974: movdqu xmm0, xmmword ptr [rdx + r12]
    zmm0 = 0x0;

    // 0x180a2d97a: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x180a2d998: mov rsi, r15
    rsi = v3689;

    // 0x180a2d9b0: mov r12, rcx
    r12 = v4376;

    // 0x180a2d9b8: mov rdi, r15
    rdi = v3689;

    // 0x180a2d9c0: mov r11, rcx
    r11 = v4411;

    // 0x180a2da1a: mov r9, r15
    r9 = v3689;

    // 0x180a2da21: mov r15, r9
    r15 = v4559;

    // 0x180a2da2b: mov r9, rax
    r9 = v4442;

    // 0x180a2da96: mov r9, rdx
    r9 = v4734;

    // 0x180a2da99: xor r9, r8
    r9 = v4741;

    // 0x180a2daa0: mov rcx, r9
    rcx = v4752;

    // 0x180a2daa7: mov rsi, r9
    rsi = v4752;

    // 0x180a2dabe: mov r10, rdx
    r10 = v4734;

    // 0x180a2dac1: xor r10, r9
    r10 = v4788;

    // 0x180a2dac8: mov rcx, r10
    rcx = v4799;

    // 0x180a2dacf: mov r11, r10
    r11 = v4799;

    // 0x180a2db07: mov r9, rdx
    r9 = v4734;

    // 0x180a2db0a: xor r9, r8
    r9 = v4866;

    // 0x180a2db11: mov rcx, r9
    rcx = v4877;

    // 0x180a2db18: mov r10, r9
    r10 = v4877;

    // 0x180a2db4e: xor rdx, r8
    rdx = v4940;

    // 0x180a2db55: mov rcx, rdx
    rcx = v4949;

    // 0x180a2db5c: mov r9, rdx
    r9 = v4949;

    // 0x180a2db9e: mov rdx, rdi
    rdx = v4409;

    // 0x180a2dba7: mov rsi, rdx
    rsi = v5050;

    // 0x180a2dbbc: mov rcx, rax
    rcx = v4442;

    // 0x180a2dbca: mov rcx, r12
    rcx = v4398;

    // 0x180a2dbe2: mov rsi, rdi
    rsi = v4409;

    // 0x180a2dbf3: mov r10, rsi
    r10 = v5170;

    // 0x180a2dc0a: mov rcx, rax
    rcx = v4442;

    // 0x180a2dc18: mov r8, r12
    r8 = v4398;

    // 0x180a2dc1b: mov r11, r12
    r11 = v4398;

    // 0x180a2dc52: mov r13, qword ptr [rbp - 0x100]
    r13 = v3676;

    // 0x180a2dc67: mov r12, rdi
    r12 = v5337;

    // 0x180a2dc90: mov rdi, rax
    rdi = v5406;

    // 0x180a2dcf4: mov r9, rdx
    r9 = v5552;

    // 0x180a2dcf7: xor r9, r8
    r9 = v5559;

    // 0x180a2dcfe: mov rcx, r9
    rcx = v5570;

    // 0x180a2dd05: mov rsi, r9
    rsi = v5570;

    // 0x180a2dd1c: mov r11, rdx
    r11 = v5552;

    // 0x180a2dd1f: xor r11, r10
    r11 = v5606;

    // 0x180a2dd26: mov rcx, r11
    rcx = v5617;

    // 0x180a2dd2d: mov r9, r11
    r9 = v5617;

    // 0x180a2dd4f: mov r11, rdx
    r11 = v5552;

    // 0x180a2dd52: xor r11, r10
    r11 = v5668;

    // 0x180a2dd59: mov rcx, r11
    rcx = v5679;

    // 0x180a2dd60: mov rbx, r11
    rbx = v5679;

    // 0x180a2dd95: mov r11, r9
    r11 = v5752;

    // 0x180a2dda9: xor rdx, r9
    rdx = v5767;

    // 0x180a2ddb0: mov rcx, rdx
    rcx = v5776;

    // 0x180a2ddb7: mov r10, rdx
    r10 = v5776;

    // 0x180a2ddd8: or rcx, r8
    rcx = v5710;

    // 0x180a2dde9: mov r15, r11
    r15 = v5850;

    // 0x180a2ddec: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5092;

    // 0x180a2de05: mov r8, r13
    r8 = v5319;

    // 0x180a2de13: mov rdx, qword ptr [rbp - 8]
    rdx = v2807;

    // 0x180a2de35: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5210;

    // 0x180a2dead: mov r10, rsi
    r10 = v6100;

    // 0x180a2deb0: xor r10, r9
    r10 = v6107;

    // 0x180a2deb7: mov rcx, r10
    rcx = v6118;

    // 0x180a2debe: mov r8, r10
    r8 = v6118;

    // 0x180a2ded2: mov rbx, rsi
    rbx = v6100;

    // 0x180a2ded5: xor rbx, r11
    rbx = v6147;

    // 0x180a2dedc: mov rcx, rbx
    rcx = v6158;

    // 0x180a2dee3: mov r14, rbx
    r14 = v6158;

    // 0x180a2df1d: mov r10, rsi
    r10 = v6100;

    // 0x180a2df20: xor r10, r9
    r10 = v6232;

    // 0x180a2df27: mov rcx, r10
    rcx = v6243;

    // 0x180a2df2e: mov r11, r10
    r11 = v6243;

    // 0x180a2df64: xor rsi, r9
    rsi = v6316;

    // 0x180a2df6b: mov rcx, rsi
    rcx = v6325;

    // 0x180a2df72: mov r10, rsi
    r10 = v6325;

    // 0x180a2dfa5: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4442;

    // 0x180a2dfc2: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4446;

    // 0x180a2e038: mov r9, rsi
    r9 = v6608;

    // 0x180a2e03b: xor r9, r8
    r9 = v6615;

    // 0x180a2e042: mov rcx, r9
    rcx = v6626;

    // 0x180a2e049: mov rdx, r9
    rdx = v6626;

    // 0x180a2e064: mov r9, rsi
    r9 = v6608;

    // 0x180a2e067: xor r9, r8
    r9 = v6666;

    // 0x180a2e06e: mov rcx, r9
    rcx = v6677;

    // 0x180a2e075: mov r10, r9
    r10 = v6677;

    // 0x180a2e0ab: mov r9, rsi
    r9 = v6608;

    // 0x180a2e0ae: xor r9, r8
    r9 = v6750;

    // 0x180a2e0b5: mov rcx, r9
    rcx = v6761;

    // 0x180a2e0bc: mov r10, r9
    r10 = v6761;

    // 0x180a2e0f0: xor rsi, r8
    rsi = v6824;

    // 0x180a2e0f7: mov rcx, rsi
    rcx = v6833;

    // 0x180a2e0fe: mov r9, rsi
    r9 = v6833;

    // 0x180a2e130: mov rax, qword ptr [rbp - 0xd8]
    rax = v5030;

    // 0x180a2e137: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4345;

    // 0x180a2e147: mov rax, rcx
    rax = v6918;

    // 0x180a2e1b6: mov rdx, rcx
    rdx = v7131;

    // 0x180a2e1b9: mov r8, rcx
    r8 = v7131;

    // 0x180a2e1bc: xor rdx, rax
    rdx = v7133;

    // 0x180a2e1c3: mov rcx, rdx
    rcx = v7146;

    // 0x180a2e1ca: mov rsi, rdx
    rsi = v7146;

    // 0x180a2e1db: mov rdi, rsi
    rdi = v7182;

    // 0x180a2e1de: mov rax, r8
    rax = v7137;

    // 0x180a2e1eb: xor rax, rsi
    rax = v7190;

    // 0x180a2e1f2: mov rcx, rax
    rcx = v7199;

    // 0x180a2e1f9: mov rdx, rax
    rdx = v7199;

    // 0x180a2e232: mov rsi, r8
    rsi = v7137;

    // 0x180a2e235: mov r9, r8
    r9 = v7137;

    // 0x180a2e23f: xor rsi, rdx
    rsi = v7273;

    // 0x180a2e246: mov rcx, rsi
    rcx = v7297;

    // 0x180a2e24d: mov r10, rsi
    r10 = v7297;

    // 0x180a2e261: mov r8, rdi
    r8 = v7186;

    // 0x180a2e295: mov rsi, r9
    rsi = v7277;

    // 0x180a2e298: xor rsi, rdx
    rsi = v7394;

    // 0x180a2e29f: mov rcx, rsi
    rcx = v7405;

    // 0x180a2e2a6: mov r10, rsi
    r10 = v7405;

    // 0x180a2e2e4: imul rcx, qword ptr [rbp - 0xf8]
    rcx = v4015;

    // 0x180a2e2f3: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3226;

    // 0x180a2e2fa: imul rcx, r8
    rcx = v7503;

    // 0x180a2e316: mov r11, qword ptr [rbp - 0x48]
    r11 = v2995;

    // 0x180a2e327: mov r12, rcx
    r12 = v7519;

    // 0x180a2e32a: mov r9, rcx
    r9 = v7519;

    // 0x180a2e32d: xor r12, r15
    r12 = v7540;

    // 0x180a2e334: mov rcx, r12
    rcx = v7553;

    // 0x180a2e33b: mov r14, r12
    r14 = v7553;

    // 0x180a2e363: mov r12, r9
    r12 = v7544;

    // 0x180a2e366: xor r12, r15
    r12 = v7603;

    // 0x180a2e36d: mov rcx, r12
    rcx = v7614;

    // 0x180a2e374: mov r11, r12
    r11 = v7614;

    // 0x180a2e39f: mov r13, r9
    r13 = v7544;

    // 0x180a2e3a9: xor r13, r14
    r13 = v7670;

    // 0x180a2e3b0: mov rcx, r13
    rcx = v7692;

    // 0x180a2e3b7: mov r12, r13
    r12 = v7692;

    // 0x180a2e3db: or rcx, r15
    rcx = v7663;

    // 0x180a2e3ec: mov r12, r9
    r12 = v7544;

    // 0x180a2e3ef: xor r12, r15
    r12 = v7764;

    // 0x180a2e3f6: mov rcx, r12
    rcx = v7775;

    // 0x180a2e3fd: mov r13, r12
    r13 = v7775;

    // 0x180a2e42a: or rdx, rax
    rdx = v7255;

    // 0x180a2e448: or r11, rcx
    r11 = v7841;

    // 0x180a2e44b: mov rbx, r11
    rbx = v7893;

    // 0x180a2e44e: mov r9, rdi
    r9 = v7381;

    // 0x180a2e458: or rbx, rdi
    rbx = v7900;

    // 0x180a2e45b: imul r10, rbx
    r10 = v7584;

    // 0x180a2e462: mov rdx, r8
    rdx = v7511;

    // 0x180a2e465: imul rax, r8
    rax = v7926;

    // 0x180a2e474: mov rax, rsi
    rax = v7942;

    // 0x180a2e47f: mov r10, rsi
    r10 = v7942;

    // 0x180a2e49c: or rsi, rcx
    rsi = v7959;

    // 0x180a2e4a6: mov rcx, rdi
    rcx = v7998;

    // 0x180a2e4af: imul rcx, rbx
    rcx = v8002;

    // 0x180a2e4b6: imul rcx, rdx
    rcx = v8022;

    // 0x180a2e4cc: or rax, rsi
    rax = v8036;

    // 0x180a2e4cf: mov rsi, rdi
    rsi = v7998;

    // 0x180a2e4d8: imul rsi, rbx
    rsi = v8075;

    // 0x180a2e4df: mov rax, r8
    rax = v7940;

    // 0x180a2e4ed: imul rsi, rdx
    rsi = v8095;

    // 0x180a2e4fc: mov r14, r10
    r14 = v7955;

    // 0x180a2e502: sub rdi, r10
    rdi = v7998;

    // 0x180a2e505: mov rax, r8
    rax = v8105;

    // 0x180a2e50b: mov rsi, rcx
    rsi = v8122;

    // 0x180a2e514: mov r10, r8
    r10 = v8105;

    // 0x180a2e517: sub r10, rcx
    r10 = v8179;

    // 0x180a2e53e: or r13, r10
    r13 = v8203;

    // 0x180a2e541: mov r10, r13
    r10 = v8259;

    // 0x180a2e54e: xor r10, rax
    r10 = v8268;

    // 0x180a2e555: mov rcx, r10
    rcx = v8277;

    // 0x180a2e55c: mov rsi, r10
    rsi = v8277;

    // 0x180a2e570: mov r15, r13
    r15 = v8259;

    // 0x180a2e573: xor r15, rdx
    r15 = v8306;

    // 0x180a2e57a: mov rcx, r15
    rcx = v8317;

    // 0x180a2e581: mov r12, r15
    r12 = v8317;

    // 0x180a2e5ca: mov r15, r13
    r15 = v8259;

    // 0x180a2e5cd: xor r15, r10
    r15 = v8421;

    // 0x180a2e5d4: mov rcx, r15
    rcx = v8432;

    // 0x180a2e5db: mov r12, r15
    r12 = v8432;

    // 0x180a2e60e: mov rax, r15
    rax = v8512;

    // 0x180a2e622: mov r15, r13
    r15 = v8259;

    // 0x180a2e625: xor r15, r10
    r15 = v8527;

    // 0x180a2e62c: mov rcx, r15
    rcx = v8538;

    // 0x180a2e633: mov r12, r15
    r12 = v8538;

    // 0x180a2e671: or rcx, rax
    rcx = v8514;

    // 0x180a2e67b: or r11, rdx
    r11 = v7893;

    // 0x180a2e67e: or r11, rcx
    r11 = v8644;

    // 0x180a2e681: or r11, r9
    r11 = v8651;

    // 0x180a2e684: imul rdi, r11
    rdi = v8145;

    // 0x180a2e68b: mov rax, rdi
    rax = v8669;

    // 0x180a2e698: mov r15, qword ptr [rbp - 8]
    r15 = v2807;

    // 0x180a2e69f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2995;

    // 0x180a2e6a3: mov r10, rdx
    r10 = v8690;

    // 0x180a2e6b6: imul r14, r11
    r14 = v8704;

    // 0x180a2e6ba: mov r9, qword ptr [rbp - 0x30]
    r9 = v3949;

    // 0x180a2e6d1: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3226;

    // 0x180a2e6d8: imul rax, rcx
    rax = v8677;

    // 0x180a2e6e7: imul r10, rcx
    r10 = v8736;

    // 0x180a2e6fb: mov r10, rdi
    r10 = v8752;

    // 0x180a2e70e: mov r11, qword ptr [rbp - 0x2c8]
    r11 = v8105;

    // 0x180a2e715: sub r11, rdi
    r11 = v8805;

    // 0x180a2e735: or r8, r11
    r8 = v8822;

    // 0x180a2e747: mov r11, r8
    r11 = v8894;

    // 0x180a2e74d: mov r10, r8
    r10 = v8894;

    // 0x180a2e76d: sub r11, r15
    r11 = v8938;

    // 0x180a2e777: add r12, r11
    r12 = v8945;

    // 0x180a2e77a: mov r15, r14
    r15 = v8932;

    // 0x180a2e781: add r14, r12
    r14 = v8957;

    // 0x180a2e78b: mov r10, r11
    r10 = v8982;

    // 0x180a2e79d: add rdi, r11
    rdi = v8988;

    // 0x180a2e7a0: add rdi, r14
    rdi = v8974;

    // 0x180a2e7a7: add r10, rcx
    r10 = v8928;

    // 0x180a2e7b4: mov r12, r10
    r12 = v9029;

    // 0x180a2e7cc: mov r11, r8
    r11 = v9068;

    // 0x180a2e7e5: mov rcx, rax
    rcx = v9110;

    // 0x180a2e83c: mov r8, qword ptr [rbp - 8]
    r8 = v2807;

    // 0x180a2e880: imul rdi, r10
    rdi = v9265;

    // 0x180a2e897: imul r10, rbx
    r10 = v9319;

    // 0x180a2e8bf: mov rdi, qword ptr [rbp - 0x2e0]
    rdi = v2805;

    // 0x180a2e8c6: xor rdi, rdx
    rdi = v9376;

    // 0x180a2e8cd: mov rcx, rdi
    rcx = v9387;

    // 0x180a2e8d4: mov r9, rdi
    r9 = v9387;

    // 0x180a2e912: sub rdx, r10
    rdx = v9459;

    // 0x180a2e915: imul rdx, qword ptr [rbp - 0x250]
    rdx = v9461;

    // 0x180a2e927: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v7137;

    // 0x180a2e92e: xor r9, r15
    r9 = v9473;

    // 0x180a2e935: mov rcx, r9
    rcx = v9484;

    // 0x180a2e93c: mov rdi, r9
    rdi = v9484;

    // 0x180a2e946: add rdx, r10
    rdx = v9469;

    // 0x180a2e957: mov r9, r8
    r9 = v9237;

    // 0x180a2e95d: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3226;

    // 0x180a2e97b: imul r10, rcx
    r10 = v9565;

    // 0x180a2e986: mov rcx, rdi
    rcx = v9532;

    // 0x180a2e9bb: xor r13, r15
    r13 = v9650;

    // 0x180a2e9c2: mov rcx, r13
    rcx = v9659;

    // 0x180a2e9c9: mov rbx, r13
    rbx = v9659;

    // 0x180a2e9f2: mov r9, qword ptr [rbp - 0x2c0]
    r9 = v7477;

    // 0x180a2ea03: imul r11, r8
    r11 = v9608;

    // 0x180a2ea25: add rcx, qword ptr [rbp - 0x1c8]
    rcx = v7544;

    // 0x180a2ea3a: or rsi, rcx
    rsi = v9801;

    // 0x180a2ea3d: mov rdi, rsi
    rdi = v9825;

    // 0x180a2ea4a: xor rdi, rax
    rdi = v9834;

    // 0x180a2ea51: mov rcx, rdi
    rcx = v9843;

    // 0x180a2ea58: mov rbx, rdi
    rbx = v9843;

    // 0x180a2ea6f: mov r15, rsi
    r15 = v9825;

    // 0x180a2ea72: xor r15, rdi
    r15 = v9879;

    // 0x180a2ea79: mov rcx, r15
    rcx = v9890;

    // 0x180a2ea80: mov r13, r15
    r13 = v9890;

    // 0x180a2ea95: mov rax, qword ptr [rbp - 0x240]
    rax = v9216;

    // 0x180a2eaa0: add rax, qword ptr [rbp - 0x2b8]
    rax = v9188;

    // 0x180a2eaae: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3226;

    // 0x180a2eab5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9357;

    // 0x180a2eab9: imul rcx, rax
    rcx = v9964;

    // 0x180a2eac1: mov r12, r10
    r12 = v9588;

    // 0x180a2ead1: imul r8, r14
    r8 = v9777;

    // 0x180a2eaeb: mov r9, rdi
    r9 = v10037;

    // 0x180a2eaff: mov r10, rsi
    r10 = v9825;

    // 0x180a2eb02: xor r10, rdi
    r10 = v10052;

    // 0x180a2eb09: mov rcx, r10
    rcx = v10063;

    // 0x180a2eb10: mov r15, r10
    r15 = v10063;

    // 0x180a2eb46: mov r10, rsi
    r10 = v9825;

    // 0x180a2eb49: xor r10, rdi
    r10 = v10126;

    // 0x180a2eb50: mov rcx, r10
    rcx = v10137;

    // 0x180a2eb57: mov r15, r10
    r15 = v10137;

    // 0x180a2eb99: xor rsi, rdi
    rsi = v10228;

    // 0x180a2eba0: mov rcx, rsi
    rcx = v10237;

    // 0x180a2eba7: mov rax, rsi
    rax = v10237;

    // 0x180a2ebea: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v7955;

    // 0x180a2ebf1: mov r12, rsi
    r12 = v10336;

    // 0x180a2ebf4: xor r12, r15
    r12 = v10334;

    // 0x180a2ebfb: mov rcx, r12
    rcx = v10347;

    // 0x180a2ec02: mov rdi, r12
    rdi = v10347;

    // 0x180a2ec09: shr rdi, cl
    rdi = v10362;

    // 0x180a2ec19: mov r12, rsi
    r12 = v10336;

    // 0x180a2ec1c: xor r12, r13
    r12 = v10383;

    // 0x180a2ec23: mov rcx, r12
    rcx = v10394;

    // 0x180a2ec2a: mov rax, r12
    rax = v10394;

    // 0x180a2ec4c: mov r12, rsi
    r12 = v10336;

    // 0x180a2ec4f: xor r12, r15
    r12 = v10445;

    // 0x180a2ec56: mov rcx, r12
    rcx = v10456;

    // 0x180a2ec5d: mov r13, r12
    r13 = v10456;

    // 0x180a2ec99: imul rbx, r9
    rbx = v10326;

    // 0x180a2ecae: mov r15, rsi
    r15 = v10336;

    // 0x180a2ecb1: xor r15, r10
    r15 = v10554;

    // 0x180a2ecb8: mov rcx, r15
    rcx = v10565;

    // 0x180a2ecbf: mov r12, r15
    r12 = v10565;

    // 0x180a2ecf8: mov r15, rsi
    r15 = v10336;

    // 0x180a2ecfb: xor r15, r10
    r15 = v10638;

    // 0x180a2ed02: mov rcx, r15
    rcx = v10649;

    // 0x180a2ed09: mov r12, r15
    r12 = v10649;

    // 0x180a2ed2e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9573;

    // 0x180a2ed70: add rcx, rax
    rcx = v10802;

    // 0x180a2ed7a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9068;

    // 0x180a2ed81: mov r9, rcx
    r9 = v10833;

    // 0x180a2ed88: mov rdi, qword ptr [rbp - 0x130]
    rdi = v9122;

    // 0x180a2ed97: mov rax, qword ptr [rbp - 0xc8]
    rax = v3650;

    // 0x180a2ed9e: sub rsi, rax
    rsi = t1;

    // 0x180a2eda1: imul rsi, qword ptr [rbp - 0x198]
    rsi = v10864;

    // 0x180a2edb0: mov r8, qword ptr [rbp - 0x200]
    r8 = v9943;

    // 0x180a2edb7: mov rdx, r8
    rdx = v10887;

    // 0x180a2edba: sub rdx, rax
    rdx = t2;

    // 0x180a2edc4: mov r12, rcx
    r12 = v10833;

    // 0x180a2edc7: mov r11, rcx
    r11 = v10833;

    // 0x180a2edcd: mov rax, r12
    rax = v10914;

    // 0x180a2eddd: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v9055;

    // 0x180a2ede4: add rcx, r12
    rcx = v10914;

    // 0x180a2ee08: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9168;

    // 0x180a2ee11: mov r15, rdx
    r15 = v10998;

    // 0x180a2ee14: mov rsi, rdx
    rsi = v10998;

    // 0x180a2ee22: or r15, rcx
    r15 = v10953;

    // 0x180a2ee25: mov rcx, r15
    rcx = v11028;

    // 0x180a2ee39: mov rax, qword ptr [rbp - 0x240]
    rax = v9216;

    // 0x180a2ee57: mov rsi, rdi
    rsi = v10844;

    // 0x180a2ee5e: or rsi, r11
    rsi = v10912;

    // 0x180a2ee72: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x180a2ee8b: mov rdi, rsi
    rdi = v11187;

    // 0x180a2ee8e: xor rdi, r8
    rdi = v11194;

    // 0x180a2ee95: mov rcx, rdi
    rcx = v11205;

    // 0x180a2ee9c: mov rax, rdi
    rax = v11205;

    // 0x180a2eeba: mov rdi, rsi
    rdi = v11187;

    // 0x180a2eebd: xor rdi, r8
    rdi = v11252;

    // 0x180a2eec4: mov rcx, rdi
    rcx = v11263;

    // 0x180a2eecb: mov rdx, rdi
    rdx = v11263;

    // 0x180a2eef6: mov r14, rsi
    r14 = v11187;

    // 0x180a2eef9: xor r14, rax
    r14 = v11319;

    // 0x180a2ef00: mov rcx, r14
    rcx = v11330;

    // 0x180a2ef07: mov rdi, r14
    rdi = v11330;

    // 0x180a2ef32: xor rsi, rdi
    rsi = v11386;

    // 0x180a2ef39: mov rcx, rsi
    rcx = v11395;

    // 0x180a2ef40: mov r14, rsi
    r14 = v11395;

    // 0x180a2ef84: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11037;

    // 0x180a2ef90: mov r13, qword ptr [rbp - 0x88]
    r13 = v10891;

    // 0x180a2ef97: add r13, rcx
    r13 = v11527;

    // 0x180a2efa4: add rax, qword ptr [rbp - 0x298]
    rax = v11537;

    // 0x180a2efd1: mov r10, qword ptr [rbp - 0x130]
    r10 = v9122;

    // 0x180a2efeb: sub rax, r12
    rax = v11612;

    // 0x180a2f027: mov rdx, r15
    rdx = v11028;

    // 0x180a2f02a: xor rdx, rsi
    rdx = v11721;

    // 0x180a2f031: mov rcx, rdx
    rcx = v11732;

    // 0x180a2f038: mov rdi, rdx
    rdi = v11732;

    // 0x180a2f04f: mov r9, r15
    r9 = v11028;

    // 0x180a2f052: xor r9, r8
    r9 = v11768;

    // 0x180a2f059: mov rcx, r9
    rcx = v11779;

    // 0x180a2f060: mov rdx, r9
    rdx = v11779;

    // 0x180a2f082: mov r8, r15
    r8 = v11028;

    // 0x180a2f085: xor r8, rsi
    r8 = v11830;

    // 0x180a2f08c: mov rcx, r8
    rcx = v11841;

    // 0x180a2f093: mov r9, r8
    r9 = v11841;

    // 0x180a2f0ce: xor r15, rdi
    r15 = v11913;

    // 0x180a2f0d5: mov rcx, r15
    rcx = v11922;

    // 0x180a2f0dc: mov r8, r15
    r8 = v11922;

    // 0x180a2f100: mov rsi, qword ptr [rbp - 0x200]
    rsi = v9943;

    // 0x180a2f10e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8754;

    // 0x180a2f119: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9966;

    // 0x180a2f11d: mov rcx, qword ptr [rdx + rcx]
    rcx = v11985;

    // 0x180a2f13a: mov r11, qword ptr [rbp - 8]
    r11 = v2807;

    // 0x180a2f144: sub rax, qword ptr [rbp - 0x30]
    rax = v12042;

    // 0x180a2f171: add r9, r13
    r9 = v11529;

    // 0x180a2f174: mov rax, qword ptr [rbp - 0x90]
    rax = v10872;

    // 0x180a2f17b: sub r9, rax
    r9 = t3;

    // 0x180a2f17e: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v9991;

    // 0x180a2f185: imul r9, r8
    r9 = v12120;

    // 0x180a2f189: add r9, rax
    r9 = t4;

    // 0x180a2f18c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3650;

    // 0x180a2f193: add rdx, r9
    rdx = t5;

    // 0x180a2f196: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v10523;

    // 0x180a2f19d: mov rax, rdi
    rax = v12152;

    // 0x180a2f1a0: mov rsi, qword ptr [rbp - 0x208]
    rsi = v10680;

    // 0x180a2f1a7: or rax, rsi
    rax = v12154;

    // 0x180a2f1b1: neg r9
    r9 = t6;

    // 0x180a2f1b4: imul r9, rax
    r9 = v12176;

    // 0x180a2f1b8: add r9, rdx
    r9 = t7;

    // 0x180a2f1cf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3663;

    // 0x180a2f1d3: mov r10, qword ptr [rbp - 0x58]
    r10 = v2803;

    // 0x180a2f1d7: sub rdx, r10
    rdx = t8;

    // 0x180a2f1da: sub rdx, rax
    rdx = t9;

    // 0x180a2f1dd: mov r9, rdx
    r9 = v12228;

    // 0x180a2f1ea: add rdx, r9
    rdx = t10;

    // 0x180a2f1ed: mov r9, qword ptr [rbp - 0x2e8]
    r9 = v3196;

    // 0x180a2f1f4: or r9, qword ptr [rbp - 0x2d8]
    r9 = v7862;

    // 0x180a2f1fb: or r9, rsi
    r9 = v12156;

    // 0x180a2f205: mov rsi, r9
    rsi = v12257;

    // 0x180a2f208: or rsi, qword ptr [rbp - 0x2d0]
    rsi = v7381;

    // 0x180a2f20f: or rsi, rdi
    rsi = v12152;

    // 0x180a2f215: imul rsi, rdx
    rsi = v12240;

    // 0x180a2f229: add rdx, rsi
    rdx = t11;

    // 0x180a2f233: mov rdi, qword ptr [rbp - 0x288]
    rdi = v3717;

    // 0x180a2f23a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3691;

    // 0x180a2f23e: sub rdx, rdi
    rdx = t12;

    // 0x180a2f241: mov rax, qword ptr [rbp - 0x250]
    rax = v3144;

    // 0x180a2f248: or rax, qword ptr [rbp - 0x258]
    rax = v12351;

    // 0x180a2f24f: imul rax, rdx
    rax = v12343;

    // 0x180a2f253: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5030;

    // 0x180a2f25d: mov r10, qword ptr [rbp - 0x110]
    r10 = v6905;

    // 0x180a2f26a: mov rsi, qword ptr [rbp - 0x290]
    rsi = v5857;

    // 0x180a2f284: mov r9, qword ptr [rbp - 0x118]
    r9 = v6397;

    // 0x180a2f297: add rax, rdi
    rax = t13;

    // 0x180a2f2eb: sub rsi, rax
    rsi = t14;

    // 0x180a2f2ee: imul rsi, qword ptr [rbp - 0x1d0]
    rsi = v12557;

    // 0x180a2f2f6: sub rcx, rax
    rcx = t15;

    // 0x180a2f2f9: add rax, rsi
    rax = t16;

    // 0x180a2f2fc: sub rcx, rsi
    rcx = t17;

    // 0x180a2f306: imul r8, rcx
    r8 = v12585;

    // 0x180a2f30a: add r8, rax
    r8 = t18;

    // 0x180a2f314: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4310;

    // 0x180a2f31b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5752;

    // 0x180a2f32f: lea rax, [rcx + rdx]
    rax = v12643;

    // 0x180a2f333: or rcx, rdx
    rcx = v12643;

    // 0x180a2f339: mov rdx, rax
    rdx = v12659;

    // 0x180a2f33c: or rdx, rsi
    rdx = v12634;

    // 0x180a2f33f: add rax, rsi
    rax = v12634;

    // 0x180a2f375: mov rdi, rax
    rdi = v12676;

    // 0x180a2f384: mov rdx, rdi
    rdx = v12752;

    // 0x180a2f387: or rdx, rsi
    rdx = v12727;

    // 0x180a2f38a: add rdi, rsi
    rdi = v12727;

    // 0x180a2f393: or rdi, rcx
    rdi = v12711;

    // 0x180a2f396: mov rsi, rax
    rsi = v12785;

    // 0x180a2f39c: mov r12, qword ptr [rbp - 0x28]
    r12 = v5112;

    // 0x180a2f3bc: or rdx, rax
    rdx = v12851;

    // 0x180a2f3c9: mov rsi, rdx
    rsi = v12881;

    // 0x180a2f3cc: xor rsi, rax
    rsi = v12888;

    // 0x180a2f3d3: mov rcx, rsi
    rcx = v12899;

    // 0x180a2f3da: mov rdi, rsi
    rdi = v12899;

    // 0x180a2f3fc: xor rdx, rax
    rdx = v12950;

    // 0x180a2f403: mov rcx, rdx
    rcx = v12959;

    // 0x180a2f40a: mov rsi, rdx
    rsi = v12959;

    // 0x180a2f446: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4398;

    // 0x180a2f44d: mov rcx, rsi
    rcx = v13060;

    // 0x180a2f495: mov rax, rcx
    rax = v13071;

    // 0x180a2f4d1: mov r8, rsi
    r8 = v13060;

    // 0x180a2f549: mov rdi, qword ptr [rbp - 0x38]
    rdi = v13119;

    // 0x180a2f5e5: mov rax, qword ptr [rbp - 0x68]
    rax = v5170;

    // 0x180a2f633: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v4398;

    // 0x180a2f66e: mov rax, qword ptr [rbp - 0x28]
    rax = v12820;

    // 0x180a2f6b6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v13322;

    // 0x180a2f6d4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13348;

    // 0x180a2f6df: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13397;

    // 0x180a2f76a: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v13547;

    // 0x180a2f78e: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v13520;

    // 0x180a2f7f2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13862;

    // 0x180a2f7f9: mov rdi, qword ptr [rbp - 0x108]
    rdi = v13811;

    // 0x180a2f808: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13951;

    // 0x180a2f80c: mov r9, qword ptr [rbp - 0x70]
    r9 = v13997;

    // 0x180a2f815: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v13915;

    // 0x180a2f81c: mov r11, qword ptr [rbp - 0x140]
    r11 = v14073;

    // 0x180a2f82b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v14017;

    // 0x180a2f82f: mov r12, qword ptr [rbp - 0xe8]
    r12 = v13977;

    // 0x180a2f846: mov rdi, qword ptr [rbp - 0x168]
    rdi = v13774;

    // 0x180a2f875: mov r8, qword ptr [rbp - 0x68]
    r8 = v13690;

    // 0x180a2f8d7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13302;

    // 0x180a2f8e3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13071;

    // 0x180a2f8f2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14042;

    // 0x180a2f901: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v4398;

    // 0x180a2f945: mov r8, qword ptr [rbp - 0x28]
    r8 = v12820;

    // 0x180a2f986: mov rbx, qword ptr [rbp - 0x108]
    rbx = v13811;

    // 0x180a2f993: mov r14, r11
    r14 = v14959;

    // 0x180a2f9b2: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v13862;

    // 0x180a2f9d8: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v13915;

    // 0x180a2f9fc: mov r11, qword ptr [rbp - 0x168]
    r11 = v13774;

    // 0x180a2fa49: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v13977;

    // 0x180a2fa52: mov r14, rbx
    r14 = v15055;

    // 0x180a2fa55: mov r12, qword ptr [rbp - 0x60]
    r12 = v13951;

    // 0x180a2fa5c: mov r11, rcx
    r11 = v15251;

    // 0x180a2fa5f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13997;

    // 0x180a2fa95: mov r10, r12
    r10 = v15249;

    // 0x180a2fade: mov rdx, qword ptr [rbp - 0x140]
    rdx = v15150;

    // 0x180a2faf3: mov r8, qword ptr [rbp - 0x40]
    r8 = v14756;

    // 0x180a2fb8e: mov r10, qword ptr [rbp - 0x68]
    r10 = v14627;

    // 0x180a2fba2: mov rsi, r10
    rsi = v15720;

    // 0x180a2fba5: xor rsi, rdx
    rsi = v15727;

    // 0x180a2fbac: mov rcx, rsi
    rcx = v15738;

    // 0x180a2fbb3: mov rax, rsi
    rax = v15738;

    // 0x180a2fbce: mov rdi, r10
    rdi = v15720;

    // 0x180a2fbd1: xor rdi, rdx
    rdi = v15778;

    // 0x180a2fbd8: mov rcx, rdi
    rcx = v15789;

    // 0x180a2fbdf: mov rsi, rdi
    rsi = v15789;

    // 0x180a2fbe6: shr rsi, cl
    rsi = v15804;

    // 0x180a2fbfd: mov r8, r10
    r8 = v15720;

    // 0x180a2fc00: xor r8, rdi
    r8 = v15836;

    // 0x180a2fc07: mov rcx, r8
    rcx = v15847;

    // 0x180a2fc0e: mov rdx, r8
    rdx = v15847;

    // 0x180a2fc39: mov r8, r10
    r8 = v15720;

    // 0x180a2fc3c: xor r8, rsi
    r8 = v15903;

    // 0x180a2fc43: mov rcx, r8
    rcx = v15914;

    // 0x180a2fc4a: mov rdi, r8
    rdi = v15914;

    // 0x180a2fc61: or rcx, r9
    rcx = v15878;

    // 0x180a2fc7d: or rax, rcx
    rax = v15952;

    // 0x180a2fc8a: mov rax, qword ptr [rbp - 0xc0]
    rax = v5883;

    // 0x180a2fcab: mov r9, rax
    r9 = v16015;

    // 0x180a2fcb1: mov r13, rdx
    r13 = v16034;

    // 0x180a2fcbb: mov rax, qword ptr [rbp - 0x100]
    rax = v3676;

    // 0x180a2fcc2: mov rdi, rax
    rdi = v16059;

    // 0x180a2fcd3: mov r12, rdi
    r12 = v16070;

    // 0x180a2fcd9: mov rdi, r11
    rdi = v16079;

    // 0x180a2fcef: mov rcx, rax
    rcx = v16059;

    // 0x180a2fd32: mov rdx, r12
    rdx = v16083;

    // 0x180a2fd3d: mov r14, r13
    r14 = v16227;

    // 0x180a2fd47: mov r13, rdi
    r13 = v16087;

    // 0x180a2fdc3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v16147;

    // 0x180a2fe2d: mov rax, qword ptr [rbp - 0xa0]
    rax = v5210;

    // 0x180a2fe47: mov r14, qword ptr [rbp - 0x100]
    r14 = v3676;

    // 0x180a2fe78: mov rdi, rcx
    rdi = v16358;

    // 0x180a2fe94: mov r11, qword ptr [rbp - 0xc0]
    r11 = v16038;

    // 0x180a2feab: mov rcx, qword ptr [rbp - 0x68]
    rcx = v16083;

    // 0x180a2feed: mov rax, qword ptr [rbp - 0x28]
    rax = v16367;

    // 0x180a2ff1d: mov r10, qword ptr [rbp - 0x80]
    r10 = v16296;

    // 0x180a2ff85: mov r14, qword ptr [rbp - 0x170]
    r14 = v16311;

    // 0x180a2ff8c: mov r8, qword ptr [rbp - 0x50]
    r8 = v16147;

    // 0x180a30007: mov rax, qword ptr [rbp - 0x1a0]
    rax = v16227;

    // 0x180a30052: mov r14, qword ptr [rbp - 0xb8]
    r14 = v16781;

    // 0x180a30059: mov rax, qword ptr [rbp - 0x28]
    rax = v16829;

    // 0x180a3006a: mov rax, qword ptr [rbp - 0xd0]
    rax = v17014;

    // 0x180a3007c: mov rax, qword ptr [rbp - 0x110]
    rax = v16809;

    // 0x180a30088: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v16936;

    // 0x180a3008f: mov rax, qword ptr [rbp - 0x38]
    rax = v16860;

    // 0x180a300ca: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16595;

    // 0x180a30125: mov rax, qword ptr [rbp - 0x70]
    rax = v16988;

    // 0x180a30134: mov rax, qword ptr [rbp - 0x40]
    rax = v16358;

    // 0x180a30140: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3676;

    // 0x180a30159: mov rax, qword ptr [rbp - 0x68]
    rax = v16083;

    // 0x180a3017c: mov rax, qword ptr [rbp - 0xc0]
    rax = v16038;

    // 0x180a301f7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v16716;

    // 0x180a3023b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v16905;

    // 0x180a30241: mov r14, qword ptr [rbp - 0x168]
    r14 = v16691;

    // 0x180a30248: mov rax, qword ptr [rbp - 0x28]
    rax = v16829;

    // 0x180a30251: mov rax, qword ptr [rbp - 0xd0]
    rax = v17014;

    // 0x180a30287: mov rdx, qword ptr [rbp - 0x108]
    rdx = v16737;

    // 0x180a302bf: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v16781;

    // 0x180a302d3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v16860;

    // 0x180a303b9: mov r9, qword ptr [rbp - 0xa0]
    r9 = v17528;

    // 0x180a303d0: mov rsi, r9
    rsi = v18578;

    // 0x180a303d3: xor rsi, rdx
    rsi = v18585;

    // 0x180a303da: mov rcx, rsi
    rcx = v18596;

    // 0x180a303e1: mov rax, rsi
    rax = v18596;

    // 0x180a303f8: mov r8, r9
    r8 = v18578;

    // 0x180a303fb: xor r8, rdi
    r8 = v18632;

    // 0x180a30402: mov rcx, r8
    rcx = v18643;

    // 0x180a30409: mov rsi, r8
    rsi = v18643;

    // 0x180a3042b: mov rdi, r9
    rdi = v18578;

    // 0x180a3042e: xor rdi, rdx
    rdi = v18694;

    // 0x180a30435: mov rcx, rdi
    rcx = v18705;

    // 0x180a3043c: mov r8, rdi
    r8 = v18705;

    // 0x180a3046a: or rdx, rcx
    rdx = v18736;

    // 0x180a30477: mov r8, r9
    r8 = v18578;

    // 0x180a3047a: xor r8, rsi
    r8 = v18777;

    // 0x180a30481: mov rcx, r8
    rcx = v18788;

    // 0x180a30488: mov rdi, r8
    rdi = v18788;

    // 0x180a304ab: or rax, rdx
    rax = v18770;

    // 0x180a304b8: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3676;

    // 0x180a304e8: mov r9, rcx
    r9 = v18871;

    // 0x180a3059b: mov r10, r9
    r10 = v19183;

    // 0x180a305bd: mov r11, qword ptr [rbp - 0x10]
    r11 = v18894;

    // 0x180a3065c: mov rax, qword ptr [rbp - 0x148]
    rax = v4446;

    // 0x180a306a2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3676;

    // 0x180a306f0: mov rax, qword ptr [rbp - 0x60]
    rax = v19262;

    // 0x180a306fb: mov rax, qword ptr [rbp - 0x18]
    rax = v19168;

    // 0x180a30731: mov rax, qword ptr [rbp - 0x20]
    rax = v19088;

    // 0x180a3073c: mov rax, qword ptr [rbp - 0x40]
    rax = v19205;

    // 0x180a30797: mov r15, qword ptr [rbp - 0x168]
    r15 = v19105;

    // 0x180a3079e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v18996;

    // 0x180a307c2: mov r8, qword ptr [rbp - 0x180]
    r8 = v19222;

    // 0x180a307c9: mov r10, qword ptr [rbp - 0x78]
    r10 = v19048;

    // 0x180a307ec: mov rdi, qword ptr [rbp - 0x138]
    rdi = v19183;

    // 0x180a3085c: mov rax, qword ptr [rbp - 0x120]
    rax = v19609;

    // 0x180a30863: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v19581;

    // 0x180a30872: mov r9, qword ptr [rbp - 0x60]
    r9 = v19645;

    // 0x180a30876: mov rax, qword ptr [rbp - 0x20]
    rax = v19738;

    // 0x180a3087f: mov r8, qword ptr [rbp - 0x88]
    r8 = v19544;

    // 0x180a30886: mov rax, qword ptr [rbp - 0x128]
    rax = v19523;

    // 0x180a30898: mov rax, qword ptr [rbp - 0x98]
    rax = v19789;

    // 0x180a308a2: mov r9, r13
    r9 = v19858;

    // 0x180a308aa: mov rdi, qword ptr [rbp - 0x18]
    rdi = v19665;

    // 0x180a308b2: mov r15, qword ptr [rbp - 0x170]
    r15 = v19718;

    // 0x180a308c3: mov r13, qword ptr [rbp - 0x40]
    r13 = v19758;

    // 0x180a308cc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v19878;

    // 0x180a308f2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v19484;

    // 0x180a30964: mov rax, qword ptr [rbp - 0x100]
    rax = v3676;

    // 0x180a30986: mov rax, qword ptr [rbp - 0x58]
    rax = v19829;

    // 0x180a309ec: mov rcx, r15
    rcx = v20685;

    // 0x180a309ff: mov r15, r9
    r15 = v20230;

    // 0x180a30a02: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v19581;

    // 0x180a30a2b: mov r8, qword ptr [rbp - 0x118]
    r8 = v19628;

    // 0x180a30a67: mov rdx, r15
    rdx = v20719;

    // 0x180a30a70: mov r15, qword ptr [rbp - 0x120]
    r15 = v19609;

    // 0x180a30a90: mov rcx, qword ptr [rbp - 0x50]
    rcx = v19878;

    // 0x180a30abf: mov rdi, qword ptr [rbp - 0x60]
    rdi = v19645;

    // 0x180a30ac3: mov r12, qword ptr [rbp - 0x128]
    r12 = v19523;

    // 0x180a30ad0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v19738;

    // 0x180a30b4e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v20892;

    // 0x180a30b5f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v20564;

    // 0x180a30c0b: mov r10, qword ptr [rbp - 0x148]
    r10 = v20393;

    // 0x180a30c22: mov rsi, r10
    rsi = v21477;

    // 0x180a30c25: xor rsi, rdx
    rsi = v21484;

    // 0x180a30c2c: mov rcx, rsi
    rcx = v21495;

    // 0x180a30c33: mov rax, rsi
    rax = v21495;

    // 0x180a30c4e: mov rdi, r10
    rdi = v21477;

    // 0x180a30c51: xor rdi, rdx
    rdi = v21535;

    // 0x180a30c58: mov rcx, rdi
    rcx = v21546;

    // 0x180a30c5f: mov rsi, rdi
    rsi = v21546;

    // 0x180a30c7d: mov r8, r10
    r8 = v21477;

    // 0x180a30c80: xor r8, rdi
    r8 = v21593;

    // 0x180a30c87: mov rcx, r8
    rcx = v21604;

    // 0x180a30c8e: mov rdx, r8
    rdx = v21604;

    // 0x180a30c95: shr rdx, cl
    rdx = v21619;

    // 0x180a30cb9: mov r8, r10
    r8 = v21477;

    // 0x180a30cbc: xor r8, rsi
    r8 = v21660;

    // 0x180a30cc3: mov rcx, r8
    rcx = v21671;

    // 0x180a30cca: mov rdi, r8
    rdi = v21671;

    // 0x180a30ce1: or rcx, r9
    rcx = v21635;

    // 0x180a30cfd: or rax, rcx
    rax = v21709;

    // 0x180a30d0a: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v4398;

    // 0x180a30df8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v21793;

    // 0x180a30e07: mov r14, r12
    r14 = v21770;

    // 0x180a30ea1: mov rax, qword ptr [rbp - 0x210]
    rax = v4411;

    // 0x180a30ed4: mov r9, r14
    r9 = v22122;

    // 0x180a30f32: mov r14, qword ptr [rbp - 0x40]
    r14 = v22023;

    // 0x180a30f3e: mov r14, qword ptr [rbp - 0x60]
    r14 = v22060;

    // 0x180a30f4a: mov r14, qword ptr [rbp - 0x20]
    r14 = v21988;

    // 0x180a30f68: mov rax, qword ptr [rbp - 0x148]
    rax = v22151;

    // 0x180a30feb: mov r8, qword ptr [rbp - 0x88]
    r8 = v21904;

    // 0x180a3100b: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v22040;

    // 0x180a3104e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v22003;

    // 0x180a3106c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v22097;

    // 0x180a310c0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v22502;

    // 0x180a310c7: mov r10, qword ptr [rbp - 0x90]
    r10 = v22436;

    // 0x180a310d3: mov r10, qword ptr [rbp - 0xb8]
    r10 = v22481;

    // 0x180a310da: mov rax, qword ptr [rbp - 0x60]
    rax = v22539;

    // 0x180a310e3: mov rax, qword ptr [rbp - 0x148]
    rax = v22599;

    // 0x180a310ea: mov r12, qword ptr [rbp - 0xd0]
    r12 = v22676;

    // 0x180a310fb: mov rax, qword ptr [rbp - 0x40]
    rax = v22519;

    // 0x180a310ff: mov rcx, qword ptr [rbp - 0x20]
    rcx = v22559;

    // 0x180a31111: mov rcx, qword ptr [rbp - 0x50]
    rcx = v22630;

    // 0x180a3111b: mov r12, qword ptr [rbp - 0x108]
    r12 = v22707;

    // 0x180a31156: mov rdi, qword ptr [rbp - 0x210]
    rdi = v22364;

    // 0x180a31167: or r11d, esi
    r11 = 0x0;

    // 0x180a311a5: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4398;

    // 0x180a311ba: mov rcx, qword ptr [rbp - 0x18]
    rcx = v22732;

    // 0x180a31206: shr ebx, 2
    rbx = 0x0;

    // 0x180a31234: mov rsi, qword ptr [rbp - 0x90]
    rsi = v22436;

    // 0x180a31277: mov r8, qword ptr [rbp - 0x50]
    r8 = v22630;

    // 0x180a312b8: mov r10, qword ptr [rbp - 0x40]
    r10 = v22519;

    // 0x180a312c0: mov r12, qword ptr [rbp - 0x20]
    r12 = v22559;

    // 0x180a312d3: and r9d, r8d
    r9 = 0x0;

    // 0x180a31306: mov r12, qword ptr [rbp - 0x60]
    r12 = v22539;

    // 0x180a3130a: mov r10, qword ptr [rbp - 0x118]
    r10 = v22502;

    // 0x180a31318: mov rsi, qword ptr [rbp - 0x148]
    rsi = v22599;

    // 0x180a31325: mov r13d, dword ptr [rbp - 0x78]
    r13 = 0x0;

    // 0x180a31335: mov r8d, dword ptr [rbp - 0xb0]
    r8 = 0x0;

    // 0x180a3133f: and r14d, eax
    r14 = 0x0;

    // 0x180a31348: seta al
    rax = 0x0;

    // 0x180a3138f: seta cl
    rcx = 0x0;

    // 0x180a31394: mov edi, dword ptr [rbp - 0x80]
    rdi = 0x0;

    // 0x180a3139e: seta dl
    rdx = 0x0;

    // 0x180a313a1: mov r10, qword ptr [rbp - 0x18]
    r10 = v23406;

    // 0x180a313c7: add r10d, esi
    r10 = 0x0;

    // 0x180a313e2: add esi, r10d
    rsi = 0x0;

    // 0x180a313e5: add r15d, dword ptr [rbp - 0x128]
    r15 = 0x0;

    // 0x1803ff2ee: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x1803ff2f3;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t19;
    *(uint8_t*)0x7fff001fee4e = t20;
    *(uint8_t*)0x7fff001fee4d = t21;
    *(uint8_t*)0x7fff001fee4c = t22;
    *(uint8_t*)0x7fff001fee4b = t23;
    *(uint8_t*)0x7fff001fee4a = t24;
    *(uint8_t*)0x7fff001fee49 = t25;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t26;
    *(uint8_t*)0x7fff001fee7e = t27;
    *(uint8_t*)0x7fff001fee7d = t28;
    *(uint8_t*)0x7fff001fee7c = t29;
    *(uint8_t*)0x7fff001fee7b = t30;
    *(uint8_t*)0x7fff001fee7a = t31;
    *(uint8_t*)0x7fff001fee79 = t32;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t33;
    *(uint8_t*)0x7fff001fee26 = t34;
    *(uint8_t*)0x7fff001fee25 = t35;
    *(uint8_t*)0x7fff001fee24 = t36;
    *(uint8_t*)0x7fff001fee23 = t37;
    *(uint8_t*)0x7fff001fee22 = t38;
    *(uint8_t*)0x7fff001fee21 = t39;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t40;
    *(uint8_t*)0x7fff001feebe = t41;
    *(uint8_t*)0x7fff001feebd = t42;
    *(uint8_t*)0x7fff001feebc = t43;
    *(uint8_t*)0x7fff001feebb = t44;
    *(uint8_t*)0x7fff001feeba = t45;
    *(uint8_t*)0x7fff001feeb9 = t46;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t47;
    *(uint8_t*)0x7fff001feec6 = t48;
    *(uint8_t*)0x7fff001feec5 = t49;
    *(uint8_t*)0x7fff001feec4 = t50;
    *(uint8_t*)0x7fff001feec3 = t51;
    *(uint8_t*)0x7fff001feec2 = t52;
    *(uint8_t*)0x7fff001feec1 = t53;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t54;
    *(uint8_t*)0x7fff001feee6 = t55;
    *(uint8_t*)0x7fff001feee5 = t56;
    *(uint8_t*)0x7fff001feee4 = t57;
    *(uint8_t*)0x7fff001feee3 = t58;
    *(uint8_t*)0x7fff001feee2 = t59;
    *(uint8_t*)0x7fff001feee1 = t60;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t61;
    *(uint8_t*)0x7fff001feefe = t62;
    *(uint8_t*)0x7fff001feefd = t63;
    *(uint8_t*)0x7fff001feefc = t64;
    *(uint8_t*)0x7fff001feefb = t65;
    *(uint8_t*)0x7fff001feefa = t66;
    *(uint8_t*)0x7fff001feef9 = t67;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t68;
    *(uint8_t*)0x7fff001fef0e = t69;
    *(uint8_t*)0x7fff001fef0d = t70;
    *(uint8_t*)0x7fff001fef0c = t71;
    *(uint8_t*)0x7fff001fef0b = t72;
    *(uint8_t*)0x7fff001fef0a = t73;
    *(uint8_t*)0x7fff001fef09 = t74;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t75;
    *(uint8_t*)0x7fff001fef36 = t76;
    *(uint8_t*)0x7fff001fef35 = t77;
    *(uint8_t*)0x7fff001fef34 = t78;
    *(uint8_t*)0x7fff001fef33 = t79;
    *(uint8_t*)0x7fff001fef32 = t80;
    *(uint8_t*)0x7fff001fef31 = t81;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t82;
    *(uint8_t*)0x7fff001fef66 = t83;
    *(uint8_t*)0x7fff001fef65 = t84;
    *(uint8_t*)0x7fff001fef64 = t85;
    *(uint8_t*)0x7fff001fef63 = t86;
    *(uint8_t*)0x7fff001fef62 = t87;
    *(uint8_t*)0x7fff001fef61 = t88;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t89;
    *(uint8_t*)0x7fff001fef7e = t90;
    *(uint8_t*)0x7fff001fef7d = t91;
    *(uint8_t*)0x7fff001fef7c = t92;
    *(uint8_t*)0x7fff001fef7b = t93;
    *(uint8_t*)0x7fff001fef7a = t94;
    *(uint8_t*)0x7fff001fef79 = t95;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t96;
    *(uint8_t*)0x7fff001fefbe = t97;
    *(uint8_t*)0x7fff001fefbd = t98;
    *(uint8_t*)0x7fff001fefbc = t99;
    *(uint8_t*)0x7fff001fefbb = t100;
    *(uint8_t*)0x7fff001fefba = t101;
    *(uint8_t*)0x7fff001fefb9 = t102;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ff2fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18095604f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc;
    *(uint8_t*)0x7fff001fee46 = 0x9e;
    *(uint8_t*)0x7fff001fee45 = 0x25;
    *(uint8_t*)0x7fff001fee44 = 0xf0;
    *(uint8_t*)0x7fff001fee43 = 0x1b;
    *(uint8_t*)0x7fff001fee42 = 0xe7;
    *(uint8_t*)0x7fff001fee41 = 0xe4;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180956060: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe5;
    *(uint8_t*)0x7fff001fefde = 0x29;
    *(uint8_t*)0x7fff001fefdd = 0xc7;
    *(uint8_t*)0x7fff001fefdc = 0x57;
    *(uint8_t*)0x7fff001fefdb = 0x5e;
    *(uint8_t*)0x7fff001fefda = 0x33;
    *(uint8_t*)0x7fff001fefd9 = 0x54;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a2d413: push rbp
    *(uint8_t*)0x7fff001fee37 = t96;
    *(uint8_t*)0x7fff001fee36 = t97;
    *(uint8_t*)0x7fff001fee35 = t98;
    *(uint8_t*)0x7fff001fee34 = t99;
    *(uint8_t*)0x7fff001fee33 = t100;
    *(uint8_t*)0x7fff001fee32 = t101;
    *(uint8_t*)0x7fff001fee31 = t102;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a2d41e: mov qword ptr [rbp - 0x230], r12
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x7f;
    *(uint8_t*)0x7fff001fec04 = 0xff;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x1f;
    *(uint8_t*)0x7fff001fec01 = 0xee;
    *(uint64_t*)0x7fff001fec00 = v2673;

    // 0x180a2d554: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2d567: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2995;

    // 0x180a2d574: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3144;

    // 0x180a2d588: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0xe5;
    *(uint8_t*)0x7fff001fee2e = 0x29;
    *(uint8_t*)0x7fff001fee2d = 0xc7;
    *(uint8_t*)0x7fff001fee2c = 0x57;
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x180a2d58c: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x113d720ea510d067;

    // 0x180a2d593: mov qword ptr [rbp - 0x2e8], r9
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v3196;

    // 0x180a2d5a7: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x113d720ea510d068;

    // 0x180a2d5ae: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3226;

    // 0x180a2d647: mov qword ptr [rbp - 0x2e0], r15
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v2805;

    // 0x180a2d673: mov qword ptr [rbp - 0x1d0], rbx
    *(uint64_t*)0x7fff001fec60 = v3340;

    // 0x180a2d6c8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x24e568a5fafd7a73;

    // 0x180a2d6d8: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3590;

    // 0x180a2d702: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x1;
    *(uint8_t*)0x7fff001fea63 = 0x7f;
    *(uint8_t*)0x7fff001fea62 = 0xff;
    *(uint8_t*)0x7fff001fea61 = 0xb6;
    *(uint64_t*)0x7fff001fea60 = v3618;

    // 0x180a2d70d: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0xc;
    *(uint8_t*)0x7fff001feb46 = 0x9e;
    *(uint8_t*)0x7fff001feb45 = 0x25;
    *(uint8_t*)0x7fff001feb44 = 0xf0;
    *(uint8_t*)0x7fff001feb43 = 0x1b;
    *(uint8_t*)0x7fff001feb42 = 0xe7;
    *(uint8_t*)0x7fff001feb41 = 0xe4;
    *(uint64_t*)0x7fff001feb40 = v3637;

    // 0x180a2d719: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t103;
    *(uint8_t*)0x7fff001fed6e = t104;
    *(uint8_t*)0x7fff001fed6d = t105;
    *(uint8_t*)0x7fff001fed6c = t106;
    *(uint8_t*)0x7fff001fed6b = t107;
    *(uint8_t*)0x7fff001fed6a = t108;
    *(uint8_t*)0x7fff001fed69 = t109;
    *(uint64_t*)0x7fff001fed68 = v3650;

    // 0x180a2d725: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t110;
    *(uint8_t*)0x7fff001fedf6 = t111;
    *(uint8_t*)0x7fff001fedf5 = t112;
    *(uint8_t*)0x7fff001fedf4 = t113;
    *(uint8_t*)0x7fff001fedf3 = t114;
    *(uint8_t*)0x7fff001fedf2 = t115;
    *(uint8_t*)0x7fff001fedf1 = t116;
    *(uint64_t*)0x7fff001fedf0 = v3663;

    // 0x180a2d72e: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3676;

    // 0x180a2d73f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t117;
    *(uint8_t*)0x7fff001fee16 = t118;
    *(uint8_t*)0x7fff001fee15 = t119;
    *(uint8_t*)0x7fff001fee14 = t120;
    *(uint8_t*)0x7fff001fee13 = t121;
    *(uint8_t*)0x7fff001fee12 = t122;
    *(uint8_t*)0x7fff001fee11 = t123;
    *(uint64_t*)0x7fff001fee10 = v3691;

    // 0x180a2d74b: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = t124;
    *(uint8_t*)0x7fff001fea96 = t125;
    *(uint8_t*)0x7fff001fea95 = t126;
    *(uint8_t*)0x7fff001fea94 = t127;
    *(uint8_t*)0x7fff001fea93 = t128;
    *(uint8_t*)0x7fff001fea92 = t129;
    *(uint8_t*)0x7fff001fea91 = t130;
    *(uint64_t*)0x7fff001fea90 = v3704;

    // 0x180a2d75a: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = t131;
    *(uint8_t*)0x7fff001febae = t132;
    *(uint8_t*)0x7fff001febad = t133;
    *(uint8_t*)0x7fff001febac = t134;
    *(uint8_t*)0x7fff001febab = t135;
    *(uint8_t*)0x7fff001febaa = t136;
    *(uint8_t*)0x7fff001feba9 = t137;
    *(uint64_t*)0x7fff001feba8 = v3717;

    // 0x180a2d769: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = t138;
    *(uint8_t*)0x7fff001fea86 = t139;
    *(uint8_t*)0x7fff001fea85 = t140;
    *(uint8_t*)0x7fff001fea84 = t141;
    *(uint8_t*)0x7fff001fea83 = t142;
    *(uint8_t*)0x7fff001fea82 = t143;
    *(uint8_t*)0x7fff001fea81 = t144;
    *(uint64_t*)0x7fff001fea80 = v3730;

    // 0x180a2d778: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = t145;
    *(uint8_t*)0x7fff001fea8e = t146;
    *(uint8_t*)0x7fff001fea8d = t147;
    *(uint8_t*)0x7fff001fea8c = t148;
    *(uint8_t*)0x7fff001fea8b = t149;
    *(uint8_t*)0x7fff001fea8a = t150;
    *(uint8_t*)0x7fff001fea89 = t151;
    *(uint64_t*)0x7fff001fea88 = v3743;

    // 0x180a2d787: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t152;
    *(uint8_t*)0x7fff001febee = t153;
    *(uint8_t*)0x7fff001febed = t154;
    *(uint8_t*)0x7fff001febec = t155;
    *(uint8_t*)0x7fff001febeb = t156;
    *(uint8_t*)0x7fff001febea = t157;
    *(uint8_t*)0x7fff001febe9 = t158;
    *(uint64_t*)0x7fff001febe8 = v3756;

    // 0x180a2d796: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = t159;
    *(uint8_t*)0x7fff001fea7e = t160;
    *(uint8_t*)0x7fff001fea7d = t161;
    *(uint8_t*)0x7fff001fea7c = t162;
    *(uint8_t*)0x7fff001fea7b = t163;
    *(uint8_t*)0x7fff001fea7a = t164;
    *(uint8_t*)0x7fff001fea79 = t165;
    *(uint64_t*)0x7fff001fea78 = v3769;

    // 0x180a2d7a5: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v3782;

    // 0x180a2d7b4: mov qword ptr [rbp - 0x3c0], rcx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v3795;

    // 0x180a2d813: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint128_t*)0x7fff001febb0 = 0x0;

    // 0x180a2d82a: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2803;

    // 0x180a2d838: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3949;

    // 0x180a2d873: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4015;

    // 0x180a2d951: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v4279;

    // 0x180a2d962: cmp r8, rax
    *(bytes<0>*)<sym> = 0x64069c1b7e38c132;

    // 0x180a2d96d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4310;

    // 0x180a2d98c: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v4345;

    // 0x180a2d9c3: mov qword ptr [rbp - 0x210], rcx
    *(uint64_t*)0x7fff001fec20 = v4411;

    // 0x180a2d9dc: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4446;

    // 0x180a2d9eb: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2d9f8: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2da24: mov qword ptr [rbp - 0x398], r9
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v4559;

    // 0x180a2da32: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4581;

    // 0x180a2da43: cmp bx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2da4d: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2da63: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2daf1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2daf7: mov byte ptr [rbp - 0xde], bl
    *(uint8_t*)0x7fff001fed52 = 0x1;

    // 0x180a2db36: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2db3d: mov byte ptr [rbp - 0xdf], r10b
    *(uint8_t*)0x7fff001fed51 = 0x1;

    // 0x180a2db7a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2db85: mov dword ptr [rbp - 0x228], ecx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x1;
    *(uint32_t*)0x7fff001fec08 = 0x1;

    // 0x180a2db97: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5030;

    // 0x180a2dbaa: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5050;

    // 0x180a2dbc3: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v5092;

    // 0x180a2dbd1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5112;

    // 0x180a2dbe5: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint64_t*)0x7fff001febf8 = v4409;

    // 0x180a2dbf6: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5170;

    // 0x180a2dc11: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5210;

    // 0x180a2dc1e: mov qword ptr [rbp - 0x1b8], r12
    *(uint64_t*)0x7fff001fec78 = v4398;

    // 0x180a2dc2b: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2dc34: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2dc6a: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v5337;

    // 0x180a2dc75: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4442;

    // 0x180a2dc93: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v5406;

    // 0x180a2dca0: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2dcb7: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2dcc1: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2dd8e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2dd98: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5752;

    // 0x180a2de0c: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v5883;

    // 0x180a2de53: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2de75: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2de80: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2df08: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2df4e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2df54: mov dword ptr [rbp - 0x224], ebx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint32_t*)0x7fff001fec0c = 0x1;

    // 0x180a2df96: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2dfe4: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e007: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e011: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e095: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e09b: mov dword ptr [rbp - 0x220], ebx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x1;
    *(uint32_t*)0x7fff001fec10 = 0x1;

    // 0x180a2e0da: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e121: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e14c: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v6905;

    // 0x180a2e155: mov qword ptr [rbp - 0x290], r15
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v5857;

    // 0x180a2e172: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v6397;

    // 0x180a2e185: mov dword ptr [rbp - 0x200], esi
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180a2e190: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x180a2e199: cmp dl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a2e222: mov dword ptr [rbp - 0x270], ecx
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x1;
    *(uint32_t*)0x7fff001febc0 = 0x1;

    // 0x180a2e238: mov qword ptr [rbp - 0x1f8], r8
    *(uint64_t*)0x7fff001fec38 = v7137;

    // 0x180a2e264: mov qword ptr [rbp - 0x1f0], rdi
    *(uint64_t*)0x7fff001fec40 = v7186;

    // 0x180a2e279: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e285: mov dword ptr [rbp - 0x26c], edx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x1;
    *(uint32_t*)0x7fff001febc4 = 0x1;

    // 0x180a2e2ba: mov dword ptr [rbp - 0x198], ebx
    *(uint32_t*)0x7fff001fec98 = 0x1;

    // 0x180a2e2d9: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v7477;

    // 0x180a2e3a2: mov qword ptr [rbp - 0x1c8], r9
    *(uint64_t*)0x7fff001fec68 = v7544;

    // 0x180a2e41e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e430: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v7862;

    // 0x180a2e451: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v7381;

    // 0x180a2e48f: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e4c1: cmp rsi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e4e6: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v8105;

    // 0x180a2e4f5: mov qword ptr [rbp - 0x2a8], r10
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v7955;

    // 0x180a2e525: cmp r10, rax
    *(bytes<0>*)<sym> = v8203;

    // 0x180a2e52f: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180a2e5aa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e5b0: mov dword ptr [rbp - 0x218], eax
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x1;
    *(uint32_t*)0x7fff001fec18 = 0x1;

    // 0x180a2e5b9: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v8408;

    // 0x180a2e5fe: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e604: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x1;
    *(uint32_t*)0x7fff001fec14 = 0x1;

    // 0x180a2e611: mov qword ptr [rbp - 0x380], r15
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v8512;

    // 0x180a2e654: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e65b: mov dword ptr [rbp - 0x214], r10d
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint32_t*)0x7fff001fec1c = 0x1;

    // 0x180a2e66a: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v8613;

    // 0x180a2e674: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v8626;

    // 0x180a2e6eb: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v8754;

    // 0x180a2e71f: cmp r11, r10
    *(bytes<0>*)<sym> = v8822;

    // 0x180a2e726: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180a2e738: mov qword ptr [rbp - 0x378], r8
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v8876;

    // 0x180a2e7c2: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v9055;

    // 0x180a2e7cf: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v9068;

    // 0x180a2e7dc: cmp rcx, r12
    *(bytes<0>*)<sym> = v8928;

    // 0x180a2e7e2: cmp r8, r12
    *(bytes<0>*)<sym> = v9068;

    // 0x180a2e7eb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9122;

    // 0x180a2e7f9: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v9143;

    // 0x180a2e806: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9168;

    // 0x180a2e81a: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v9188;

    // 0x180a2e821: cmp rax, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2e82b: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v9216;

    // 0x180a2e8b1: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v9357;

    // 0x180a2e8ec: mov qword ptr [rbp - 0x390], r9
    *(uint8_t*)0x7fff001feaa7 = 0xa1;
    *(uint8_t*)0x7fff001feaa6 = 0xda;
    *(uint8_t*)0x7fff001feaa5 = 0xe1;
    *(uint8_t*)0x7fff001feaa4 = 0x4f;
    *(uint8_t*)0x7fff001feaa3 = 0xcf;
    *(uint8_t*)0x7fff001feaa2 = 0x70;
    *(uint8_t*)0x7fff001feaa1 = 0x18;
    *(uint64_t*)0x7fff001feaa0 = v9427;

    // 0x180a2e967: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v9545;

    // 0x180a2e97f: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v9573;

    // 0x180a2e9fc: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9745;

    // 0x180a2eaa7: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v9943;

    // 0x180a2eabd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint64_t*)0x7fff001fede8 = v9966;

    // 0x180a2eaca: mov qword ptr [rbp - 0x1f8], r14
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v9991;

    // 0x180a2eae4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2eaee: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v10037;

    // 0x180a2eb2e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2eb35: mov byte ptr [rbp - 0xdd], r14b
    *(uint8_t*)0x7fff001fed53 = 0x1;

    // 0x180a2eb80: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2eb89: mov dword ptr [rbp - 0x268], eax
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x1;
    *(uint32_t*)0x7fff001febc8 = 0x1;

    // 0x180a2ebbb: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x31;
    *(uint8_t*)0x7fff001fead6 = 0xb1;
    *(uint8_t*)0x7fff001fead5 = 0x2a;
    *(uint8_t*)0x7fff001fead4 = 0x6d;
    *(uint8_t*)0x7fff001fead3 = 0x4c;
    *(uint8_t*)0x7fff001fead2 = 0xa0;
    *(uint8_t*)0x7fff001fead1 = 0x24;
    *(uint64_t*)0x7fff001fead0 = v10277;

    // 0x180a2ebc6: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v10295;

    // 0x180a2ec92: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v10523;

    // 0x180a2ece7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xefab266b6c5fbc55;

    // 0x180a2ed1a: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v10680;

    // 0x180a2ed73: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0xa8;
    *(uint8_t*)0x7fff001fec6e = 0x67;
    *(uint8_t*)0x7fff001fec6d = 0xc9;
    *(uint8_t*)0x7fff001fec6c = 0xa6;
    *(uint8_t*)0x7fff001fec6b = 0x17;
    *(uint8_t*)0x7fff001fec6a = 0xe4;
    *(uint8_t*)0x7fff001fec69 = 0x12;
    *(uint64_t*)0x7fff001fec68 = v10814;

    // 0x180a2eda9: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t166;
    *(uint8_t*)0x7fff001feda6 = t167;
    *(uint8_t*)0x7fff001feda5 = t168;
    *(uint8_t*)0x7fff001feda4 = t169;
    *(uint8_t*)0x7fff001feda3 = t170;
    *(uint8_t*)0x7fff001feda2 = t171;
    *(uint8_t*)0x7fff001feda1 = t172;
    *(uint64_t*)0x7fff001feda0 = v10872;

    // 0x180a2edbd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t173;
    *(uint8_t*)0x7fff001fedae = t174;
    *(uint8_t*)0x7fff001fedad = t175;
    *(uint8_t*)0x7fff001fedac = t176;
    *(uint8_t*)0x7fff001fedab = t177;
    *(uint8_t*)0x7fff001fedaa = t178;
    *(uint8_t*)0x7fff001feda9 = t179;
    *(uint64_t*)0x7fff001feda8 = v10891;

    // 0x180a2ede7: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v10934;

    // 0x180a2edf8: cmp rcx, rax
    *(bytes<0>*)<sym> = v10953;

    // 0x180a2edfb: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v10953;

    // 0x180a2ee17: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v10998;

    // 0x180a2ee2b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11037;

    // 0x180a2ee2f: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180a2ef7d: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v11497;

    // 0x180a2ef8c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11512;

    // 0x180a2efb8: cmp rax, qword ptr [rbp - 0x2a0]
    *(bytes<0>*)<sym> = v11549;

    // 0x180a2eff7: cmp rax, r12
    *(bytes<0>*)<sym> = v11637;

    // 0x180a2f004: cmp r12, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180a2f115: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v11985;

    // 0x180a2f15c: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v12075;

    // 0x180a2f166: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v12088;

    // 0x180a2f1aa: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v12158;

    // 0x180a2f1bb: mov qword ptr [rbp - 0x318], r9
    *(uint8_t*)0x7fff001feb1f = t180;
    *(uint8_t*)0x7fff001feb1e = t181;
    *(uint8_t*)0x7fff001feb1d = t182;
    *(uint8_t*)0x7fff001feb1c = t183;
    *(uint8_t*)0x7fff001feb1b = t184;
    *(uint8_t*)0x7fff001feb1a = t185;
    *(uint8_t*)0x7fff001feb19 = t186;
    *(uint64_t*)0x7fff001feb18 = v12188;

    // 0x180a2f1fe: mov qword ptr [rbp - 0x330], r9
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v12257;

    // 0x180a2f22c: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = t187;
    *(uint8_t*)0x7fff001feb26 = t188;
    *(uint8_t*)0x7fff001feb25 = t189;
    *(uint8_t*)0x7fff001feb24 = t190;
    *(uint8_t*)0x7fff001feb23 = t191;
    *(uint8_t*)0x7fff001feb22 = t192;
    *(uint8_t*)0x7fff001feb21 = t193;
    *(uint64_t*)0x7fff001feb20 = v12320;

    // 0x180a2f2a0: cmp dl, bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x180a2f2a9: cmp bl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a2f30d: mov qword ptr [rbp - 0x308], r8
    *(uint8_t*)0x7fff001feb2f = t194;
    *(uint8_t*)0x7fff001feb2e = t195;
    *(uint8_t*)0x7fff001feb2d = t196;
    *(uint8_t*)0x7fff001feb2c = t197;
    *(uint8_t*)0x7fff001feb2b = t198;
    *(uint8_t*)0x7fff001feb2a = t199;
    *(uint8_t*)0x7fff001feb29 = t200;
    *(uint64_t*)0x7fff001feb28 = v12604;

    // 0x180a2f35a: mov dword ptr [rbp - 0x264], ecx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1;
    *(uint32_t*)0x7fff001febcc = 0x1;

    // 0x180a2f369: mov dword ptr [rbp - 0x260], esi
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x1;
    *(uint32_t*)0x7fff001febd0 = 0x1;

    // 0x180a2f3a9: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f3b2: cmp rsi, rax
    *(bytes<0>*)<sym> = v12827;

    // 0x180a2f3eb: mov qword ptr [rbp - 0x2f8], rdi
    *(uint8_t*)0x7fff001feb3f = 0x10;
    *(uint8_t*)0x7fff001feb3e = 0xfd;
    *(uint8_t*)0x7fff001feb3d = 0xd7;
    *(uint8_t*)0x7fff001feb3c = 0xf;
    *(uint8_t*)0x7fff001feb3b = 0x75;
    *(uint8_t*)0x7fff001feb3a = 0xc5;
    *(uint8_t*)0x7fff001feb39 = 0xd0;
    *(uint64_t*)0x7fff001feb38 = v12935;

    // 0x180a2f41b: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = 0xa6;
    *(uint8_t*)0x7fff001feb36 = 0xc2;
    *(uint8_t*)0x7fff001feb35 = 0x1e;
    *(uint8_t*)0x7fff001feb34 = 0x3e;
    *(uint8_t*)0x7fff001feb33 = 0x8a;
    *(uint8_t*)0x7fff001feb32 = 0xfe;
    *(uint8_t*)0x7fff001feb31 = 0xb1;
    *(uint64_t*)0x7fff001feb30 = v12995;

    // 0x180a2f47a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v13119;

    // 0x180a2f498: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13071;

    // 0x180a2f4bc: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v12820;

    // 0x180a2f4f4: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v13302;

    // 0x180a2f4ff: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v13322;

    // 0x180a2f511: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v13348;

    // 0x180a2f52d: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v13397;

    // 0x180a2f550: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v13443;

    // 0x180a2f55a: cmp word ptr [rbp - 0xd8], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f56f: cmp r14w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f582: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13520;

    // 0x180a2f593: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v13547;

    // 0x180a2f5d3: cmp word ptr [rbp - 0x10], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f5eb: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v13690;

    // 0x180a2f62c: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v13774;

    // 0x180a2f64e: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v13811;

    // 0x180a2f675: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v13862;

    // 0x180a2f69d: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v13915;

    // 0x180a2f6af: mov dword ptr [rbp - 0x190], r13d
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x180a2f6bd: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v13951;

    // 0x180a2f6cd: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v13977;

    // 0x180a2f6db: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v13997;

    // 0x180a2f6e6: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v14017;

    // 0x180a2f6f2: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v14042;

    // 0x180a2f707: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v14073;

    // 0x180a2f74e: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f75e: cmp word ptr [rbp - 0x78], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f77d: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f785: mov dword ptr [rbp - 0x1e0], r14d
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180a2f7a3: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f7d2: cmp di, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f7e1: cmp r9w, word ptr [rbp - 0x14c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f83b: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v14483;

    // 0x180a2f88a: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v14627;

    // 0x180a2f8a7: cmp word ptr [rbp - 0x138], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f8ba: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f8df: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v14739;

    // 0x180a2f8ee: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v14756;

    // 0x180a2f8fd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v14773;

    // 0x180a2f94d: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v14869;

    // 0x180a2f980: mov dword ptr [rbp - 0x25c], edi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x180a2f9a6: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f9ca: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2f9e7: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fa20: mov qword ptr [rbp - 0x140], r14
    *(uint64_t*)0x7fff001fecf0 = v15150;

    // 0x180a2fa3f: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fa8d: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fad4: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fae5: cmp dx, word ptr [rbp - 0x1a8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fb36: cmp cx, word ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fb44: cmp dx, word ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fb58: cmp cx, word ptr [rbp - 0x154]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fc83: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v16000;

    // 0x180a2fd02: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v16147;

    // 0x180a2fd10: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v16038;

    // 0x180a2fd2b: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v16199;

    // 0x180a2fd35: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v16083;

    // 0x180a2fd40: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v16227;

    // 0x180a2fd4e: mov qword ptr [rbp - 0x138], r13
    *(uint64_t*)0x7fff001fecf8 = v16249;

    // 0x180a2fd6a: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v16296;

    // 0x180a2fd71: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v16311;

    // 0x180a2fd86: mov dword ptr [rbp - 0x1a8], r15d
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x180a2fd9a: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v16367;

    // 0x180a2fda4: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fdab: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x180a2fdb6: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fdbd: mov dword ptr [rbp - 0x154], edx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x180a2fe05: mov dword ptr [rbp - 0x1d8], esi
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x180a2fe17: cmp word ptr [rbp - 0x180], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2fe36: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v16595;

    // 0x180a2fe7b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v16358;

    // 0x180a2fe84: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v16691;

    // 0x180a2fe9f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16716;

    // 0x180a2feb2: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v16737;

    // 0x180a2febe: mov dword ptr [rbp - 0x14c], esi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x180a2fed1: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v16781;

    // 0x180a2fee6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v16809;

    // 0x180a2fef4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16829;

    // 0x180a2ff06: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v16860;

    // 0x180a2ff25: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16905;

    // 0x180a2ff38: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v16936;

    // 0x180a2ff60: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v16988;

    // 0x180a2ff71: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v17014;

    // 0x180a2ff9f: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2ffa7: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180a2ffc0: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2ffc7: mov dword ptr [rbp - 0x170], ebx
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x180a2ffdc: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a2ffe4: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v17175;

    // 0x180a2fff9: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30000: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v17220;

    // 0x180a30034: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3003f: cmp cx, word ptr [rbp - 0x1d8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30075: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v17359;

    // 0x180a300b5: mov dword ptr [rbp - 0x1a0], edi
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x180a300db: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v17528;

    // 0x180a300fa: cmp word ptr [rbp - 0xdc], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3010d: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30130: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17640;

    // 0x180a3013c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v17657;

    // 0x180a30156: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180a30164: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17700;

    // 0x180a30172: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180a3018a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17742;

    // 0x180a30191: shr dword ptr [rbp - 0x118], 5
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x180a301a3: shr dword ptr [rbp - 0x140], 5
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180a301e2: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3020f: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30228: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3027d: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a302b8: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3030c: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30316: cmp r13w, word ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30369: cmp dx, word ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30377: cmp r9w, word ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30386: cmp r13w, word ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a304b1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18858;

    // 0x180a304dc: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v18894;

    // 0x180a3051f: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v18996;

    // 0x180a3052f: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v19015;

    // 0x180a3054a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19048;

    // 0x180a30561: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v19088;

    // 0x180a3056b: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v19105;

    // 0x180a30593: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v19168;

    // 0x180a3059e: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v19183;

    // 0x180a305ac: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v19205;

    // 0x180a305b6: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v19222;

    // 0x180a305c5: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v19242;

    // 0x180a305d3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v19262;

    // 0x180a305de: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v19279;

    // 0x180a305e7: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a305f9: cmp r15w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3064b: cmp word ptr [rbp - 0x158], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30665: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v19484;

    // 0x180a30681: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19523;

    // 0x180a3069b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v19544;

    // 0x180a306bf: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v19581;

    // 0x180a306d5: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19609;

    // 0x180a306e9: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v19628;

    // 0x180a306f7: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v19645;

    // 0x180a30702: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v19665;

    // 0x180a3072a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v19718;

    // 0x180a30738: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19738;

    // 0x180a30743: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v19758;

    // 0x180a30755: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v19789;

    // 0x180a3076f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v19829;

    // 0x180a30793: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v19878;

    // 0x180a307b6: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a307bc: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180a307d8: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a307fd: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30804: mov dword ptr [rbp - 0x180], r14d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x180a3080e: cmp bx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30840: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3084b: cmp r15w, word ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30891: mov dword ptr [rbp - 0x108], r15d
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180a308bc: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v20254;

    // 0x180a30906: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v20393;

    // 0x180a30926: cmp word ptr [rbp - 0x15c], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30938: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30949: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180a30953: mov dword ptr [rbp - 0x138], r14d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180a30972: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v20534;

    // 0x180a30991: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20564;

    // 0x180a309df: shr dword ptr [rbp - 0xb8], 5
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180a309f9: mov dword ptr [rbp - 0x178], edx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x180a30a1f: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30a25: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180a30a44: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30a4b: mov dword ptr [rbp - 0xdc], ebx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x180a30a5a: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30a61: mov dword ptr [rbp - 0x1b0], edx
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x180a30a89: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v20892;

    // 0x180a30ab5: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30abc: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180a30b00: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30b44: cmp r12w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30b55: cmp di, word ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30bab: cmp ax, word ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30bba: cmp di, word ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30bc9: cmp r9w, word ptr [rbp - 0x15c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30d03: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v21757;

    // 0x180a30d2c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v21793;

    // 0x180a30d75: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21904;

    // 0x180a30d8f: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v21930;

    // 0x180a30dba: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v21988;

    // 0x180a30dc1: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v22003;

    // 0x180a30dce: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v22023;

    // 0x180a30dd9: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v22040;

    // 0x180a30de6: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v22060;

    // 0x180a30df1: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v22077;

    // 0x180a30dff: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22097;

    // 0x180a30e20: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v22151;

    // 0x180a30e30: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30e3b: mov dword ptr [rbp - 0x15c], esi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x180a30e43: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30e4c: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x180a30e81: mov dword ptr [rbp - 0x238], edi
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x180a30e90: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a30e9b: mov dword ptr [rbp - 0x168], ecx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x180a30eaa: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v22364;

    // 0x180a30ece: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180a30ee9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22436;

    // 0x180a30f14: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22481;

    // 0x180a30f2b: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22502;

    // 0x180a30f3a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22519;

    // 0x180a30f46: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22539;

    // 0x180a30f52: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22559;

    // 0x180a30f72: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v22599;

    // 0x180a30f88: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22630;

    // 0x180a30fac: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22676;

    // 0x180a30fc1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v22707;

    // 0x180a30fd0: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v22732;

    // 0x180a31001: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a31008: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180a31020: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a31028: mov dword ptr [rbp - 0x38], r9d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180a3103f: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a31047: mov dword ptr [rbp - 0xe8], r8d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180a3105e: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a31065: mov dword ptr [rbp - 0x88], r9d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180a31096: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3109d: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180a310a2: cmp r12w, word ptr [rbp - 0x238]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a310ae: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180a310bd: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180a3110a: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v23135;

    // 0x180a31171: mov dword ptr [rbp - 0xa8], ebx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180a31179: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3118b: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a31195: mov dword ptr [rbp - 0x210], edi
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x180a311a2: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180a311b3: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v23389;

    // 0x180a311c5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23406;

    // 0x180a311d6: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180a311e3: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180a311f0: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180a31200: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180a31209: shr dword ptr [rbp - 0x120], 5
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180a31210: shr dword ptr [rbp - 0x188], 5
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x180a31217: shr dword ptr [rbp - 0x1e8], 5
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x180a3121e: shr dword ptr [rbp - 0x128], 5
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x180a31229: shr dword ptr [rbp - 0x98], 5
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180a3124b: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180a31251: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a31258: mov dword ptr [rbp - 0x48], r8d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180a31267: mov dword ptr [rbp - 0xf8], edi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x180a31283: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180a3128e: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a31295: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180a312a4: cmp r10w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a312ac: mov dword ptr [rbp - 0xc8], edi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180a312d9: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180a312f8: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a31300: mov dword ptr [rbp - 0x130], edi
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x180a31344: cmp cx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a3138b: cmp r14w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a31397: cmp di, word ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x0;
```
