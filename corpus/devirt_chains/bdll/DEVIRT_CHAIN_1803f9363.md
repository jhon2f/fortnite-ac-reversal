# Devirtualized pseudocode — chain bdll_1803f9363

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f9363` |
| seed | `0xf75a3a3c6b47d300` |
| insns_emulated | `769` |
| expected_insns | `677` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 683 |
| raw mem_writes | 974 |
| stmts after lifting | 1657 |
| constant-only writes before fold | 1059 |
| constant-only writes after fold  | 1059 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 509 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v5068 - v3095)
    t2 = (v5162 - v3173)
    t3 = (v5031 + v5164)
    t4 = (v5060 - v3082)
    t5 = (v5050 - v3134)
    t6 = (v5031 + v5259)
    t7 = (v5324 - v5316)
    t8 = (v5338 - v5316)
    t9 = (v5449 - v5451)
   t10 = (v5164 + v5430)
   t11 = (v5497 - v5461)
   t12 = (v5211 - v5707)
   t13 = (v5719 + v5596)
   t14 = (v5228 - v5707)
   t15 = (v5755 + v5654)
   t16 = (v5830 - v5832)
   t17 = (v5853 - v5832)
   t18 = (v5411 - v5902)
   t19 = (v5926 + v5430)
   t20 = (v6326 * v6324)
   t21 = (v6332 >> 0x20)
   t22 = (v6341 >> 0x3c)
   t23 = (v6334 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
   t24 = (v6350 ^ v6328)
   t25 = (v6357 * v6324)
   t26 = (v6364 ^ v6322)
   t27 = (v6375 * v6368)
   t28 = (v6381 ^ v6377)
   t29 = (v6368 * v6398)
   t30 = (v6404 ^ v6400)
   t31 = extract<63:0>(bvudiv(0x0, zext<?>(v6212)))
   t32 = extract<63:0>(bvurem(0x0, zext<?>(v6212)))
   t33 = extract<63:56>(v2059)
   t34 = extract<55:48>(v2059)
   t35 = extract<47:40>(v2059)
   t36 = extract<39:32>(v2059)
   t37 = extract<31:24>(v2059)
   t38 = extract<23:16>(v2059)
   t39 = extract<15:8>(v2059)
   t40 = extract<63:56>(v2050)
   t41 = extract<55:48>(v2050)
   t42 = extract<47:40>(v2050)
   t43 = extract<39:32>(v2050)
   t44 = extract<31:24>(v2050)
   t45 = extract<23:16>(v2050)
   t46 = extract<15:8>(v2050)
   t47 = extract<63:56>(v2056)
   t48 = extract<55:48>(v2056)
   t49 = extract<47:40>(v2056)
   t50 = extract<39:32>(v2056)
   t51 = extract<31:24>(v2056)
   t52 = extract<23:16>(v2056)
   t53 = extract<15:8>(v2056)
   t54 = extract<63:56>(v2048)
   t55 = extract<55:48>(v2048)
   t56 = extract<47:40>(v2048)
   t57 = extract<39:32>(v2048)
   t58 = extract<31:24>(v2048)
   t59 = extract<23:16>(v2048)
   t60 = extract<15:8>(v2048)
   t61 = extract<63:56>(v2049)
   t62 = extract<55:48>(v2049)
   t63 = extract<47:40>(v2049)
   t64 = extract<39:32>(v2049)
   t65 = extract<31:24>(v2049)
   t66 = extract<23:16>(v2049)
   t67 = extract<15:8>(v2049)
   t68 = extract<63:56>(v2055)
   t69 = extract<55:48>(v2055)
   t70 = extract<47:40>(v2055)
   t71 = extract<39:32>(v2055)
   t72 = extract<31:24>(v2055)
   t73 = extract<23:16>(v2055)
   t74 = extract<15:8>(v2055)
   t75 = extract<63:56>(v2054)
   t76 = extract<55:48>(v2054)
   t77 = extract<47:40>(v2054)
   t78 = extract<39:32>(v2054)
   t79 = extract<31:24>(v2054)
   t80 = extract<23:16>(v2054)
   t81 = extract<15:8>(v2054)
   t82 = extract<63:56>(v2051)
   t83 = extract<55:48>(v2051)
   t84 = extract<47:40>(v2051)
   t85 = extract<39:32>(v2051)
   t86 = extract<31:24>(v2051)
   t87 = extract<23:16>(v2051)
   t88 = extract<15:8>(v2051)
   t89 = extract<63:56>(v2247)
   t90 = extract<55:48>(v2247)
   t91 = extract<47:40>(v2247)
   t92 = extract<39:32>(v2247)
   t93 = extract<31:24>(v2247)
   t94 = extract<23:16>(v2247)
   t95 = extract<15:8>(v2247)
   t96 = extract<63:56>(v2058)
   t97 = extract<55:48>(v2058)
   t98 = extract<47:40>(v2058)
   t99 = extract<39:32>(v2058)
  t100 = extract<31:24>(v2058)
  t101 = extract<23:16>(v2058)
  t102 = extract<15:8>(v2058)
  t103 = extract<63:56>(v2053)
  t104 = extract<55:48>(v2053)
  t105 = extract<47:40>(v2053)
  t106 = extract<39:32>(v2053)
  t107 = extract<31:24>(v2053)
  t108 = extract<23:16>(v2053)
  t109 = extract<15:8>(v2053)
  t110 = extract<63:56>(v2057)
  t111 = extract<55:48>(v2057)
  t112 = extract<47:40>(v2057)
  t113 = extract<39:32>(v2057)
  t114 = extract<31:24>(v2057)
  t115 = extract<23:16>(v2057)
  t116 = extract<15:8>(v2057)
  t117 = extract<63:56>(v2805)
  t118 = extract<55:48>(v2805)
  t119 = extract<47:40>(v2805)
  t120 = extract<39:32>(v2805)
  t121 = extract<31:24>(v2805)
  t122 = extract<23:16>(v2805)
  t123 = extract<15:8>(v2805)
  t124 = extract<63:56>(v2818)
  t125 = extract<55:48>(v2818)
  t126 = extract<47:40>(v2818)
  t127 = extract<39:32>(v2818)
  t128 = extract<31:24>(v2818)
  t129 = extract<23:16>(v2818)
  t130 = extract<15:8>(v2818)
  t131 = extract<63:56>(v3028)
  t132 = extract<55:48>(v3028)
  t133 = extract<47:40>(v3028)
  t134 = extract<39:32>(v3028)
  t135 = extract<31:24>(v3028)
  t136 = extract<23:16>(v3028)
  t137 = extract<15:8>(v3028)
  t138 = extract<63:56>(v3057)
  t139 = extract<55:48>(v3057)
  t140 = extract<47:40>(v3057)
  t141 = extract<39:32>(v3057)
  t142 = extract<31:24>(v3057)
  t143 = extract<23:16>(v3057)
  t144 = extract<15:8>(v3057)
  t145 = extract<63:56>(v3082)
  t146 = extract<55:48>(v3082)
  t147 = extract<47:40>(v3082)
  t148 = extract<39:32>(v3082)
  t149 = extract<31:24>(v3082)
  t150 = extract<23:16>(v3082)
  t151 = extract<15:8>(v3082)
  t152 = extract<63:56>(v3095)
  t153 = extract<55:48>(v3095)
  t154 = extract<47:40>(v3095)
  t155 = extract<39:32>(v3095)
  t156 = extract<31:24>(v3095)
  t157 = extract<23:16>(v3095)
  t158 = extract<15:8>(v3095)
  t159 = extract<63:56>(v3121)
  t160 = extract<55:48>(v3121)
  t161 = extract<47:40>(v3121)
  t162 = extract<39:32>(v3121)
  t163 = extract<31:24>(v3121)
  t164 = extract<23:16>(v3121)
  t165 = extract<15:8>(v3121)
  t166 = extract<63:56>(v3134)
  t167 = extract<55:48>(v3134)
  t168 = extract<47:40>(v3134)
  t169 = extract<39:32>(v3134)
  t170 = extract<31:24>(v3134)
  t171 = extract<23:16>(v3134)
  t172 = extract<15:8>(v3134)
  t173 = extract<63:56>(v3160)
  t174 = extract<55:48>(v3160)
  t175 = extract<47:40>(v3160)
  t176 = extract<39:32>(v3160)
  t177 = extract<31:24>(v3160)
  t178 = extract<23:16>(v3160)
  t179 = extract<15:8>(v3160)
  t180 = extract<63:56>(v3173)
  t181 = extract<55:48>(v3173)
  t182 = extract<47:40>(v3173)
  t183 = extract<39:32>(v3173)
  t184 = extract<31:24>(v3173)
  t185 = extract<23:16>(v3173)
  t186 = extract<15:8>(v3173)
  t187 = extract<63:56>(v5070)
  t188 = extract<55:48>(v5070)
  t189 = extract<47:40>(v5070)
  t190 = extract<39:32>(v5070)
  t191 = extract<31:24>(v5070)
  t192 = extract<23:16>(v5070)
  t193 = extract<15:8>(v5070)
  t194 = extract<63:56>(v5259)
  t195 = extract<55:48>(v5259)
  t196 = extract<47:40>(v5259)
  t197 = extract<39:32>(v5259)
  t198 = extract<31:24>(v5259)
  t199 = extract<23:16>(v5259)
  t200 = extract<15:8>(v5259)
  t201 = extract<63:56>(v5368)
  t202 = extract<55:48>(v5368)
  t203 = extract<47:40>(v5368)
  t204 = extract<39:32>(v5368)
  t205 = extract<31:24>(v5368)
  t206 = extract<23:16>(v5368)
  t207 = extract<15:8>(v5368)
  t208 = extract<63:56>(v5559)
  t209 = extract<55:48>(v5559)
  t210 = extract<47:40>(v5559)
  t211 = extract<39:32>(v5559)
  t212 = extract<31:24>(v5559)
  t213 = extract<23:16>(v5559)
  t214 = extract<15:8>(v5559)
  t215 = extract<63:56>(v5811)
  t216 = extract<55:48>(v5811)
  t217 = extract<47:40>(v5811)
  t218 = extract<39:32>(v5811)
  t219 = extract<31:24>(v5811)
  t220 = extract<23:16>(v5811)
  t221 = extract<15:8>(v5811)
  t222 = extract<63:56>(v5992)
  t223 = extract<55:48>(v5992)
  t224 = extract<47:40>(v5992)
  t225 = extract<39:32>(v5992)
  t226 = extract<31:24>(v5992)
  t227 = extract<23:16>(v5992)
  t228 = extract<15:8>(v5992)
  t229 = extract<63:56>(v6248)
  t230 = extract<55:48>(v6248)
  t231 = extract<47:40>(v6248)
  t232 = extract<39:32>(v6248)
  t233 = extract<31:24>(v6248)
  t234 = extract<23:16>(v6248)
  t235 = extract<15:8>(v6248)
  t236 = extract<63:56>(v6206)
  t237 = extract<55:48>(v6206)
  t238 = extract<47:40>(v6206)
  t239 = extract<39:32>(v6206)
  t240 = extract<31:24>(v6206)
  t241 = extract<23:16>(v6206)
  t242 = extract<15:8>(v6206)
  t243 = extract<63:56>(v6240)
  t244 = extract<55:48>(v6240)
  t245 = extract<47:40>(v6240)
  t246 = extract<39:32>(v6240)
  t247 = extract<31:24>(v6240)
  t248 = extract<23:16>(v6240)
  t249 = extract<15:8>(v6240)
  t250 = (v6234 & v6383)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815a6e24: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806ff34b: mov rbp, rsp
    rbp = v2770;

    // 0x1806ff355: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1806ff35d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1806ff369: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1806ff375: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1806ff381: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1806ff3eb: add rcx, rax
    rcx = v2848;

    // 0x1806ff42a: sub rdx, rax
    rdx = v3002;

    // 0x1806ff43a: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1806ff449: add rcx, rax
    rcx = v3041;

    // 0x1806ff44c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1806ff45f: add rcx, rsi
    rcx = v3049;

    // 0x1806ff462: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1806ff46e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1806ff47a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1806ff486: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1806ff495: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1806ff4ad: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1806ff4bc: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1806ff4c8: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1806ff509: add rsi, rcx
    rsi = v3210;

    // 0x1806ff51a: mov rsi, rax
    rsi = v3186;

    // 0x1806ff51d: xor rsi, rdx
    rsi = v3261;

    // 0x1806ff524: mov rcx, rsi
    rcx = v3272;

    // 0x1806ff52b: mov r10, rsi
    r10 = v3272;

    // 0x1806ff542: mov rbx, rax
    rbx = v3186;

    // 0x1806ff545: xor rbx, r11
    rbx = v3308;

    // 0x1806ff54c: mov rcx, rbx
    rcx = v3319;

    // 0x1806ff553: mov rsi, rbx
    rsi = v3319;

    // 0x1806ff575: mov rbx, rax
    rbx = v3186;

    // 0x1806ff578: xor rbx, r11
    rbx = v3370;

    // 0x1806ff57f: mov rcx, rbx
    rcx = v3381;

    // 0x1806ff586: mov r15, rbx
    r15 = v3381;

    // 0x1806ff5be: mov rbx, rax
    rbx = v3186;

    // 0x1806ff5c1: xor rbx, r11
    rbx = v3447;

    // 0x1806ff5c8: mov rcx, rbx
    rcx = v3458;

    // 0x1806ff5cf: mov r15, rbx
    r15 = v3458;

    // 0x1806ff602: mov r11, rax
    r11 = v3186;

    // 0x1806ff605: xor r11, r10
    r11 = v3530;

    // 0x1806ff60c: mov rcx, r11
    rcx = v3541;

    // 0x1806ff613: mov r15, r11
    r15 = v3541;

    // 0x1806ff63e: mov r13, rcx
    r13 = v3602;

    // 0x1806ff64f: mov r11, rax
    r11 = v3186;

    // 0x1806ff652: xor r11, r10
    r11 = v3622;

    // 0x1806ff659: mov rcx, r11
    rcx = v3633;

    // 0x1806ff660: mov rsi, r11
    rsi = v3633;

    // 0x1806ff677: mov r15, rax
    r15 = v3186;

    // 0x1806ff67a: xor r15, rbx
    r15 = v3669;

    // 0x1806ff681: mov rcx, r15
    rcx = v3680;

    // 0x1806ff688: mov r11, r15
    r11 = v3680;

    // 0x1806ff6aa: mov rbx, rax
    rbx = v3186;

    // 0x1806ff6ad: xor rbx, r10
    rbx = v3731;

    // 0x1806ff6b4: mov rcx, rbx
    rcx = v3742;

    // 0x1806ff6bb: mov r15, rbx
    r15 = v3742;

    // 0x1806ff701: sub r10, rdx
    r10 = v3831;

    // 0x1806ff718: mov r15, rax
    r15 = v3186;

    // 0x1806ff71b: xor r15, r11
    r15 = v3854;

    // 0x1806ff722: mov rcx, r15
    rcx = v3865;

    // 0x1806ff730: mov r12, r15
    r12 = v3865;

    // 0x1806ff769: mov rbx, rax
    rbx = v3186;

    // 0x1806ff76c: xor rbx, r11
    rbx = v3951;

    // 0x1806ff773: mov rcx, rbx
    rcx = v3962;

    // 0x1806ff77a: mov r12, rbx
    r12 = v3962;

    // 0x1806ff791: add r10, rdx
    r10 = v3807;

    // 0x1806ff794: sub r12, r10
    r12 = v4009;

    // 0x1806ff7ae: mov r11, rax
    r11 = v3186;

    // 0x1806ff7b1: xor r11, rsi
    r11 = v4042;

    // 0x1806ff7b8: mov rcx, r11
    rcx = v4053;

    // 0x1806ff7bf: mov rdi, r11
    rdi = v4053;

    // 0x1806ff7cd: mov r15, r8
    r15 = v3991;

    // 0x1806ff7d0: add rdx, r10
    rdx = v4016;

    // 0x1806ff7e4: mov r11, rax
    r11 = v3186;

    // 0x1806ff7e7: xor r11, r10
    r11 = v4107;

    // 0x1806ff7ee: mov rcx, r11
    rcx = v4118;

    // 0x1806ff7f5: mov rsi, r11
    rsi = v4118;

    // 0x1806ff813: mov r11, rax
    r11 = v3186;

    // 0x1806ff816: xor r11, r10
    r11 = v4165;

    // 0x1806ff81d: mov rcx, r11
    rcx = v4176;

    // 0x1806ff824: mov rbx, r11
    rbx = v4176;

    // 0x1806ff869: sub rsi, rdx
    rsi = v4261;

    // 0x1806ff88b: mov r10, rax
    r10 = v3186;

    // 0x1806ff88e: xor r10, r9
    r10 = v4304;

    // 0x1806ff895: mov rcx, r10
    rcx = v4315;

    // 0x1806ff89c: mov r11, r10
    r11 = v4315;

    // 0x1806ff8a3: shr r11, cl
    r11 = v4330;

    // 0x1806ff8db: mov r10, rax
    r10 = v3186;

    // 0x1806ff8de: xor r10, r9
    r10 = v4396;

    // 0x1806ff8e5: mov rcx, r10
    rcx = v4407;

    // 0x1806ff8ec: mov r11, r10
    r11 = v4407;

    // 0x1806ff8f3: shr r11, cl
    r11 = v4422;

    // 0x1806ff907: mov rcx, r11
    rcx = v4447;

    // 0x1806ff90a: sub rcx, rdx
    rcx = v4465;

    // 0x1806ff90d: sub rcx, rsi
    rcx = v4467;

    // 0x1806ff927: mov rbx, rax
    rbx = v3186;

    // 0x1806ff92a: xor rbx, r11
    rbx = v4493;

    // 0x1806ff931: mov rcx, rbx
    rcx = v4504;

    // 0x1806ff938: mov r10, rbx
    r10 = v4504;

    // 0x1806ff94c: mov r13, rax
    r13 = v3186;

    // 0x1806ff94f: xor r13, r12
    r13 = v4533;

    // 0x1806ff956: mov rcx, r13
    rcx = v4544;

    // 0x1806ff95d: mov r9, r13
    r9 = v4544;

    // 0x1806ff98f: mov r11, rax
    r11 = v3186;

    // 0x1806ff992: xor r11, r10
    r11 = v4611;

    // 0x1806ff999: mov rcx, r11
    rcx = v4622;

    // 0x1806ff9a0: mov r12, r11
    r12 = v4622;

    // 0x1806ff9c8: mov r14, qword ptr [rbp - 8]
    r14 = v2980;

    // 0x1806ff9d3: add r10, rdx
    r10 = v4088;

    // 0x1806ff9e0: sub r11, r10
    r11 = v4703;

    // 0x1806ffa02: mov r12, rax
    r12 = v3186;

    // 0x1806ffa05: xor r12, r14
    r12 = v4746;

    // 0x1806ffa0c: mov rcx, r12
    rcx = v4757;

    // 0x1806ffa13: mov r13, r12
    r13 = v4757;

    // 0x1806ffa1a: shr r13, cl
    r13 = v4772;

    // 0x1806ffa41: mov r8, qword ptr [rbp - 0x10]
    r8 = v3242;

    // 0x1806ffa51: mov r12, r14
    r12 = v4838;

    // 0x1806ffa5e: xor rax, r8
    rax = v4842;

    // 0x1806ffa65: mov rcx, rax
    rcx = v4851;

    // 0x1806ffa6c: mov r14, rax
    r14 = v4851;

    // 0x1806ffa8a: sub r14, rdx
    r14 = v4911;

    // 0x1806ffa8d: sub r14, rsi
    r14 = v4918;

    // 0x1806ffa90: sub r14, rdi
    r14 = v4926;

    // 0x1806ffa93: sub r14, r11
    r14 = v4934;

    // 0x1806ffaa3: add r10, qword ptr [rbp - 0x78]
    r10 = v2792;

    // 0x1806ffaa7: add r10, r11
    r10 = v4960;

    // 0x1806ffabb: add rcx, rax
    rcx = v4978;

    // 0x1806ffac2: mov r11, r15
    r11 = v4086;

    // 0x1806ffac5: or r11, qword ptr [rbp - 0x20]
    r11 = v3813;

    // 0x1806ffad3: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2844;

    // 0x1806ffb01: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3108;

    // 0x1806ffb0b: mov rax, qword ptr [rbp - 0x68]
    rax = v3147;

    // 0x1806ffb0f: sub rax, qword ptr [rbp - 0x18]
    rax = t1;

    // 0x1806ffb30: add rax, r10
    rax = v5095;

    // 0x1806ffb3e: sub r10, rax
    r10 = v5091;

    // 0x1806ffb4b: add rax, r10
    rax = v5128;

    // 0x1806ffb4e: mov r14, qword ptr [rbp - 0x28]
    r14 = v4271;

    // 0x1806ffb5d: or r14, qword ptr [rbp - 0x48]
    r14 = v4378;

    // 0x1806ffb61: mov r13, rsi
    r13 = v5050;

    // 0x1806ffb64: sub r13, qword ptr [rbp - 0x58]
    r13 = t2;

    // 0x1806ffb68: lea r9, [r12 + r13]
    r9 = t3;

    // 0x1806ffb7d: mov r8, r15
    r8 = v5060;

    // 0x1806ffb80: sub r8, qword ptr [rbp - 8]
    r8 = v5188;

    // 0x1806ffba8: sub r15, qword ptr [rbp - 0x60]
    r15 = t4;

    // 0x1806ffbb4: sub rsi, qword ptr [rbp - 0x70]
    rsi = t5;

    // 0x1806ffbbc: add r12, rsi
    r12 = t6;

    // 0x1806ffbc7: mov r15, r11
    r15 = v5011;

    // 0x1806ffbca: or r15, r14
    r15 = v5155;

    // 0x1806ffbcd: mov r11, qword ptr [rbp - 0x20]
    r11 = v5070;

    // 0x1806ffbd5: add r11, qword ptr [rbp - 0x18]
    r11 = v3095;

    // 0x1806ffbd9: mov rax, qword ptr [rbp - 0xb0]
    rax = v3160;

    // 0x1806ffbe0: sub rax, r11
    rax = t7;

    // 0x1806ffbe8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2818;

    // 0x1806ffbef: sub rsi, r11
    rsi = t8;

    // 0x1806ffbf2: sub rsi, rax
    rsi = v5340;

    // 0x1806ffbf5: add rax, r11
    rax = v5316;

    // 0x1806ffbfd: add rax, rsi
    rax = v5356;

    // 0x1806ffc00: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1806ffc07: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4990;

    // 0x1806ffc42: mov rsi, rdi
    rsi = v5411;

    // 0x1806ffc45: mov rax, qword ptr [rbp - 0x58]
    rax = v3173;

    // 0x1806ffc49: sub rsi, rax
    rsi = t9;

    // 0x1806ffc4c: add rax, r9
    rax = v5451;

    // 0x1806ffc4f: sub rsi, r9
    rsi = v5453;

    // 0x1806ffc52: add r13, r11
    r13 = t10;

    // 0x1806ffc55: sub r13, r9
    r13 = v5477;

    // 0x1806ffc5c: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3028;

    // 0x1806ffc63: sub r9, rax
    r9 = t11;

    // 0x1806ffc66: add rax, rsi
    rax = v5461;

    // 0x1806ffc69: sub r13, rsi
    r13 = v5485;

    // 0x1806ffc6c: sub r9, rsi
    r9 = v5499;

    // 0x1806ffc6f: mov r11, qword ptr [rbp - 0x40]
    r11 = v4713;

    // 0x1806ffc77: add rax, r13
    rax = v5507;

    // 0x1806ffc7a: sub r9, r13
    r9 = v5523;

    // 0x1806ffc7d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4882;

    // 0x1806ffc85: add r9, rax
    r9 = v5537;

    // 0x1806ffc8d: add r8, qword ptr [rbp - 8]
    r8 = v4825;

    // 0x1806ffc91: mov rsi, rcx
    rsi = v5211;

    // 0x1806ffc94: sub rsi, r8
    rsi = v5586;

    // 0x1806ffca8: mov r9, rdx
    r9 = v5228;

    // 0x1806ffcab: sub r9, r8
    r9 = v5610;

    // 0x1806ffcae: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3057;

    // 0x1806ffcb5: sub r13, r8
    r13 = v5620;

    // 0x1806ffcb8: add r8, rsi
    r8 = v5606;

    // 0x1806ffcbb: sub r9, rsi
    r9 = v5612;

    // 0x1806ffcbe: sub r13, rsi
    r13 = v5622;

    // 0x1806ffcd2: add r8, r9
    r8 = v5664;

    // 0x1806ffcd5: sub r13, r9
    r13 = v5646;

    // 0x1806ffcdc: add r13, r8
    r13 = v5668;

    // 0x1806ffce7: mov r8, qword ptr [rbp - 0x60]
    r8 = v3082;

    // 0x1806ffceb: sub rcx, r8
    rcx = t12;

    // 0x1806ffcee: mov r9, qword ptr [rbp - 0x80]
    r9 = v5244;

    // 0x1806ffcf2: sub rcx, r9
    rcx = v5709;

    // 0x1806ffcf5: add rcx, rax
    rcx = t13;

    // 0x1806ffcfc: sub rdx, r8
    rdx = t14;

    // 0x1806ffcff: sub rdx, r9
    rdx = v5739;

    // 0x1806ffd02: sub rdx, rcx
    rdx = v5747;

    // 0x1806ffd05: add rdx, rsi
    rdx = t15;

    // 0x1806ffd08: add rcx, r9
    rcx = v5717;

    // 0x1806ffd0f: add rcx, rdx
    rcx = v5779;

    // 0x1806ffd12: add r8, rcx
    r8 = v5707;

    // 0x1806ffd1c: add rcx, r8
    rcx = v5791;

    // 0x1806ffd27: mov rax, qword ptr [rbp - 0xe0]
    rax = v2805;

    // 0x1806ffd2e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3147;

    // 0x1806ffd32: sub rax, rsi
    rax = t16;

    // 0x1806ffd35: or r15, r11
    r15 = v5531;

    // 0x1806ffd3c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3121;

    // 0x1806ffd43: sub rdx, rsi
    rdx = t17;

    // 0x1806ffd46: sub rdx, r15
    rdx = v5855;

    // 0x1806ffd4d: add rdx, r15
    rdx = v5849;

    // 0x1806ffd50: add rdx, rsi
    rdx = v5832;

    // 0x1806ffd5b: mov rax, qword ptr [rbp - 0x70]
    rax = v3134;

    // 0x1806ffd5f: sub rdi, rax
    rdi = t18;

    // 0x1806ffd62: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5286;

    // 0x1806ffd66: sub rdi, rcx
    rdi = v5904;

    // 0x1806ffd6d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5259;

    // 0x1806ffd71: add rdx, qword ptr [rbp - 0x18]
    rdx = t19;

    // 0x1806ffd75: sub rdx, rcx
    rdx = v5928;

    // 0x1806ffd78: sub rdx, rdi
    rdx = v5936;

    // 0x1806ffd7b: add rdi, rcx
    rdi = v5912;

    // 0x1806ffd82: add rdi, rdx
    rdi = v5960;

    // 0x1806ffd85: add rax, rdi
    rax = v5902;

    // 0x1806ffd8f: add rdi, rax
    rdi = v5972;

    // 0x1806ffdc6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5140;

    // 0x1806ffdcd: sub r10, rdi
    r10 = v5120;

    // 0x1806ffdda: add rcx, r10
    rcx = v6056;

    // 0x1806ffde2: sub r10, rcx
    r10 = v6048;

    // 0x1806ffdef: add rdx, r10
    rdx = v6078;

    // 0x1806ffdf6: sub r10, rdx
    r10 = v6070;

    // 0x1806ffe03: add rsi, r10
    rsi = v6100;

    // 0x1806ffe0a: add rax, qword ptr [rbp - 0xd8]
    rax = v2831;

    // 0x1806ffe11: add rax, qword ptr [rbp - 0x98]
    rax = v6114;

    // 0x1806ffe18: add rax, rdi
    rax = v6122;

    // 0x1806ffe1b: add rax, rcx
    rax = v6130;

    // 0x1806ffe1e: add rax, rdx
    rax = v6138;

    // 0x1806ffe21: add rax, rsi
    rax = v6146;

    // 0x1806ffe3c: pop rbp
    rbp = v2057;

    // 0x1803ddd61: mov rsp, r12
    rsp = v5376;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5368;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5559;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5688;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5811;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5883;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5992;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6222;

    // 0x18014a178: mov rax, rcx
    rax = v6220;

    // 0x18014a185: mov rsi, rcx
    rsi = v6220;

    // 0x18014a188: imul rsi, r11
    rsi = t20;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6328;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t21;

    // 0x18014a193: mov rcx, rsi
    rcx = v6328;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t22;

    // 0x18014a19a: shr rdx, cl
    rdx = t23;

    // 0x18014a19d: xor rdx, rsi
    rdx = t24;

    // 0x18014a1a0: imul rdx, r11
    rdx = t25;

    // 0x18014a1a4: xor rdx, rax
    rdx = t26;

    // 0x18014a1b1: imul rax, rdx
    rax = t27;

    // 0x18014a1bf: xor rcx, rax
    rcx = t28;

    // 0x18014a1d1: imul rdx, rax
    rdx = t29;

    // 0x18014a1df: xor rsi, rdx
    rsi = t30;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6383;

    // 0x18014a1ea: mov rax, r11
    rax = v6413;

    // 0x18014a1f0: div r8
    rax = t31;
    rdx = t32;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t33;
    *(uint8_t*)0x7fff001fee4e = t34;
    *(uint8_t*)0x7fff001fee4d = t35;
    *(uint8_t*)0x7fff001fee4c = t36;
    *(uint8_t*)0x7fff001fee4b = t37;
    *(uint8_t*)0x7fff001fee4a = t38;
    *(uint8_t*)0x7fff001fee49 = t39;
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
    *(uint8_t*)0x7fff001fee7f = t40;
    *(uint8_t*)0x7fff001fee7e = t41;
    *(uint8_t*)0x7fff001fee7d = t42;
    *(uint8_t*)0x7fff001fee7c = t43;
    *(uint8_t*)0x7fff001fee7b = t44;
    *(uint8_t*)0x7fff001fee7a = t45;
    *(uint8_t*)0x7fff001fee79 = t46;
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
    *(uint8_t*)0x7fff001fee27 = t47;
    *(uint8_t*)0x7fff001fee26 = t48;
    *(uint8_t*)0x7fff001fee25 = t49;
    *(uint8_t*)0x7fff001fee24 = t50;
    *(uint8_t*)0x7fff001fee23 = t51;
    *(uint8_t*)0x7fff001fee22 = t52;
    *(uint8_t*)0x7fff001fee21 = t53;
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
    *(uint8_t*)0x7fff001feebf = t54;
    *(uint8_t*)0x7fff001feebe = t55;
    *(uint8_t*)0x7fff001feebd = t56;
    *(uint8_t*)0x7fff001feebc = t57;
    *(uint8_t*)0x7fff001feebb = t58;
    *(uint8_t*)0x7fff001feeba = t59;
    *(uint8_t*)0x7fff001feeb9 = t60;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t61;
    *(uint8_t*)0x7fff001feec6 = t62;
    *(uint8_t*)0x7fff001feec5 = t63;
    *(uint8_t*)0x7fff001feec4 = t64;
    *(uint8_t*)0x7fff001feec3 = t65;
    *(uint8_t*)0x7fff001feec2 = t66;
    *(uint8_t*)0x7fff001feec1 = t67;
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
    *(uint8_t*)0x7fff001feee7 = t68;
    *(uint8_t*)0x7fff001feee6 = t69;
    *(uint8_t*)0x7fff001feee5 = t70;
    *(uint8_t*)0x7fff001feee4 = t71;
    *(uint8_t*)0x7fff001feee3 = t72;
    *(uint8_t*)0x7fff001feee2 = t73;
    *(uint8_t*)0x7fff001feee1 = t74;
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
    *(uint8_t*)0x7fff001feeff = t75;
    *(uint8_t*)0x7fff001feefe = t76;
    *(uint8_t*)0x7fff001feefd = t77;
    *(uint8_t*)0x7fff001feefc = t78;
    *(uint8_t*)0x7fff001feefb = t79;
    *(uint8_t*)0x7fff001feefa = t80;
    *(uint8_t*)0x7fff001feef9 = t81;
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
    *(uint8_t*)0x7fff001fef0f = t82;
    *(uint8_t*)0x7fff001fef0e = t83;
    *(uint8_t*)0x7fff001fef0d = t84;
    *(uint8_t*)0x7fff001fef0c = t85;
    *(uint8_t*)0x7fff001fef0b = t86;
    *(uint8_t*)0x7fff001fef0a = t87;
    *(uint8_t*)0x7fff001fef09 = t88;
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
    *(uint8_t*)0x7fff001fef37 = t89;
    *(uint8_t*)0x7fff001fef36 = t90;
    *(uint8_t*)0x7fff001fef35 = t91;
    *(uint8_t*)0x7fff001fef34 = t92;
    *(uint8_t*)0x7fff001fef33 = t93;
    *(uint8_t*)0x7fff001fef32 = t94;
    *(uint8_t*)0x7fff001fef31 = t95;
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
    *(uint8_t*)0x7fff001fef67 = t96;
    *(uint8_t*)0x7fff001fef66 = t97;
    *(uint8_t*)0x7fff001fef65 = t98;
    *(uint8_t*)0x7fff001fef64 = t99;
    *(uint8_t*)0x7fff001fef63 = t100;
    *(uint8_t*)0x7fff001fef62 = t101;
    *(uint8_t*)0x7fff001fef61 = t102;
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
    *(uint8_t*)0x7fff001fef7f = t103;
    *(uint8_t*)0x7fff001fef7e = t104;
    *(uint8_t*)0x7fff001fef7d = t105;
    *(uint8_t*)0x7fff001fef7c = t106;
    *(uint8_t*)0x7fff001fef7b = t107;
    *(uint8_t*)0x7fff001fef7a = t108;
    *(uint8_t*)0x7fff001fef79 = t109;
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
    *(uint8_t*)0x7fff001fefbf = t110;
    *(uint8_t*)0x7fff001fefbe = t111;
    *(uint8_t*)0x7fff001fefbd = t112;
    *(uint8_t*)0x7fff001fefbc = t113;
    *(uint8_t*)0x7fff001fefbb = t114;
    *(uint8_t*)0x7fff001fefba = t115;
    *(uint8_t*)0x7fff001fefb9 = t116;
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

    // 0x1803f937a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815a6e35: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815a6e46: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806ff34a: push rbp
    *(uint8_t*)0x7fff001fee37 = t110;
    *(uint8_t*)0x7fff001fee36 = t111;
    *(uint8_t*)0x7fff001fee35 = t112;
    *(uint8_t*)0x7fff001fee34 = t113;
    *(uint8_t*)0x7fff001fee33 = t114;
    *(uint8_t*)0x7fff001fee32 = t115;
    *(uint8_t*)0x7fff001fee31 = t116;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806ff359: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xa5;
    *(uint8_t*)0x7fff001fedbe = 0xb;
    *(uint8_t*)0x7fff001fedbd = 0x57;
    *(uint8_t*)0x7fff001fedbc = 0xd8;
    *(uint8_t*)0x7fff001fedbb = 0xc6;
    *(uint8_t*)0x7fff001fedba = 0x75;
    *(uint8_t*)0x7fff001fedb9 = 0x25;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1806ff362: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t117;
    *(uint8_t*)0x7fff001fed56 = t118;
    *(uint8_t*)0x7fff001fed55 = t119;
    *(uint8_t*)0x7fff001fed54 = t120;
    *(uint8_t*)0x7fff001fed53 = t121;
    *(uint8_t*)0x7fff001fed52 = t122;
    *(uint8_t*)0x7fff001fed51 = t123;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x1806ff36e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t124;
    *(uint8_t*)0x7fff001fed66 = t125;
    *(uint8_t*)0x7fff001fed65 = t126;
    *(uint8_t*)0x7fff001fed64 = t127;
    *(uint8_t*)0x7fff001fed63 = t128;
    *(uint8_t*)0x7fff001fed62 = t129;
    *(uint8_t*)0x7fff001fed61 = t130;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x1806ff37a: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x1806ff3a2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfdba973029274a6c;

    // 0x1806ff3d7: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xc69bb84190544678;

    // 0x1806ff40f: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x418f5a30dce9f2a8;

    // 0x1806ff416: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2980;

    // 0x1806ff43f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t131;
    *(uint8_t*)0x7fff001fed7e = t132;
    *(uint8_t*)0x7fff001fed7d = t133;
    *(uint8_t*)0x7fff001fed7c = t134;
    *(uint8_t*)0x7fff001fed7b = t135;
    *(uint8_t*)0x7fff001fed7a = t136;
    *(uint8_t*)0x7fff001fed79 = t137;
    *(uint64_t*)0x7fff001fed78 = v3028;

    // 0x1806ff454: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t138;
    *(uint8_t*)0x7fff001fed76 = t139;
    *(uint8_t*)0x7fff001fed75 = t140;
    *(uint8_t*)0x7fff001fed74 = t141;
    *(uint8_t*)0x7fff001fed73 = t142;
    *(uint8_t*)0x7fff001fed72 = t143;
    *(uint8_t*)0x7fff001fed71 = t144;
    *(uint64_t*)0x7fff001fed70 = v3057;

    // 0x1806ff46a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t145;
    *(uint8_t*)0x7fff001fedd6 = t146;
    *(uint8_t*)0x7fff001fedd5 = t147;
    *(uint8_t*)0x7fff001fedd4 = t148;
    *(uint8_t*)0x7fff001fedd3 = t149;
    *(uint8_t*)0x7fff001fedd2 = t150;
    *(uint8_t*)0x7fff001fedd1 = t151;
    *(uint64_t*)0x7fff001fedd0 = v3082;

    // 0x1806ff476: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t152;
    *(uint8_t*)0x7fff001fee1e = t153;
    *(uint8_t*)0x7fff001fee1d = t154;
    *(uint8_t*)0x7fff001fee1c = t155;
    *(uint8_t*)0x7fff001fee1b = t156;
    *(uint8_t*)0x7fff001fee1a = t157;
    *(uint8_t*)0x7fff001fee19 = t158;
    *(uint64_t*)0x7fff001fee18 = v3095;

    // 0x1806ff482: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3108;

    // 0x1806ff48e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t159;
    *(uint8_t*)0x7fff001fed6e = t160;
    *(uint8_t*)0x7fff001fed6d = t161;
    *(uint8_t*)0x7fff001fed6c = t162;
    *(uint8_t*)0x7fff001fed6b = t163;
    *(uint8_t*)0x7fff001fed6a = t164;
    *(uint8_t*)0x7fff001fed69 = t165;
    *(uint64_t*)0x7fff001fed68 = v3121;

    // 0x1806ff49d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t166;
    *(uint8_t*)0x7fff001fedc6 = t167;
    *(uint8_t*)0x7fff001fedc5 = t168;
    *(uint8_t*)0x7fff001fedc4 = t169;
    *(uint8_t*)0x7fff001fedc3 = t170;
    *(uint8_t*)0x7fff001fedc2 = t171;
    *(uint8_t*)0x7fff001fedc1 = t172;
    *(uint64_t*)0x7fff001fedc0 = v3134;

    // 0x1806ff4a9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v3147;

    // 0x1806ff4b5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t173;
    *(uint8_t*)0x7fff001fed86 = t174;
    *(uint8_t*)0x7fff001fed85 = t175;
    *(uint8_t*)0x7fff001fed84 = t176;
    *(uint8_t*)0x7fff001fed83 = t177;
    *(uint8_t*)0x7fff001fed82 = t178;
    *(uint8_t*)0x7fff001fed81 = t179;
    *(uint64_t*)0x7fff001fed80 = v3160;

    // 0x1806ff4c4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t180;
    *(uint8_t*)0x7fff001fedde = t181;
    *(uint8_t*)0x7fff001feddd = t182;
    *(uint8_t*)0x7fff001feddc = t183;
    *(uint8_t*)0x7fff001feddb = t184;
    *(uint8_t*)0x7fff001fedda = t185;
    *(uint8_t*)0x7fff001fedd9 = t186;
    *(uint64_t*)0x7fff001fedd8 = v3173;

    // 0x1806ff4da: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x18033106f = 0x0;
    *(uint8_t*)0x18033106e = 0x0;
    *(uint8_t*)0x18033106d = 0x0;
    *(uint8_t*)0x18033106c = 0x0;
    *(uint8_t*)0x18033106b = 0x0;
    *(uint8_t*)0x18033106a = 0x0;
    *(uint8_t*)0x180331069 = 0x0;
    *(uint64_t*)0x180331068 = v3186;

    // 0x1806ff50c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3242;

    // 0x1806ff631: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1e546e2d9c87e262;

    // 0x1806ff641: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3602;

    // 0x1806ff6f3: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3813;

    // 0x1806ff729: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1806ff754: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1956b1e3eeb5b1cb;

    // 0x1806ff855: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xa;
    *(uint8_t*)0x7fff001fedae = 0xb0;
    *(uint8_t*)0x7fff001fedad = 0x9a;
    *(uint8_t*)0x7fff001fedac = 0x3a;
    *(uint8_t*)0x7fff001fedab = 0x6f;
    *(uint8_t*)0x7fff001fedaa = 0xb8;
    *(uint8_t*)0x7fff001feda9 = 0xc8;
    *(uint64_t*)0x7fff001feda8 = v2844;

    // 0x1806ff870: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4271;

    // 0x1806ff8ba: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x82a61f3021f51a65;

    // 0x1806ff8cd: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4378;

    // 0x1806ff900: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xe8;
    *(uint8_t*)0x7fff001fed96 = 0xce;
    *(uint8_t*)0x7fff001fed95 = 0x18;
    *(uint8_t*)0x7fff001fed94 = 0xf0;
    *(uint8_t*)0x7fff001fed93 = 0x27;
    *(uint8_t*)0x7fff001fed92 = 0xeb;
    *(uint8_t*)0x7fff001fed91 = 0xc1;
    *(uint64_t*)0x7fff001fed90 = v4447;

    // 0x1806ff9e7: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4713;

    // 0x1806ffa34: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe7d2749cf270d0f0;

    // 0x1806ffa49: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4825;

    // 0x1806ffa7c: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4882;

    // 0x1806ffabe: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x38;
    *(uint8_t*)0x7fff001fee26 = 0x50;
    *(uint8_t*)0x7fff001fee25 = 0xab;
    *(uint8_t*)0x7fff001fee24 = 0x43;
    *(uint8_t*)0x7fff001fee23 = 0xa1;
    *(uint8_t*)0x7fff001fee22 = 0x7;
    *(uint8_t*)0x7fff001fee21 = 0xb;
    *(uint64_t*)0x7fff001fee20 = v4990;

    // 0x1806ffb13: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t187;
    *(uint8_t*)0x7fff001fee16 = t188;
    *(uint8_t*)0x7fff001fee15 = t189;
    *(uint8_t*)0x7fff001fee14 = t190;
    *(uint8_t*)0x7fff001fee13 = t191;
    *(uint8_t*)0x7fff001fee12 = t192;
    *(uint8_t*)0x7fff001fee11 = t193;
    *(uint64_t*)0x7fff001fee10 = v5070;

    // 0x1806ffb37: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5105;

    // 0x1806ffb56: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5140;

    // 0x1806ffbb0: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5244;

    // 0x1806ffbb8: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t194;
    *(uint8_t*)0x7fff001fee06 = t195;
    *(uint8_t*)0x7fff001fee05 = t196;
    *(uint8_t*)0x7fff001fee04 = t197;
    *(uint8_t*)0x7fff001fee03 = t198;
    *(uint8_t*)0x7fff001fee02 = t199;
    *(uint8_t*)0x7fff001fee01 = t200;
    *(uint64_t*)0x7fff001fee00 = v5259;

    // 0x1806ffbc3: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5286;

    // 0x1806ffc0b: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0x50;
    *(uint8_t*)0x7fff001fee45 = 0xab;
    *(uint8_t*)0x7fff001fee44 = 0x43;
    *(uint8_t*)0x7fff001fee43 = 0xa1;
    *(uint8_t*)0x7fff001fee42 = 0x7;
    *(uint8_t*)0x7fff001fee41 = 0xb;
    *(uint64_t*)0x7fff001fee40 = v5378;

    // 0x1806ffc0f: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t201;
    *(uint8_t*)0x7fff001fee7e = t202;
    *(uint8_t*)0x7fff001fee7d = t203;
    *(uint8_t*)0x7fff001fee7c = t204;
    *(uint8_t*)0x7fff001fee7b = t205;
    *(uint8_t*)0x7fff001fee7a = t206;
    *(uint8_t*)0x7fff001fee79 = t207;
    *(uint64_t*)0x7fff001fee78 = v5368;

    // 0x1806ffc3e: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x51;
    *(uint8_t*)0x7fff001fee1e = 0x29;
    *(uint8_t*)0x7fff001fee1d = 0xe7;
    *(uint8_t*)0x7fff001fee1c = 0x1e;
    *(uint8_t*)0x7fff001fee1b = 0x8d;
    *(uint8_t*)0x7fff001fee1a = 0x50;
    *(uint8_t*)0x7fff001fee19 = 0x86;
    *(uint64_t*)0x7fff001fee18 = v5430;

    // 0x1806ffc88: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t208;
    *(uint8_t*)0x7fff001feebe = t209;
    *(uint8_t*)0x7fff001feebd = t210;
    *(uint8_t*)0x7fff001feebc = t211;
    *(uint8_t*)0x7fff001feebb = t212;
    *(uint8_t*)0x7fff001feeba = t213;
    *(uint8_t*)0x7fff001feeb9 = t214;
    *(uint64_t*)0x7fff001feeb8 = v5559;

    // 0x1806ffcdf: mov qword ptr [r12 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5688;

    // 0x1806ffd1f: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t215;
    *(uint8_t*)0x7fff001feee6 = t216;
    *(uint8_t*)0x7fff001feee5 = t217;
    *(uint8_t*)0x7fff001feee4 = t218;
    *(uint8_t*)0x7fff001feee3 = t219;
    *(uint8_t*)0x7fff001feee2 = t220;
    *(uint8_t*)0x7fff001feee1 = t221;
    *(uint64_t*)0x7fff001feee0 = v5811;

    // 0x1806ffd53: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v5883;

    // 0x1806ffd92: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t222;
    *(uint8_t*)0x7fff001fef36 = t223;
    *(uint8_t*)0x7fff001fef35 = t224;
    *(uint8_t*)0x7fff001fef34 = t225;
    *(uint8_t*)0x7fff001fef33 = t226;
    *(uint8_t*)0x7fff001fef32 = t227;
    *(uint8_t*)0x7fff001fef31 = t228;
    *(uint64_t*)0x7fff001fef30 = v5992;

    // 0x1806ffdaf: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x38;
    *(uint8_t*)0x7fff001fefde = 0xac;
    *(uint8_t*)0x7fff001fefdd = 0x90;
    *(uint8_t*)0x7fff001fefdc = 0xcb;
    *(uint8_t*)0x7fff001fefdb = 0x30;
    *(uint8_t*)0x7fff001fefda = 0x21;
    *(uint8_t*)0x7fff001fefd9 = 0xf8;
    *(uint64_t*)0x7fff001fefd8 = v6021;

    // 0x1803ddd64: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x1803ddd69;

    // 0x1803ddd71: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x1803ddd76;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t229;
    *(uint8_t*)0x7fff001feff6 = t230;
    *(uint8_t*)0x7fff001feff5 = t231;
    *(uint8_t*)0x7fff001feff4 = t232;
    *(uint8_t*)0x7fff001feff3 = t233;
    *(uint8_t*)0x7fff001feff2 = t234;
    *(uint8_t*)0x7fff001feff1 = t235;
    *(uint64_t*)0x7fff001feff0 = v6248;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t236;
    *(uint8_t*)0x7fff001fefee = t237;
    *(uint8_t*)0x7fff001fefed = t238;
    *(uint8_t*)0x7fff001fefec = t239;
    *(uint8_t*)0x7fff001fefeb = t240;
    *(uint8_t*)0x7fff001fefea = t241;
    *(uint8_t*)0x7fff001fefe9 = t242;
    *(uint64_t*)0x7fff001fefe8 = v6206;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t243;
    *(uint8_t*)0x7fff001fefe6 = t244;
    *(uint8_t*)0x7fff001fefe5 = t245;
    *(uint8_t*)0x7fff001fefe4 = t246;
    *(uint8_t*)0x7fff001fefe3 = t247;
    *(uint8_t*)0x7fff001fefe2 = t248;
    *(uint8_t*)0x7fff001fefe1 = t249;
    *(uint64_t*)0x7fff001fefe0 = v6240;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6234;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t250;
```
