# Devirtualized pseudocode — chain bdll_1803b1917

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b1917` |
| seed | `0x78a0b1f5fa03efdf` |
| insns_emulated | `835` |
| expected_insns | `741` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 746 |
| raw mem_writes | 1015 |
| stmts after lifting | 1761 |
| constant-only writes before fold | 1158 |
| constant-only writes after fold  | 1158 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 543 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x95eb7a35660d698
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v4732 ^ v4728)
    t2 = (v4734 * v4728)
    t3 = (v4745 >> 0x3c)
    t4 = (v4754 >> 0x20)
    t5 = (v4756 >> (zext<64>(extract<7:0>(v4747)) & 0x3f))
    t6 = (v4763 ^ v4741)
    t7 = (v4802 * v4728)
    t8 = (v4815 ^ v4813)
    t9 = (v4817 * v4813)
   t10 = (v4828 >> 0x3c)
   t11 = (v4837 >> 0x20)
   t12 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
   t13 = (v4846 ^ v4824)
   t14 = (v4853 * v4813)
   t15 = (v4809 ^ v4860)
   t16 = (v4871 ^ v4864)
   t17 = (v4882 ^ v4880)
   t18 = (v4884 * v4880)
   t19 = (v4895 >> 0x3c)
   t20 = (v4904 >> 0x20)
   t21 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t22 = (v4913 ^ v4891)
   t23 = (v4920 * v4880)
   t24 = (v4927 ^ v4860)
   t25 = (v4938 ^ v4931)
   t26 = (v4940 | v4873)
   t27 = concat(extract<63:8>(v4931), ((v4980 == 1) ? 0x1 : 0x0))
   t28 = (v4986 ^ v4984)
   t29 = (v4988 * v4984)
   t30 = (v4999 >> 0x3c)
   t31 = (v5008 >> 0x20)
   t32 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
   t33 = (v5017 ^ v4995)
   t34 = (v5024 * v4984)
   t35 = concat(extract<63:8>(v4931), 0x0)
   t36 = (v5031 ^ v4860)
   t37 = (v5049 ^ v5042)
   t38 = concat(0x0, ((v5063 == 1) ? 0x1 : 0x0))
   t39 = (v4730 ^ v5076)
   t40 = (v5078 * v5076)
   t41 = (v5089 >> 0x3c)
   t42 = (v5098 >> 0x20)
   t43 = (v5100 >> (zext<64>(extract<7:0>(v5091)) & 0x3f))
   t44 = (v5107 ^ v5085)
   t45 = (v5114 * v5076)
   t46 = (v5121 ^ v4860)
   t47 = (v5158 + v5150)
   t48 = -(v5410)
   t49 = (v5058 | v4975)
   t50 = concat(0x8d821b6e4122ae, ((v5445 == 0) ? 0x1 : 0x0))
   t51 = concat(0x8d821b6e4122ae, (((v5445 == 0) ? 0x1 : 0x0) | 0x1))
   t52 = concat(0x8d821b6e4122ae, ((((v5445 == 0) ? 0x1 : 0x0) | 0x1) & 0xf1))
   t53 = zext<?>(v5483)
   t54 = zext<?>(v5486)
   t55 = (v5494 * v5414)
   t56 = (v5501 + v5410)
   t57 = (v5550 ^ v3410)
   t58 = (v5567 - v5558)
   t59 = (v5582 + v5574)
   t60 = (v5598 - v5558)
   t61 = (v5125 - v3356)
   t62 = (v5632 + v5624)
   t63 = (v5851 ^ v3410)
   t64 = -(v6011)
   t65 = (v6584 * v6582)
   t66 = (v6590 >> 0x20)
   t67 = (v6599 >> 0x3c)
   t68 = (v6592 >> (zext<64>(extract<7:0>(v6601)) & 0x3f))
   t69 = (v6608 ^ v6586)
   t70 = (v6615 * v6582)
   t71 = (v6622 ^ v6470)
   t72 = (v6633 * v6626)
   t73 = (v6639 ^ v6635)
   t74 = (v6648 * v6626)
   t75 = (v6654 ^ v6650)
   t76 = (v6663 * v6626)
   t77 = (v6669 ^ v6665)
   t78 = extract<63:56>(v2059)
   t79 = extract<55:48>(v2059)
   t80 = extract<47:40>(v2059)
   t81 = extract<39:32>(v2059)
   t82 = extract<31:24>(v2059)
   t83 = extract<23:16>(v2059)
   t84 = extract<15:8>(v2059)
   t85 = extract<63:56>(v2050)
   t86 = extract<55:48>(v2050)
   t87 = extract<47:40>(v2050)
   t88 = extract<39:32>(v2050)
   t89 = extract<31:24>(v2050)
   t90 = extract<23:16>(v2050)
   t91 = extract<15:8>(v2050)
   t92 = extract<63:56>(v2056)
   t93 = extract<55:48>(v2056)
   t94 = extract<47:40>(v2056)
   t95 = extract<39:32>(v2056)
   t96 = extract<31:24>(v2056)
   t97 = extract<23:16>(v2056)
   t98 = extract<15:8>(v2056)
   t99 = extract<63:56>(v2048)
  t100 = extract<55:48>(v2048)
  t101 = extract<47:40>(v2048)
  t102 = extract<39:32>(v2048)
  t103 = extract<31:24>(v2048)
  t104 = extract<23:16>(v2048)
  t105 = extract<15:8>(v2048)
  t106 = extract<63:56>(v2049)
  t107 = extract<55:48>(v2049)
  t108 = extract<47:40>(v2049)
  t109 = extract<39:32>(v2049)
  t110 = extract<31:24>(v2049)
  t111 = extract<23:16>(v2049)
  t112 = extract<15:8>(v2049)
  t113 = extract<63:56>(v2055)
  t114 = extract<55:48>(v2055)
  t115 = extract<47:40>(v2055)
  t116 = extract<39:32>(v2055)
  t117 = extract<31:24>(v2055)
  t118 = extract<23:16>(v2055)
  t119 = extract<15:8>(v2055)
  t120 = extract<63:56>(v2054)
  t121 = extract<55:48>(v2054)
  t122 = extract<47:40>(v2054)
  t123 = extract<39:32>(v2054)
  t124 = extract<31:24>(v2054)
  t125 = extract<23:16>(v2054)
  t126 = extract<15:8>(v2054)
  t127 = extract<63:56>(v2051)
  t128 = extract<55:48>(v2051)
  t129 = extract<47:40>(v2051)
  t130 = extract<39:32>(v2051)
  t131 = extract<31:24>(v2051)
  t132 = extract<23:16>(v2051)
  t133 = extract<15:8>(v2051)
  t134 = extract<63:56>(v2247)
  t135 = extract<55:48>(v2247)
  t136 = extract<47:40>(v2247)
  t137 = extract<39:32>(v2247)
  t138 = extract<31:24>(v2247)
  t139 = extract<23:16>(v2247)
  t140 = extract<15:8>(v2247)
  t141 = extract<63:56>(v2058)
  t142 = extract<55:48>(v2058)
  t143 = extract<47:40>(v2058)
  t144 = extract<39:32>(v2058)
  t145 = extract<31:24>(v2058)
  t146 = extract<23:16>(v2058)
  t147 = extract<15:8>(v2058)
  t148 = extract<63:56>(v2053)
  t149 = extract<55:48>(v2053)
  t150 = extract<47:40>(v2053)
  t151 = extract<39:32>(v2053)
  t152 = extract<31:24>(v2053)
  t153 = extract<23:16>(v2053)
  t154 = extract<15:8>(v2053)
  t155 = extract<63:56>(v2057)
  t156 = extract<55:48>(v2057)
  t157 = extract<47:40>(v2057)
  t158 = extract<39:32>(v2057)
  t159 = extract<31:24>(v2057)
  t160 = extract<23:16>(v2057)
  t161 = extract<15:8>(v2057)
  t162 = extract<63:56>(v3330)
  t163 = extract<55:48>(v3330)
  t164 = extract<47:40>(v3330)
  t165 = extract<39:32>(v3330)
  t166 = extract<31:24>(v3330)
  t167 = extract<23:16>(v3330)
  t168 = extract<15:8>(v3330)
  t169 = extract<63:56>(v3343)
  t170 = extract<55:48>(v3343)
  t171 = extract<47:40>(v3343)
  t172 = extract<39:32>(v3343)
  t173 = extract<31:24>(v3343)
  t174 = extract<23:16>(v3343)
  t175 = extract<15:8>(v3343)
  t176 = extract<63:56>(v3358)
  t177 = extract<55:48>(v3358)
  t178 = extract<47:40>(v3358)
  t179 = extract<39:32>(v3358)
  t180 = extract<31:24>(v3358)
  t181 = extract<23:16>(v3358)
  t182 = extract<15:8>(v3358)
  t183 = extract<63:56>(v3371)
  t184 = extract<55:48>(v3371)
  t185 = extract<47:40>(v3371)
  t186 = extract<39:32>(v3371)
  t187 = extract<31:24>(v3371)
  t188 = extract<23:16>(v3371)
  t189 = extract<15:8>(v3371)
  t190 = extract<63:56>(v3384)
  t191 = extract<55:48>(v3384)
  t192 = extract<47:40>(v3384)
  t193 = extract<39:32>(v3384)
  t194 = extract<31:24>(v3384)
  t195 = extract<23:16>(v3384)
  t196 = extract<15:8>(v3384)
  t197 = extract<63:56>(v3397)
  t198 = extract<55:48>(v3397)
  t199 = extract<47:40>(v3397)
  t200 = extract<39:32>(v3397)
  t201 = extract<31:24>(v3397)
  t202 = extract<23:16>(v3397)
  t203 = extract<15:8>(v3397)
  t204 = extract<63:56>(v3410)
  t205 = extract<55:48>(v3410)
  t206 = extract<47:40>(v3410)
  t207 = extract<39:32>(v3410)
  t208 = extract<31:24>(v3410)
  t209 = extract<23:16>(v3410)
  t210 = extract<15:8>(v3410)
  t211 = ((((v5445 == 0) ? 0x1 : 0x0) | 0x1) & 0xf1)
  t212 = zext<?>(v5482)
  t213 = (v5483 & 0x1)
  t214 = extract<63:56>(v5505)
  t215 = extract<55:48>(v5505)
  t216 = extract<47:40>(v5505)
  t217 = extract<39:32>(v5505)
  t218 = extract<31:24>(v5505)
  t219 = extract<23:16>(v5505)
  t220 = extract<15:8>(v5505)
  t221 = extract<63:56>(v5819)
  t222 = extract<55:48>(v5819)
  t223 = extract<47:40>(v5819)
  t224 = extract<39:32>(v5819)
  t225 = extract<31:24>(v5819)
  t226 = extract<23:16>(v5819)
  t227 = extract<15:8>(v5819)
  t228 = extract<63:56>(v6029)
  t229 = extract<55:48>(v6029)
  t230 = extract<47:40>(v6029)
  t231 = extract<39:32>(v6029)
  t232 = extract<31:24>(v6029)
  t233 = extract<23:16>(v6029)
  t234 = extract<15:8>(v6029)
  t235 = extract<63:56>(v6506)
  t236 = extract<55:48>(v6506)
  t237 = extract<47:40>(v6506)
  t238 = extract<39:32>(v6506)
  t239 = extract<31:24>(v6506)
  t240 = extract<23:16>(v6506)
  t241 = extract<15:8>(v6506)
  t242 = extract<63:56>(v6464)
  t243 = extract<55:48>(v6464)
  t244 = extract<47:40>(v6464)
  t245 = extract<39:32>(v6464)
  t246 = extract<31:24>(v6464)
  t247 = extract<23:16>(v6464)
  t248 = extract<15:8>(v6464)
  t249 = extract<63:56>(v6498)
  t250 = extract<55:48>(v6498)
  t251 = extract<47:40>(v6498)
  t252 = extract<39:32>(v6498)
  t253 = extract<31:24>(v6498)
  t254 = extract<23:16>(v6498)
  t255 = extract<15:8>(v6498)
  t256 = (v6656 & v6641)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814dcfa1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181131239: mov rbp, rsp
    rbp = v2770;

    // 0x181131243: mov r15, r12
    r15 = v2673;

    // 0x181131246: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x18113124e: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18113125a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1811312b3: mov r8, rcx
    r8 = v2893;

    // 0x1811312b6: mov r11, rcx
    r11 = v2893;

    // 0x1811312b9: xor r8, rdi
    r8 = v2895;

    // 0x1811312c0: mov rcx, r8
    rcx = v2908;

    // 0x1811312c7: mov r10, r8
    r10 = v2908;

    // 0x1811312ef: mov r8, r11
    r8 = v2899;

    // 0x1811312f2: mov rbx, r11
    rbx = v2899;

    // 0x1811312f5: xor r8, rdi
    r8 = v2958;

    // 0x1811312fc: mov rcx, r8
    rcx = v2971;

    // 0x181131303: mov rax, r8
    rax = v2971;

    // 0x181131317: mov r11, r10
    r11 = v2954;

    // 0x181131324: mov r8, rbx
    r8 = v2962;

    // 0x18113132b: xor r8, rdi
    r8 = v3020;

    // 0x181131332: mov rcx, r8
    rcx = v3042;

    // 0x181131339: mov r10, r8
    r10 = v3042;

    // 0x18113135a: mov r13, r11
    r13 = v3018;

    // 0x181131375: mov rax, r12
    rax = v2855;

    // 0x18113138e: mov r11, rbx
    r11 = v2962;

    // 0x181131391: xor r11, r10
    r11 = v3148;

    // 0x181131398: mov rcx, r11
    rcx = v3159;

    // 0x18113139f: mov rbx, r11
    rbx = v3159;

    // 0x1811313d1: add r9, rax
    r9 = v3124;

    // 0x1811313ee: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2842;

    // 0x18113142b: mov r10, qword ptr [r15]
    r10 = v2710;

    // 0x181131432: mov r10, qword ptr [r15 + 8]
    r10 = v2059;

    // 0x18113143d: mov r10, qword ptr [r15 + 0x38]
    r10 = v2050;

    // 0x181131445: mov rax, qword ptr [r15 + 0x50]
    rax = v2234;

    // 0x181131449: mov r10, qword ptr [r15 + 0x78]
    r10 = v2048;

    // 0x181131454: mov r10, qword ptr [r15 + 0x80]
    r10 = v2049;

    // 0x181131462: mov rdx, qword ptr [r15 + 0xb8]
    rdx = v2054;

    // 0x18113146d: mov r10, qword ptr [r15 + 0xf0]
    r10 = v2247;

    // 0x18113147b: mov r10, qword ptr [r15 + 0x120]
    r10 = v2058;

    // 0x181131497: mov r15, qword ptr [rbp - 0x18]
    r15 = v2857;

    // 0x1811314cd: sub rcx, r10
    rcx = v3499;

    // 0x1811314d0: add rcx, r9
    rcx = v3507;

    // 0x1811314d6: add rbx, r10
    rbx = v3523;

    // 0x1811314dd: add rbx, rcx
    rbx = v3531;

    // 0x181131523: mov rdx, r13
    rdx = v3220;

    // 0x18113152d: sub rcx, r10
    rcx = v3620;

    // 0x181131530: add rcx, r9
    rcx = v3628;

    // 0x181131536: mov r13, rax
    r13 = v3356;

    // 0x18113153d: add r11, r10
    r11 = v3644;

    // 0x181131540: mov r10, rsi
    r10 = v3258;

    // 0x181131547: add r11, rcx
    r11 = v3665;

    // 0x181131593: sub rsi, r8
    rsi = v3752;

    // 0x181131596: add rsi, r9
    rsi = v3768;

    // 0x18113159c: add rax, r8
    rax = v3784;

    // 0x1811315a9: mov r15, qword ptr [rbp - 0x50]
    r15 = v2796;

    // 0x1811315ad: mov r8, r15
    r8 = v3802;

    // 0x1811315b0: xor r8, rdx
    r8 = v3800;

    // 0x1811315b7: mov rcx, r8
    rcx = v3813;

    // 0x1811315be: mov r9, r8
    r9 = v3813;

    // 0x1811315cc: add rax, rsi
    rax = v3792;

    // 0x1811315dd: mov r13, r9
    r13 = v3872;

    // 0x1811315ea: mov r8, r15
    r8 = v3802;

    // 0x1811315ed: xor r8, rsi
    r8 = v3878;

    // 0x1811315f4: mov rcx, r8
    rcx = v3889;

    // 0x1811315fb: mov rdx, r8
    rdx = v3889;

    // 0x18113160f: mov r10, r15
    r10 = v3802;

    // 0x181131612: xor r10, r9
    r10 = v3918;

    // 0x181131619: mov rcx, r10
    rcx = v3929;

    // 0x181131620: mov r14, r10
    r14 = v3929;

    // 0x181131675: mov r10, r15
    r10 = v3802;

    // 0x181131678: xor r10, rsi
    r10 = v4044;

    // 0x18113167f: mov rcx, r10
    rcx = v4055;

    // 0x181131686: mov r14, r10
    r14 = v4055;

    // 0x1811316c7: mov r10, r15
    r10 = v3802;

    // 0x1811316ca: xor r10, r9
    r10 = v4147;

    // 0x1811316d1: mov rcx, r10
    rcx = v4158;

    // 0x1811316d8: mov r14, r10
    r14 = v4158;

    // 0x181131736: mov r14, rax
    r14 = v4269;

    // 0x181131747: mov rdx, r15
    rdx = v3802;

    // 0x18113174a: xor rdx, rax
    rdx = v4289;

    // 0x181131751: mov rcx, rdx
    rcx = v4300;

    // 0x181131758: mov rsi, rdx
    rsi = v4300;

    // 0x18113176f: mov r10, r15
    r10 = v3802;

    // 0x181131772: xor r10, r9
    r10 = v4336;

    // 0x181131779: mov rcx, r10
    rcx = v4347;

    // 0x181131780: mov rdx, r10
    rdx = v4347;

    // 0x1811317a2: mov r9, r15
    r9 = v3802;

    // 0x1811317a5: xor r9, rax
    r9 = v4398;

    // 0x1811317ac: mov rcx, r9
    rcx = v4409;

    // 0x1811317b3: mov r10, r9
    r10 = v4409;

    // 0x1811317e5: mov rdx, rdi
    rdx = v3304;

    // 0x1811317ea: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2809;

    // 0x1811317fa: sub rdi, r8
    rdi = v4491;

    // 0x181131823: mov r10, r15
    r10 = v3802;

    // 0x181131826: xor r10, rax
    r10 = v4538;

    // 0x18113182d: mov rcx, r10
    rcx = v4549;

    // 0x181131834: mov r14, r10
    r14 = v4549;

    // 0x181131864: mov r14, rax
    r14 = v4630;

    // 0x181131871: mov r10, r15
    r10 = v3802;

    // 0x181131874: xor r10, rdx
    r10 = v4634;

    // 0x18113187b: mov rcx, r10
    rcx = v4645;

    // 0x181131882: mov rax, r10
    rax = v4645;

    // 0x181131889: shr rax, cl
    rax = v4660;

    // 0x1811318a4: add rdi, r8
    rdi = v4474;

    // 0x1811318a7: sub rax, rdi
    rax = v4705;

    // 0x1811318b4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3384;

    // 0x1811318b8: mov r10, rdx
    r10 = v4730;

    // 0x1811318bb: xor r10, r9
    r10 = t1;

    // 0x1811318be: imul r10, r9
    r10 = t2;

    // 0x1811318c2: mov rcx, r10
    rcx = v4741;

    // 0x1811318c5: shr rcx, 0x3c
    rcx = t3;

    // 0x1811318c9: mov r8, r10
    r8 = v4741;

    // 0x1811318cc: shr r8, 0x20
    r8 = t4;

    // 0x1811318d0: shr r8, cl
    r8 = t5;

    // 0x1811318ee: sub r11, rdi
    r11 = v4784;

    // 0x1811318f1: sub r11, rsi
    r11 = v4786;

    // 0x1811318f4: xor r8, r10
    r8 = t6;

    // 0x1811318f7: imul r8, r9
    r8 = t7;

    // 0x181131905: mov r10, rdx
    r10 = v4730;

    // 0x181131908: xor r10, r9
    r10 = t8;

    // 0x18113190b: imul r10, r9
    r10 = t9;

    // 0x18113190f: mov rcx, r10
    rcx = v4824;

    // 0x181131912: shr rcx, 0x3c
    rcx = t10;

    // 0x181131916: mov rax, r10
    rax = v4824;

    // 0x181131919: shr rax, 0x20
    rax = t11;

    // 0x18113191d: shr rax, cl
    rax = t12;

    // 0x181131920: xor rax, r10
    rax = t13;

    // 0x181131923: imul rax, r9
    rax = t14;

    // 0x181131927: xor r8, rax
    r8 = t15;

    // 0x181131934: xor r10, r8
    r10 = t16;

    // 0x181131941: mov r9, rdx
    r9 = v4730;

    // 0x181131944: xor r9, r8
    r9 = t17;

    // 0x181131947: imul r9, r8
    r9 = t18;

    // 0x18113194b: mov rcx, r9
    rcx = v4891;

    // 0x18113194e: shr rcx, 0x3c
    rcx = t19;

    // 0x181131952: mov r14, r9
    r14 = v4891;

    // 0x181131955: shr r14, 0x20
    r14 = t20;

    // 0x181131959: shr r14, cl
    r14 = t21;

    // 0x18113195c: xor r14, r9
    r14 = t22;

    // 0x18113195f: imul r14, r8
    r14 = t23;

    // 0x181131963: xor r14, rax
    r14 = t24;

    // 0x181131970: xor r9, r14
    r9 = t25;

    // 0x181131973: mov r13, qword ptr [rbp - 0x10]
    r13 = v2842;

    // 0x18113198a: or r9, r10
    r9 = t26;

    // 0x18113198d: sete r14b
    r14 = t27;

    // 0x18113199b: mov r15, rdx
    r15 = v4730;

    // 0x18113199e: xor r15, r8
    r15 = t28;

    // 0x1811319a1: imul r15, r8
    r15 = t29;

    // 0x1811319a5: mov rcx, r15
    rcx = v4995;

    // 0x1811319a8: shr rcx, 0x3c
    rcx = t30;

    // 0x1811319ac: mov r10, r15
    r10 = v4995;

    // 0x1811319af: shr r10, 0x20
    r10 = t31;

    // 0x1811319b3: shr r10, cl
    r10 = t32;

    // 0x1811319b6: xor r10, r15
    r10 = t33;

    // 0x1811319b9: imul r10, r8
    r10 = t34;

    // 0x1811319bd: and r14b, r13b
    r14 = t35;

    // 0x1811319c0: xor r10, rax
    r10 = t36;

    // 0x1811319d0: xor r8, r10
    r8 = t37;

    // 0x1811319d3: sete r15b
    r15 = t38;

    // 0x1811319e8: xor rdx, r10
    rdx = t39;

    // 0x1811319eb: imul rdx, r10
    rdx = t40;

    // 0x1811319ef: mov rcx, rdx
    rcx = v5085;

    // 0x1811319f2: shr rcx, 0x3c
    rcx = t41;

    // 0x1811319f6: mov r14, rdx
    r14 = v5085;

    // 0x1811319f9: shr r14, 0x20
    r14 = t42;

    // 0x1811319fd: shr r14, cl
    r14 = t43;

    // 0x181131a00: xor r14, rdx
    r14 = t44;

    // 0x181131a03: imul r14, r10
    r14 = t45;

    // 0x181131a07: xor r14, rax
    r14 = t46;

    // 0x181131a0a: mov rax, r14
    rax = v5125;

    // 0x181131a0d: sub rax, rdi
    rax = v5132;

    // 0x181131a10: sub rax, rsi
    rax = v5134;

    // 0x181131a13: sub rax, r11
    rax = v5142;

    // 0x181131a20: add rbx, rax
    rbx = t47;

    // 0x181131a2d: mov r12, qword ptr [rbp - 0x20]
    r12 = v2962;

    // 0x181131a31: xor r12, r10
    r12 = v5168;

    // 0x181131a38: mov rcx, r12
    rcx = v5179;

    // 0x181131a3f: mov rax, r12
    rax = v5179;

    // 0x181131a49: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3220;

    // 0x181131a63: sub rax, rdi
    rax = v5228;

    // 0x181131a66: sub rax, rsi
    rax = v5250;

    // 0x181131a69: sub rax, r11
    rax = v5258;

    // 0x181131a6c: sub rax, rbx
    rax = v5266;

    // 0x181131a7c: add rdi, qword ptr [rbp - 0x78]
    rdi = v3317;

    // 0x181131a80: add rdi, rsi
    rdi = v5292;

    // 0x181131a83: add rdi, r11
    rdi = v5300;

    // 0x181131a86: add rdi, rbx
    rdi = v5308;

    // 0x181131a9a: mov r11, rdx
    r11 = v5210;

    // 0x181131aa1: add rax, r10
    rax = v5326;

    // 0x181131aa4: mov rdi, rax
    rdi = v5351;

    // 0x181131aab: mov r12, qword ptr [rbp - 0x40]
    r12 = v2809;

    // 0x181131ac3: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3330;

    // 0x181131aca: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4239;

    // 0x181131ad1: sub r13, r10
    r13 = t48;

    // 0x181131ad4: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4612;

    // 0x181131ae7: or r8, r9
    r8 = t49;

    // 0x181131af4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3846;

    // 0x181131b03: setne sil
    rsi = t50;

    // 0x181131b07: or sil, al
    rsi = t51;

    // 0x181131b0a: and sil, dl
    rsi = t52;

    // 0x181131b10: movzx esi, sil
    rsi = t53;

    // 0x181131b14: and esi, edx
    rsi = t54;

    // 0x181131b16: or esi, r11d
    rsi = t54;

    // 0x181131b19: imul rsi, r13
    rsi = t55;

    // 0x181131b1d: add rsi, r10
    rsi = t56;

    // 0x181131b20: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x181131b35: mov r11, r12
    r11 = v5372;

    // 0x181131b48: xor rsi, qword ptr [rbp - 0x70]
    rsi = t57;

    // 0x181131b59: sub rdx, rsi
    rdx = t58;

    // 0x181131b66: add r8, rdx
    r8 = t59;

    // 0x181131b69: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4501;

    // 0x181131b74: mov rax, qword ptr [rbp - 0x30]
    rax = v3343;

    // 0x181131b78: sub rax, rsi
    rax = t60;

    // 0x181131b7b: add rsi, r8
    rsi = v5558;

    // 0x181131b7e: sub rax, r8
    rax = v5600;

    // 0x181131b81: sub r14, qword ptr [rbp - 0x68]
    r14 = t61;

    // 0x181131b8f: add r9, r14
    r9 = t62;

    // 0x181131baf: add rdx, r8
    rdx = v5652;

    // 0x181131bba: sub r8, rdx
    r8 = v5648;

    // 0x181131bc7: add rdx, r8
    rdx = v5685;

    // 0x181131bca: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4676;

    // 0x181131bd9: sub r8, rdx
    r8 = v5677;

    // 0x181131be6: add r12, r8
    r12 = v5720;

    // 0x181131be9: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4958;

    // 0x181131bf4: sub r8, r12
    r8 = v5712;

    // 0x181131c01: add rbx, r8
    rbx = v5744;

    // 0x181131c08: mov r10, r15
    r10 = v5069;

    // 0x181131c0b: or r10, rdx
    r10 = v5730;

    // 0x181131c0e: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4031;

    // 0x181131c15: or r13, rcx
    r13 = v5767;

    // 0x181131c18: mov rdx, rcx
    rdx = v5592;

    // 0x181131c22: or r13, qword ptr [rbp - 0xc0]
    r13 = v5778;

    // 0x181131c29: or r13, r14
    r13 = v5785;

    // 0x181131c2c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5210;

    // 0x181131c30: or r14, rdi
    r14 = v5799;

    // 0x181131c33: or r14, r10
    r14 = v5760;

    // 0x181131c3a: add rax, rsi
    rax = v5608;

    // 0x181131c3d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2792;

    // 0x181131c5f: xor rax, qword ptr [rbp - 0x70]
    rax = t63;

    // 0x181131c63: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4224;

    // 0x181131c67: sub rax, rcx
    rax = v5859;

    // 0x181131c6e: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3358;

    // 0x181131c75: sub r15, rcx
    r15 = v5880;

    // 0x181131c78: sub r15, rax
    r15 = v5882;

    // 0x181131c7b: add rax, rcx
    rax = v5866;

    // 0x181131c82: add r15, rax
    r15 = v5898;

    // 0x181131c96: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5451;

    // 0x181131c9a: sub rax, rcx
    rax = v5931;

    // 0x181131cae: mov rax, qword ptr [rbp - 0xf0]
    rax = v3371;

    // 0x181131cb5: sub rax, rcx
    rax = v5962;

    // 0x181131cb8: sub rax, r15
    rax = v5964;

    // 0x181131cbf: add r15, rcx
    r15 = v5938;

    // 0x181131cc2: add rax, r15
    rax = v5984;

    // 0x181131ccc: mov rax, qword ptr [rbp - 0xf8]
    rax = v3397;

    // 0x181131cd3: mov r14, qword ptr [rbp - 0x18]
    r14 = v4224;

    // 0x181131cd7: sub r14, rax
    r14 = t64;

    // 0x181131cda: mov r15, rdi
    r15 = v5799;

    // 0x181131ce1: add r14, rax
    r14 = v6011;

    // 0x181131ceb: or r13, r10
    r13 = v5792;

    // 0x181131cee: or r13, rdi
    r13 = v6048;

    // 0x181131cfb: imul rax, r13
    rax = v6062;

    // 0x181131d18: mov r11, rsi
    r11 = v5827;

    // 0x181131d1b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3317;

    // 0x181131d1f: mov r13, qword ptr [rbp - 0x68]
    r13 = v3356;

    // 0x181131d30: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2809;

    // 0x181131d3a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3980;

    // 0x181131d55: mov rax, qword ptr [rbp - 0x10]
    rax = v5451;

    // 0x181131d5f: sub rax, r14
    rax = v6160;

    // 0x181131d62: mov rdi, rax
    rdi = v6168;

    // 0x181131d75: add rcx, r14
    rcx = v6188;

    // 0x181131d89: add rdi, rax
    rdi = v6206;

    // 0x181131da3: sub rax, r9
    rax = v6246;

    // 0x181131db3: add r9, rdx
    r9 = v6099;

    // 0x181131dc7: add rax, rdi
    rax = v6282;

    // 0x181131df8: sub r8, rbx
    r8 = v5736;

    // 0x181131e05: add rsi, r8
    rsi = v6356;

    // 0x181131e0c: add rax, r13
    rax = v6097;

    // 0x181131e0f: add rax, qword ptr [rbp - 0x38]
    rax = v6370;

    // 0x181131e13: add rax, qword ptr [rbp - 0x30]
    rax = v6378;

    // 0x181131e17: add rax, r12
    rax = v6386;

    // 0x181131e1a: add rax, rbx
    rax = v6394;

    // 0x181131e1d: add rax, rsi
    rax = v6402;

    // 0x181131e31: mov r12, r11
    r12 = v6093;

    // 0x181131e3b: pop rbp
    rbp = v2057;

    // 0x180400b4f: mov rsp, r12
    rsp = v6436;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5505;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5819;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5910;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5992;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6029;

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
    rax = v6078;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v6480;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6478;

    // 0x18000fb89: mov rdx, r8
    rdx = v6470;

    // 0x18000fb8c: imul rdx, rax
    rdx = t65;

    // 0x18000fb90: mov r10, rdx
    r10 = v6586;

    // 0x18000fb93: shr r10, 0x20
    r10 = t66;

    // 0x18000fb97: mov rcx, rdx
    rcx = v6586;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t67;

    // 0x18000fb9e: shr r10, cl
    r10 = t68;

    // 0x18000fba1: xor r10, rdx
    r10 = t69;

    // 0x18000fba4: imul r10, rax
    r10 = t70;

    // 0x18000fba8: xor r10, r8
    r10 = t71;

    // 0x18000fbb5: imul rax, r10
    rax = t72;

    // 0x18000fbc3: xor rcx, rax
    rcx = t73;

    // 0x18000fbd0: imul rax, r10
    rax = t74;

    // 0x18000fbde: xor r8, rax
    r8 = t75;

    // 0x18000fbeb: imul rax, r10
    rax = t76;

    // 0x18000fbf9: xor rsi, rax
    rsi = t77;

    // 0x18000fbfc: mov r10, rcx
    r10 = v6641;

    // 0x18000fc04: mov rax, r10
    rax = v6678;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t78;
    *(uint8_t*)0x7fff001fee4e = t79;
    *(uint8_t*)0x7fff001fee4d = t80;
    *(uint8_t*)0x7fff001fee4c = t81;
    *(uint8_t*)0x7fff001fee4b = t82;
    *(uint8_t*)0x7fff001fee4a = t83;
    *(uint8_t*)0x7fff001fee49 = t84;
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
    *(uint8_t*)0x7fff001fee7f = t85;
    *(uint8_t*)0x7fff001fee7e = t86;
    *(uint8_t*)0x7fff001fee7d = t87;
    *(uint8_t*)0x7fff001fee7c = t88;
    *(uint8_t*)0x7fff001fee7b = t89;
    *(uint8_t*)0x7fff001fee7a = t90;
    *(uint8_t*)0x7fff001fee79 = t91;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t92;
    *(uint8_t*)0x7fff001fee26 = t93;
    *(uint8_t*)0x7fff001fee25 = t94;
    *(uint8_t*)0x7fff001fee24 = t95;
    *(uint8_t*)0x7fff001fee23 = t96;
    *(uint8_t*)0x7fff001fee22 = t97;
    *(uint8_t*)0x7fff001fee21 = t98;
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
    *(uint8_t*)0x7fff001feebf = t99;
    *(uint8_t*)0x7fff001feebe = t100;
    *(uint8_t*)0x7fff001feebd = t101;
    *(uint8_t*)0x7fff001feebc = t102;
    *(uint8_t*)0x7fff001feebb = t103;
    *(uint8_t*)0x7fff001feeba = t104;
    *(uint8_t*)0x7fff001feeb9 = t105;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t106;
    *(uint8_t*)0x7fff001feec6 = t107;
    *(uint8_t*)0x7fff001feec5 = t108;
    *(uint8_t*)0x7fff001feec4 = t109;
    *(uint8_t*)0x7fff001feec3 = t110;
    *(uint8_t*)0x7fff001feec2 = t111;
    *(uint8_t*)0x7fff001feec1 = t112;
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
    *(uint8_t*)0x7fff001feee7 = t113;
    *(uint8_t*)0x7fff001feee6 = t114;
    *(uint8_t*)0x7fff001feee5 = t115;
    *(uint8_t*)0x7fff001feee4 = t116;
    *(uint8_t*)0x7fff001feee3 = t117;
    *(uint8_t*)0x7fff001feee2 = t118;
    *(uint8_t*)0x7fff001feee1 = t119;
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
    *(uint8_t*)0x7fff001feeff = t120;
    *(uint8_t*)0x7fff001feefe = t121;
    *(uint8_t*)0x7fff001feefd = t122;
    *(uint8_t*)0x7fff001feefc = t123;
    *(uint8_t*)0x7fff001feefb = t124;
    *(uint8_t*)0x7fff001feefa = t125;
    *(uint8_t*)0x7fff001feef9 = t126;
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
    *(uint8_t*)0x7fff001fef0f = t127;
    *(uint8_t*)0x7fff001fef0e = t128;
    *(uint8_t*)0x7fff001fef0d = t129;
    *(uint8_t*)0x7fff001fef0c = t130;
    *(uint8_t*)0x7fff001fef0b = t131;
    *(uint8_t*)0x7fff001fef0a = t132;
    *(uint8_t*)0x7fff001fef09 = t133;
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
    *(uint8_t*)0x7fff001fef37 = t134;
    *(uint8_t*)0x7fff001fef36 = t135;
    *(uint8_t*)0x7fff001fef35 = t136;
    *(uint8_t*)0x7fff001fef34 = t137;
    *(uint8_t*)0x7fff001fef33 = t138;
    *(uint8_t*)0x7fff001fef32 = t139;
    *(uint8_t*)0x7fff001fef31 = t140;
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
    *(uint8_t*)0x7fff001fef67 = t141;
    *(uint8_t*)0x7fff001fef66 = t142;
    *(uint8_t*)0x7fff001fef65 = t143;
    *(uint8_t*)0x7fff001fef64 = t144;
    *(uint8_t*)0x7fff001fef63 = t145;
    *(uint8_t*)0x7fff001fef62 = t146;
    *(uint8_t*)0x7fff001fef61 = t147;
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
    *(uint8_t*)0x7fff001fef7f = t148;
    *(uint8_t*)0x7fff001fef7e = t149;
    *(uint8_t*)0x7fff001fef7d = t150;
    *(uint8_t*)0x7fff001fef7c = t151;
    *(uint8_t*)0x7fff001fef7b = t152;
    *(uint8_t*)0x7fff001fef7a = t153;
    *(uint8_t*)0x7fff001fef79 = t154;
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
    *(uint8_t*)0x7fff001fefbf = t155;
    *(uint8_t*)0x7fff001fefbe = t156;
    *(uint8_t*)0x7fff001fefbd = t157;
    *(uint8_t*)0x7fff001fefbc = t158;
    *(uint8_t*)0x7fff001fefbb = t159;
    *(uint8_t*)0x7fff001fefba = t160;
    *(uint8_t*)0x7fff001fefb9 = t161;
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

    // 0x1803b192e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814dcfb2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814dcfc3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181131238: push rbp
    *(uint8_t*)0x7fff001fee37 = t155;
    *(uint8_t*)0x7fff001fee36 = t156;
    *(uint8_t*)0x7fff001fee35 = t157;
    *(uint8_t*)0x7fff001fee34 = t158;
    *(uint8_t*)0x7fff001fee33 = t159;
    *(uint8_t*)0x7fff001fee32 = t160;
    *(uint8_t*)0x7fff001fee31 = t161;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181131256: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x18113126c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x743ecd19918e6e9d;

    // 0x18113127f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x743ecd19918e6e9e;

    // 0x181131285: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2842;

    // 0x181131293: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x181131327: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2962;

    // 0x18113135d: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3018;

    // 0x1811313bd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa2cf5a797865b6b4;

    // 0x18113140d: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xf9979db11ec8e049;

    // 0x181131410: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181131420: cmp r14, r10
    *(bytes<0>*)<sym> = 0xf9979db11ec8e04a;

    // 0x181131427: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x18113142e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0xcb;
    *(uint8_t*)0x7fff001fedbe = 0x41;
    *(uint8_t*)0x7fff001fedbd = 0xc9;
    *(uint8_t*)0x7fff001fedbc = 0x88;
    *(uint8_t*)0x7fff001fedbb = 0x62;
    *(uint8_t*)0x7fff001fedba = 0xf8;
    *(uint8_t*)0x7fff001fedb9 = 0x6c;
    *(uint64_t*)0x7fff001fedb8 = v3317;

    // 0x181131436: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t162;
    *(uint8_t*)0x7fff001fed6e = t163;
    *(uint8_t*)0x7fff001fed6d = t164;
    *(uint8_t*)0x7fff001fed6c = t165;
    *(uint8_t*)0x7fff001fed6b = t166;
    *(uint8_t*)0x7fff001fed6a = t167;
    *(uint8_t*)0x7fff001fed69 = t168;
    *(uint64_t*)0x7fff001fed68 = v3330;

    // 0x181131441: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t169;
    *(uint8_t*)0x7fff001fee06 = t170;
    *(uint8_t*)0x7fff001fee05 = t171;
    *(uint8_t*)0x7fff001fee04 = t172;
    *(uint8_t*)0x7fff001fee03 = t173;
    *(uint8_t*)0x7fff001fee02 = t174;
    *(uint8_t*)0x7fff001fee01 = t175;
    *(uint64_t*)0x7fff001fee00 = v3343;

    // 0x18113144d: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t176;
    *(uint8_t*)0x7fff001fed4e = t177;
    *(uint8_t*)0x7fff001fed4d = t178;
    *(uint8_t*)0x7fff001fed4c = t179;
    *(uint8_t*)0x7fff001fed4b = t180;
    *(uint8_t*)0x7fff001fed4a = t181;
    *(uint8_t*)0x7fff001fed49 = t182;
    *(uint64_t*)0x7fff001fed48 = v3358;

    // 0x18113145b: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t183;
    *(uint8_t*)0x7fff001fed46 = t184;
    *(uint8_t*)0x7fff001fed45 = t185;
    *(uint8_t*)0x7fff001fed44 = t186;
    *(uint8_t*)0x7fff001fed43 = t187;
    *(uint8_t*)0x7fff001fed42 = t188;
    *(uint8_t*)0x7fff001fed41 = t189;
    *(uint64_t*)0x7fff001fed40 = v3371;

    // 0x181131469: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t190;
    *(uint8_t*)0x7fff001fedb6 = t191;
    *(uint8_t*)0x7fff001fedb5 = t192;
    *(uint8_t*)0x7fff001fedb4 = t193;
    *(uint8_t*)0x7fff001fedb3 = t194;
    *(uint8_t*)0x7fff001fedb2 = t195;
    *(uint8_t*)0x7fff001fedb1 = t196;
    *(uint64_t*)0x7fff001fedb0 = v3384;

    // 0x181131474: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t197;
    *(uint8_t*)0x7fff001fed3e = t198;
    *(uint8_t*)0x7fff001fed3d = t199;
    *(uint8_t*)0x7fff001fed3c = t200;
    *(uint8_t*)0x7fff001fed3b = t201;
    *(uint8_t*)0x7fff001fed3a = t202;
    *(uint8_t*)0x7fff001fed39 = t203;
    *(uint64_t*)0x7fff001fed38 = v3397;

    // 0x181131482: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t204;
    *(uint8_t*)0x7fff001fedc6 = t205;
    *(uint8_t*)0x7fff001fedc5 = t206;
    *(uint8_t*)0x7fff001fedc4 = t207;
    *(uint8_t*)0x7fff001fedc3 = t208;
    *(uint8_t*)0x7fff001fedc2 = t209;
    *(uint8_t*)0x7fff001fedc1 = t210;
    *(uint64_t*)0x7fff001fedc0 = v3410;

    // 0x181131486: mov qword ptr [r9 + r8], rcx
    *(uint8_t*)0x7fff001fed2f = 0x5f;
    *(uint8_t*)0x7fff001fed2e = 0xeb;
    *(uint8_t*)0x7fff001fed2d = 0x77;
    *(uint8_t*)0x7fff001fed2c = 0x89;
    *(uint8_t*)0x7fff001fed2b = 0x81;
    *(uint8_t*)0x7fff001fed2a = 0x16;
    *(uint8_t*)0x7fff001fed29 = 0x71;
    *(uint64_t*)0x7fff001fed28 = v3250;

    // 0x181131526: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3220;

    // 0x181131539: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v3356;

    // 0x181131554: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x36;
    *(uint8_t*)0x7fff001fedf6 = 0xd7;
    *(uint8_t*)0x7fff001fedf5 = 0xce;
    *(uint8_t*)0x7fff001fedf4 = 0x2c;
    *(uint8_t*)0x7fff001fedf3 = 0xd;
    *(uint8_t*)0x7fff001fedf2 = 0xeb;
    *(uint8_t*)0x7fff001fedf1 = 0x70;
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x1811315cf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x72;
    *(uint8_t*)0x7fff001fed7e = 0x7d;
    *(uint8_t*)0x7fff001fed7d = 0xe4;
    *(uint8_t*)0x7fff001fed7c = 0x93;
    *(uint8_t*)0x7fff001fed7b = 0x3f;
    *(uint8_t*)0x7fff001fed7a = 0x11;
    *(uint8_t*)0x7fff001fed79 = 0x60;
    *(uint64_t*)0x7fff001fed78 = v3846;

    // 0x18113163b: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x27;
    *(uint8_t*)0x7fff001fed56 = 0xc9;
    *(uint8_t*)0x7fff001fed55 = 0x13;
    *(uint8_t*)0x7fff001fed54 = 0xd3;
    *(uint8_t*)0x7fff001fed53 = 0xb6;
    *(uint8_t*)0x7fff001fed52 = 0xcd;
    *(uint8_t*)0x7fff001fed51 = 0x71;
    *(uint64_t*)0x7fff001fed50 = v3980;

    // 0x181131664: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4031;

    // 0x1811316ad: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4118;

    // 0x1811316f8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfa1c85af92c023bf;

    // 0x181131709: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4224;

    // 0x18113171b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4239;

    // 0x181131725: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4252;

    // 0x181131739: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4269;

    // 0x181131800: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4501;

    // 0x18113180e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xf7;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0xf9;
    *(uint8_t*)0x7fff001feda4 = 0x58;
    *(uint8_t*)0x7fff001feda3 = 0x2e;
    *(uint8_t*)0x7fff001feda2 = 0xa5;
    *(uint8_t*)0x7fff001feda1 = 0x7a;
    *(uint64_t*)0x7fff001feda0 = v4518;

    // 0x18113185a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xe0;
    *(uint8_t*)0x7fff001fedae = 0x8f;
    *(uint8_t*)0x7fff001fedad = 0x19;
    *(uint8_t*)0x7fff001fedac = 0x12;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0xef;
    *(uint8_t*)0x7fff001feda9 = 0x49;
    *(uint64_t*)0x7fff001feda8 = v4612;

    // 0x181131893: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4676;

    // 0x18113197f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4958;

    // 0x181131a5b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xc1;
    *(uint8_t*)0x7fff001fee0e = 0x76;
    *(uint8_t*)0x7fff001fee0d = 0x30;
    *(uint8_t*)0x7fff001fee0c = 0xb9;
    *(uint8_t*)0x7fff001fee0b = 0x9d;
    *(uint8_t*)0x7fff001fee0a = 0x5d;
    *(uint8_t*)0x7fff001fee09 = 0xa7;
    *(uint64_t*)0x7fff001fee08 = v5228;

    // 0x181131a9d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5210;

    // 0x181131aa7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x70;
    *(uint8_t*)0x7fff001fee16 = 0x66;
    *(uint8_t*)0x7fff001fee15 = 0xa1;
    *(uint8_t*)0x7fff001fee14 = 0x3f;
    *(uint8_t*)0x7fff001fee13 = 0xc3;
    *(uint8_t*)0x7fff001fee12 = 0xce;
    *(uint8_t*)0x7fff001fee11 = 0xf9;
    *(uint64_t*)0x7fff001fee10 = v5351;

    // 0x181131aff: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5451;

    // 0x181131b10: movzx esi, sil
    *(bytes<0>*)<sym> = t211;
    *(bytes<0>*)<sym> = t212;

    // 0x181131b14: and esi, edx
    *(bytes<0>*)<sym> = t213;

    // 0x181131b24: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = 0x70;
    *(uint8_t*)0x7fff001fee46 = 0x66;
    *(uint8_t*)0x7fff001fee45 = 0xa1;
    *(uint8_t*)0x7fff001fee44 = 0x3f;
    *(uint8_t*)0x7fff001fee43 = 0xc3;
    *(uint8_t*)0x7fff001fee42 = 0xce;
    *(uint8_t*)0x7fff001fee41 = 0xf9;
    *(uint64_t*)0x7fff001fee40 = v5359;

    // 0x181131b27: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
    *(uint64_t*)0x7fff001fee48 = v5505;

    // 0x181131bb6: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5662;

    // 0x181131bd5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5697;

    // 0x181131c41: mov qword ptr [rsi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t221;
    *(uint8_t*)0x7fff001fee7e = t222;
    *(uint8_t*)0x7fff001fee7d = t223;
    *(uint8_t*)0x7fff001fee7c = t224;
    *(uint8_t*)0x7fff001fee7b = t225;
    *(uint8_t*)0x7fff001fee7a = t226;
    *(uint8_t*)0x7fff001fee79 = t227;
    *(uint64_t*)0x7fff001fee78 = v5819;

    // 0x181131c85: mov qword ptr [rsi + 0x78], r15
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5910;

    // 0x181131cc5: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5992;

    // 0x181131ce4: mov qword ptr [rsi + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t228;
    *(uint8_t*)0x7fff001fef36 = t229;
    *(uint8_t*)0x7fff001fef35 = t230;
    *(uint8_t*)0x7fff001fef34 = t231;
    *(uint8_t*)0x7fff001fef33 = t232;
    *(uint8_t*)0x7fff001fef32 = t233;
    *(uint8_t*)0x7fff001fef31 = t234;
    *(uint64_t*)0x7fff001fef30 = v6029;

    // 0x181131d11: mov qword ptr [rsi + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6078;

    // 0x181131d8c: mov qword ptr [r11 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xd8;
    *(uint8_t*)0x7fff001fefde = 0xa4;
    *(uint8_t*)0x7fff001fefdd = 0xbf;
    *(uint8_t*)0x7fff001fefdc = 0xb1;
    *(uint8_t*)0x7fff001fefdb = 0xe0;
    *(uint8_t*)0x7fff001fefda = 0x3e;
    *(uint8_t*)0x7fff001fefd9 = 0xe;
    *(uint64_t*)0x7fff001fefd8 = v6218;

    // 0x181131dca: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6294;

    // 0x181131de2: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6323;

    // 0x180400b52: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x180400b57;

    // 0x180400b5f: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x180400b64;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t235;
    *(uint8_t*)0x7fff001feff6 = t236;
    *(uint8_t*)0x7fff001feff5 = t237;
    *(uint8_t*)0x7fff001feff4 = t238;
    *(uint8_t*)0x7fff001feff3 = t239;
    *(uint8_t*)0x7fff001feff2 = t240;
    *(uint8_t*)0x7fff001feff1 = t241;
    *(uint64_t*)0x7fff001feff0 = v6506;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t242;
    *(uint8_t*)0x7fff001fefee = t243;
    *(uint8_t*)0x7fff001fefed = t244;
    *(uint8_t*)0x7fff001fefec = t245;
    *(uint8_t*)0x7fff001fefeb = t246;
    *(uint8_t*)0x7fff001fefea = t247;
    *(uint8_t*)0x7fff001fefe9 = t248;
    *(uint64_t*)0x7fff001fefe8 = v6464;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t249;
    *(uint8_t*)0x7fff001fefe6 = t250;
    *(uint8_t*)0x7fff001fefe5 = t251;
    *(uint8_t*)0x7fff001fefe4 = t252;
    *(uint8_t*)0x7fff001fefe3 = t253;
    *(uint8_t*)0x7fff001fefe2 = t254;
    *(uint8_t*)0x7fff001fefe1 = t255;
    *(uint64_t*)0x7fff001fefe0 = v6498;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t256;
```
