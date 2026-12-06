# Devirtualized pseudocode — chain bdll_1803e117b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e117b` |
| seed | `0x594ace72fb526e23` |
| insns_emulated | `977` |
| expected_insns | `885` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 870 |
| raw mem_writes | 1140 |
| stmts after lifting | 2010 |
| constant-only writes before fold | 1275 |
| constant-only writes after fold  | 1275 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xd7bb99a1594fbdd8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2854 - v2848)
    t2 = (v3131 - v2925)
    t3 = (v2852 - v3599)
    t4 = (v3601 - v3628)
    t5 = (v3643 + v3635)
    t6 = (v3628 + v3599)
    t7 = (v5902 - v5904)
    t8 = (v5922 - v5904)
    t9 = (v5953 + v5943)
   t10 = (v5999 + v5943)
   t11 = (v6041 + v6033)
   t12 = (v5943 + v6057)
   t13 = (v6139 + v6129)
   t14 = (v6206 - v6208)
   t15 = (v6218 + v6210)
   t16 = (v6230 - v5920)
   t17 = (v6232 - v6242)
   t18 = (v6257 + v6249)
   t19 = (v6267 - v6228)
   t20 = (v6269 - v5936)
   t21 = (v6285 + v6277)
   t22 = (v6342 + v5936)
   t23 = (v6242 + v6419)
   t24 = (v6299 - v6423)
   t25 = (v6441 + v6433)
   t26 = (v6419 + v6395)
   t27 = (v6308 - v6423)
   t28 = (v6722 + v6714)
   t29 = (v6748 + v6740)
   t30 = (v6834 - v6836)
   t31 = (v6850 - v6836)
   t32 = (v7011 - v7013)
   t33 = (v7023 + v7015)
   t34 = (v7037 - v7045)
   t35 = (v7059 - v7013)
   t36 = (v7087 + v7085)
   t37 = (v7101 + v7045)
   t38 = (v7119 + v7127)
   t39 = (v7450 * v7448)
   t40 = (v7456 >> 0x20)
   t41 = (v7465 >> 0x3c)
   t42 = (v7458 >> (zext<64>(extract<7:0>(v7467)) & 0x3f))
   t43 = (v7474 ^ v7452)
   t44 = (v7481 * v7448)
   t45 = (v7488 ^ v7446)
   t46 = (v7499 * v7492)
   t47 = (v7505 ^ v7501)
   t48 = (v7492 * v7522)
   t49 = (v7528 ^ v7524)
   t50 = (v7547 * v7444)
   t51 = extract<127:64>((zext<?>(v7547) * 0xa1c53d8))
   t52 = extract<63:0>(bvudiv(concat(v7550, v7549), 0x0))
   t53 = extract<63:0>(bvurem(concat(v7550, v7549), 0x0))
   t54 = extract<63:56>(v2059)
   t55 = extract<55:48>(v2059)
   t56 = extract<47:40>(v2059)
   t57 = extract<39:32>(v2059)
   t58 = extract<31:24>(v2059)
   t59 = extract<23:16>(v2059)
   t60 = extract<15:8>(v2059)
   t61 = extract<63:56>(v2050)
   t62 = extract<55:48>(v2050)
   t63 = extract<47:40>(v2050)
   t64 = extract<39:32>(v2050)
   t65 = extract<31:24>(v2050)
   t66 = extract<23:16>(v2050)
   t67 = extract<15:8>(v2050)
   t68 = extract<63:56>(v2056)
   t69 = extract<55:48>(v2056)
   t70 = extract<47:40>(v2056)
   t71 = extract<39:32>(v2056)
   t72 = extract<31:24>(v2056)
   t73 = extract<23:16>(v2056)
   t74 = extract<15:8>(v2056)
   t75 = extract<63:56>(v2048)
   t76 = extract<55:48>(v2048)
   t77 = extract<47:40>(v2048)
   t78 = extract<39:32>(v2048)
   t79 = extract<31:24>(v2048)
   t80 = extract<23:16>(v2048)
   t81 = extract<15:8>(v2048)
   t82 = extract<63:56>(v2049)
   t83 = extract<55:48>(v2049)
   t84 = extract<47:40>(v2049)
   t85 = extract<39:32>(v2049)
   t86 = extract<31:24>(v2049)
   t87 = extract<23:16>(v2049)
   t88 = extract<15:8>(v2049)
   t89 = extract<63:56>(v2055)
   t90 = extract<55:48>(v2055)
   t91 = extract<47:40>(v2055)
   t92 = extract<39:32>(v2055)
   t93 = extract<31:24>(v2055)
   t94 = extract<23:16>(v2055)
   t95 = extract<15:8>(v2055)
   t96 = extract<63:56>(v2054)
   t97 = extract<55:48>(v2054)
   t98 = extract<47:40>(v2054)
   t99 = extract<39:32>(v2054)
  t100 = extract<31:24>(v2054)
  t101 = extract<23:16>(v2054)
  t102 = extract<15:8>(v2054)
  t103 = extract<63:56>(v2051)
  t104 = extract<55:48>(v2051)
  t105 = extract<47:40>(v2051)
  t106 = extract<39:32>(v2051)
  t107 = extract<31:24>(v2051)
  t108 = extract<23:16>(v2051)
  t109 = extract<15:8>(v2051)
  t110 = extract<63:56>(v2247)
  t111 = extract<55:48>(v2247)
  t112 = extract<47:40>(v2247)
  t113 = extract<39:32>(v2247)
  t114 = extract<31:24>(v2247)
  t115 = extract<23:16>(v2247)
  t116 = extract<15:8>(v2247)
  t117 = extract<63:56>(v2058)
  t118 = extract<55:48>(v2058)
  t119 = extract<47:40>(v2058)
  t120 = extract<39:32>(v2058)
  t121 = extract<31:24>(v2058)
  t122 = extract<23:16>(v2058)
  t123 = extract<15:8>(v2058)
  t124 = extract<63:56>(v2053)
  t125 = extract<55:48>(v2053)
  t126 = extract<47:40>(v2053)
  t127 = extract<39:32>(v2053)
  t128 = extract<31:24>(v2053)
  t129 = extract<23:16>(v2053)
  t130 = extract<15:8>(v2053)
  t131 = extract<63:56>(v2057)
  t132 = extract<55:48>(v2057)
  t133 = extract<47:40>(v2057)
  t134 = extract<39:32>(v2057)
  t135 = extract<31:24>(v2057)
  t136 = extract<23:16>(v2057)
  t137 = extract<15:8>(v2057)
  t138 = extract<63:56>(v2807)
  t139 = extract<55:48>(v2807)
  t140 = extract<47:40>(v2807)
  t141 = extract<39:32>(v2807)
  t142 = extract<31:24>(v2807)
  t143 = extract<23:16>(v2807)
  t144 = extract<15:8>(v2807)
  t145 = extract<63:56>(v2820)
  t146 = extract<55:48>(v2820)
  t147 = extract<47:40>(v2820)
  t148 = extract<39:32>(v2820)
  t149 = extract<31:24>(v2820)
  t150 = extract<23:16>(v2820)
  t151 = extract<15:8>(v2820)
  t152 = extract<63:56>(v2835)
  t153 = extract<55:48>(v2835)
  t154 = extract<47:40>(v2835)
  t155 = extract<39:32>(v2835)
  t156 = extract<31:24>(v2835)
  t157 = extract<23:16>(v2835)
  t158 = extract<15:8>(v2835)
  t159 = extract<63:56>(v2848)
  t160 = extract<55:48>(v2848)
  t161 = extract<47:40>(v2848)
  t162 = extract<39:32>(v2848)
  t163 = extract<31:24>(v2848)
  t164 = extract<23:16>(v2848)
  t165 = extract<15:8>(v2848)
  t166 = extract<63:56>(v2906)
  t167 = extract<55:48>(v2906)
  t168 = extract<47:40>(v2906)
  t169 = extract<39:32>(v2906)
  t170 = extract<31:24>(v2906)
  t171 = extract<23:16>(v2906)
  t172 = extract<15:8>(v2906)
  t173 = extract<63:56>(v2940)
  t174 = extract<55:48>(v2940)
  t175 = extract<47:40>(v2940)
  t176 = extract<39:32>(v2940)
  t177 = extract<31:24>(v2940)
  t178 = extract<23:16>(v2940)
  t179 = extract<15:8>(v2940)
  t180 = extract<63:56>(v2966)
  t181 = extract<55:48>(v2966)
  t182 = extract<47:40>(v2966)
  t183 = extract<39:32>(v2966)
  t184 = extract<31:24>(v2966)
  t185 = extract<23:16>(v2966)
  t186 = extract<15:8>(v2966)
  t187 = extract<63:56>(v2979)
  t188 = extract<55:48>(v2979)
  t189 = extract<47:40>(v2979)
  t190 = extract<39:32>(v2979)
  t191 = extract<31:24>(v2979)
  t192 = extract<23:16>(v2979)
  t193 = extract<15:8>(v2979)
  t194 = extract<63:56>(v3005)
  t195 = extract<55:48>(v3005)
  t196 = extract<47:40>(v3005)
  t197 = extract<39:32>(v3005)
  t198 = extract<31:24>(v3005)
  t199 = extract<23:16>(v3005)
  t200 = extract<15:8>(v3005)
  t201 = extract<63:56>(v2925)
  t202 = extract<55:48>(v2925)
  t203 = extract<47:40>(v2925)
  t204 = extract<39:32>(v2925)
  t205 = extract<31:24>(v2925)
  t206 = extract<23:16>(v2925)
  t207 = extract<15:8>(v2925)
  t208 = extract<63:56>(v3665)
  t209 = extract<55:48>(v3665)
  t210 = extract<47:40>(v3665)
  t211 = extract<39:32>(v3665)
  t212 = extract<31:24>(v3665)
  t213 = extract<23:16>(v3665)
  t214 = extract<15:8>(v3665)
  t215 = extract<63:56>(v6185)
  t216 = extract<55:48>(v6185)
  t217 = extract<47:40>(v6185)
  t218 = extract<39:32>(v6185)
  t219 = extract<31:24>(v6185)
  t220 = extract<23:16>(v6185)
  t221 = extract<15:8>(v6185)
  t222 = extract<63:56>(v6342)
  t223 = extract<55:48>(v6342)
  t224 = extract<47:40>(v6342)
  t225 = extract<39:32>(v6342)
  t226 = extract<31:24>(v6342)
  t227 = extract<23:16>(v6342)
  t228 = extract<15:8>(v6342)
  t229 = extract<63:56>(v6357)
  t230 = extract<55:48>(v6357)
  t231 = extract<47:40>(v6357)
  t232 = extract<39:32>(v6357)
  t233 = extract<31:24>(v6357)
  t234 = extract<23:16>(v6357)
  t235 = extract<15:8>(v6357)
  t236 = extract<63:56>(v6762)
  t237 = extract<55:48>(v6762)
  t238 = extract<47:40>(v6762)
  t239 = extract<39:32>(v6762)
  t240 = extract<31:24>(v6762)
  t241 = extract<23:16>(v6762)
  t242 = extract<15:8>(v6762)
  t243 = extract<63:56>(v7137)
  t244 = extract<55:48>(v7137)
  t245 = extract<47:40>(v7137)
  t246 = extract<39:32>(v7137)
  t247 = extract<31:24>(v7137)
  t248 = extract<23:16>(v7137)
  t249 = extract<15:8>(v7137)
  t250 = extract<63:56>(v7372)
  t251 = extract<55:48>(v7372)
  t252 = extract<47:40>(v7372)
  t253 = extract<39:32>(v7372)
  t254 = extract<31:24>(v7372)
  t255 = extract<23:16>(v7372)
  t256 = extract<15:8>(v7372)
  t257 = extract<63:56>(v7330)
  t258 = extract<55:48>(v7330)
  t259 = extract<47:40>(v7330)
  t260 = extract<39:32>(v7330)
  t261 = extract<31:24>(v7330)
  t262 = extract<23:16>(v7330)
  t263 = extract<15:8>(v7330)
  t264 = extract<63:56>(v7364)
  t265 = extract<55:48>(v7364)
  t266 = extract<47:40>(v7364)
  t267 = extract<39:32>(v7364)
  t268 = extract<31:24>(v7364)
  t269 = extract<23:16>(v7364)
  t270 = extract<15:8>(v7364)
  t271 = (v7358 & v7507)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18173007c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809424af: mov rbp, rsp
    rbp = v2770;

    // 0x1809424b9: mov r13, r12
    r13 = v2673;

    // 0x1809424bc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1809424c7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1809424d3: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1809424dc: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1809424e1: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1809424ea: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1809424f2: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180942501: mov rax, rcx
    rax = v2852;

    // 0x180942504: sub rax, rsi
    rax = t1;

    // 0x18094252f: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180942543: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x18094254b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18094255a: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180942575: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180942581: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180942590: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x18094259f: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1809425b9: mov rdx, r9
    rdx = v3018;

    // 0x1809425c6: mov rax, r9
    rax = v3018;

    // 0x1809425d7: or rax, rsi
    rax = v3033;

    // 0x1809425f7: mov rdx, rcx
    rdx = v2852;

    // 0x180942605: mov rax, rcx
    rax = v2852;

    // 0x18094260f: sub rax, r8
    rax = t2;

    // 0x180942659: mov rsi, rcx
    rsi = v2852;

    // 0x180942670: add rdx, rax
    rdx = v3217;

    // 0x18094267d: mov rax, rbx
    rax = v2850;

    // 0x1809426c1: mov rbx, rsi
    rbx = v3328;

    // 0x1809426e2: add r15, rdi
    r15 = v3272;

    // 0x18094273c: sub rdx, rdi
    rdx = v3463;

    // 0x18094274f: add r15, rdi
    r15 = v3489;

    // 0x180942756: add r15, r8
    r15 = v3497;

    // 0x18094278f: add rdi, r8
    rdi = v3568;

    // 0x180942796: mov r14, qword ptr [rbp - 8]
    r14 = v3005;

    // 0x18094279a: sub rcx, r14
    rcx = t3;

    // 0x18094279d: mov rdx, r10
    rdx = v2919;

    // 0x1809427b5: sub rcx, rdx
    rcx = t4;

    // 0x1809427c2: add rdi, rcx
    rdi = t5;

    // 0x1809427c9: add rdx, r14
    rdx = t6;

    // 0x1809427cc: add rdx, rdi
    rdx = v3657;

    // 0x1809427dd: mov rbx, r9
    rbx = v3018;

    // 0x1809427e0: xor rbx, rdi
    rbx = v3684;

    // 0x1809427e7: mov rcx, rbx
    rcx = v3695;

    // 0x1809427ee: mov r11, rbx
    r11 = v3695;

    // 0x180942809: mov r12, r9
    r12 = v3018;

    // 0x18094280c: xor r12, r15
    r12 = v3724;

    // 0x180942813: mov rcx, r12
    rcx = v3746;

    // 0x18094281a: mov r8, r12
    r8 = v3746;

    // 0x18094284c: mov rbx, r9
    rbx = v3018;

    // 0x18094284f: xor rbx, r11
    rbx = v3814;

    // 0x180942856: mov rcx, rbx
    rcx = v3825;

    // 0x18094285d: mov r15, rbx
    r15 = v3825;

    // 0x180942888: mov r15, r9
    r15 = v3018;

    // 0x18094288b: xor r15, rbx
    r15 = v3881;

    // 0x180942892: mov rcx, r15
    rcx = v3892;

    // 0x180942899: mov r12, r15
    r12 = v3892;

    // 0x1809428cc: xor r9, r11
    r9 = v3964;

    // 0x1809428d3: mov rcx, r9
    rcx = v3973;

    // 0x1809428da: mov r15, r9
    r15 = v3973;

    // 0x180942905: mov rdx, rax
    rdx = v4034;

    // 0x180942916: mov rax, qword ptr [rbp - 0xa8]
    rax = v2992;

    // 0x18094291d: mov r8, rax
    r8 = v4056;

    // 0x180942920: xor r8, r11
    r8 = v4054;

    // 0x180942927: mov rcx, r8
    rcx = v4067;

    // 0x18094292e: mov r9, r8
    r9 = v4067;

    // 0x180942945: mov r15, rax
    r15 = v4056;

    // 0x180942948: xor r15, rbx
    r15 = v4103;

    // 0x18094294f: mov rcx, r15
    rcx = v4114;

    // 0x180942956: mov r8, r15
    r8 = v4114;

    // 0x180942978: mov rbx, rax
    rbx = v4056;

    // 0x18094297b: xor rbx, r11
    rbx = v4165;

    // 0x180942982: mov rcx, rbx
    rcx = v4176;

    // 0x180942989: mov r15, rbx
    r15 = v4176;

    // 0x1809429bb: mov r14, qword ptr [rbp - 0x18]
    r14 = v3270;

    // 0x1809429d3: sub r9, rdi
    r9 = v4267;

    // 0x1809429ea: mov r15, rax
    r15 = v4056;

    // 0x1809429ed: xor r15, r11
    r15 = v4290;

    // 0x1809429f4: mov rcx, r15
    rcx = v4301;

    // 0x1809429fb: mov r12, r15
    r12 = v4301;

    // 0x180942a26: mov r12, r11
    r12 = v4372;

    // 0x180942a37: mov r11, rax
    r11 = v4056;

    // 0x180942a3a: xor r11, r10
    r11 = v4378;

    // 0x180942a41: mov rcx, r11
    rcx = v4389;

    // 0x180942a48: mov r15, r11
    r15 = v4389;

    // 0x180942a6d: add r9, rdi
    r9 = v4241;

    // 0x180942a70: mov rcx, r15
    rcx = v4447;

    // 0x180942a73: sub rcx, r9
    rcx = v4473;

    // 0x180942a87: add r13, r9
    r13 = v4465;

    // 0x180942a94: mov r8, rax
    r8 = v4056;

    // 0x180942a97: xor r8, r9
    r8 = v4505;

    // 0x180942a9e: mov rcx, r8
    rcx = v4516;

    // 0x180942aa5: mov rdi, r8
    rdi = v4516;

    // 0x180942abc: mov r11, rax
    r11 = v4056;

    // 0x180942abf: xor r11, r10
    r11 = v4552;

    // 0x180942ac6: mov rcx, r11
    rcx = v4563;

    // 0x180942acd: mov r8, r11
    r8 = v4563;

    // 0x180942aef: mov r10, rax
    r10 = v4056;

    // 0x180942af2: xor r10, r9
    r10 = v4614;

    // 0x180942af9: mov rcx, r10
    rcx = v4625;

    // 0x180942b00: mov r11, r10
    r11 = v4625;

    // 0x180942b3d: sub rdx, r13
    rdx = v4699;

    // 0x180942b4e: mov r11, rdx
    r11 = v4722;

    // 0x180942b64: mov r9, rax
    r9 = v4056;

    // 0x180942b67: xor r9, rsi
    r9 = v4744;

    // 0x180942b6e: mov rcx, r9
    rcx = v4755;

    // 0x180942b75: mov r10, r9
    r10 = v4755;

    // 0x180942ba5: mov r9, rax
    r9 = v4056;

    // 0x180942ba8: xor r9, rsi
    r9 = v4821;

    // 0x180942baf: mov rcx, r9
    rcx = v4832;

    // 0x180942bb6: mov r10, r9
    r10 = v4832;

    // 0x180942bd6: sub r10, r13
    r10 = v4892;

    // 0x180942bd9: sub r10, r11
    r10 = v4899;

    // 0x180942bdc: mov rsi, r11
    rsi = v4726;

    // 0x180942bfa: mov r11, rax
    r11 = v4056;

    // 0x180942bfd: xor r11, r10
    r11 = v4938;

    // 0x180942c04: mov rcx, r11
    rcx = v4949;

    // 0x180942c0b: mov r9, r11
    r9 = v4949;

    // 0x180942c1f: mov r15, rax
    r15 = v4056;

    // 0x180942c22: xor r15, rbx
    r15 = v4978;

    // 0x180942c29: mov rcx, r15
    rcx = v4989;

    // 0x180942c30: mov r8, r15
    r8 = v4989;

    // 0x180942c62: mov r11, rax
    r11 = v4056;

    // 0x180942c65: xor r11, r9
    r11 = v5056;

    // 0x180942c6c: mov rcx, r11
    rcx = v5067;

    // 0x180942c73: mov rbx, r11
    rbx = v5067;

    // 0x180942c9b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3428;

    // 0x180942ca5: add r9, r13
    r9 = v4497;

    // 0x180942cb2: sub r11, r9
    r11 = v5148;

    // 0x180942cd3: mov r15, rax
    r15 = v4056;

    // 0x180942cd6: mov rsi, rax
    rsi = v4056;

    // 0x180942cd9: xor r15, r10
    r15 = v5184;

    // 0x180942ce0: mov rcx, r15
    rcx = v5197;

    // 0x180942ce7: mov r12, r15
    r12 = v5197;

    // 0x180942cfb: mov rax, qword ptr [rbp - 0x48]
    rax = v3509;

    // 0x180942cff: mov r14, qword ptr [rbp - 0x38]
    r14 = v3580;

    // 0x180942d23: mov rax, qword ptr [rbp - 0x40]
    rax = v3611;

    // 0x180942d27: mov rcx, qword ptr [rbp - 8]
    rcx = v3005;

    // 0x180942d2b: mov rax, qword ptr [rax + rcx]
    rax = v3178;

    // 0x180942d3d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3665;

    // 0x180942d53: xor rsi, rax
    rsi = v5310;

    // 0x180942d5a: mov rcx, rsi
    rcx = v5319;

    // 0x180942d61: mov r12, rsi
    r12 = v5319;

    // 0x180942d7b: sub r12, r13
    r12 = v5368;

    // 0x180942d7e: sub r12, qword ptr [rbp - 0x20]
    r12 = v5375;

    // 0x180942d82: sub r12, rdi
    r12 = v5383;

    // 0x180942d85: sub r12, r11
    r12 = v5391;

    // 0x180942d95: add r9, qword ptr [rbp - 0xb0]
    r9 = v2794;

    // 0x180942d9c: add r9, r11
    r9 = v5417;

    // 0x180942db0: add rcx, rax
    rcx = v5435;

    // 0x180942db7: mov r12, qword ptr [rbp - 0x10]
    r12 = v2820;

    // 0x180942dbb: sub r12, r14
    r12 = v5466;

    // 0x180942dbe: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4034;

    // 0x180942dc2: mov rax, rbx
    rax = v5476;

    // 0x180942dc9: add r14, rax
    r14 = v5480;

    // 0x180942dcc: mov r9, qword ptr [rbp - 0x50]
    r9 = v2966;

    // 0x180942dd0: sub r9, r14
    r9 = v5492;

    // 0x180942dd3: mov rdx, r9
    rdx = v5494;

    // 0x180942dd6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4249;

    // 0x180942dde: add rax, rdx
    rax = v5506;

    // 0x180942de1: sub r12, rax
    r12 = v5468;

    // 0x180942dfc: add rcx, rax
    rcx = v5532;

    // 0x180942e07: sub rax, rcx
    rax = v5528;

    // 0x180942e14: add rdi, rax
    rdi = v5565;

    // 0x180942e17: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4418;

    // 0x180942e26: sub rax, rdi
    rax = v5557;

    // 0x180942e33: add rdi, rax
    rdi = v5600;

    // 0x180942e36: mov r15, qword ptr [rbp - 0x88]
    r15 = v4709;

    // 0x180942e45: sub rax, rdi
    rax = v5592;

    // 0x180942e52: add rdi, rax
    rdi = v5635;

    // 0x180942e55: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4863;

    // 0x180942e64: sub rax, rdi
    rax = v5627;

    // 0x180942e71: add r13, rax
    r13 = v5670;

    // 0x180942e74: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5158;

    // 0x180942e83: sub rax, r13
    rax = v5662;

    // 0x180942e90: add r13, rax
    r13 = v5705;

    // 0x180942e9b: or r10, rdi
    r10 = v5680;

    // 0x180942ea2: mov rax, r12
    rax = v5518;

    // 0x180942ea9: mov r13, rcx
    r13 = v5575;

    // 0x180942eac: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2953;

    // 0x180942eb0: sub rdi, r14
    rdi = v5756;

    // 0x180942eb3: sub rdi, rdx
    rdi = v5758;

    // 0x180942eb6: sub rdi, rax
    rdi = v5766;

    // 0x180942ec1: mov r8, rdi
    r8 = v5782;

    // 0x180942ec4: add rax, rdx
    rax = v5506;

    // 0x180942ec7: mov rdi, r9
    rdi = v5494;

    // 0x180942eca: sub rdi, rax
    rdi = v5798;

    // 0x180942ecd: sub rdi, r8
    rdi = v5800;

    // 0x180942ed0: add rdx, r14
    rdx = v5484;

    // 0x180942ed3: mov rax, r12
    rax = v5518;

    // 0x180942ed6: sub rax, rcx
    rax = v5824;

    // 0x180942ed9: add rdx, rcx
    rdx = v5786;

    // 0x180942ee0: mov r12, r11
    r12 = v5645;

    // 0x180942ee3: sub rdi, rax
    rdi = v5808;

    // 0x180942ee6: add rdx, rax
    rdx = v5842;

    // 0x180942eed: add rdx, rdi
    rdx = v5864;

    // 0x180942ef0: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x180942ef7: mov rcx, qword ptr [rbp - 8]
    rcx = v5447;

    // 0x180942f02: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2835;

    // 0x180942f06: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2979;

    // 0x180942f0d: sub rdi, r11
    rdi = t7;

    // 0x180942f10: mov rax, rbx
    rax = v5476;

    // 0x180942f17: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2927;

    // 0x180942f1e: mov rcx, r10
    rcx = v5920;

    // 0x180942f21: sub rcx, r11
    rcx = t8;

    // 0x180942f2e: mov r14, qword ptr [rbp - 0x18]
    r14 = v3270;

    // 0x180942f35: sub rcx, rax
    rcx = v5924;

    // 0x180942f45: add rdx, rcx
    rdx = t9;

    // 0x180942f4c: sub rdi, rax
    rdi = v5906;

    // 0x180942f4f: sub rdi, rdx
    rdi = v5973;

    // 0x180942f52: mov rsi, rdi
    rsi = v5981;

    // 0x180942f55: mov r9, rdi
    r9 = v5981;

    // 0x180942f6d: add rdi, rcx
    rdi = t10;

    // 0x180942f70: sub rdi, rdx
    rdi = v6017;

    // 0x180942f73: sub rdi, rsi
    rdi = v6025;

    // 0x180942f80: add r8, rdi
    r8 = t11;

    // 0x180942f98: add rcx, rdi
    rcx = t12;

    // 0x180942f9b: sub rcx, rdx
    rcx = v6075;

    // 0x180942f9e: sub rcx, rsi
    rcx = v6083;

    // 0x180942fa1: add rsi, r8
    rsi = v6051;

    // 0x180942fa4: sub rcx, r8
    rcx = v6091;

    // 0x180942fa7: mov rdi, r9
    rdi = v5991;

    // 0x180942faa: sub rdi, rsi
    rdi = v6115;

    // 0x180942fb1: sub rcx, rdi
    rcx = v6107;

    // 0x180942fb4: mov r8, rdi
    r8 = v6125;

    // 0x180942fc1: add rdi, rcx
    rdi = t13;

    // 0x180942fc4: add rax, r11
    rax = v5904;

    // 0x180942fc7: add rax, rdx
    rax = v6149;

    // 0x180942fca: add rax, rsi
    rax = v6157;

    // 0x180942fcd: add rax, r8
    rax = v6165;

    // 0x180942fd5: add rax, rdi
    rax = v6173;

    // 0x180942fd8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2792;

    // 0x180942fe3: mov rax, qword ptr [rbp - 0x68]
    rax = v2906;

    // 0x180942fe7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3308;

    // 0x180942fee: sub rax, rdx
    rax = t14;

    // 0x180942ffb: add rdi, rax
    rdi = t15;

    // 0x180942ffe: mov rcx, r10
    rcx = v5920;

    // 0x180943001: mov rax, qword ptr [rbp - 0xd8]
    rax = v2925;

    // 0x180943008: sub rax, r10
    rax = t16;

    // 0x180943018: sub rax, r15
    rax = t17;

    // 0x180943025: add r10, rax
    r10 = t18;

    // 0x180943028: mov rax, qword ptr [rbp - 0xf0]
    rax = v2848;

    // 0x18094302f: sub rax, rcx
    rax = t19;

    // 0x180943032: sub rax, rbx
    rax = t20;

    // 0x18094303f: add r12, rax
    r12 = t21;

    // 0x18094304c: mov rax, r14
    rax = v5934;

    // 0x18094306a: or rax, r13
    rax = v6326;

    // 0x18094306d: mov r14, rax
    r14 = v6333;

    // 0x180943070: imul rax, r12
    rax = v6287;

    // 0x180943078: add rax, rbx
    rax = t22;

    // 0x18094308a: mov rax, qword ptr [rbp - 0x78]
    rax = v4034;

    // 0x180943092: add rdx, rax
    rdx = v6208;

    // 0x180943098: imul r14, r10
    r14 = v6259;

    // 0x18094309c: add r15, r14
    r15 = t23;

    // 0x1809430a3: sub rsi, r15
    rsi = t24;

    // 0x1809430b0: add r11, rsi
    r11 = t25;

    // 0x1809430b3: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4709;

    // 0x1809430be: sub r10, r11
    r10 = v6259;

    // 0x1809430c4: add r14, r13
    r14 = t26;

    // 0x1809430dc: sub rdi, rax
    rdi = v6220;

    // 0x1809430df: sub rdi, rsi
    rdi = v6503;

    // 0x1809430e2: mov r13, rdi
    r13 = v6511;

    // 0x1809430ed: sub r8, rsi
    r8 = v6431;

    // 0x1809430f0: sub r8, r13
    r8 = v6525;

    // 0x180943104: sub rdi, r13
    rdi = v6511;

    // 0x180943107: sub rdi, rdx
    rdi = v6555;

    // 0x18094310a: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4863;

    // 0x180943118: sub rcx, rsi
    rcx = v6577;

    // 0x18094311b: sub rcx, r13
    rcx = v6585;

    // 0x18094311e: sub rcx, rdx
    rcx = v6593;

    // 0x180943121: sub rcx, rdi
    rcx = v6601;

    // 0x180943131: add rax, qword ptr [rbp - 0xd0]
    rax = v3328;

    // 0x180943138: add rax, rsi
    rax = v6627;

    // 0x18094313b: add rax, r13
    rax = v6635;

    // 0x18094313e: add rax, rdx
    rax = v6643;

    // 0x180943141: add rax, rdi
    rax = v6651;

    // 0x180943144: mov r13, qword ptr [rbp - 0x10]
    r13 = v5730;

    // 0x18094314c: add rax, r8
    rax = v6659;

    // 0x18094314f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2792;

    // 0x18094315d: sub r9, r15
    r9 = t27;

    // 0x180943164: sub r9, r11
    r9 = v6694;

    // 0x180943167: sub r9, r10
    r9 = v6706;

    // 0x180943174: add rax, r9
    rax = t28;

    // 0x180943177: add r14, r11
    r14 = v6473;

    // 0x18094317a: add r14, r10
    r14 = v6732;

    // 0x180943187: add rcx, r14
    rcx = t29;

    // 0x18094318e: add rcx, rax
    rcx = v6750;

    // 0x180943198: mov r15, rdx
    r15 = v6681;

    // 0x18094319b: mov r11, qword ptr [rbp - 0x88]
    r11 = v4709;

    // 0x1809431a2: mov rcx, r11
    rcx = v6783;

    // 0x1809431a5: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4249;

    // 0x1809431a9: or rcx, rdi
    rcx = v6787;

    // 0x1809431ac: mov r10, qword ptr [rbp - 0x90]
    r10 = v4418;

    // 0x1809431b3: or rcx, r10
    rcx = v6796;

    // 0x1809431b6: or rcx, r13
    rcx = v6667;

    // 0x1809431b9: or rcx, rbx
    rcx = v6571;

    // 0x1809431bc: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4034;

    // 0x1809431c0: or rcx, rdx
    rcx = v6819;

    // 0x1809431d1: mov r9, qword ptr [rbp - 0x110]
    r9 = v2940;

    // 0x1809431d8: mov r14, qword ptr [rbp - 0x48]
    r14 = v5289;

    // 0x1809431dc: sub r9, r14
    r9 = t30;

    // 0x1809431e3: mov r8, qword ptr [rbp - 0x118]
    r8 = v2807;

    // 0x1809431ea: sub r8, r14
    r8 = t31;

    // 0x1809431ed: sub r8, rdx
    r8 = v6852;

    // 0x1809431f0: mov rsi, r8
    rsi = v6860;

    // 0x1809431f7: lea rdi, [rdx + r14]
    rdi = v6836;

    // 0x1809431fb: sub r9, rdx
    r9 = v6838;

    // 0x1809431fe: sub r9, rsi
    r9 = v6876;

    // 0x180943201: mov rdx, r9
    rdx = v6884;

    // 0x180943208: add rdi, rsi
    rdi = v6874;

    // 0x18094320b: sub r8, rsi
    r8 = v6860;

    // 0x18094320e: add rdi, rdx
    rdi = v6898;

    // 0x180943211: sub r8, rdx
    r8 = v6906;

    // 0x180943214: sub r9, rdx
    r9 = v6884;

    // 0x180943217: mov rdx, r8
    rdx = v6922;

    // 0x18094321e: add rdi, rdx
    rdi = v6914;

    // 0x180943221: sub r9, rdx
    r9 = v6930;

    // 0x180943224: sub r8, rdx
    r8 = v6922;

    // 0x18094322b: add rdi, r9
    rdi = v6944;

    // 0x18094322e: sub r8, r9
    r8 = v6960;

    // 0x180943235: add r8, rdi
    r8 = v6972;

    // 0x18094323f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5999;

    // 0x180943243: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6357;

    // 0x180943247: sub rsi, rdi
    rsi = t32;

    // 0x180943254: add rdx, rsi
    rdx = t33;

    // 0x18094325b: sub r12, rdx
    r12 = v6287;

    // 0x18094325e: mov r8, qword ptr [rbp - 0x70]
    r8 = v6342;

    // 0x180943262: sub r12, r8
    r12 = t34;

    // 0x180943269: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6057;

    // 0x18094326d: sub rsi, rdi
    rsi = t35;

    // 0x180943270: sub rsi, rdx
    rsi = v7061;

    // 0x180943273: sub rsi, r12
    rsi = v7069;

    // 0x180943276: mov rdi, rsi
    rdi = v7077;

    // 0x180943283: add rsi, rdi
    rsi = t36;

    // 0x18094328a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6376;

    // 0x18094328e: add rdi, r8
    rdi = t37;

    // 0x180943291: add rdi, rdx
    rdi = v7103;

    // 0x180943294: add rdi, r12
    rdi = v7111;

    // 0x1809432a1: add rdi, rdx
    rdi = t38;

    // 0x1809432a4: add rdi, rsi
    rdi = v7129;

    // 0x1809432a7: mov r12, r15
    r12 = v6781;

    // 0x1809432b1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2992;

    // 0x1809432d0: add rcx, qword ptr [rbp - 0x108]
    rcx = v3178;

    // 0x1809432fd: add rax, qword ptr [rbp - 0xf8]
    rax = v2833;

    // 0x180943304: add rax, qword ptr [rbp - 0x50]
    rax = v7230;

    // 0x180943308: add rax, qword ptr [rbp - 0x40]
    rax = v7238;

    // 0x18094330c: add rax, qword ptr [rbp - 0x38]
    rax = v7246;

    // 0x180943310: add rax, qword ptr [rbp - 0x30]
    rax = v7254;

    // 0x180943314: add rax, qword ptr [rbp - 0x28]
    rax = v7262;

    // 0x180943318: add rax, qword ptr [rbp - 0x20]
    rax = v7270;

    // 0x180943334: pop rbp
    rbp = v2057;

    // 0x1803f4cea: mov rsp, r12
    rsp = v7145;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5868;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6185;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6673;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6762;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6992;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7137;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7182;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7346;

    // 0x18014a178: mov rax, rcx
    rax = v7344;

    // 0x18014a185: mov rsi, rcx
    rsi = v7344;

    // 0x18014a188: imul rsi, r11
    rsi = t39;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7452;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t40;

    // 0x18014a193: mov rcx, rsi
    rcx = v7452;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t41;

    // 0x18014a19a: shr rdx, cl
    rdx = t42;

    // 0x18014a19d: xor rdx, rsi
    rdx = t43;

    // 0x18014a1a0: imul rdx, r11
    rdx = t44;

    // 0x18014a1a4: xor rdx, rax
    rdx = t45;

    // 0x18014a1b1: imul rax, rdx
    rax = t46;

    // 0x18014a1bf: xor rcx, rax
    rcx = t47;

    // 0x18014a1d1: imul rdx, rax
    rdx = t48;

    // 0x18014a1df: xor rsi, rdx
    rsi = t49;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7507;

    // 0x18014a1ea: mov rax, r11
    rax = v7537;

    // 0x18014a1ed: mul r10
    rax = t50;
    rdx = t51;

    // 0x18014a1f0: div r8
    rax = t52;
    rdx = t53;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t54;
    *(uint8_t*)0x7fff001fee4e = t55;
    *(uint8_t*)0x7fff001fee4d = t56;
    *(uint8_t*)0x7fff001fee4c = t57;
    *(uint8_t*)0x7fff001fee4b = t58;
    *(uint8_t*)0x7fff001fee4a = t59;
    *(uint8_t*)0x7fff001fee49 = t60;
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
    *(uint8_t*)0x7fff001fee7f = t61;
    *(uint8_t*)0x7fff001fee7e = t62;
    *(uint8_t*)0x7fff001fee7d = t63;
    *(uint8_t*)0x7fff001fee7c = t64;
    *(uint8_t*)0x7fff001fee7b = t65;
    *(uint8_t*)0x7fff001fee7a = t66;
    *(uint8_t*)0x7fff001fee79 = t67;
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
    *(uint8_t*)0x7fff001fee27 = t68;
    *(uint8_t*)0x7fff001fee26 = t69;
    *(uint8_t*)0x7fff001fee25 = t70;
    *(uint8_t*)0x7fff001fee24 = t71;
    *(uint8_t*)0x7fff001fee23 = t72;
    *(uint8_t*)0x7fff001fee22 = t73;
    *(uint8_t*)0x7fff001fee21 = t74;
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
    *(uint8_t*)0x7fff001feebf = t75;
    *(uint8_t*)0x7fff001feebe = t76;
    *(uint8_t*)0x7fff001feebd = t77;
    *(uint8_t*)0x7fff001feebc = t78;
    *(uint8_t*)0x7fff001feebb = t79;
    *(uint8_t*)0x7fff001feeba = t80;
    *(uint8_t*)0x7fff001feeb9 = t81;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t82;
    *(uint8_t*)0x7fff001feec6 = t83;
    *(uint8_t*)0x7fff001feec5 = t84;
    *(uint8_t*)0x7fff001feec4 = t85;
    *(uint8_t*)0x7fff001feec3 = t86;
    *(uint8_t*)0x7fff001feec2 = t87;
    *(uint8_t*)0x7fff001feec1 = t88;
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
    *(uint8_t*)0x7fff001feee7 = t89;
    *(uint8_t*)0x7fff001feee6 = t90;
    *(uint8_t*)0x7fff001feee5 = t91;
    *(uint8_t*)0x7fff001feee4 = t92;
    *(uint8_t*)0x7fff001feee3 = t93;
    *(uint8_t*)0x7fff001feee2 = t94;
    *(uint8_t*)0x7fff001feee1 = t95;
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
    *(uint8_t*)0x7fff001feeff = t96;
    *(uint8_t*)0x7fff001feefe = t97;
    *(uint8_t*)0x7fff001feefd = t98;
    *(uint8_t*)0x7fff001feefc = t99;
    *(uint8_t*)0x7fff001feefb = t100;
    *(uint8_t*)0x7fff001feefa = t101;
    *(uint8_t*)0x7fff001feef9 = t102;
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
    *(uint8_t*)0x7fff001fef0f = t103;
    *(uint8_t*)0x7fff001fef0e = t104;
    *(uint8_t*)0x7fff001fef0d = t105;
    *(uint8_t*)0x7fff001fef0c = t106;
    *(uint8_t*)0x7fff001fef0b = t107;
    *(uint8_t*)0x7fff001fef0a = t108;
    *(uint8_t*)0x7fff001fef09 = t109;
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
    *(uint8_t*)0x7fff001fef37 = t110;
    *(uint8_t*)0x7fff001fef36 = t111;
    *(uint8_t*)0x7fff001fef35 = t112;
    *(uint8_t*)0x7fff001fef34 = t113;
    *(uint8_t*)0x7fff001fef33 = t114;
    *(uint8_t*)0x7fff001fef32 = t115;
    *(uint8_t*)0x7fff001fef31 = t116;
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
    *(uint8_t*)0x7fff001fef67 = t117;
    *(uint8_t*)0x7fff001fef66 = t118;
    *(uint8_t*)0x7fff001fef65 = t119;
    *(uint8_t*)0x7fff001fef64 = t120;
    *(uint8_t*)0x7fff001fef63 = t121;
    *(uint8_t*)0x7fff001fef62 = t122;
    *(uint8_t*)0x7fff001fef61 = t123;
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
    *(uint8_t*)0x7fff001fef7f = t124;
    *(uint8_t*)0x7fff001fef7e = t125;
    *(uint8_t*)0x7fff001fef7d = t126;
    *(uint8_t*)0x7fff001fef7c = t127;
    *(uint8_t*)0x7fff001fef7b = t128;
    *(uint8_t*)0x7fff001fef7a = t129;
    *(uint8_t*)0x7fff001fef79 = t130;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t131;
    *(uint8_t*)0x7fff001fefbe = t132;
    *(uint8_t*)0x7fff001fefbd = t133;
    *(uint8_t*)0x7fff001fefbc = t134;
    *(uint8_t*)0x7fff001fefbb = t135;
    *(uint8_t*)0x7fff001fefba = t136;
    *(uint8_t*)0x7fff001fefb9 = t137;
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

    // 0x1803e1192: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18173008d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18173009e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809424ae: push rbp
    *(uint8_t*)0x7fff001fee37 = t131;
    *(uint8_t*)0x7fff001fee36 = t132;
    *(uint8_t*)0x7fff001fee35 = t133;
    *(uint8_t*)0x7fff001fee34 = t134;
    *(uint8_t*)0x7fff001fee33 = t135;
    *(uint8_t*)0x7fff001fee32 = t136;
    *(uint8_t*)0x7fff001fee31 = t137;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809424c0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xc5;
    *(uint8_t*)0x7fff001fed86 = 0x33;
    *(uint8_t*)0x7fff001fed85 = 0x5;
    *(uint8_t*)0x7fff001fed84 = 0x2b;
    *(uint8_t*)0x7fff001fed83 = 0xb5;
    *(uint8_t*)0x7fff001fed82 = 0xee;
    *(uint8_t*)0x7fff001fed81 = 0x3c;
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x1809424cc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t138;
    *(uint8_t*)0x7fff001fed1e = t139;
    *(uint8_t*)0x7fff001fed1d = t140;
    *(uint8_t*)0x7fff001fed1c = t141;
    *(uint8_t*)0x7fff001fed1b = t142;
    *(uint8_t*)0x7fff001fed1a = t143;
    *(uint8_t*)0x7fff001fed19 = t144;
    *(uint64_t*)0x7fff001fed18 = v2807;

    // 0x1809424d8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t145;
    *(uint8_t*)0x7fff001fee26 = t146;
    *(uint8_t*)0x7fff001fee25 = t147;
    *(uint8_t*)0x7fff001fee24 = t148;
    *(uint8_t*)0x7fff001fee23 = t149;
    *(uint8_t*)0x7fff001fee22 = t150;
    *(uint8_t*)0x7fff001fee21 = t151;
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x1809424e6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t152;
    *(uint8_t*)0x7fff001fedd6 = t153;
    *(uint8_t*)0x7fff001fedd5 = t154;
    *(uint8_t*)0x7fff001fedd4 = t155;
    *(uint8_t*)0x7fff001fedd3 = t156;
    *(uint8_t*)0x7fff001fedd2 = t157;
    *(uint8_t*)0x7fff001fedd1 = t158;
    *(uint64_t*)0x7fff001fedd0 = v2835;

    // 0x180942507: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t159;
    *(uint8_t*)0x7fff001fed46 = t160;
    *(uint8_t*)0x7fff001fed45 = t161;
    *(uint8_t*)0x7fff001fed44 = t162;
    *(uint8_t*)0x7fff001fed43 = t163;
    *(uint8_t*)0x7fff001fed42 = t164;
    *(uint8_t*)0x7fff001fed41 = t165;
    *(uint64_t*)0x7fff001fed40 = v2848;

    // 0x180942518: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf025106938a0be77;

    // 0x18094252c: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf025106938a0be78;

    // 0x180942537: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t166;
    *(uint8_t*)0x7fff001fedce = t167;
    *(uint8_t*)0x7fff001fedcd = t168;
    *(uint8_t*)0x7fff001fedcc = t169;
    *(uint8_t*)0x7fff001fedcb = t170;
    *(uint8_t*)0x7fff001fedca = t171;
    *(uint8_t*)0x7fff001fedc9 = t172;
    *(uint64_t*)0x7fff001fedc8 = v2906;

    // 0x180942553: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2927;

    // 0x180942562: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t173;
    *(uint8_t*)0x7fff001fed26 = t174;
    *(uint8_t*)0x7fff001fed25 = t175;
    *(uint8_t*)0x7fff001fed24 = t176;
    *(uint8_t*)0x7fff001fed23 = t177;
    *(uint8_t*)0x7fff001fed22 = t178;
    *(uint8_t*)0x7fff001fed21 = t179;
    *(uint64_t*)0x7fff001fed20 = v2940;

    // 0x180942571: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2953;

    // 0x18094257d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t180;
    *(uint8_t*)0x7fff001fede6 = t181;
    *(uint8_t*)0x7fff001fede5 = t182;
    *(uint8_t*)0x7fff001fede4 = t183;
    *(uint8_t*)0x7fff001fede3 = t184;
    *(uint8_t*)0x7fff001fede2 = t185;
    *(uint8_t*)0x7fff001fede1 = t186;
    *(uint64_t*)0x7fff001fede0 = v2966;

    // 0x180942589: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t187;
    *(uint8_t*)0x7fff001fed56 = t188;
    *(uint8_t*)0x7fff001fed55 = t189;
    *(uint8_t*)0x7fff001fed54 = t190;
    *(uint8_t*)0x7fff001fed53 = t191;
    *(uint8_t*)0x7fff001fed52 = t192;
    *(uint8_t*)0x7fff001fed51 = t193;
    *(uint64_t*)0x7fff001fed50 = v2979;

    // 0x180942598: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2992;

    // 0x1809425a7: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t194;
    *(uint8_t*)0x7fff001fee2e = t195;
    *(uint8_t*)0x7fff001fee2d = t196;
    *(uint8_t*)0x7fff001fee2c = t197;
    *(uint8_t*)0x7fff001fee2b = t198;
    *(uint8_t*)0x7fff001fee2a = t199;
    *(uint8_t*)0x7fff001fee29 = t200;
    *(uint64_t*)0x7fff001fee28 = v3005;

    // 0x1809425cd: cmp rsi, rdx
    *(bytes<0>*)<sym> = v3033;

    // 0x180942601: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xa;
    *(uint64_t*)0x18 = v3098;

    // 0x180942608: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t201;
    *(uint8_t*)0x7fff001fed5e = t202;
    *(uint8_t*)0x7fff001fed5d = t203;
    *(uint8_t*)0x7fff001fed5c = t204;
    *(uint8_t*)0x7fff001fed5b = t205;
    *(uint8_t*)0x7fff001fed5a = t206;
    *(uint8_t*)0x7fff001fed59 = t207;
    *(uint64_t*)0x7fff001fed58 = v2925;

    // 0x180942623: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x21;
    *(uint8_t*)0x7fff001fed36 = 0x59;
    *(uint8_t*)0x7fff001fed35 = 0x98;
    *(uint8_t*)0x7fff001fed34 = 0x3d;
    *(uint8_t*)0x7fff001fed33 = 0x34;
    *(uint8_t*)0x7fff001fed32 = 0xa8;
    *(uint8_t*)0x7fff001fed31 = 0xc7;
    *(uint64_t*)0x7fff001fed30 = v3158;

    // 0x180942637: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xb7;
    *(uint8_t*)0x7fff001fed2e = 0x7c;
    *(uint8_t*)0x7fff001fed2d = 0x38;
    *(uint8_t*)0x7fff001fed2c = 0xda;
    *(uint8_t*)0x7fff001fed2b = 0xa5;
    *(uint8_t*)0x7fff001fed2a = 0x45;
    *(uint8_t*)0x7fff001fed29 = 0x2b;
    *(uint64_t*)0x7fff001fed28 = v3178;

    // 0x18094263e: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7 = 0xb7;
    *(uint8_t*)0x6 = 0x7c;
    *(uint8_t*)0x5 = 0x38;
    *(uint8_t*)0x4 = 0xda;
    *(uint8_t*)0x3 = 0xa5;
    *(uint8_t*)0x2 = 0x45;
    *(uint8_t*)0x1 = 0x2b;
    *(uint64_t*)0x0 = v3178;

    // 0x180942652: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2833;

    // 0x1809426ad: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x66;
    *(uint8_t*)0x7fff001fed6e = 0x6d;
    *(uint8_t*)0x7fff001fed6d = 0x7d;
    *(uint8_t*)0x7fff001fed6c = 0xa1;
    *(uint8_t*)0x7fff001fed6b = 0x2b;
    *(uint8_t*)0x7fff001fed6a = 0x49;
    *(uint8_t*)0x7fff001fed69 = 0x7d;
    *(uint64_t*)0x7fff001fed68 = v3308;

    // 0x1809426c4: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xa;
    *(uint8_t*)0x7fff001fed62 = 0x1c;
    *(uint8_t*)0x7fff001fed61 = 0x53;
    *(uint64_t*)0x7fff001fed60 = v3328;

    // 0x1809426db: cmp rax, r8
    *(bytes<0>*)<sym> = 0xcf59e90bd3129904;

    // 0x180942713: cmp rax, r8
    *(bytes<0>*)<sym> = 0xa43fd697430e3330;

    // 0x18094271a: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3428;

    // 0x180942728: mov qword ptr [r8 + rdx], rbx
    *(uint8_t*)0x180320b4f = 0x0;
    *(uint8_t*)0x180320b4e = 0x0;
    *(uint8_t*)0x180320b4d = 0x0;
    *(uint8_t*)0x180320b4c = 0x0;
    *(uint8_t*)0x180320b4b = 0xa;
    *(uint8_t*)0x180320b4a = 0x1c;
    *(uint8_t*)0x180320b49 = 0x53;
    *(uint64_t*)0x180320b48 = v3336;

    // 0x180942759: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3509;

    // 0x18094276a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3270;

    // 0x180942792: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3580;

    // 0x1809427a4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3611;

    // 0x1809427cf: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t208;
    *(uint8_t*)0x7fff001fee06 = t209;
    *(uint8_t*)0x7fff001fee05 = t210;
    *(uint8_t*)0x7fff001fee04 = t211;
    *(uint8_t*)0x7fff001fee03 = t212;
    *(uint8_t*)0x7fff001fee02 = t213;
    *(uint8_t*)0x7fff001fee01 = t214;
    *(uint64_t*)0x7fff001fee00 = v3665;

    // 0x180942802: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1809428f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x34530d48b7abd45;

    // 0x180942908: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4034;

    // 0x1809429c5: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4249;

    // 0x180942a1f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x515f885d2b410b16;

    // 0x180942a55: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4418;

    // 0x180942a66: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0xfb;
    *(uint8_t*)0x7fff001fed76 = 0x2b;
    *(uint8_t*)0x7fff001fed75 = 0xef;
    *(uint8_t*)0x7fff001fed74 = 0x96;
    *(uint8_t*)0x7fff001fed73 = 0xf;
    *(uint8_t*)0x7fff001fed72 = 0xb9;
    *(uint8_t*)0x7fff001fed71 = 0x38;
    *(uint64_t*)0x7fff001fed70 = v4447;

    // 0x180942b43: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4709;

    // 0x180942b95: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x30558cf0be6b55e8;

    // 0x180942bc5: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4863;

    // 0x180942bdf: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4726;

    // 0x180942cb8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5158;

    // 0x180942d03: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x180320b57 = 0x0;
    *(uint8_t*)0x180320b56 = 0x0;
    *(uint8_t*)0x180320b55 = 0x0;
    *(uint8_t*)0x180320b54 = 0x0;
    *(uint8_t*)0x180320b53 = 0x75;
    *(uint8_t*)0x180320b52 = 0x5e;
    *(uint8_t*)0x180320b51 = 0x42;
    *(uint64_t*)0x180320b50 = v5230;

    // 0x180942d20: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf0c7ca48a7a3a38b;

    // 0x180942d2f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xb7;
    *(uint8_t*)0x7fff001fedee = 0x7c;
    *(uint8_t*)0x7fff001feded = 0x38;
    *(uint8_t*)0x7fff001fedec = 0xda;
    *(uint8_t*)0x7fff001fedeb = 0xa5;
    *(uint8_t*)0x7fff001fedea = 0x45;
    *(uint8_t*)0x7fff001fede9 = 0x2b;
    *(uint64_t*)0x7fff001fede8 = v5289;

    // 0x180942db3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0xb7;
    *(uint8_t*)0x7fff001fee2e = 0x9c;
    *(uint8_t*)0x7fff001fee2d = 0xa0;
    *(uint8_t*)0x7fff001fee2c = 0x68;
    *(uint8_t*)0x7fff001fee2b = 0x70;
    *(uint8_t*)0x7fff001fee2a = 0xcb;
    *(uint8_t*)0x7fff001fee29 = 0xee;
    *(uint64_t*)0x7fff001fee28 = v5447;

    // 0x180942e03: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5542;

    // 0x180942e22: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5577;

    // 0x180942e41: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5612;

    // 0x180942e60: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5647;

    // 0x180942e7f: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5682;

    // 0x180942e97: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5715;

    // 0x180942e9e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5730;

    // 0x180942efb: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0xb7;
    *(uint8_t*)0x7fff001fee46 = 0x9c;
    *(uint8_t*)0x7fff001fee45 = 0xa0;
    *(uint8_t*)0x7fff001fee44 = 0x68;
    *(uint8_t*)0x7fff001fee43 = 0x70;
    *(uint8_t*)0x7fff001fee42 = 0xcb;
    *(uint8_t*)0x7fff001fee41 = 0xee;
    *(uint64_t*)0x7fff001fee40 = v5878;

    // 0x180942efe: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5868;

    // 0x180942f69: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x7f;
    *(uint8_t*)0x7fff001fedd6 = 0xd0;
    *(uint8_t*)0x7fff001fedd5 = 0x9c;
    *(uint8_t*)0x7fff001fedd4 = 0xfb;
    *(uint8_t*)0x7fff001fedd3 = 0x8;
    *(uint8_t*)0x7fff001fedd2 = 0x9e;
    *(uint8_t*)0x7fff001fedd1 = 0xc3;
    *(uint64_t*)0x7fff001fedd0 = v5999;

    // 0x180942f94: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xb7;
    *(uint8_t*)0x7fff001fedde = 0x20;
    *(uint8_t*)0x7fff001feddd = 0x7d;
    *(uint8_t*)0x7fff001feddc = 0x9c;
    *(uint8_t*)0x7fff001feddb = 0xbd;
    *(uint8_t*)0x7fff001fedda = 0x40;
    *(uint8_t*)0x7fff001fedd9 = 0x12;
    *(uint64_t*)0x7fff001fedd8 = v6057;

    // 0x180942fdf: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t215;
    *(uint8_t*)0x7fff001feebe = t216;
    *(uint8_t*)0x7fff001feebd = t217;
    *(uint8_t*)0x7fff001feebc = t218;
    *(uint8_t*)0x7fff001feebb = t219;
    *(uint8_t*)0x7fff001feeba = t220;
    *(uint8_t*)0x7fff001feeb9 = t221;
    *(uint64_t*)0x7fff001feeb8 = v6185;

    // 0x180943074: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t222;
    *(uint8_t*)0x7fff001fedc6 = t223;
    *(uint8_t*)0x7fff001fedc5 = t224;
    *(uint8_t*)0x7fff001fedc4 = t225;
    *(uint8_t*)0x7fff001fedc3 = t226;
    *(uint8_t*)0x7fff001fedc2 = t227;
    *(uint8_t*)0x7fff001fedc1 = t228;
    *(uint64_t*)0x7fff001fedc0 = v6342;

    // 0x18094307b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t229;
    *(uint8_t*)0x7fff001fedce = t230;
    *(uint8_t*)0x7fff001fedcd = t231;
    *(uint8_t*)0x7fff001fedcc = t232;
    *(uint8_t*)0x7fff001fedcb = t233;
    *(uint8_t*)0x7fff001fedca = t234;
    *(uint8_t*)0x7fff001fedc9 = t235;
    *(uint64_t*)0x7fff001fedc8 = v6357;

    // 0x180943082: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x4e;
    *(uint8_t*)0x7fff001fee1e = 0x6b;
    *(uint8_t*)0x7fff001fee1d = 0xcc;
    *(uint8_t*)0x7fff001fee1c = 0xb0;
    *(uint8_t*)0x7fff001fee1b = 0x97;
    *(uint8_t*)0x7fff001fee1a = 0x7f;
    *(uint8_t*)0x7fff001fee19 = 0xb;
    *(uint64_t*)0x7fff001fee18 = v6376;

    // 0x180943156: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xa;
    *(uint8_t*)0x7fff001feec2 = 0x1c;
    *(uint8_t*)0x7fff001feec1 = 0x53;
    *(uint64_t*)0x7fff001feec0 = v6673;

    // 0x180943191: mov qword ptr [rdx + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t236;
    *(uint8_t*)0x7fff001feee6 = t237;
    *(uint8_t*)0x7fff001feee5 = t238;
    *(uint8_t*)0x7fff001feee4 = t239;
    *(uint8_t*)0x7fff001feee3 = t240;
    *(uint8_t*)0x7fff001feee2 = t241;
    *(uint8_t*)0x7fff001feee1 = t242;
    *(uint64_t*)0x7fff001feee0 = v6762;

    // 0x180943238: mov qword ptr [r15 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0xb7;
    *(uint8_t*)0x7fff001fef0e = 0x7c;
    *(uint8_t*)0x7fff001fef0d = 0x38;
    *(uint8_t*)0x7fff001fef0c = 0xda;
    *(uint8_t*)0x7fff001fef0b = 0xa5;
    *(uint8_t*)0x7fff001fef0a = 0x45;
    *(uint8_t*)0x7fff001fef09 = 0x2b;
    *(uint64_t*)0x7fff001fef08 = v6992;

    // 0x1809432aa: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t243;
    *(uint8_t*)0x7fff001fef36 = t244;
    *(uint8_t*)0x7fff001fef35 = t245;
    *(uint8_t*)0x7fff001fef34 = t246;
    *(uint8_t*)0x7fff001fef33 = t247;
    *(uint8_t*)0x7fff001fef32 = t248;
    *(uint8_t*)0x7fff001fef31 = t249;
    *(uint64_t*)0x7fff001fef30 = v7137;

    // 0x1809432d7: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0xb7;
    *(uint8_t*)0x7fff001fefb6 = 0x7c;
    *(uint8_t*)0x7fff001fefb5 = 0x38;
    *(uint8_t*)0x7fff001fefb4 = 0xda;
    *(uint8_t*)0x7fff001fefb3 = 0xa5;
    *(uint8_t*)0x7fff001fefb2 = 0x45;
    *(uint8_t*)0x7fff001fefb1 = 0x2b;
    *(uint64_t*)0x7fff001fefb0 = v7182;

    // 0x1809432f6: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xea;
    *(uint8_t*)0x7fff001fefde = 0xb2;
    *(uint8_t*)0x7fff001fefdd = 0x46;
    *(uint8_t*)0x7fff001fefdc = 0xc6;
    *(uint8_t*)0x7fff001fefdb = 0xf6;
    *(uint8_t*)0x7fff001fefda = 0x3e;
    *(uint8_t*)0x7fff001fefd9 = 0x47;
    *(uint64_t*)0x7fff001fefd8 = v7211;

    // 0x1803f4ced: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x1803f4cf2;

    // 0x1803f4cfa: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x1803f4cff;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t250;
    *(uint8_t*)0x7fff001feff6 = t251;
    *(uint8_t*)0x7fff001feff5 = t252;
    *(uint8_t*)0x7fff001feff4 = t253;
    *(uint8_t*)0x7fff001feff3 = t254;
    *(uint8_t*)0x7fff001feff2 = t255;
    *(uint8_t*)0x7fff001feff1 = t256;
    *(uint64_t*)0x7fff001feff0 = v7372;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t257;
    *(uint8_t*)0x7fff001fefee = t258;
    *(uint8_t*)0x7fff001fefed = t259;
    *(uint8_t*)0x7fff001fefec = t260;
    *(uint8_t*)0x7fff001fefeb = t261;
    *(uint8_t*)0x7fff001fefea = t262;
    *(uint8_t*)0x7fff001fefe9 = t263;
    *(uint64_t*)0x7fff001fefe8 = v7330;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t264;
    *(uint8_t*)0x7fff001fefe6 = t265;
    *(uint8_t*)0x7fff001fefe5 = t266;
    *(uint8_t*)0x7fff001fefe4 = t267;
    *(uint8_t*)0x7fff001fefe3 = t268;
    *(uint8_t*)0x7fff001fefe2 = t269;
    *(uint8_t*)0x7fff001fefe1 = t270;
    *(uint64_t*)0x7fff001fefe0 = v7364;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7358;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t271;
```
