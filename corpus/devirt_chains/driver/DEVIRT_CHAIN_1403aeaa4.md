# Devirtualized pseudocode — chain driver_1403aeaa4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aeaa4` |
| seed | `0xb52e76c5f1c7f8e9` |
| insns_emulated | `4000` |
| expected_insns | `663` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1996` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 641 |
| raw mem_writes | 7477 |
| stmts after lifting | 8118 |
| constant-only writes before fold | 7467 |
| constant-only writes after fold  | 7467 |
| byte-stores coalesced | 87 |
| stmts killed by DCE | 6964 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1998
```

## CSE common sub-expressions

```
    t1 = (v3048 - v2922)
    t2 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t3 = (v3496 ^ v3494)
    t4 = (v3498 * v3494)
    t5 = (v3509 >> 0x3c)
    t6 = (v3518 >> 0x20)
    t7 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
    t8 = (v3536 ^ v3534)
    t9 = (v3538 * v3534)
   t10 = (v3549 >> 0x3c)
   t11 = (v3558 >> 0x20)
   t12 = (v3560 >> (zext<64>(extract<7:0>(v3551)) & 0x3f))
   t13 = (v3527 ^ v3505)
   t14 = (v3574 * v3494)
   t15 = (v3567 ^ v3545)
   t16 = (v3585 * v3534)
   t17 = (v3598 ^ v3596)
   t18 = (v3600 * v3596)
   t19 = (v3611 >> 0x3c)
   t20 = (v3620 >> 0x20)
   t21 = (v3622 >> (zext<64>(extract<7:0>(v3613)) & 0x3f))
   t22 = (v3629 ^ v3607)
   t23 = (v3636 * v3596)
   t24 = (v3643 ^ v3592)
   t25 = (v3656 ^ v3654)
   t26 = (v3658 * v3654)
   t27 = (v3669 >> 0x3c)
   t28 = (v3678 >> 0x20)
   t29 = (v3680 >> (zext<64>(extract<7:0>(v3671)) & 0x3f))
   t30 = (v3694 ^ v3647)
   t31 = (v3687 ^ v3665)
   t32 = (v3703 * v3654)
   t33 = (v3710 ^ v3592)
   t34 = (v3721 ^ v3714)
   t35 = (v3581 ^ v3592)
   t36 = (v3748 + v3730)
   t37 = (v3723 | v3696)
   t38 = concat(0x0, ((v3770 == 1) ? 0x1 : 0x0))
   t39 = (v3351 ^ v3774)
   t40 = (v3776 * v3774)
   t41 = (v3787 >> 0x3c)
   t42 = (v3796 >> 0x20)
   t43 = (v3798 >> (zext<64>(extract<7:0>(v3789)) & 0x3f))
   t44 = (v3805 ^ v3783)
   t45 = (v3812 * v3774)
   t46 = (v3819 ^ v3592)
   t47 = concat(0x0, ((v3838 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3844)
   t49 = (v3750 * v3852)
   t50 = (v4184 - v4158)
   t51 = (v4315 - v4307)
   t52 = (v4336 + v4317)
   t53 = (v4641 - v4390)
   t54 = (v4755 - v4390)
   t55 = (v4820 + v4770)
   t56 = (v5002 - v4994)
   t57 = (v5169 - v4390)
   t58 = (v5208 + v5200)
   t59 = (v4994 + v2805)
   t60 = (v5234 + v5226)
   t61 = (v5267 - v5269)
   t62 = (v5292 * v5271)
   t63 = (v5303 - v5269)
   t64 = (v5269 + v5299)
   t65 = (v5305 - v5299)
   t66 = (v5271 - v5299)
   t67 = (v5402 - v5395)
   t68 = (v5412 + v5404)
   t69 = (v5414 * v5462)
   t70 = (v5485 * v5462)
   t71 = (v5507 - v5509)
   t72 = concat(extract<63:8>(v5469), 0x1)
   t73 = (v5688 - v5686)
   t74 = (v5690 * v5462)
   t75 = (v5698 + v5686)
   t76 = (v5721 - v5723)
   t77 = (v5737 - v5723)
   t78 = (v5755 + v5747)
   t79 = (v5723 + v2805)
   t80 = (v5785 + v5777)
   t81 = (v5814 * v5816)
   t82 = (v5818 + v2957)
   t83 = (v5830 * v5816)
   t84 = (v5836 + v5832)
   t85 = (v5867 + v5859)
   t86 = (v5889 + v5881)
   t87 = (v5927 + v5919)
   t88 = (v5929 + v5248)
   t89 = extract<63:56>(v2048)
   t90 = extract<55:48>(v2048)
   t91 = extract<47:40>(v2048)
   t92 = extract<39:32>(v2048)
   t93 = extract<31:24>(v2048)
   t94 = extract<23:16>(v2048)
   t95 = extract<15:8>(v2048)
   t96 = extract<63:56>(v2050)
   t97 = extract<55:48>(v2050)
   t98 = extract<47:40>(v2050)
   t99 = extract<39:32>(v2050)
  t100 = extract<31:24>(v2050)
  t101 = extract<23:16>(v2050)
  t102 = extract<15:8>(v2050)
  t103 = extract<63:56>(v2054)
  t104 = extract<55:48>(v2054)
  t105 = extract<47:40>(v2054)
  t106 = extract<39:32>(v2054)
  t107 = extract<31:24>(v2054)
  t108 = extract<23:16>(v2054)
  t109 = extract<15:8>(v2054)
  t110 = extract<63:56>(v2058)
  t111 = extract<55:48>(v2058)
  t112 = extract<47:40>(v2058)
  t113 = extract<39:32>(v2058)
  t114 = extract<31:24>(v2058)
  t115 = extract<23:16>(v2058)
  t116 = extract<15:8>(v2058)
  t117 = extract<63:56>(v2056)
  t118 = extract<55:48>(v2056)
  t119 = extract<47:40>(v2056)
  t120 = extract<39:32>(v2056)
  t121 = extract<31:24>(v2056)
  t122 = extract<23:16>(v2056)
  t123 = extract<15:8>(v2056)
  t124 = extract<63:56>(v2051)
  t125 = extract<55:48>(v2051)
  t126 = extract<47:40>(v2051)
  t127 = extract<39:32>(v2051)
  t128 = extract<31:24>(v2051)
  t129 = extract<23:16>(v2051)
  t130 = extract<15:8>(v2051)
  t131 = extract<63:56>(v2053)
  t132 = extract<55:48>(v2053)
  t133 = extract<47:40>(v2053)
  t134 = extract<39:32>(v2053)
  t135 = extract<31:24>(v2053)
  t136 = extract<23:16>(v2053)
  t137 = extract<15:8>(v2053)
  t138 = extract<63:56>(v2055)
  t139 = extract<55:48>(v2055)
  t140 = extract<47:40>(v2055)
  t141 = extract<39:32>(v2055)
  t142 = extract<31:24>(v2055)
  t143 = extract<23:16>(v2055)
  t144 = extract<15:8>(v2055)
  t145 = extract<63:56>(v2057)
  t146 = extract<55:48>(v2057)
  t147 = extract<47:40>(v2057)
  t148 = extract<39:32>(v2057)
  t149 = extract<31:24>(v2057)
  t150 = extract<23:16>(v2057)
  t151 = extract<15:8>(v2057)
  t152 = extract<63:56>(v2403)
  t153 = extract<55:48>(v2403)
  t154 = extract<47:40>(v2403)
  t155 = extract<39:32>(v2403)
  t156 = extract<31:24>(v2403)
  t157 = extract<23:16>(v2403)
  t158 = extract<15:8>(v2403)
  t159 = extract<63:56>(v2059)
  t160 = extract<55:48>(v2059)
  t161 = extract<47:40>(v2059)
  t162 = extract<39:32>(v2059)
  t163 = extract<31:24>(v2059)
  t164 = extract<23:16>(v2059)
  t165 = extract<15:8>(v2059)
  t166 = extract<63:56>(v2049)
  t167 = extract<55:48>(v2049)
  t168 = extract<47:40>(v2049)
  t169 = extract<39:32>(v2049)
  t170 = extract<31:24>(v2049)
  t171 = extract<23:16>(v2049)
  t172 = extract<15:8>(v2049)
  t173 = extract<63:56>(v2818)
  t174 = extract<55:48>(v2818)
  t175 = extract<47:40>(v2818)
  t176 = extract<39:32>(v2818)
  t177 = extract<31:24>(v2818)
  t178 = extract<23:16>(v2818)
  t179 = extract<15:8>(v2818)
  t180 = extract<63:56>(v2831)
  t181 = extract<55:48>(v2831)
  t182 = extract<47:40>(v2831)
  t183 = extract<39:32>(v2831)
  t184 = extract<31:24>(v2831)
  t185 = extract<23:16>(v2831)
  t186 = extract<15:8>(v2831)
  t187 = extract<63:56>(v2944)
  t188 = extract<55:48>(v2944)
  t189 = extract<47:40>(v2944)
  t190 = extract<39:32>(v2944)
  t191 = extract<31:24>(v2944)
  t192 = extract<23:16>(v2944)
  t193 = extract<15:8>(v2944)
  t194 = extract<63:56>(v2970)
  t195 = extract<55:48>(v2970)
  t196 = extract<47:40>(v2970)
  t197 = extract<39:32>(v2970)
  t198 = extract<31:24>(v2970)
  t199 = extract<23:16>(v2970)
  t200 = extract<15:8>(v2970)
  t201 = extract<63:56>(v2996)
  t202 = extract<55:48>(v2996)
  t203 = extract<47:40>(v2996)
  t204 = extract<39:32>(v2996)
  t205 = extract<31:24>(v2996)
  t206 = extract<23:16>(v2996)
  t207 = extract<15:8>(v2996)
  t208 = extract<63:56>(v3009)
  t209 = extract<55:48>(v3009)
  t210 = extract<47:40>(v3009)
  t211 = extract<39:32>(v3009)
  t212 = extract<31:24>(v3009)
  t213 = extract<23:16>(v3009)
  t214 = extract<15:8>(v3009)
  t215 = extract<63:56>(v3022)
  t216 = extract<55:48>(v3022)
  t217 = extract<47:40>(v3022)
  t218 = extract<39:32>(v3022)
  t219 = extract<31:24>(v3022)
  t220 = extract<23:16>(v3022)
  t221 = extract<15:8>(v3022)
  t222 = extract<63:56>(v3035)
  t223 = extract<55:48>(v3035)
  t224 = extract<47:40>(v3035)
  t225 = extract<39:32>(v3035)
  t226 = extract<31:24>(v3035)
  t227 = extract<23:16>(v3035)
  t228 = extract<15:8>(v3035)
  t229 = extract<63:56>(v3050)
  t230 = extract<55:48>(v3050)
  t231 = extract<47:40>(v3050)
  t232 = extract<39:32>(v3050)
  t233 = extract<31:24>(v3050)
  t234 = extract<23:16>(v3050)
  t235 = extract<15:8>(v3050)
  t236 = extract<7:0>(v3035)
  t237 = extract<31:0>(v3035)
  t238 = extract<63:56>(v3231)
  t239 = extract<55:48>(v3231)
  t240 = extract<47:40>(v3231)
  t241 = extract<39:32>(v3231)
  t242 = extract<31:24>(v3231)
  t243 = extract<23:16>(v3231)
  t244 = extract<15:8>(v3231)
  t245 = extract<63:56>(v3730)
  t246 = extract<55:48>(v3730)
  t247 = extract<47:40>(v3730)
  t248 = extract<39:32>(v3730)
  t249 = extract<31:24>(v3730)
  t250 = extract<23:16>(v3730)
  t251 = extract<15:8>(v3730)
  t252 = (v3823 - v3830)
  t253 = (extract<31:0>(v3842) & extract<31:0>(v3772))
  t254 = extract<63:56>(v3845)
  t255 = extract<55:48>(v3845)
  t256 = extract<47:40>(v3845)
  t257 = extract<39:32>(v3845)
  t258 = extract<31:24>(v3844)
  t259 = extract<23:16>(v3844)
  t260 = extract<15:8>(v3844)
  t261 = extract<63:56>(v5248)
  t262 = extract<55:48>(v5248)
  t263 = extract<47:40>(v5248)
  t264 = extract<39:32>(v5248)
  t265 = extract<31:24>(v5248)
  t266 = extract<23:16>(v5248)
  t267 = extract<15:8>(v5248)
  t268 = extract<63:56>(v5564)
  t269 = extract<55:48>(v5564)
  t270 = extract<47:40>(v5564)
  t271 = extract<39:32>(v5564)
  t272 = extract<31:24>(v5564)
  t273 = extract<23:16>(v5564)
  t274 = extract<15:8>(v5564)
  t275 = extract<63:56>(v5383)
  t276 = extract<55:48>(v5383)
  t277 = extract<47:40>(v5383)
  t278 = extract<39:32>(v5383)
  t279 = extract<31:24>(v5383)
  t280 = extract<23:16>(v5383)
  t281 = extract<15:8>(v5383)
  t282 = extract<63:56>(v5473)
  t283 = extract<55:48>(v5473)
  t284 = extract<47:40>(v5473)
  t285 = extract<39:32>(v5473)
  t286 = extract<31:24>(v5473)
  t287 = extract<23:16>(v5473)
  t288 = extract<15:8>(v5473)
  t289 = extract<63:56>(v5505)
  t290 = extract<55:48>(v5505)
  t291 = extract<47:40>(v5505)
  t292 = extract<39:32>(v5505)
  t293 = extract<31:24>(v5505)
  t294 = extract<23:16>(v5505)
  t295 = extract<15:8>(v5505)
  t296 = extract<63:56>(v5523)
  t297 = extract<55:48>(v5523)
  t298 = extract<47:40>(v5523)
  t299 = extract<39:32>(v5523)
  t300 = extract<31:24>(v5523)
  t301 = extract<23:16>(v5523)
  t302 = extract<15:8>(v5523)
  t303 = extract<63:56>(v5671)
  t304 = extract<55:48>(v5671)
  t305 = extract<47:40>(v5671)
  t306 = extract<39:32>(v5671)
  t307 = extract<31:24>(v5671)
  t308 = extract<23:16>(v5671)
  t309 = extract<15:8>(v5671)
  t310 = extract<63:56>(v5702)
  t311 = extract<55:48>(v5702)
  t312 = extract<47:40>(v5702)
  t313 = extract<39:32>(v5702)
  t314 = extract<31:24>(v5702)
  t315 = extract<23:16>(v5702)
  t316 = extract<15:8>(v5702)
  t317 = extract<63:56>(v5795)
  t318 = extract<55:48>(v5795)
  t319 = extract<47:40>(v5795)
  t320 = extract<39:32>(v5795)
  t321 = extract<31:24>(v5795)
  t322 = extract<23:16>(v5795)
  t323 = extract<15:8>(v5795)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14011a82c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142618b81: mov rbp, rsp
    rbp = v2783;

    // 0x142618b8b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142618b93: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142618b9f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142618bab: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x142618be3: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x142618bf2: mov rdi, rdx
    rdi = v2890;

    // 0x142618bf8: mov rsi, rdi
    rsi = v2894;

    // 0x142618c17: add r10, r8
    r10 = v2928;

    // 0x142618c1a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142618c23: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142618c32: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142618c41: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142618c4d: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x142618c5c: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142618c6b: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x142618c7a: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x142618c89: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142618c91: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x142618ca0: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x142618cc7: mov r10, rdi
    r10 = v2894;

    // 0x142618cda: mov rcx, rax
    rcx = v2886;

    // 0x142618ce4: add r11, rbx
    r11 = v3120;

    // 0x142618cf4: mov rbx, rdi
    rbx = v2894;

    // 0x142618d0e: add r10, r14
    r10 = v3169;

    // 0x142618d14: mov rbx, rax
    rbx = v2886;

    // 0x142618d3b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2944;

    // 0x142618d43: sub r8, r9
    r8 = t1;

    // 0x142618d46: add r9, rbx
    r9 = v2922;

    // 0x142618d49: sub r8, rbx
    r8 = v3244;

    // 0x142618d50: mov rsi, rax
    rsi = v3227;

    // 0x142618d53: add r9, r8
    r9 = v3252;

    // 0x142618d68: mov r14, rax
    r14 = v3299;

    // 0x142618d80: sub rdx, rbx
    rdx = v3185;

    // 0x142618d83: sub rdx, r8
    rdx = v3318;

    // 0x142618d8a: mov rax, r14
    rax = v3301;

    // 0x142618d91: mov rdx, qword ptr [rdx + r9]
    rdx = t2;

    // 0x142618d9f: mov r14, r15
    r14 = v2844;

    // 0x142618db5: mov rdi, r9
    rdi = v3374;

    // 0x142618dcc: sub r10, rdi
    r10 = v3397;

    // 0x142618ddf: sub r9, rdi
    r9 = v3374;

    // 0x142618de2: add r8, rdi
    r8 = v3423;

    // 0x142618de9: mov r13, rsi
    r13 = v3272;

    // 0x142618dec: sub r9, r11
    r9 = v3431;

    // 0x142618def: add r8, r11
    r8 = v3439;

    // 0x142618df6: add r8, r9
    r8 = v3461;

    // 0x142618e11: mov r9, rdx
    r9 = v3351;

    // 0x142618e14: xor r9, rdi
    r9 = t3;

    // 0x142618e17: imul r9, rdi
    r9 = t4;

    // 0x142618e1b: mov rcx, r9
    rcx = v3505;

    // 0x142618e1e: shr rcx, 0x3c
    rcx = t5;

    // 0x142618e22: mov rax, r9
    rax = v3505;

    // 0x142618e25: shr rax, 0x20
    rax = t6;

    // 0x142618e29: shr rax, cl
    rax = t7;

    // 0x142618e36: mov r11, rdx
    r11 = v3351;

    // 0x142618e39: xor r11, r10
    r11 = t8;

    // 0x142618e3c: imul r11, r10
    r11 = t9;

    // 0x142618e40: mov rcx, r11
    rcx = v3545;

    // 0x142618e43: shr rcx, 0x3c
    rcx = t10;

    // 0x142618e47: mov r8, r11
    r8 = v3545;

    // 0x142618e4a: shr r8, 0x20
    r8 = t11;

    // 0x142618e4e: shr r8, cl
    r8 = t12;

    // 0x142618e51: xor rax, r9
    rax = t13;

    // 0x142618e54: imul rax, rdi
    rax = t14;

    // 0x142618e58: xor r8, r11
    r8 = t15;

    // 0x142618e5b: imul r8, r10
    r8 = t16;

    // 0x142618e69: mov r10, rdx
    r10 = v3351;

    // 0x142618e6c: xor r10, r9
    r10 = t17;

    // 0x142618e6f: imul r10, r9
    r10 = t18;

    // 0x142618e73: mov rcx, r10
    rcx = v3607;

    // 0x142618e76: shr rcx, 0x3c
    rcx = t19;

    // 0x142618e7a: mov rdi, r10
    rdi = v3607;

    // 0x142618e7d: shr rdi, 0x20
    rdi = t20;

    // 0x142618e81: shr rdi, cl
    rdi = t21;

    // 0x142618e84: xor rdi, r10
    rdi = t22;

    // 0x142618e87: imul rdi, r9
    rdi = t23;

    // 0x142618e8b: xor rdi, r8
    rdi = t24;

    // 0x142618e98: mov r10, rdx
    r10 = v3351;

    // 0x142618e9b: xor r10, r9
    r10 = t25;

    // 0x142618e9e: imul r10, r9
    r10 = t26;

    // 0x142618ea2: mov rcx, r10
    rcx = v3665;

    // 0x142618ea5: shr rcx, 0x3c
    rcx = t27;

    // 0x142618ea9: mov r11, r10
    r11 = v3665;

    // 0x142618eac: shr r11, 0x20
    r11 = t28;

    // 0x142618eb0: shr r11, cl
    r11 = t29;

    // 0x142618ebd: xor rcx, rdi
    rcx = t30;

    // 0x142618ec0: xor r11, r10
    r11 = t31;

    // 0x142618ec3: imul r11, r9
    r11 = t32;

    // 0x142618ec7: xor r11, r8
    r11 = t33;

    // 0x142618ed4: xor r9, r11
    r9 = t34;

    // 0x142618ed7: xor rax, r8
    rax = t35;

    // 0x142618eeb: add rdi, rax
    rdi = t36;

    // 0x142618ef0: or r9, rcx
    r9 = t37;

    // 0x142618ef3: sete bl
    rbx = t38;

    // 0x142618f00: xor rdx, r9
    rdx = t39;

    // 0x142618f03: imul rdx, r9
    rdx = t40;

    // 0x142618f07: mov rcx, rdx
    rcx = v3783;

    // 0x142618f0a: shr rcx, 0x3c
    rcx = t41;

    // 0x142618f0e: mov r10, rdx
    r10 = v3783;

    // 0x142618f11: shr r10, 0x20
    r10 = t42;

    // 0x142618f15: shr r10, cl
    r10 = t43;

    // 0x142618f18: xor r10, rdx
    r10 = t44;

    // 0x142618f1b: imul r10, r9
    r10 = t45;

    // 0x142618f1f: xor r10, r8
    r10 = t46;

    // 0x142618f34: sete al
    rax = t47;

    // 0x142618f37: and eax, ebx
    rax = t48;

    // 0x142618f39: mov r15, rax
    r15 = v3845;

    // 0x142618f4a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2983;

    // 0x142618f4e: mov r9, rsi
    r9 = v3867;

    // 0x142618f51: xor r9, r8
    r9 = v3865;

    // 0x142618f58: mov rcx, r9
    rcx = v3878;

    // 0x142618f5f: mov rdx, r9
    rdx = v3878;

    // 0x142618f76: mov r11, rsi
    r11 = v3867;

    // 0x142618f79: xor r11, r10
    r11 = v3914;

    // 0x142618f80: mov rcx, r11
    rcx = v3925;

    // 0x142618f87: mov r9, r11
    r9 = v3925;

    // 0x142618fa9: mov r10, rsi
    r10 = v3867;

    // 0x142618fac: xor r10, r8
    r10 = v3976;

    // 0x142618fb3: mov rcx, r10
    rcx = v3987;

    // 0x142618fba: mov r11, r10
    r11 = v3987;

    // 0x142618fd1: mov rbx, rax
    rbx = v4018;

    // 0x142618fef: mov r11, rax
    r11 = v4058;

    // 0x142619000: mov r9, rsi
    r9 = v3867;

    // 0x142619003: xor r9, r8
    r9 = v4078;

    // 0x14261900a: mov rcx, r9
    rcx = v4089;

    // 0x142619011: mov r10, r9
    r10 = v4089;

    // 0x142619032: mov r9, rax
    r9 = v4138;

    // 0x142619039: imul rdi, r15
    rdi = t49;

    // 0x142619040: mov r10, qword ptr [rbp - 0x20]
    r10 = v2886;

    // 0x142619055: sub r8, rdi
    r8 = t50;

    // 0x14261905c: mov rcx, r11
    rcx = v4065;

    // 0x142619070: mov r10, rax
    r10 = v4218;

    // 0x142619081: mov r9, rsi
    r9 = v3867;

    // 0x142619084: xor r9, rax
    r9 = v4238;

    // 0x14261908b: mov rcx, r9
    rcx = v4249;

    // 0x142619092: mov r11, r9
    r11 = v4249;

    // 0x1426190aa: add r8, rdi
    r8 = v4158;

    // 0x1426190ad: mov rax, r11
    rax = v4289;

    // 0x1426190b0: sub rax, r8
    rax = t51;

    // 0x1426190c1: add r12, rax
    r12 = t52;

    // 0x1426190ce: mov rdi, rsi
    rdi = v3867;

    // 0x1426190d1: xor rdi, rax
    rdi = v4346;

    // 0x1426190d8: mov rcx, rdi
    rcx = v4357;

    // 0x1426190df: mov rdx, rdi
    rdx = v4357;

    // 0x1426190ed: add r12, r8
    r12 = v4307;

    // 0x142619101: mov r8, rsi
    r8 = v3867;

    // 0x142619104: xor r8, rdi
    r8 = v4409;

    // 0x14261910b: mov rcx, r8
    rcx = v4420;

    // 0x142619112: mov rax, r8
    rax = v4420;

    // 0x142619130: mov r8, rsi
    r8 = v3867;

    // 0x142619133: xor r8, rdi
    r8 = v4467;

    // 0x14261913a: mov rcx, r8
    rcx = v4478;

    // 0x142619141: mov r9, r8
    r9 = v4478;

    // 0x14261917c: mov r8, rsi
    r8 = v3867;

    // 0x14261917f: xor r8, rdi
    r8 = v4550;

    // 0x142619186: mov rcx, r8
    rcx = v4561;

    // 0x14261918d: mov r9, r8
    r9 = v4561;

    // 0x1426191ae: mov r8, r13
    r8 = v3451;

    // 0x1426191b4: mov r10, r14
    r10 = v3355;

    // 0x1426191c8: sub r14, r12
    r14 = t53;

    // 0x1426191df: mov r9, rdi
    r9 = v4682;

    // 0x1426191ec: xor rsi, rdi
    rsi = v4686;

    // 0x1426191f3: mov rcx, rsi
    rcx = v4695;

    // 0x1426191fa: mov rdx, rsi
    rdx = v4695;

    // 0x142619207: mov rbx, r9
    rbx = v4724;

    // 0x142619218: sub rdx, r12
    rdx = t54;

    // 0x14261921b: sub rdx, r14
    rdx = v4762;

    // 0x142619228: mov r8, qword ptr [rbp - 0x38]
    r8 = v3063;

    // 0x14261922c: mov rdi, r8
    rdi = v4780;

    // 0x142619236: mov rcx, rdi
    rcx = v4791;

    // 0x14261923d: mov rsi, rdi
    rsi = v4791;

    // 0x142619251: add r11, rdx
    r11 = t55;

    // 0x142619265: mov rdi, r8
    rdi = v4780;

    // 0x142619268: mov rdx, r8
    rdx = v4780;

    // 0x142619272: mov rcx, rdi
    rcx = v4854;

    // 0x142619279: mov r8, rdi
    r8 = v4854;

    // 0x1426192a4: mov rsi, rdx
    rsi = v4845;

    // 0x1426192ae: mov rcx, rsi
    rcx = v4921;

    // 0x1426192b5: mov r9, rsi
    r9 = v4921;

    // 0x1426192dd: mov r13, qword ptr [rbp - 0x18]
    r13 = v3301;

    // 0x1426192e8: add rsi, r12
    rsi = v4390;

    // 0x1426192f5: sub r9, rsi
    r9 = t56;

    // 0x142619310: mov rdi, rdx
    rdi = v4845;

    // 0x14261931a: mov rcx, rdx
    rcx = v5038;

    // 0x142619321: mov rax, rdx
    rax = v5038;

    // 0x14261935d: mov rcx, rdi
    rcx = v5120;

    // 0x142619364: mov rdx, rdi
    rdx = v5120;

    // 0x14261937e: sub rdx, r12
    rdx = t57;

    // 0x142619381: sub rdx, r14
    rdx = v5176;

    // 0x142619384: sub rdx, r11
    rdx = v5184;

    // 0x142619387: sub rdx, r9
    rdx = v5192;

    // 0x142619394: add rax, rdx
    rax = t58;

    // 0x142619397: add rsi, qword ptr [rbp - 0x48]
    rsi = t59;

    // 0x14261939b: add rsi, r9
    rsi = v5218;

    // 0x1426193a8: add rcx, rsi
    rcx = t60;

    // 0x1426193af: add rcx, rax
    rcx = v5236;

    // 0x1426193b6: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2818;

    // 0x1426193bd: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2996;

    // 0x1426193c4: sub r14, rsi
    r14 = t61;

    // 0x1426193c7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4218;

    // 0x1426193cb: or rbx, qword ptr [rbp - 0x30]
    rbx = v4166;

    // 0x1426193cf: mov rax, rbx
    rax = v5281;

    // 0x1426193d2: mov r13, qword ptr [rbp - 0x28]
    r13 = v3845;

    // 0x1426193d6: or rax, r13
    rax = v5290;

    // 0x1426193d9: imul rax, r14
    rax = t62;

    // 0x1426193dd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2944;

    // 0x1426193e1: sub rcx, rsi
    rcx = t63;

    // 0x1426193e4: add rsi, rax
    rsi = t64;

    // 0x1426193e7: sub rcx, rax
    rcx = t65;

    // 0x1426193ea: sub r14, rax
    r14 = t66;

    // 0x1426193ed: mov r11, qword ptr [rbp - 0x60]
    r11 = v4651;

    // 0x1426193f5: add rsi, rcx
    rsi = v5313;

    // 0x1426193f8: sub r14, rcx
    r14 = v5329;

    // 0x1426193fb: mov r9, r10
    r9 = v5151;

    // 0x1426193fe: or r9, r15
    r9 = v5012;

    // 0x142619401: mov rax, r9
    rax = v5361;

    // 0x142619404: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4724;

    // 0x142619408: or rax, rcx
    rax = v5370;

    // 0x14261940f: add r14, rsi
    r14 = v5343;

    // 0x14261941c: mov r12, qword ptr [rbp - 0x50]
    r12 = v3355;

    // 0x142619423: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2831;

    // 0x14261942a: sub rsi, rax
    rsi = t67;

    // 0x142619437: add rdi, rsi
    rdi = t68;

    // 0x142619447: or r15, r11
    r15 = v5337;

    // 0x14261944a: or r15, rcx
    r15 = v5370;

    // 0x14261944d: mov rsi, rbx
    rsi = v5281;

    // 0x142619450: or rsi, r15
    rsi = v5439;

    // 0x142619453: or rsi, r10
    rsi = v5151;

    // 0x142619456: or rsi, r13
    rsi = v5290;

    // 0x142619459: imul rdi, rsi
    rdi = t69;

    // 0x14261945d: add r8, rdi
    r8 = v5469;

    // 0x142619460: mov rax, qword ptr [rbp - 0xa8]
    rax = v2970;

    // 0x142619467: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3305;

    // 0x14261946e: sub rax, rcx
    rax = v5481;

    // 0x142619471: imul rax, rsi
    rax = t70;

    // 0x142619475: add rax, rcx
    rax = v5493;

    // 0x142619478: mov r13, rax
    r13 = v5497;

    // 0x14261947b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3063;

    // 0x14261947f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3009;

    // 0x142619486: sub rdx, rcx
    rdx = t71;

    // 0x14261948d: add rdx, rcx
    rdx = v5509;

    // 0x142619490: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4138;

    // 0x142619498: mov rax, r12
    rax = v5393;

    // 0x14261949d: mov dil, byte ptr [rbp - 1]
    rdi = t72;

    // 0x1426194a4: mov r12, rax
    r12 = v5546;

    // 0x1426194ab: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x1426194af: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5248;

    // 0x1426194cc: mov r14, rax
    r14 = v5562;

    // 0x1426194db: or rax, r15
    rax = v5639;

    // 0x1426194de: or rax, r10
    rax = v5641;

    // 0x1426194eb: imul rdi, rax
    rdi = v5655;

    // 0x1426194fc: imul rax, qword ptr [rbp - 0xc0]
    rax = v3035;

    // 0x14261950b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3022;

    // 0x142619512: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3050;

    // 0x142619519: sub rdi, rax
    rdi = t73;

    // 0x14261951c: imul rdi, rsi
    rdi = t74;

    // 0x142619520: add rdi, rax
    rdi = t75;

    // 0x142619534: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3730;

    // 0x14261953b: sub rax, rcx
    rax = t76;

    // 0x142619543: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4289;

    // 0x142619547: sub rdx, rcx
    rdx = t77;

    // 0x14261954a: sub rdx, rax
    rdx = v5739;

    // 0x142619557: add rsi, rdx
    rsi = t78;

    // 0x14261955f: add rcx, qword ptr [rbp - 0x48]
    rcx = t79;

    // 0x142619563: add rcx, rax
    rcx = v5769;

    // 0x142619570: add rax, rcx
    rax = t80;

    // 0x142619573: add rax, rsi
    rax = v5787;

    // 0x142619587: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3845;

    // 0x14261958b: imul rsi, rcx
    rsi = t81;

    // 0x14261958f: add rsi, qword ptr [rbp - 0xd8]
    rsi = t82;

    // 0x1426195a0: imul rax, rcx
    rax = t83;

    // 0x1426195ae: add rdi, rax
    rdi = t84;

    // 0x1426195b5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4724;

    // 0x1426195b9: or rcx, r11
    rcx = v5337;

    // 0x1426195bc: sub rax, rdi
    rax = v5832;

    // 0x1426195c9: add rdx, rax
    rdx = t85;

    // 0x1426195d0: sub rax, rdx
    rax = v5859;

    // 0x1426195dd: add r8, rax
    r8 = t86;

    // 0x1426195e4: add rdi, rsi
    rdi = v5822;

    // 0x1426195e7: add rdi, rdx
    rdi = v5903;

    // 0x1426195ea: add rdi, r8
    rdi = v5911;

    // 0x1426195f7: add rax, rdi
    rax = t87;

    // 0x1426195fa: add rax, qword ptr [rbp - 0x18]
    rax = t88;

    // 0x1426195fe: mov r12, r14
    r12 = v5621;

    // 0x142619608: pop rbp
    rbp = v2057;

    // 0x1403f9e80: mov rsp, r12
    rsp = v5945;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5383;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5473;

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
    r9 = v5505;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5523;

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
    rbx = v5671;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5702;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f9e90: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t89;
    *(uint8_t*)0x7fff001fee4e = t90;
    *(uint8_t*)0x7fff001fee4d = t91;
    *(uint8_t*)0x7fff001fee4c = t92;
    *(uint8_t*)0x7fff001fee4b = t93;
    *(uint8_t*)0x7fff001fee4a = t94;
    *(uint8_t*)0x7fff001fee49 = t95;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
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
    *(uint8_t*)0x7fff001fee77 = t96;
    *(uint8_t*)0x7fff001fee76 = t97;
    *(uint8_t*)0x7fff001fee75 = t98;
    *(uint8_t*)0x7fff001fee74 = t99;
    *(uint8_t*)0x7fff001fee73 = t100;
    *(uint8_t*)0x7fff001fee72 = t101;
    *(uint8_t*)0x7fff001fee71 = t102;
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
    *(uint8_t*)0x7fff001fee97 = t103;
    *(uint8_t*)0x7fff001fee96 = t104;
    *(uint8_t*)0x7fff001fee95 = t105;
    *(uint8_t*)0x7fff001fee94 = t106;
    *(uint8_t*)0x7fff001fee93 = t107;
    *(uint8_t*)0x7fff001fee92 = t108;
    *(uint8_t*)0x7fff001fee91 = t109;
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
    *(uint8_t*)0x7fff001feecf = t110;
    *(uint8_t*)0x7fff001feece = t111;
    *(uint8_t*)0x7fff001feecd = t112;
    *(uint8_t*)0x7fff001feecc = t113;
    *(uint8_t*)0x7fff001feecb = t114;
    *(uint8_t*)0x7fff001feeca = t115;
    *(uint8_t*)0x7fff001feec9 = t116;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t117;
    *(uint8_t*)0x7fff001fee26 = t118;
    *(uint8_t*)0x7fff001fee25 = t119;
    *(uint8_t*)0x7fff001fee24 = t120;
    *(uint8_t*)0x7fff001fee23 = t121;
    *(uint8_t*)0x7fff001fee22 = t122;
    *(uint8_t*)0x7fff001fee21 = t123;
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
    *(uint8_t*)0x7fff001fef2f = t124;
    *(uint8_t*)0x7fff001fef2e = t125;
    *(uint8_t*)0x7fff001fef2d = t126;
    *(uint8_t*)0x7fff001fef2c = t127;
    *(uint8_t*)0x7fff001fef2b = t128;
    *(uint8_t*)0x7fff001fef2a = t129;
    *(uint8_t*)0x7fff001fef29 = t130;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t131;
    *(uint8_t*)0x7fff001fef3e = t132;
    *(uint8_t*)0x7fff001fef3d = t133;
    *(uint8_t*)0x7fff001fef3c = t134;
    *(uint8_t*)0x7fff001fef3b = t135;
    *(uint8_t*)0x7fff001fef3a = t136;
    *(uint8_t*)0x7fff001fef39 = t137;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t138;
    *(uint8_t*)0x7fff001fef46 = t139;
    *(uint8_t*)0x7fff001fef45 = t140;
    *(uint8_t*)0x7fff001fef44 = t141;
    *(uint8_t*)0x7fff001fef43 = t142;
    *(uint8_t*)0x7fff001fef42 = t143;
    *(uint8_t*)0x7fff001fef41 = t144;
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
    *(uint8_t*)0x7fff001fef67 = t145;
    *(uint8_t*)0x7fff001fef66 = t146;
    *(uint8_t*)0x7fff001fef65 = t147;
    *(uint8_t*)0x7fff001fef64 = t148;
    *(uint8_t*)0x7fff001fef63 = t149;
    *(uint8_t*)0x7fff001fef62 = t150;
    *(uint8_t*)0x7fff001fef61 = t151;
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
    *(uint8_t*)0x7fff001fef97 = t152;
    *(uint8_t*)0x7fff001fef96 = t153;
    *(uint8_t*)0x7fff001fef95 = t154;
    *(uint8_t*)0x7fff001fef94 = t155;
    *(uint8_t*)0x7fff001fef93 = t156;
    *(uint8_t*)0x7fff001fef92 = t157;
    *(uint8_t*)0x7fff001fef91 = t158;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t159;
    *(uint8_t*)0x7fff001fef9e = t160;
    *(uint8_t*)0x7fff001fef9d = t161;
    *(uint8_t*)0x7fff001fef9c = t162;
    *(uint8_t*)0x7fff001fef9b = t163;
    *(uint8_t*)0x7fff001fef9a = t164;
    *(uint8_t*)0x7fff001fef99 = t165;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t166;
    *(uint8_t*)0x7fff001fefb6 = t167;
    *(uint8_t*)0x7fff001fefb5 = t168;
    *(uint8_t*)0x7fff001fefb4 = t169;
    *(uint8_t*)0x7fff001fefb3 = t170;
    *(uint8_t*)0x7fff001fefb2 = t171;
    *(uint8_t*)0x7fff001fefb1 = t172;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x1403aeabb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14011a83d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14011a84b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14011a860: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x2d;
    *(uint8_t*)0x7fff001fefe6 = 0xf9;
    *(uint8_t*)0x7fff001fefe5 = 0x2f;
    *(uint8_t*)0x7fff001fefe4 = 0x77;
    *(uint8_t*)0x7fff001fefe3 = 0x1e;
    *(uint8_t*)0x7fff001fefe2 = 0x48;
    *(uint8_t*)0x7fff001fefe1 = 0xb8;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142618b80: push rbp
    *(uint8_t*)0x7fff001fee37 = t145;
    *(uint8_t*)0x7fff001fee36 = t146;
    *(uint8_t*)0x7fff001fee35 = t147;
    *(uint8_t*)0x7fff001fee34 = t148;
    *(uint8_t*)0x7fff001fee33 = t149;
    *(uint8_t*)0x7fff001fee32 = t150;
    *(uint8_t*)0x7fff001fee31 = t151;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142618b8f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x55;
    *(uint8_t*)0x7fff001fedee = 0x46;
    *(uint8_t*)0x7fff001feded = 0x33;
    *(uint8_t*)0x7fff001fedec = 0xf4;
    *(uint8_t*)0x7fff001fedeb = 0x64;
    *(uint8_t*)0x7fff001fedea = 0xd7;
    *(uint8_t*)0x7fff001fede9 = 0x24;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x142618b98: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t173;
    *(uint8_t*)0x7fff001fed96 = t174;
    *(uint8_t*)0x7fff001fed95 = t175;
    *(uint8_t*)0x7fff001fed94 = t176;
    *(uint8_t*)0x7fff001fed93 = t177;
    *(uint8_t*)0x7fff001fed92 = t178;
    *(uint8_t*)0x7fff001fed91 = t179;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x142618ba4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t180;
    *(uint8_t*)0x7fff001fed7e = t181;
    *(uint8_t*)0x7fff001fed7d = t182;
    *(uint8_t*)0x7fff001fed7c = t183;
    *(uint8_t*)0x7fff001fed7b = t184;
    *(uint8_t*)0x7fff001fed7a = t185;
    *(uint8_t*)0x7fff001fed79 = t186;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x142618bca: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa48a57260b21f4b9;

    // 0x142618bcd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142618bdd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa48a57260b21f4ba;

    // 0x142618c1f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t187;
    *(uint8_t*)0x7fff001fedf6 = t188;
    *(uint8_t*)0x7fff001fedf5 = t189;
    *(uint8_t*)0x7fff001fedf4 = t190;
    *(uint8_t*)0x7fff001fedf3 = t191;
    *(uint8_t*)0x7fff001fedf2 = t192;
    *(uint8_t*)0x7fff001fedf1 = t193;
    *(uint64_t*)0x7fff001fedf0 = v2944;

    // 0x142618c2b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2957;

    // 0x142618c3a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t194;
    *(uint8_t*)0x7fff001fed8e = t195;
    *(uint8_t*)0x7fff001fed8d = t196;
    *(uint8_t*)0x7fff001fed8c = t197;
    *(uint8_t*)0x7fff001fed8b = t198;
    *(uint8_t*)0x7fff001fed8a = t199;
    *(uint8_t*)0x7fff001fed89 = t200;
    *(uint64_t*)0x7fff001fed88 = v2970;

    // 0x142618c49: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2983;

    // 0x142618c55: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t201;
    *(uint8_t*)0x7fff001fed9e = t202;
    *(uint8_t*)0x7fff001fed9d = t203;
    *(uint8_t*)0x7fff001fed9c = t204;
    *(uint8_t*)0x7fff001fed9b = t205;
    *(uint8_t*)0x7fff001fed9a = t206;
    *(uint8_t*)0x7fff001fed99 = t207;
    *(uint64_t*)0x7fff001fed98 = v2996;

    // 0x142618c64: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t208;
    *(uint8_t*)0x7fff001fed86 = t209;
    *(uint8_t*)0x7fff001fed85 = t210;
    *(uint8_t*)0x7fff001fed84 = t211;
    *(uint8_t*)0x7fff001fed83 = t212;
    *(uint8_t*)0x7fff001fed82 = t213;
    *(uint8_t*)0x7fff001fed81 = t214;
    *(uint64_t*)0x7fff001fed80 = v3009;

    // 0x142618c73: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t215;
    *(uint8_t*)0x7fff001fed66 = t216;
    *(uint8_t*)0x7fff001fed65 = t217;
    *(uint8_t*)0x7fff001fed64 = t218;
    *(uint8_t*)0x7fff001fed63 = t219;
    *(uint8_t*)0x7fff001fed62 = t220;
    *(uint8_t*)0x7fff001fed61 = t221;
    *(uint64_t*)0x7fff001fed60 = v3022;

    // 0x142618c82: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t222;
    *(uint8_t*)0x7fff001fed76 = t223;
    *(uint8_t*)0x7fff001fed75 = t224;
    *(uint8_t*)0x7fff001fed74 = t225;
    *(uint8_t*)0x7fff001fed73 = t226;
    *(uint8_t*)0x7fff001fed72 = t227;
    *(uint8_t*)0x7fff001fed71 = t228;
    *(uint64_t*)0x7fff001fed70 = v3035;

    // 0x142618c99: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t229;
    *(uint8_t*)0x7fff001fed6e = t230;
    *(uint8_t*)0x7fff001fed6d = t231;
    *(uint8_t*)0x7fff001fed6c = t232;
    *(uint8_t*)0x7fff001fed6b = t233;
    *(uint8_t*)0x7fff001fed6a = t234;
    *(uint8_t*)0x7fff001fed69 = t235;
    *(uint64_t*)0x7fff001fed68 = v3050;

    // 0x142618ca8: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x44;
    *(uint8_t*)0x7fff001fedfe = 0xb8;
    *(uint8_t*)0x7fff001fedfd = 0x81;
    *(uint8_t*)0x7fff001fedfc = 0xf3;
    *(uint8_t*)0x7fff001fedfb = 0x60;
    *(uint8_t*)0x7fff001fedfa = 0x4;
    *(uint8_t*)0x7fff001fedf9 = 0xd5;
    *(uint64_t*)0x7fff001fedf8 = v3063;

    // 0x142618cb6: mov dword ptr [r11 + r10], ebx
    *(uint8_t*)0x7fff001ff02b = t226;
    *(uint8_t*)0x7fff001ff02a = t227;
    *(uint8_t*)0x7fff001ff029 = t228;
    *(uint8_t*)0x7fff001ff028 = t236;
    *(uint32_t*)0x7fff001ff028 = t237;

    // 0x142618d17: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2886;

    // 0x142618d2b: cmp r15, r14
    *(bytes<0>*)<sym> = 0x69fac3f07acd740a;

    // 0x142618d3f: mov qword ptr [r14 + r11], rsi
    *(uint8_t*)0x7fff001ff027 = t238;
    *(uint8_t*)0x7fff001ff026 = t239;
    *(uint8_t*)0x7fff001ff025 = t240;
    *(uint8_t*)0x7fff001ff024 = t241;
    *(uint8_t*)0x7fff001ff023 = t242;
    *(uint8_t*)0x7fff001ff022 = t243;
    *(uint8_t*)0x7fff001ff021 = t244;
    *(uint64_t*)0x7fff001ff020 = v3231;

    // 0x142618d62: cmp r15, r11
    *(bytes<0>*)<sym> = 0x427070f80a70f2d4;

    // 0x142618d79: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3305;

    // 0x142618d8d: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3301;

    // 0x142618e03: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v3351;

    // 0x142618eda: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t245;
    *(uint8_t*)0x7fff001fedae = t246;
    *(uint8_t*)0x7fff001fedad = t247;
    *(uint8_t*)0x7fff001fedac = t248;
    *(uint8_t*)0x7fff001fedab = t249;
    *(uint8_t*)0x7fff001fedaa = t250;
    *(uint8_t*)0x7fff001feda9 = t251;
    *(uint64_t*)0x7fff001feda8 = v3730;

    // 0x142618f2c: cmp r10, rcx
    *(bytes<0>*)<sym> = t252;

    // 0x142618f37: and eax, ebx
    *(bytes<0>*)<sym> = t253;

    // 0x142618f3c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t254;
    *(uint8_t*)0x7fff001fee0e = t255;
    *(uint8_t*)0x7fff001fee0d = t256;
    *(uint8_t*)0x7fff001fee0c = t257;
    *(uint8_t*)0x7fff001fee0b = t258;
    *(uint8_t*)0x7fff001fee0a = t259;
    *(uint8_t*)0x7fff001fee09 = t260;
    *(uint64_t*)0x7fff001fee08 = v3845;

    // 0x142618fd4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x7a;
    *(uint8_t*)0x7fff001fedb6 = 0xa9;
    *(uint8_t*)0x7fff001fedb5 = 0xf8;
    *(uint8_t*)0x7fff001fedb4 = 0xe6;
    *(uint8_t*)0x7fff001fedb3 = 0x24;
    *(uint8_t*)0x7fff001fedb2 = 0x3a;
    *(uint8_t*)0x7fff001fedb1 = 0x40;
    *(uint64_t*)0x7fff001fedb0 = v4018;

    // 0x142618ff2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x7e;
    *(uint8_t*)0x7fff001fedbe = 0xea;
    *(uint8_t*)0x7fff001fedbd = 0x2c;
    *(uint8_t*)0x7fff001fedbc = 0xb9;
    *(uint8_t*)0x7fff001fedbb = 0x92;
    *(uint8_t*)0x7fff001fedba = 0xd8;
    *(uint8_t*)0x7fff001fedb9 = 0x9e;
    *(uint64_t*)0x7fff001fedb8 = v4058;

    // 0x142619035: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x21;
    *(uint8_t*)0x7fff001fedc6 = 0x5a;
    *(uint8_t*)0x7fff001fedc5 = 0xe6;
    *(uint8_t*)0x7fff001fedc4 = 0xf5;
    *(uint8_t*)0x7fff001fedc3 = 0x38;
    *(uint8_t*)0x7fff001fedc2 = 0x9c;
    *(uint8_t*)0x7fff001fedc1 = 0x43;
    *(uint64_t*)0x7fff001fedc0 = v4138;

    // 0x142619047: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4166;

    // 0x142619073: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4218;

    // 0x1426190a6: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xf6;
    *(uint8_t*)0x7fff001fedde = 0xcc;
    *(uint8_t*)0x7fff001feddd = 0x5b;
    *(uint8_t*)0x7fff001feddc = 0x48;
    *(uint8_t*)0x7fff001feddb = 0xee;
    *(uint8_t*)0x7fff001fedda = 0x5b;
    *(uint8_t*)0x7fff001fedd9 = 0x30;
    *(uint64_t*)0x7fff001fedd8 = v4289;

    // 0x1426190b3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1426191b7: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x2d;
    *(uint8_t*)0x7fff001fede6 = 0xf9;
    *(uint8_t*)0x7fff001fede5 = 0x2f;
    *(uint8_t*)0x7fff001fede4 = 0x77;
    *(uint8_t*)0x7fff001fede3 = 0x1e;
    *(uint8_t*)0x7fff001fede2 = 0x48;
    *(uint8_t*)0x7fff001fede1 = 0xb8;
    *(uint64_t*)0x7fff001fede0 = v3355;

    // 0x1426191ce: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4651;

    // 0x14261920a: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4724;

    // 0x142619345: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5fe0ca3e083094ba;

    // 0x1426193b2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t261;
    *(uint8_t*)0x7fff001fee1e = t262;
    *(uint8_t*)0x7fff001fee1d = t263;
    *(uint8_t*)0x7fff001fee1c = t264;
    *(uint8_t*)0x7fff001fee1b = t265;
    *(uint8_t*)0x7fff001fee1a = t266;
    *(uint8_t*)0x7fff001fee19 = t267;
    *(uint64_t*)0x7fff001fee18 = v5248;

    // 0x1426194b3: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t268;
    *(uint8_t*)0x7fff001fee46 = t269;
    *(uint8_t*)0x7fff001fee45 = t270;
    *(uint8_t*)0x7fff001fee44 = t271;
    *(uint8_t*)0x7fff001fee43 = t272;
    *(uint8_t*)0x7fff001fee42 = t273;
    *(uint8_t*)0x7fff001fee41 = t274;
    *(uint64_t*)0x7fff001fee40 = v5564;

    // 0x1426194b6: mov qword ptr [rax + 8], r14
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
    *(uint64_t*)0x7fff001fee48 = v5383;

    // 0x1426194ba: mov qword ptr [rax + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
    *(uint64_t*)0x7fff001fee70 = v5473;

    // 0x1426194be: mov qword ptr [rax + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v5505;

    // 0x1426194c5: mov qword ptr [rax + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
    *(uint64_t*)0x7fff001fef40 = v5523;

    // 0x142619504: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v5671;

    // 0x142619523: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t310;
    *(uint8_t*)0x7fff001fefb6 = t311;
    *(uint8_t*)0x7fff001fefb5 = t312;
    *(uint8_t*)0x7fff001fefb4 = t313;
    *(uint8_t*)0x7fff001fefb3 = t314;
    *(uint8_t*)0x7fff001fefb2 = t315;
    *(uint8_t*)0x7fff001fefb1 = t316;
    *(uint64_t*)0x7fff001fefb0 = v5702;

    // 0x142619576: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t317;
    *(uint8_t*)0x7fff001fefde = t318;
    *(uint8_t*)0x7fff001fefdd = t319;
    *(uint8_t*)0x7fff001fefdc = t320;
    *(uint8_t*)0x7fff001fefdb = t321;
    *(uint8_t*)0x7fff001fefda = t322;
    *(uint8_t*)0x7fff001fefd9 = t323;
    *(uint64_t*)0x7fff001fefd8 = v5795;

    // 0x1403f9e83: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x1403f9e88;

    // 0x1403f9e90: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x1403f9e94;

    // 0x1996: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
