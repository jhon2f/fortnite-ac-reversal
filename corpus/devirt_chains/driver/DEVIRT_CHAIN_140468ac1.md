# Devirtualized pseudocode — chain driver_140468ac1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140468ac1` |
| seed | `0x395397a803cfea31` |
| insns_emulated | `3662` |
| expected_insns | `959` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cef94` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 940 |
| raw mem_writes | 6401 |
| stmts after lifting | 2205 |
| constant-only writes before fold | 1414 |
| constant-only writes after fold  | 1414 |
| byte-stores coalesced | 204 |
| stmts killed by DCE | 707 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cef96
```

## CSE common sub-expressions

```
    t1 = (v2848 - v2844)
    t2 = (v3241 - v2846)
    t3 = (v3243 - v3226)
    t4 = (v3259 + v3226)
    t5 = (v3263 + v2795)
    t6 = (v3301 + 0xffffffffffffff60)
    t7 = -(v3263)
    t8 = (v3384 - v3377)
    t9 = (v3394 + v3377)
   t10 = (v3037 - v3469)
   t11 = (v3496 + v3489)
   t12 = (v3504 - v3512)
   t13 = (v3524 + v3516)
   t14 = (v3534 + v3512)
   t15 = (v3538 + v2795)
   t16 = (v3619 + 0xffffffffffffff60)
   t17 = -(v3538)
   t18 = (v3654 - v3656)
   t19 = (v3676 >> 0x25)
   t20 = (v3656 + 0x10)
   t21 = (v3685 & v3437)
   t22 = zext<?>(v3710)
   t23 = (v3711 << 0x25)
   t24 = (v3719 | v3695)
   t25 = (v3733 - v3726)
   t26 = (v2996 + v4087)
   t27 = (v2996 >> 0x25)
   t28 = (v4089 & v3693)
   t29 = zext<?>(v4113)
   t30 = (v4114 << 0x25)
   t31 = (v4122 | v4098)
   t32 = (v4155 - v4129)
   t33 = (v4147 + v4157)
   t34 = (v4173 + v4129)
   t35 = (v5549 ^ v5545)
   t36 = (v5551 * v5545)
   t37 = (v5562 >> 0x3c)
   t38 = (v5571 >> 0x20)
   t39 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
   t40 = (v5580 ^ v5558)
   t41 = (v5597 * v5545)
   t42 = (v5610 ^ v5608)
   t43 = (v5612 * v5608)
   t44 = (v5623 >> 0x3c)
   t45 = (v5632 >> 0x20)
   t46 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
   t47 = (v5641 ^ v5619)
   t48 = (v5648 * v5608)
   t49 = (v5604 ^ v5655)
   t50 = (v5666 ^ v5659)
   t51 = (v5677 ^ v5675)
   t52 = (v5679 * v5675)
   t53 = (v5690 >> 0x3c)
   t54 = (v5699 >> 0x20)
   t55 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
   t56 = (v5708 ^ v5686)
   t57 = (v5715 * v5675)
   t58 = (v5722 ^ v5655)
   t59 = (v5735 ^ v5733)
   t60 = (v5737 * v5733)
   t61 = (v5748 >> 0x3c)
   t62 = (v5757 >> 0x20)
   t63 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
   t64 = (v5773 ^ v5726)
   t65 = (v5775 | v5668)
   t66 = (v5766 ^ v5744)
   t67 = (v5789 * v5733)
   t68 = (v5796 ^ v5655)
   t69 = (v5807 ^ v5800)
   t70 = concat(extract<63:8>(v5668), 0x0)
   t71 = (v5809 | v5782)
   t72 = concat(0x0, ((v5918 == 1) ? 0x1 : 0x0))
   t73 = (v5924 ^ v5922)
   t74 = (v5926 * v5922)
   t75 = (v5937 >> 0x3c)
   t76 = (v5933 >> 0x20)
   t77 = (v5948 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
   t78 = (v5955 ^ v5939)
   t79 = (v5962 * v5922)
   t80 = (v5969 ^ v5655)
   t81 = (v5973 - v5191)
   t82 = (v5980 - v5295)
   t83 = (v6012 + v6004)
   t84 = (v6082 - v6084)
   t85 = (v6100 * v6084)
   t86 = (v6102 - v6096)
   t87 = (v6096 + v6084)
   t88 = -(v6120)
   t89 = (v6136 - v6084)
   t90 = (v6138 + v3052)
   t91 = (v6128 - v6164)
   t92 = (v6154 + v6164)
   t93 = concat(extract<63:8>(v6226), 0x1)
   t94 = concat(extract<63:8>(v6226), 0x0)
   t95 = (v6665 - v6667)
   t96 = (v6691 + v6667)
   t97 = (v7029 - v7022)
   t98 = (v7039 + v7031)
   t99 = (v7758 * v7756)
  t100 = (v7764 >> 0x20)
  t101 = (v7773 >> 0x3c)
  t102 = (v7766 >> (zext<64>(extract<7:0>(v7775)) & 0x3f))
  t103 = (v7782 ^ v7760)
  t104 = (v7789 * v7756)
  t105 = (v7796 ^ v7754)
  t106 = (v7807 * v7800)
  t107 = (v7813 ^ v7754)
  t108 = (v7815 ^ v7809)
  t109 = (v7829 * v7800)
  t110 = (v7835 ^ v7831)
  t111 = (v7844 * v7800)
  t112 = (v7850 - v7846)
  t113 = extract<63:56>(v2048)
  t114 = extract<55:48>(v2048)
  t115 = extract<47:40>(v2048)
  t116 = extract<39:32>(v2048)
  t117 = extract<31:24>(v2048)
  t118 = extract<23:16>(v2048)
  t119 = extract<15:8>(v2048)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2054)
  t128 = extract<55:48>(v2054)
  t129 = extract<47:40>(v2054)
  t130 = extract<39:32>(v2054)
  t131 = extract<31:24>(v2054)
  t132 = extract<23:16>(v2054)
  t133 = extract<15:8>(v2054)
  t134 = extract<63:56>(v2058)
  t135 = extract<55:48>(v2058)
  t136 = extract<47:40>(v2058)
  t137 = extract<39:32>(v2058)
  t138 = extract<31:24>(v2058)
  t139 = extract<23:16>(v2058)
  t140 = extract<15:8>(v2058)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2051)
  t149 = extract<55:48>(v2051)
  t150 = extract<47:40>(v2051)
  t151 = extract<39:32>(v2051)
  t152 = extract<31:24>(v2051)
  t153 = extract<23:16>(v2051)
  t154 = extract<15:8>(v2051)
  t155 = extract<63:56>(v2053)
  t156 = extract<55:48>(v2053)
  t157 = extract<47:40>(v2053)
  t158 = extract<39:32>(v2053)
  t159 = extract<31:24>(v2053)
  t160 = extract<23:16>(v2053)
  t161 = extract<15:8>(v2053)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2057)
  t170 = extract<55:48>(v2057)
  t171 = extract<47:40>(v2057)
  t172 = extract<39:32>(v2057)
  t173 = extract<31:24>(v2057)
  t174 = extract<23:16>(v2057)
  t175 = extract<15:8>(v2057)
  t176 = extract<63:56>(v2403)
  t177 = extract<55:48>(v2403)
  t178 = extract<47:40>(v2403)
  t179 = extract<39:32>(v2403)
  t180 = extract<31:24>(v2403)
  t181 = extract<23:16>(v2403)
  t182 = extract<15:8>(v2403)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v2818)
  t198 = extract<55:48>(v2818)
  t199 = extract<47:40>(v2818)
  t200 = extract<39:32>(v2818)
  t201 = extract<31:24>(v2818)
  t202 = extract<23:16>(v2818)
  t203 = extract<15:8>(v2818)
  t204 = extract<63:56>(v2983)
  t205 = extract<55:48>(v2983)
  t206 = extract<47:40>(v2983)
  t207 = extract<39:32>(v2983)
  t208 = extract<31:24>(v2983)
  t209 = extract<23:16>(v2983)
  t210 = extract<15:8>(v2983)
  t211 = extract<63:56>(v3039)
  t212 = extract<55:48>(v3039)
  t213 = extract<47:40>(v3039)
  t214 = extract<39:32>(v3039)
  t215 = extract<31:24>(v3039)
  t216 = extract<23:16>(v3039)
  t217 = extract<15:8>(v3039)
  t218 = extract<63:56>(v3052)
  t219 = extract<55:48>(v3052)
  t220 = extract<47:40>(v3052)
  t221 = extract<39:32>(v3052)
  t222 = extract<31:24>(v3052)
  t223 = extract<23:16>(v3052)
  t224 = extract<15:8>(v3052)
  t225 = extract<63:56>(v3091)
  t226 = extract<55:48>(v3091)
  t227 = extract<47:40>(v3091)
  t228 = extract<39:32>(v3091)
  t229 = extract<31:24>(v3091)
  t230 = extract<23:16>(v3091)
  t231 = extract<15:8>(v3091)
  t232 = extract<63:56>(v3398)
  t233 = extract<55:48>(v3398)
  t234 = extract<47:40>(v3398)
  t235 = extract<39:32>(v3398)
  t236 = extract<31:24>(v3398)
  t237 = extract<23:16>(v3398)
  t238 = extract<15:8>(v3398)
  t239 = (v3695 - 0x10)
  t240 = (extract<31:0>(v3678) + zext<?>(v3704))
  t241 = (v4098 - v4087)
  t242 = ((extract<31:0>(v4091) + 0x1cc85a1) + zext<?>(v4107))
  t243 = extract<63:56>(v4177)
  t244 = extract<55:48>(v4177)
  t245 = extract<47:40>(v4177)
  t246 = extract<39:32>(v4177)
  t247 = extract<31:24>(v4177)
  t248 = extract<23:16>(v4177)
  t249 = extract<15:8>(v4177)
  t250 = extract<63:56>(v6226)
  t251 = extract<55:48>(v6226)
  t252 = extract<47:40>(v6226)
  t253 = extract<39:32>(v6226)
  t254 = extract<31:24>(v6226)
  t255 = extract<23:16>(v6226)
  t256 = extract<15:8>(v6226)
  t257 = extract<63:56>(v6695)
  t258 = extract<55:48>(v6695)
  t259 = extract<47:40>(v6695)
  t260 = extract<39:32>(v6695)
  t261 = extract<31:24>(v6695)
  t262 = extract<23:16>(v6695)
  t263 = extract<15:8>(v6695)
  t264 = extract<63:56>(v7650)
  t265 = extract<55:48>(v7650)
  t266 = extract<47:40>(v7650)
  t267 = extract<39:32>(v7650)
  t268 = extract<31:24>(v7650)
  t269 = extract<23:16>(v7650)
  t270 = extract<15:8>(v7650)
  t271 = extract<63:56>(v7682)
  t272 = extract<55:48>(v7682)
  t273 = extract<47:40>(v7682)
  t274 = extract<39:32>(v7682)
  t275 = extract<31:24>(v7682)
  t276 = extract<23:16>(v7682)
  t277 = extract<15:8>(v7682)
  t278 = extract<63:56>(v7680)
  t279 = extract<55:48>(v7680)
  t280 = extract<47:40>(v7680)
  t281 = extract<39:32>(v7680)
  t282 = extract<31:24>(v7680)
  t283 = extract<23:16>(v7680)
  t284 = extract<15:8>(v7680)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414bbb52: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141784e8c: mov rbp, rsp
    rbp = v2783;

    // 0x141784e96: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141784ea1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141784eb6: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x141784ec5: mov r9, r13
    r9 = v2846;

    // 0x141784ec8: sub r9, r14
    r9 = t1;

    // 0x141784ecb: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x141784f30: imul r9, rax
    r9 = v2850;

    // 0x141784f45: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141784f4e: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141784f56: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141784f62: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141784f6e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141784f7a: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x141784f82: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141784f91: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141784fbe: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141784feb: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141785002: mov r15, rax
    r15 = v3143;

    // 0x14178502d: add r12, r15
    r12 = v3210;

    // 0x141785030: imul r12, r8
    r12 = v3218;

    // 0x141785038: mov r15, r14
    r15 = v2844;

    // 0x14178503b: sub r15, r13
    r15 = t2;

    // 0x14178503e: sub r15, r12
    r15 = t3;

    // 0x141785041: imul r15, rdi
    r15 = v3251;

    // 0x141785045: add r15, r12
    r15 = t4;

    // 0x14178505e: lea r12, [r15 + rbp]
    r12 = t5;

    // 0x141785062: add r12, -0xa0
    r12 = t6;

    // 0x141785069: neg r15
    r15 = t7;

    // 0x141785074: mov r13, rdx
    r13 = v2981;

    // 0x14178509d: mov rax, rbx
    rax = v3037;

    // 0x1417850a0: sub rax, r13
    rax = t8;

    // 0x1417850a3: imul rax, rdi
    rax = v3386;

    // 0x1417850a7: add rax, r13
    rax = t9;

    // 0x1417850b2: mov rcx, rax
    rcx = v3417;

    // 0x1417850bf: mov rdx, r11
    rdx = v3178;

    // 0x1417850da: add r15, rax
    r15 = v3471;

    // 0x1417850ea: sub rbx, r11
    rbx = t10;

    // 0x1417850ed: add rbx, rax
    rbx = t11;

    // 0x1417850f0: imul r15, r8
    r15 = v3479;

    // 0x1417850f4: sub rbx, r15
    rbx = t12;

    // 0x141785101: add r12, rbx
    r12 = t13;

    // 0x141785104: imul r12, rdi
    r12 = v3526;

    // 0x141785108: add r12, r15
    r12 = t14;

    // 0x141785125: mov r8, r10
    r8 = v2858;

    // 0x14178514c: imul rbx, rdi
    rbx = v3587;

    // 0x141785150: mov r13, rdi
    r13 = v2907;

    // 0x141785156: lea rax, [r12 + rbp]
    rax = t15;

    // 0x14178515a: add rax, -0xa0
    rax = t16;

    // 0x141785160: neg r12
    r12 = t17;

    // 0x141785163: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3288;

    // 0x14178516f: mov rax, r11
    rax = v3469;

    // 0x141785172: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2983;

    // 0x141785176: sub rax, rcx
    rax = t18;

    // 0x141785179: mov r15, qword ptr [rbp - 0x18]
    r15 = v2951;

    // 0x14178517d: imul rax, r15
    rax = v3658;

    // 0x14178518a: mov rax, rcx
    rax = v3656;

    // 0x14178518d: shr rax, 0x25
    rax = t19;

    // 0x141785191: add rcx, 0x10
    rcx = t20;

    // 0x141785195: mov r10, rdx
    r10 = v3437;

    // 0x141785198: and rcx, rdx
    rcx = t21;

    // 0x14178519f: adc eax, 0
    rax = t22;

    // 0x1417851a2: shl rax, 0x25
    rax = t23;

    // 0x1417851a6: or rax, rcx
    rax = t24;

    // 0x1417851a9: mov rcx, r11
    rcx = v3469;

    // 0x1417851ac: sub rcx, rax
    rcx = t25;

    // 0x1417851af: imul rcx, r15
    rcx = v3735;

    // 0x1417851b3: mov rdx, r15
    rdx = v3666;

    // 0x1417851bb: mov rax, rbx
    rax = v3672;

    // 0x1417851c1: mov r15, rbx
    r15 = v3672;

    // 0x1417851cd: lea r12, [rbx + rcx]
    r12 = v3769;

    // 0x1417851e1: or rcx, r12
    rcx = v3773;

    // 0x1417851e4: mov r12, r11
    r12 = v3469;

    // 0x1417851ea: imul r12, rdx
    r12 = v3814;

    // 0x141785209: or r15, rbx
    r15 = v3853;

    // 0x14178520c: mov rax, r11
    rax = v3469;

    // 0x141785212: imul rax, rdx
    rax = v3892;

    // 0x141785216: mov r12, rdx
    r12 = v3747;

    // 0x14178523c: add r15, rax
    r15 = v3966;

    // 0x141785250: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2998;

    // 0x14178525a: imul r15, qword ptr [rbp - 0x10]
    r15 = v3974;

    // 0x141785273: imul rbx, r13
    rbx = v4034;

    // 0x141785296: lea rcx, [rsi + rax]
    rcx = t26;

    // 0x14178529a: shr rsi, 0x25
    rsi = t27;

    // 0x14178529e: and rcx, r10
    rcx = t28;

    // 0x1417852a4: adc esi, 0x1cc85a1
    rsi = t29;

    // 0x1417852aa: shl rsi, 0x25
    rsi = t30;

    // 0x1417852ae: or rsi, rcx
    rsi = t31;

    // 0x1417852cb: mov rax, qword ptr [rbp - 0x80]
    rax = v3011;

    // 0x1417852cf: sub rax, rsi
    rax = t32;

    // 0x1417852d2: add rcx, rax
    rcx = t33;

    // 0x1417852d5: imul rcx, r13
    rcx = v4165;

    // 0x1417852d9: add rcx, rsi
    rcx = t34;

    // 0x1417852eb: mov rax, r13
    rax = v4196;

    // 0x14178530a: or r13, rcx
    r13 = v4220;

    // 0x141785317: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2981;

    // 0x14178531b: mov rdx, rsi
    rdx = v4266;

    // 0x141785325: mov rcx, rdx
    rcx = v4277;

    // 0x14178532c: mov r9, rdx
    r9 = v4277;

    // 0x141785336: mov r14, r11
    r14 = v3469;

    // 0x14178533c: imul r14, r12
    r14 = v4308;

    // 0x141785351: mov rdi, rsi
    rdi = v4266;

    // 0x14178535b: mov rcx, rdi
    rcx = v4342;

    // 0x141785362: mov rdx, rdi
    rdx = v4342;

    // 0x141785380: mov rdi, rsi
    rdi = v4266;

    // 0x14178538a: mov rcx, rdi
    rcx = v4400;

    // 0x141785391: mov r11, rdi
    r11 = v4400;

    // 0x1417853bc: mov rdi, rsi
    rdi = v4266;

    // 0x1417853c6: mov rcx, rdi
    rcx = v4468;

    // 0x1417853cd: mov r9, rdi
    r9 = v4468;

    // 0x1417853fb: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3564;

    // 0x14178542b: mov rcx, rsi
    rcx = v4584;

    // 0x141785432: mov rdi, rsi
    rdi = v4584;

    // 0x141785465: mov r10, qword ptr [rbp - 0x28]
    r10 = v3143;

    // 0x141785469: mov rsi, r10
    rsi = v4659;

    // 0x14178546c: xor rsi, rax
    rsi = v4657;

    // 0x141785473: mov rcx, rsi
    rcx = v4670;

    // 0x14178547a: mov r9, rsi
    r9 = v4670;

    // 0x141785499: mov rdi, r10
    rdi = v4659;

    // 0x14178549c: xor rdi, rax
    rdi = v4714;

    // 0x1417854a3: mov rcx, rdi
    rcx = v4725;

    // 0x1417854aa: mov rsi, rdi
    rsi = v4725;

    // 0x1417854cb: mov r11, rax
    r11 = v4774;

    // 0x1417854df: mov rdi, r10
    rdi = v4659;

    // 0x1417854e2: xor rdi, rax
    rdi = v4794;

    // 0x1417854e9: mov rcx, rdi
    rcx = v4805;

    // 0x1417854f0: mov r8, rdi
    r8 = v4805;

    // 0x141785511: mov rdi, rax
    rdi = v4854;

    // 0x141785525: mov r15, qword ptr [rbp - 0x10]
    r15 = v2926;

    // 0x14178553a: sub r9, rdx
    r9 = v4909;

    // 0x14178553d: imul r9, rcx
    r9 = v4911;

    // 0x141785541: mov rax, r11
    rax = v4781;

    // 0x141785554: mov r8, r10
    r8 = v4659;

    // 0x141785557: xor r8, rdi
    r8 = v4934;

    // 0x14178555e: mov rcx, r8
    rcx = v4945;

    // 0x141785565: mov r11, r8
    r11 = v4945;

    // 0x141785595: mov r8, rax
    r8 = v5026;

    // 0x1417855a2: xor r10, rax
    r10 = v5030;

    // 0x1417855a9: mov rcx, r10
    rcx = v5039;

    // 0x1417855b0: mov rdi, r10
    rdi = v5039;

    // 0x1417855cb: add r9, rdx
    r9 = v4919;

    // 0x1417855ce: mov rax, rdi
    rax = v5079;

    // 0x1417855f6: mov r12, qword ptr [rbp - 0x70]
    r12 = v3024;

    // 0x1417855fa: mov rdi, r12
    rdi = v5147;

    // 0x1417855fd: xor rdi, rax
    rdi = v5145;

    // 0x141785604: mov rcx, rdi
    rcx = v5158;

    // 0x14178560b: mov rdx, rdi
    rdx = v5158;

    // 0x141785619: add rsi, r9
    rsi = v5097;

    // 0x14178562d: mov rdi, r12
    rdi = v5147;

    // 0x141785630: xor rdi, rax
    rdi = v5210;

    // 0x141785637: mov rcx, rdi
    rcx = v5221;

    // 0x14178563e: mov r9, rdi
    r9 = v5221;

    // 0x141785651: mov r8, qword ptr [rbp - 0x60]
    r8 = v3609;

    // 0x14178566c: imul rax, rcx
    rax = v5274;

    // 0x14178568e: mov rdi, r12
    rdi = v5147;

    // 0x141785691: xor rdi, rdx
    rdi = v5320;

    // 0x141785698: mov rcx, rdi
    rcx = v5331;

    // 0x14178569f: mov r10, rdi
    r10 = v5331;

    // 0x1417856ce: mov rdi, r12
    rdi = v5147;

    // 0x1417856d1: mov r11, r12
    r11 = v5147;

    // 0x1417856d4: xor rdi, rdx
    rdi = v5392;

    // 0x1417856db: mov rcx, rdi
    rcx = v5405;

    // 0x1417856e2: mov r10, rdi
    r10 = v5405;

    // 0x141785711: xor r11, rdi
    r11 = v5464;

    // 0x141785718: mov rcx, r11
    rcx = v5473;

    // 0x14178571f: mov r10, r11
    r10 = v5473;

    // 0x141785726: shr r10, cl
    r10 = v5488;

    // 0x14178574a: mov r13, qword ptr [rbp - 0x20]
    r13 = v2983;

    // 0x14178574e: mov rbx, r13
    rbx = v5547;

    // 0x141785751: xor rbx, r9
    rbx = t35;

    // 0x141785754: imul rbx, r9
    rbx = t36;

    // 0x141785758: mov rcx, rbx
    rcx = v5558;

    // 0x14178575b: shr rcx, 0x3c
    rcx = t37;

    // 0x14178575f: mov r11, rbx
    r11 = v5558;

    // 0x141785762: shr r11, 0x20
    r11 = t38;

    // 0x141785766: shr r11, cl
    r11 = t39;

    // 0x141785776: xor r11, rbx
    r11 = t40;

    // 0x141785779: imul r11, r9
    r11 = t41;

    // 0x141785787: mov r10, r13
    r10 = v5547;

    // 0x14178578a: xor r10, r9
    r10 = t42;

    // 0x14178578d: imul r10, r9
    r10 = t43;

    // 0x141785791: mov rcx, r10
    rcx = v5619;

    // 0x141785794: shr rcx, 0x3c
    rcx = t44;

    // 0x141785798: mov rbx, r10
    rbx = v5619;

    // 0x14178579b: shr rbx, 0x20
    rbx = t45;

    // 0x14178579f: shr rbx, cl
    rbx = t46;

    // 0x1417857a2: xor rbx, r10
    rbx = t47;

    // 0x1417857a5: imul rbx, r9
    rbx = t48;

    // 0x1417857a9: xor r11, rbx
    r11 = t49;

    // 0x1417857b6: xor r9, r11
    r9 = t50;

    // 0x1417857c3: mov r14, r13
    r14 = v5547;

    // 0x1417857c6: xor r14, r11
    r14 = t51;

    // 0x1417857c9: imul r14, r11
    r14 = t52;

    // 0x1417857cd: mov rcx, r14
    rcx = v5686;

    // 0x1417857d0: shr rcx, 0x3c
    rcx = t53;

    // 0x1417857d4: mov r10, r14
    r10 = v5686;

    // 0x1417857d7: shr r10, 0x20
    r10 = t54;

    // 0x1417857db: shr r10, cl
    r10 = t55;

    // 0x1417857de: xor r10, r14
    r10 = t56;

    // 0x1417857e1: imul r10, r11
    r10 = t57;

    // 0x1417857e5: xor r10, rbx
    r10 = t58;

    // 0x1417857f2: mov r14, r13
    r14 = v5547;

    // 0x1417857f5: xor r14, r11
    r14 = t59;

    // 0x1417857f8: imul r14, r11
    r14 = t60;

    // 0x1417857fc: mov rcx, r14
    rcx = v5744;

    // 0x1417857ff: shr rcx, 0x3c
    rcx = t61;

    // 0x141785803: mov r15, r14
    r15 = v5744;

    // 0x141785806: shr r15, 0x20
    r15 = t62;

    // 0x14178580a: shr r15, cl
    r15 = t63;

    // 0x141785817: xor rcx, r10
    rcx = t64;

    // 0x14178581a: or rcx, r9
    rcx = t65;

    // 0x14178581d: xor r15, r14
    r15 = t66;

    // 0x141785820: imul r15, r11
    r15 = t67;

    // 0x141785824: xor r15, rbx
    r15 = t68;

    // 0x141785831: xor r11, r15
    r11 = t69;

    // 0x141785834: mov r9b, byte ptr [rbp - 1]
    r9 = t70;

    // 0x141785838: and r9b, byte ptr [rbp - 0x28]
    r9 = t70;

    // 0x14178583c: and r9b, r12b
    r9 = t70;

    // 0x14178584e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3564;

    // 0x141785855: mov r15, qword ptr [rbp - 0x38]
    r15 = v3288;

    // 0x14178585c: lea r9, [rax + rdi]
    r9 = v5295;

    // 0x141785881: or r11, rcx
    r11 = t71;

    // 0x141785884: sete dl
    rdx = t72;

    // 0x141785891: mov r14, r13
    r14 = v5547;

    // 0x141785894: xor r14, r11
    r14 = t73;

    // 0x141785897: imul r14, r11
    r14 = t74;

    // 0x14178589b: mov rcx, r14
    rcx = v5933;

    // 0x14178589e: mov r13, r14
    r13 = v5933;

    // 0x1417858a1: shr rcx, 0x3c
    rcx = t75;

    // 0x1417858a5: shr r14, 0x20
    r14 = t76;

    // 0x1417858a9: shr r14, cl
    r14 = t77;

    // 0x1417858ac: xor r14, r13
    r14 = t78;

    // 0x1417858af: imul r14, r11
    r14 = t79;

    // 0x1417858b3: xor r14, rbx
    r14 = t80;

    // 0x1417858b6: sub r14, rsi
    r14 = t81;

    // 0x1417858b9: sub r14, rax
    r14 = t82;

    // 0x1417858bc: sub r14, rdi
    r14 = v5988;

    // 0x1417858bf: sub r14, r10
    r14 = v5996;

    // 0x1417858cc: add rax, r14
    rax = t83;

    // 0x1417858d6: add r9, r10
    r9 = v6022;

    // 0x1417858e9: mov r10, r15
    r10 = v5860;

    // 0x1417858f0: add rcx, rax
    rcx = v6040;

    // 0x1417858f3: mov r14, rcx
    r14 = v6061;

    // 0x141785907: mov r9, qword ptr [rbp - 0x48]
    r9 = v2818;

    // 0x14178590b: sub rcx, r9
    rcx = t84;

    // 0x14178590e: mov r15, qword ptr [rbp - 0x68]
    r15 = v4891;

    // 0x141785912: imul rcx, r15
    rcx = v6086;

    // 0x141785920: imul rax, r9
    rax = t85;

    // 0x141785924: sub rax, rcx
    rax = t86;

    // 0x14178592c: lea rsi, [rcx + r9]
    rsi = t87;

    // 0x141785930: add rcx, rax
    rcx = v6096;

    // 0x141785933: neg rcx
    rcx = t88;

    // 0x141785936: mov rdi, rcx
    rdi = v6128;

    // 0x141785939: sub rdi, r9
    rdi = t89;

    // 0x14178593c: add rdi, qword ptr [rbp - 0xe8]
    rdi = t90;

    // 0x141785943: add rax, rsi
    rax = v6118;

    // 0x141785946: mov r11, qword ptr [rbp - 0x58]
    r11 = v5282;

    // 0x14178594a: imul rdi, r11
    rdi = v6146;

    // 0x14178594e: sub rcx, rdi
    rcx = t91;

    // 0x141785951: add rax, rdi
    rax = t92;

    // 0x14178595b: mov rbx, rdx
    rbx = v6048;

    // 0x14178595e: or rbx, r8
    rbx = v5889;

    // 0x141785965: or rbx, qword ptr [rbp - 0x18]
    rbx = v5834;

    // 0x14178596d: add rax, rcx
    rax = v6176;

    // 0x14178597c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3609;

    // 0x141785988: mov r9, qword ptr [rbp - 0x40]
    r9 = v3564;

    // 0x141785991: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5008;

    // 0x1417859b4: mov r13, qword ptr [rbp - 0x50]
    r13 = v2673;

    // 0x1417859c0: setne al
    rax = t93;

    // 0x1417859c3: or al, dl
    rax = t93;

    // 0x1417859c5: and al, cl
    rax = t94;

    // 0x1417859da: imul rcx, rax
    rcx = v6380;

    // 0x1417859e8: mul rdx
    rax = v6386;

    // 0x1417859eb: add rdx, rcx
    rdx = v6382;

    // 0x141785a08: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2968;

    // 0x141785a13: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2831;

    // 0x141785a25: add rdx, rdi
    rdx = v6429;

    // 0x141785a28: add rdx, rsi
    rdx = v6423;

    // 0x141785a2f: mov rcx, r13
    rcx = v6329;

    // 0x141785a39: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4196;

    // 0x141785a4a: or rax, rdx
    rax = v6504;

    // 0x141785a5f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3024;

    // 0x141785a63: sub rdx, rsi
    rdx = v6517;

    // 0x141785a66: imul rdx, r15
    rdx = v6523;

    // 0x141785a71: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5127;

    // 0x141785a79: add r14, rdx
    r14 = v6531;

    // 0x141785a7c: lea rax, [r14 + rsi]
    rax = v6553;

    // 0x141785a83: mov rdx, r14
    rdx = v6563;

    // 0x141785a86: sub rdx, rsi
    rdx = v6571;

    // 0x141785a9d: imul rsi, r11
    rsi = v6591;

    // 0x141785aa8: or rbx, r11
    rbx = v6162;

    // 0x141785aab: or r8, rbx
    r8 = v6615;

    // 0x141785ab8: imul rdx, r8
    rdx = v6629;

    // 0x141785ac9: imul r11, qword ptr [rbp - 0x78]
    r11 = v2998;

    // 0x141785ad1: add r14, rax
    r14 = v6649;

    // 0x141785ad4: mov rax, qword ptr [rbp - 0x110]
    rax = v3039;

    // 0x141785adb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3130;

    // 0x141785ae2: sub rax, rdx
    rax = t95;

    // 0x141785ae8: or rbx, rdi
    rbx = v6677;

    // 0x141785aeb: imul rbx, rax
    rbx = v6669;

    // 0x141785aef: add rbx, rdx
    rbx = t96;

    // 0x141785b01: mov rsi, rax
    rsi = v6703;

    // 0x141785b15: mov r8, rax
    r8 = v6715;

    // 0x141785b18: add rdx, rsi
    rdx = v6709;

    // 0x141785b29: add rdi, rdx
    rdi = v6722;

    // 0x141785b35: mov rax, qword ptr [rbp - 0x118]
    rax = v3078;

    // 0x141785b3c: sub r8, rax
    r8 = v6720;

    // 0x141785b3f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3065;

    // 0x141785b46: sbb rdi, rsi
    rdi = v6738;

    // 0x141785b49: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6433;

    // 0x141785b59: mov r10, r8
    r10 = v6792;

    // 0x141785b5c: add r10, rax
    r10 = v6755;

    // 0x141785b5f: mov r9, rdi
    r9 = v6788;

    // 0x141785b6f: mov rcx, rax
    rcx = v6755;

    // 0x141785b79: add rdx, r12
    rdx = v6825;

    // 0x141785b80: add rsi, rdx
    rsi = v6829;

    // 0x141785b86: mov rdx, r8
    rdx = v6792;

    // 0x141785b91: sbb rcx, rdi
    rcx = v6866;

    // 0x141785b94: sub rax, r8
    rax = v6820;

    // 0x141785b97: sbb rsi, rdi
    rsi = v6841;

    // 0x141785b9a: mov rdi, rsi
    rdi = v6884;

    // 0x141785b9d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5127;

    // 0x141785ba9: add r10, rax
    r10 = v6900;

    // 0x141785baf: mov r8, qword ptr [rbp - 0x50]
    r8 = v2673;

    // 0x141785bba: sub rdx, rax
    rdx = v6858;

    // 0x141785bbd: sbb rcx, rdi
    rcx = v6868;

    // 0x141785bc7: mov rax, rdx
    rax = v6933;

    // 0x141785bca: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6293;

    // 0x141785bd1: mov r14, rax
    r14 = v6964;

    // 0x141785bdf: or rcx, rdx
    rcx = v6965;

    // 0x141785be2: add r14, r10
    r14 = v6904;

    // 0x141785bfd: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3091;

    // 0x141785c04: sub rdx, rax
    rdx = t97;

    // 0x141785c11: add rcx, rdx
    rcx = t98;

    // 0x141785c14: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2877;

    // 0x141785c1b: or rdx, r13
    rdx = v6748;

    // 0x141785c1e: mov r13, qword ptr [rbp - 0x18]
    r13 = v5834;

    // 0x141785c22: or rdx, r13
    rdx = v7058;

    // 0x141785c25: or rdx, qword ptr [rbp - 0x48]
    rdx = v6197;

    // 0x141785c3a: add r8, rdx
    r8 = v7080;

    // 0x141785c42: mov rsi, rax
    rsi = v7096;

    // 0x141785c52: mov rdi, rax
    rdi = v7102;

    // 0x141785c63: add rdx, rsi
    rdx = v7111;

    // 0x141785c74: add r11, rdx
    r11 = v7115;

    // 0x141785c77: mov rax, qword ptr [rbp - 0x138]
    rax = v3117;

    // 0x141785c7e: sub rdi, rax
    rdi = v7107;

    // 0x141785c81: mov r15, qword ptr [rbp - 0x140]
    r15 = v3104;

    // 0x141785c88: sbb r11, r15
    r11 = v7131;

    // 0x141785c8b: mov r10, qword ptr [rbp - 0x68]
    r10 = v4891;

    // 0x141785c97: mov rsi, rdi
    rsi = v7165;

    // 0x141785c9a: add rsi, rax
    rsi = v7139;

    // 0x141785c9d: mov r9, r11
    r9 = v7161;

    // 0x141785cb4: add rdx, rcx
    rdx = v7189;

    // 0x141785cbb: add r15, rdx
    r15 = v7200;

    // 0x141785cbe: mov rcx, rdi
    rcx = v7165;

    // 0x141785cc4: sbb r12, r11
    r12 = v6849;

    // 0x141785cc7: sub rax, rdi
    rax = v7195;

    // 0x141785cca: sbb r15, r11
    r15 = v7212;

    // 0x141785ccd: mov r11, qword ptr [rbp - 0x10]
    r11 = v5127;

    // 0x141785cd9: add rsi, rax
    rsi = v7260;

    // 0x141785cdf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x141785cea: sub rcx, rax
    rcx = v7222;

    // 0x141785ced: sbb r12, r15
    r12 = v7230;

    // 0x141785cf7: mov rax, qword ptr [rbp - 0x20]
    rax = v6293;

    // 0x141785d03: add rcx, rsi
    rcx = v7264;

    // 0x141785d17: mov r12, rdx
    r12 = v7280;

    // 0x141785d39: sub rcx, rax
    rcx = v7384;

    // 0x141785d3c: add rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x141785d50: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5889;

    // 0x141785d5b: add rdx, rcx
    rdx = v7404;

    // 0x141785d66: or r11, r10
    r11 = v7159;

    // 0x141785d73: imul rax, r11
    rax = v7444;

    // 0x141785d88: imul rdi, r11
    rdi = v7452;

    // 0x141785d99: imul rcx, qword ptr [rbp - 0x58]
    rcx = v7466;

    // 0x141785db2: sub rdi, rdx
    rdi = v7478;

    // 0x141785dc6: sub rdi, rsi
    rdi = v7500;

    // 0x141785dc9: mov r8, rdi
    r8 = v7522;

    // 0x141785de8: add rax, rdx
    rax = v7554;

    // 0x141785deb: add rax, rsi
    rax = v7562;

    // 0x141785dee: add rax, rdi
    rax = v7570;

    // 0x141785e0c: pop rbp
    rbp = v2057;

    // 0x140415808: mov rsp, r12
    rsp = v7368;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6226;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6657;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6695;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7088;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7686;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7630;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7630;

    // 0x1401b0898: imul rdx, rax
    rdx = t99;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7760;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t100;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7760;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t101;

    // 0x1401b08aa: shr rbx, cl
    rbx = t102;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t103;

    // 0x1401b08b0: imul rbx, rax
    rbx = t104;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t105;

    // 0x1401b08c1: imul rax, rbx
    rax = t106;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t107;

    // 0x1401b08d2: xor rcx, rax
    rcx = t108;

    // 0x1401b08df: imul rax, rbx
    rax = t109;

    // 0x1401b08ed: xor r8, rax
    r8 = t110;

    // 0x1401b08fa: imul rax, rbx
    rax = t111;

    // 0x1401b0905: sub r9, rax
    r9 = t112;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t120;
    *(uint8_t*)0x7fff001fee76 = t121;
    *(uint8_t*)0x7fff001fee75 = t122;
    *(uint8_t*)0x7fff001fee74 = t123;
    *(uint8_t*)0x7fff001fee73 = t124;
    *(uint8_t*)0x7fff001fee72 = t125;
    *(uint8_t*)0x7fff001fee71 = t126;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t127;
    *(uint8_t*)0x7fff001fee96 = t128;
    *(uint8_t*)0x7fff001fee95 = t129;
    *(uint8_t*)0x7fff001fee94 = t130;
    *(uint8_t*)0x7fff001fee93 = t131;
    *(uint8_t*)0x7fff001fee92 = t132;
    *(uint8_t*)0x7fff001fee91 = t133;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t134;
    *(uint8_t*)0x7fff001feece = t135;
    *(uint8_t*)0x7fff001feecd = t136;
    *(uint8_t*)0x7fff001feecc = t137;
    *(uint8_t*)0x7fff001feecb = t138;
    *(uint8_t*)0x7fff001feeca = t139;
    *(uint8_t*)0x7fff001feec9 = t140;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t148;
    *(uint8_t*)0x7fff001fef2e = t149;
    *(uint8_t*)0x7fff001fef2d = t150;
    *(uint8_t*)0x7fff001fef2c = t151;
    *(uint8_t*)0x7fff001fef2b = t152;
    *(uint8_t*)0x7fff001fef2a = t153;
    *(uint8_t*)0x7fff001fef29 = t154;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t155;
    *(uint8_t*)0x7fff001fef3e = t156;
    *(uint8_t*)0x7fff001fef3d = t157;
    *(uint8_t*)0x7fff001fef3c = t158;
    *(uint8_t*)0x7fff001fef3b = t159;
    *(uint8_t*)0x7fff001fef3a = t160;
    *(uint8_t*)0x7fff001fef39 = t161;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t162;
    *(uint8_t*)0x7fff001fef46 = t163;
    *(uint8_t*)0x7fff001fef45 = t164;
    *(uint8_t*)0x7fff001fef44 = t165;
    *(uint8_t*)0x7fff001fef43 = t166;
    *(uint8_t*)0x7fff001fef42 = t167;
    *(uint8_t*)0x7fff001fef41 = t168;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t169;
    *(uint8_t*)0x7fff001fef66 = t170;
    *(uint8_t*)0x7fff001fef65 = t171;
    *(uint8_t*)0x7fff001fef64 = t172;
    *(uint8_t*)0x7fff001fef63 = t173;
    *(uint8_t*)0x7fff001fef62 = t174;
    *(uint8_t*)0x7fff001fef61 = t175;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t176;
    *(uint8_t*)0x7fff001fef96 = t177;
    *(uint8_t*)0x7fff001fef95 = t178;
    *(uint8_t*)0x7fff001fef94 = t179;
    *(uint8_t*)0x7fff001fef93 = t180;
    *(uint8_t*)0x7fff001fef92 = t181;
    *(uint8_t*)0x7fff001fef91 = t182;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t183;
    *(uint8_t*)0x7fff001fef9e = t184;
    *(uint8_t*)0x7fff001fef9d = t185;
    *(uint8_t*)0x7fff001fef9c = t186;
    *(uint8_t*)0x7fff001fef9b = t187;
    *(uint8_t*)0x7fff001fef9a = t188;
    *(uint8_t*)0x7fff001fef99 = t189;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t190;
    *(uint8_t*)0x7fff001fefb6 = t191;
    *(uint8_t*)0x7fff001fefb5 = t192;
    *(uint8_t*)0x7fff001fefb4 = t193;
    *(uint8_t*)0x7fff001fefb3 = t194;
    *(uint8_t*)0x7fff001fefb2 = t195;
    *(uint8_t*)0x7fff001fefb1 = t196;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140468ad8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414bbb63: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414bbb71: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1414bbb86: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141784e8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t169;
    *(uint8_t*)0x7fff001fee36 = t170;
    *(uint8_t*)0x7fff001fee35 = t171;
    *(uint8_t*)0x7fff001fee34 = t172;
    *(uint8_t*)0x7fff001fee33 = t173;
    *(uint8_t*)0x7fff001fee32 = t174;
    *(uint8_t*)0x7fff001fee31 = t175;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141784e9a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x9;
    *(uint8_t*)0x7fff001fedae = 0xc3;
    *(uint8_t*)0x7fff001fedad = 0x8e;
    *(uint8_t*)0x7fff001fedac = 0x8e;
    *(uint8_t*)0x7fff001fedab = 0xc;
    *(uint8_t*)0x7fff001fedaa = 0x72;
    *(uint8_t*)0x7fff001feda9 = 0x40;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x141784ea6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t197;
    *(uint8_t*)0x7fff001fedee = t198;
    *(uint8_t*)0x7fff001feded = t199;
    *(uint8_t*)0x7fff001fedec = t200;
    *(uint8_t*)0x7fff001fedeb = t201;
    *(uint8_t*)0x7fff001fedea = t202;
    *(uint8_t*)0x7fff001fede9 = t203;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141784eaf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2831;

    // 0x141784edf: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1c7c5deb325851f3;

    // 0x141784ee5: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2877;

    // 0x141784ef8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1c7c5deb325851f4;

    // 0x141784f0c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x2daabb702c1d40da;

    // 0x141784f1d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x2daabb702c1d40d9;

    // 0x141784f23: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141784f2c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2951;

    // 0x141784f39: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2968;

    // 0x141784f4a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t204;
    *(uint8_t*)0x7fff001fee16 = t205;
    *(uint8_t*)0x7fff001fee15 = t206;
    *(uint8_t*)0x7fff001fee14 = t207;
    *(uint8_t*)0x7fff001fee13 = t208;
    *(uint8_t*)0x7fff001fee12 = t209;
    *(uint8_t*)0x7fff001fee11 = t210;
    *(uint64_t*)0x7fff001fee10 = v2983;

    // 0x141784f5e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2998;

    // 0x141784f6a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3011;

    // 0x141784f76: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3024;

    // 0x141784f8a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t211;
    *(uint8_t*)0x7fff001fed26 = t212;
    *(uint8_t*)0x7fff001fed25 = t213;
    *(uint8_t*)0x7fff001fed24 = t214;
    *(uint8_t*)0x7fff001fed23 = t215;
    *(uint8_t*)0x7fff001fed22 = t216;
    *(uint8_t*)0x7fff001fed21 = t217;
    *(uint64_t*)0x7fff001fed20 = v3039;

    // 0x141784f99: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t218;
    *(uint8_t*)0x7fff001fed4e = t219;
    *(uint8_t*)0x7fff001fed4d = t220;
    *(uint8_t*)0x7fff001fed4c = t221;
    *(uint8_t*)0x7fff001fed4b = t222;
    *(uint8_t*)0x7fff001fed4a = t223;
    *(uint8_t*)0x7fff001fed49 = t224;
    *(uint64_t*)0x7fff001fed48 = v3052;

    // 0x141784fa8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3065;

    // 0x141784fb7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3078;

    // 0x141784fc6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t225;
    *(uint8_t*)0x7fff001fed0e = t226;
    *(uint8_t*)0x7fff001fed0d = t227;
    *(uint8_t*)0x7fff001fed0c = t228;
    *(uint8_t*)0x7fff001fed0b = t229;
    *(uint8_t*)0x7fff001fed0a = t230;
    *(uint8_t*)0x7fff001fed09 = t231;
    *(uint64_t*)0x7fff001fed08 = v3091;

    // 0x141784fd5: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3104;

    // 0x141784fe4: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3117;

    // 0x141784ff3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xce;
    *(uint8_t*)0x7fff001fed2e = 0x69;
    *(uint8_t*)0x7fff001fed2d = 0x14;
    *(uint8_t*)0x7fff001fed2c = 0x86;
    *(uint8_t*)0x7fff001fed2b = 0x83;
    *(uint8_t*)0x7fff001fed2a = 0xbf;
    *(uint8_t*)0x7fff001fed29 = 0xa6;
    *(uint64_t*)0x7fff001fed28 = v3130;

    // 0x141784ffe: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3143;

    // 0x141785009: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14178501e: cmp r12, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x141785034: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x141785054: cmp r10, r12
    *(bytes<0>*)<sym> = 0xd0cea62e6fc799f8;

    // 0x14178505a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3288;

    // 0x141785070: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v2981;

    // 0x14178508c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x400;

    // 0x1417850aa: mov qword ptr [r15 + r12], rax
    *(uint8_t*)0x7 = t232;
    *(uint8_t*)0x6 = t233;
    *(uint8_t*)0x5 = t234;
    *(uint8_t*)0x4 = t235;
    *(uint8_t*)0x3 = t236;
    *(uint8_t*)0x2 = t237;
    *(uint8_t*)0x1 = t238;
    *(uint64_t*)0x0 = v3398;

    // 0x1417850c6: cmp r15, rcx
    *(bytes<0>*)<sym> = v3430;

    // 0x141785128: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x12;
    *(uint8_t*)0x7fff001fed46 = 0xab;
    *(uint8_t*)0x7fff001fed45 = 0xb6;
    *(uint8_t*)0x7fff001fed44 = 0x2e;
    *(uint8_t*)0x7fff001fed43 = 0x86;
    *(uint8_t*)0x7fff001fed42 = 0xca;
    *(uint8_t*)0x7fff001fed41 = 0xfa;
    *(uint64_t*)0x7fff001fed40 = v3557;

    // 0x14178516b: mov qword ptr [r12 + rax], rcx
    *(uint8_t*)0xf7 = 0xc;
    *(uint8_t*)0xf6 = 0x5f;
    *(uint8_t*)0xf5 = 0x62;
    *(uint8_t*)0xf4 = 0xa7;
    *(uint8_t*)0xf3 = 0x3a;
    *(uint8_t*)0xf2 = 0xa1;
    *(uint8_t*)0xf1 = 0x21;
    *(uint64_t*)0xf0 = v3611;

    // 0x14178519b: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t239;

    // 0x14178519f: adc eax, 0
    *(bytes<0>*)<sym> = t240;

    // 0x1417851d4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417851fe: cmp rbx, rax
    *(bytes<0>*)<sym> = v3853;

    // 0x141785219: movdqu xmmword ptr [rax + r15], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14178522e: cmp r15, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x141785249: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0xcb;
    *(uint8_t*)0x7fff001fedf6 = 0x80;
    *(uint8_t*)0x7fff001fedf5 = 0x33;
    *(uint8_t*)0x7fff001fedf4 = 0xe7;
    *(uint8_t*)0x7fff001fedf3 = 0x4e;
    *(uint8_t*)0x7fff001fedf2 = 0x49;
    *(uint8_t*)0x7fff001fedf1 = 0xc1;
    *(uint64_t*)0x7fff001fedf0 = v3564;

    // 0x14178526f: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3609;

    // 0x1417852a1: cmp rcx, rax
    *(bytes<0>*)<sym> = t241;

    // 0x1417852a4: adc esi, 0x1cc85a1
    *(bytes<0>*)<sym> = t242;

    // 0x1417852dc: mov qword ptr [rbx + r15], rcx
    *(uint8_t*)0x7fff001ff00f = t243;
    *(uint8_t*)0x7fff001ff00e = t244;
    *(uint8_t*)0x7fff001ff00d = t245;
    *(uint8_t*)0x7fff001ff00c = t246;
    *(uint8_t*)0x7fff001ff00b = t247;
    *(uint8_t*)0x7fff001ff00a = t248;
    *(uint8_t*)0x7fff001ff009 = t249;
    *(uint64_t*)0x7fff001ff008 = v4177;

    // 0x1417852e4: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4196;

    // 0x1417852ff: cmp rcx, rax
    *(bytes<0>*)<sym> = v4220;

    // 0x14178540d: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x3e3a8a37;

    // 0x141785452: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb810fadb2dad2551;

    // 0x1417854ce: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x7e;
    *(uint8_t*)0x7fff001fed6e = 0x66;
    *(uint8_t*)0x7fff001fed6d = 0x33;
    *(uint8_t*)0x7fff001fed6c = 0xa0;
    *(uint8_t*)0x7fff001fed6b = 0x2;
    *(uint8_t*)0x7fff001fed6a = 0x40;
    *(uint8_t*)0x7fff001fed69 = 0x93;
    *(uint64_t*)0x7fff001fed68 = v4774;

    // 0x141785514: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x2d;
    *(uint8_t*)0x7fff001fed66 = 0x7;
    *(uint8_t*)0x7fff001fed65 = 0xc4;
    *(uint8_t*)0x7fff001fed64 = 0x9;
    *(uint8_t*)0x7fff001fed63 = 0x3d;
    *(uint8_t*)0x7fff001fed62 = 0x83;
    *(uint8_t*)0x7fff001fed61 = 0x43;
    *(uint64_t*)0x7fff001fed60 = v4854;

    // 0x14178552c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4891;

    // 0x14178558b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xc;
    *(uint8_t*)0x7fff001fed76 = 0x94;
    *(uint8_t*)0x7fff001fed75 = 0xa5;
    *(uint8_t*)0x7fff001fed74 = 0x63;
    *(uint8_t*)0x7fff001fed73 = 0xbc;
    *(uint8_t*)0x7fff001fed72 = 0xfd;
    *(uint8_t*)0x7fff001fed71 = 0x27;
    *(uint64_t*)0x7fff001fed70 = v5008;

    // 0x1417855c4: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x1c;
    *(uint8_t*)0x7fff001fed5e = 0x56;
    *(uint8_t*)0x7fff001fed5d = 0x3b;
    *(uint8_t*)0x7fff001fed5c = 0x7c;
    *(uint8_t*)0x7fff001fed5b = 0x14;
    *(uint8_t*)0x7fff001fed5a = 0xe0;
    *(uint8_t*)0x7fff001fed59 = 0xb8;
    *(uint64_t*)0x7fff001fed58 = v5079;

    // 0x1417855e8: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5127;

    // 0x141785668: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5282;

    // 0x14178567d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7c83a05dc65bef50;

    // 0x1417856bd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x35b6c411587c81d9;

    // 0x1417856c0: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141785700: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xefb8deec757a28bf;

    // 0x14178572c: mov dword ptr [r14 + r13], ecx
    *(uint8_t*)0x7fff001fed93 = 0x3e;
    *(uint8_t*)0x7fff001fed92 = 0x3a;
    *(uint8_t*)0x7fff001fed91 = 0x8a;
    *(uint32_t*)0x7fff001fed90 = 0x3e3a8a37;

    // 0x141785846: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5834;

    // 0x141785878: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5889;

    // 0x1417858f6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xc8;
    *(uint8_t*)0x7fff001fed7e = 0xb4;
    *(uint8_t*)0x7fff001fed7d = 0xea;
    *(uint8_t*)0x7fff001fed7c = 0x9;
    *(uint8_t*)0x7fff001fed7b = 0xe1;
    *(uint8_t*)0x7fff001fed7a = 0xbd;
    *(uint8_t*)0x7fff001fed79 = 0xa1;
    *(uint64_t*)0x7fff001fed78 = v6061;

    // 0x141785954: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6048;

    // 0x141785961: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6197;

    // 0x1417859a1: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6293;

    // 0x1417859b8: mov qword ptr [r13], r14
    *(uint8_t*)0x7fff001fee47 = 0xc8;
    *(uint8_t*)0x7fff001fee46 = 0xb4;
    *(uint8_t*)0x7fff001fee45 = 0xea;
    *(uint8_t*)0x7fff001fee44 = 0x9;
    *(uint8_t*)0x7fff001fee43 = 0xe1;
    *(uint8_t*)0x7fff001fee42 = 0xbd;
    *(uint8_t*)0x7fff001fee41 = 0xa1;
    *(uint64_t*)0x7fff001fee40 = v6069;

    // 0x1417859bc: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
    *(uint64_t*)0x7fff001fee48 = v6226;

    // 0x141785a21: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6433;

    // 0x141785a2b: mov qword ptr [r13 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6457;

    // 0x141785b4d: mov qword ptr [rcx + 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6775;

    // 0x141785bb3: mov qword ptr [r8 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6645;

    // 0x141785bc0: mov qword ptr [r8 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0xc;
    *(uint8_t*)0x7fff001fef36 = 0x5f;
    *(uint8_t*)0x7fff001fef35 = 0x62;
    *(uint8_t*)0x7fff001fef34 = 0xa7;
    *(uint8_t*)0x7fff001fef33 = 0x3a;
    *(uint8_t*)0x7fff001fef32 = 0xa1;
    *(uint8_t*)0x7fff001fef31 = 0x21;
    *(uint64_t*)0x7fff001fef30 = v6657;

    // 0x141785bd4: mov qword ptr [r8 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
    *(uint64_t*)0x7fff001fef40 = v6695;

    // 0x141785be8: mov qword ptr [r8 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7001;

    // 0x141785ce3: mov qword ptr [rdx + 0x160], r14
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6993;

    // 0x141785cf0: mov qword ptr [rdx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x10;
    *(uint64_t*)0x7fff001fefb0 = v7088;

    // 0x141785d09: mov qword ptr [rdx + 0x180], r12
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7338;

    // 0x141785d10: mov qword ptr [rdx + 0x178], rcx
    *(uint64_t*)0x7fff001fefb8 = v7330;

    // 0x141785d5e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xf0;
    *(uint8_t*)0x7fff001fefde = 0xb4;
    *(uint8_t*)0x7fff001fefdd = 0x54;
    *(uint8_t*)0x7fff001fefdc = 0x9a;
    *(uint8_t*)0x7fff001fefdb = 0x1a;
    *(uint8_t*)0x7fff001fefda = 0x7e;
    *(uint8_t*)0x7fff001fefd9 = 0xeb;
    *(uint64_t*)0x7fff001fefd8 = v7418;

    // 0x14041580b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x140415810;

    // 0x140415818: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x14041581c;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t264;
    *(uint8_t*)0x7fff001feff6 = t265;
    *(uint8_t*)0x7fff001feff5 = t266;
    *(uint8_t*)0x7fff001feff4 = t267;
    *(uint8_t*)0x7fff001feff3 = t268;
    *(uint8_t*)0x7fff001feff2 = t269;
    *(uint8_t*)0x7fff001feff1 = t270;
    *(uint64_t*)0x7fff001feff0 = v7650;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t271;
    *(uint8_t*)0x7fff001fefee = t272;
    *(uint8_t*)0x7fff001fefed = t273;
    *(uint8_t*)0x7fff001fefec = t274;
    *(uint8_t*)0x7fff001fefeb = t275;
    *(uint8_t*)0x7fff001fefea = t276;
    *(uint8_t*)0x7fff001fefe9 = t277;
    *(uint64_t*)0x7fff001fefe8 = v7682;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t278;
    *(uint8_t*)0x7fff001fefe6 = t279;
    *(uint8_t*)0x7fff001fefe5 = t280;
    *(uint8_t*)0x7fff001fefe4 = t281;
    *(uint8_t*)0x7fff001fefe3 = t282;
    *(uint8_t*)0x7fff001fefe2 = t283;
    *(uint8_t*)0x7fff001fefe1 = t284;
    *(uint64_t*)0x7fff001fefe0 = v7680;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;
```
