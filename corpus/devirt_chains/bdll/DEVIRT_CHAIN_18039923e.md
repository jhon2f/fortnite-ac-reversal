# Devirtualized pseudocode — chain bdll_18039923e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039923e` |
| seed | `0x2b8820edc5104643` |
| insns_emulated | `709` |
| expected_insns | `4093` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803de8db)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803de8db` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 621 |
| raw mem_writes | 918 |
| stmts after lifting | 1539 |
| constant-only writes before fold | 934 |
| constant-only writes after fold  | 934 |
| byte-stores coalesced | 87 |
| stmts killed by DCE | 411 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0x2c5178f5b5bbe9a1
   rcx = 0x1803de8ca
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803de8db
```

## CSE common sub-expressions

```
    t1 = (v2908 ^ v2906)
    t2 = (v2910 * v2906)
    t3 = (v2921 >> 0x3c)
    t4 = (v2930 >> 0x20)
    t5 = (v2932 >> (zext<64>(extract<7:0>(v2923)) & 0x3f))
    t6 = (v2948 ^ v2946)
    t7 = (v2950 * v2946)
    t8 = (v2961 >> 0x3c)
    t9 = (v2970 >> 0x20)
   t10 = (v2972 >> (zext<64>(extract<7:0>(v2963)) & 0x3f))
   t11 = (v2939 ^ v2917)
   t12 = (v2986 * v2906)
   t13 = (v2979 ^ v2957)
   t14 = (v2997 * v2946)
   t15 = (v3010 ^ v3008)
   t16 = (v3012 * v3008)
   t17 = (v3023 >> 0x3c)
   t18 = (v3032 >> 0x20)
   t19 = (v3034 >> (zext<64>(extract<7:0>(v3025)) & 0x3f))
   t20 = (v2993 ^ v3004)
   t21 = (v3041 ^ v3019)
   t22 = (v3088 + v3063)
   t23 = (v3081 * v3008)
   t24 = (v3098 ^ v3004)
   t25 = concat(0x0, ((v3124 == 1) ? 0x1 : 0x0))
   t26 = (v3143 ^ v3141)
   t27 = (v3145 * v3141)
   t28 = (v3156 >> 0x3c)
   t29 = (v3165 >> 0x20)
   t30 = (v3167 >> (zext<64>(extract<7:0>(v3158)) & 0x3f))
   t31 = (v3174 ^ v3152)
   t32 = (v3181 * v3141)
   t33 = (v3188 ^ v3004)
   t34 = concat(extract<63:8>(v2247), ((v3207 == 1) ? 0x1 : 0x0))
   t35 = (v2828 ^ v3215)
   t36 = (v3217 * v3215)
   t37 = (v3228 >> 0x3c)
   t38 = (v3237 >> 0x20)
   t39 = (v3239 >> (zext<64>(extract<7:0>(v3230)) & 0x3f))
   t40 = (v3246 ^ v3224)
   t41 = (v3253 * v3215)
   t42 = zext<?>(v3264)
   t43 = concat(extract<63:8>(v3265), (((v3207 == 1) ? 0x1 : 0x0) & ((v3124 == 1) ? 0x1 : 0x0)))
   t44 = (v3260 ^ v3004)
   t45 = concat(0x0, ((v3289 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3303)
   t47 = zext<?>(v3306)
   t48 = (v3090 * v3307)
   t49 = (v3352 ^ v3350)
   t50 = (v3354 * v3350)
   t51 = (v3365 >> 0x3c)
   t52 = (v3374 >> 0x20)
   t53 = (v3376 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t54 = (v3383 ^ v3361)
   t55 = (v3390 * v3350)
   t56 = (v3403 ^ v3401)
   t57 = (v3405 * v3401)
   t58 = (v3416 >> 0x3c)
   t59 = (v3425 >> 0x20)
   t60 = (v3427 >> (zext<64>(extract<7:0>(v3418)) & 0x3f))
   t61 = (v3434 ^ v3412)
   t62 = (v3441 * v3401)
   t63 = (v3448 ^ v3397)
   t64 = (v3459 ^ v3452)
   t65 = (v3470 ^ v3468)
   t66 = (v3472 * v3468)
   t67 = (v3483 >> 0x3c)
   t68 = (v3492 >> 0x20)
   t69 = (v3494 >> (zext<64>(extract<7:0>(v3485)) & 0x3f))
   t70 = (v3501 ^ v3479)
   t71 = (v3508 * v3468)
   t72 = (v3515 ^ v3397)
   t73 = (v3526 ^ v3519)
   t74 = (v3535 - v3325)
   t75 = (v3537 + 0x41399)
   t76 = (v3528 | v3461)
   t77 = concat(extract<63:8>(v2247), ((v3602 == 1) ? 0x1 : 0x0))
   t78 = (v3608 ^ v3606)
   t79 = (v3610 * v3606)
   t80 = (v3621 >> 0x3c)
   t81 = (v3630 >> 0x20)
   t82 = (v3632 >> (zext<64>(extract<7:0>(v3623)) & 0x3f))
   t83 = (v3639 ^ v3617)
   t84 = (v3646 * v3606)
   t85 = concat(0x0, (0x1 & ((v3602 == 1) ? 0x1 : 0x0)))
   t86 = (v3653 ^ v3397)
   t87 = concat(0x0, ((v3686 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v3693)
   t89 = (v3348 ^ v3696)
   t90 = (v3698 * v3696)
   t91 = (v3709 >> 0x3c)
   t92 = (v3718 >> 0x20)
   t93 = (v3720 >> (zext<64>(extract<7:0>(v3711)) & 0x3f))
   t94 = zext<?>(v3734)
   t95 = (v3727 ^ v3705)
   t96 = (v3753 * v3696)
   t97 = (v3760 ^ v3397)
   t98 = (v3593 + v3325)
   t99 = (v3764 - v3771)
  t100 = (v3787 + v3779)
  t101 = (v3789 * v3735)
  t102 = concat(extract<63:8>(v3694), 0x0)
  t103 = (v3797 + v3771)
  t104 = (v4046 - v3827)
  t105 = (v4239 - v3827)
  t106 = (v4270 + v4249)
  t107 = (v4519 - v4511)
  t108 = (v4790 - v3827)
  t109 = (v4824 + v4816)
  t110 = (v4511 + v4661)
  t111 = (v4859 + v4851)
  t112 = zext<?>(v5222)
  t113 = concat(extract<63:8>(v5223), (((v3289 == 1) ? 0x1 : 0x0) & ((v3207 == 1) ? 0x1 : 0x0)))
  t114 = zext<?>(v5233)
  t115 = zext<?>(v5238)
  t116 = (v5248 * v5250)
  t117 = (v5239 * v5215)
  t118 = -(v5271)
  t119 = -((v5252 + zext<?>(v5275)))
  t120 = (v5195 - v5256)
  t121 = (v5205 - (v5252 + zext<?>(v5293)))
  t122 = (v5315 + zext<?>(v5309))
  t123 = (v5273 - v5331)
  t124 = (v5283 - (v5327 + zext<?>(v5337)))
  t125 = (v5335 + v5215)
  t126 = ((v5343 + v5250) + zext<?>(v5353))
  t127 = (v5291 - v5331)
  t128 = (v5299 - (v5327 + zext<?>(v5392)))
  t129 = (v5398 - zext<?>(v5408))
  t130 = (v5422 + v5406)
  t131 = ((v5432 + v5414) + zext<?>(v5426))
  t132 = (v5414 - zext<?>(v5465))
  t133 = (v5479 + v5463)
  t134 = ((v5489 + v5471) + zext<?>(v5483))
  t135 = (v5331 + v5509)
  t136 = (v5327 + zext<?>(v5513))
  t137 = (v5511 + v5256)
  t138 = ((v5519 + v5252) + zext<?>(v5544))
  t139 = (v5550 + zext<?>(v5571))
  t140 = (v5577 + zext<?>(v5587))
  t141 = (v5593 + zext<?>(v5603))
  t142 = (v5657 + v3063)
  t143 = (v5665 * v5691)
  t144 = (v5697 - v5693)
  t145 = (v5699 + v5673)
  t146 = (v5717 + v5693)
  t147 = (v5647 - v5721)
  t148 = (v5731 + v5739)
  t149 = (v5721 + v5509)
  t150 = (v5755 - v5721)
  t151 = (v5789 + v5781)
  t152 = (v5765 + v4772)
  t153 = (v5845 + v5837)
  t154 = (v5909 | v5715)
  t155 = (v5911 * v5920)
  t156 = (v5926 + v5922)
  t157 = (v5928 * v3735)
  t158 = (v5922 - v5936)
  t159 = (v5948 + v5940)
  t160 = (v5918 * v5962)
  t161 = (v5962 + v5968)
  t162 = (v5998 + v5996)
  t163 = (v6020 + v6012)
  t164 = (v5964 + v5641)
  t165 = (v6034 + v5936)
  t166 = (v6082 + v6074)
  t167 = (v6084 + v4873)
  t168 = zext<?>(v6114)
  t169 = extract<63:56>(v2059)
  t170 = extract<55:48>(v2059)
  t171 = extract<47:40>(v2059)
  t172 = extract<39:32>(v2059)
  t173 = extract<31:24>(v2059)
  t174 = extract<23:16>(v2059)
  t175 = extract<15:8>(v2059)
  t176 = extract<63:56>(v2050)
  t177 = extract<55:48>(v2050)
  t178 = extract<47:40>(v2050)
  t179 = extract<39:32>(v2050)
  t180 = extract<31:24>(v2050)
  t181 = extract<23:16>(v2050)
  t182 = extract<15:8>(v2050)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2049)
  t198 = extract<55:48>(v2049)
  t199 = extract<47:40>(v2049)
  t200 = extract<39:32>(v2049)
  t201 = extract<31:24>(v2049)
  t202 = extract<23:16>(v2049)
  t203 = extract<15:8>(v2049)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2247)
  t226 = extract<55:48>(v2247)
  t227 = extract<47:40>(v2247)
  t228 = extract<39:32>(v2247)
  t229 = extract<31:24>(v2247)
  t230 = extract<23:16>(v2247)
  t231 = extract<15:8>(v2247)
  t232 = extract<63:56>(v2058)
  t233 = extract<55:48>(v2058)
  t234 = extract<47:40>(v2058)
  t235 = extract<39:32>(v2058)
  t236 = extract<31:24>(v2058)
  t237 = extract<23:16>(v2058)
  t238 = extract<15:8>(v2058)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v3063)
  t254 = extract<55:48>(v3063)
  t255 = extract<47:40>(v3063)
  t256 = extract<39:32>(v3063)
  t257 = extract<31:24>(v3063)
  t258 = extract<23:16>(v3063)
  t259 = extract<15:8>(v3063)
  t260 = (v3102 - v3109)
  t261 = (v3192 - v3199)
  t262 = ((v3207 == 1) ? 0x1 : 0x0)
  t263 = extract<31:0>(v3209)
  t264 = (v3274 - v3281)
  t265 = ((v3289 == 1) ? 0x1 : 0x0)
  t266 = extract<31:0>(v3293)
  t267 = (((v3207 == 1) ? 0x1 : 0x0) & ((v3124 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v3302)
  t269 = (v3303 & extract<31:0>(v3293))
  t270 = extract<63:56>(v3307)
  t271 = extract<55:48>(v3307)
  t272 = extract<47:40>(v3307)
  t273 = extract<39:32>(v3307)
  t274 = extract<31:24>(v3306)
  t275 = extract<23:16>(v3306)
  t276 = extract<15:8>(v3306)
  t277 = (v3664 - v3671)
  t278 = (0x1 & ((v3602 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v3692)
  t280 = (extract<31:0>(v3690) & v3693)
  t281 = extract<63:56>(v3735)
  t282 = extract<55:48>(v3735)
  t283 = extract<47:40>(v3735)
  t284 = extract<39:32>(v3735)
  t285 = extract<31:24>(v3734)
  t286 = extract<23:16>(v3734)
  t287 = extract<15:8>(v3734)
  t288 = extract<63:56>(v4873)
  t289 = extract<55:48>(v4873)
  t290 = extract<47:40>(v4873)
  t291 = extract<39:32>(v4873)
  t292 = extract<31:24>(v4873)
  t293 = extract<23:16>(v4873)
  t294 = extract<15:8>(v4873)
  t295 = (((v3289 == 1) ? 0x1 : 0x0) & ((v3207 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v5232)
  t297 = (extract<31:0>(v5236) & v5233)
  t298 = extract<63:56>(v5256)
  t299 = extract<55:48>(v5256)
  t300 = extract<47:40>(v5256)
  t301 = extract<39:32>(v5256)
  t302 = extract<31:24>(v5256)
  t303 = extract<23:16>(v5256)
  t304 = extract<15:8>(v5256)
  t305 = extract<63:56>(v5367)
  t306 = extract<55:48>(v5367)
  t307 = extract<47:40>(v5367)
  t308 = extract<39:32>(v5367)
  t309 = extract<31:24>(v5367)
  t310 = extract<23:16>(v5367)
  t311 = extract<15:8>(v5367)
  t312 = extract<63:56>(v5601)
  t313 = extract<55:48>(v5601)
  t314 = extract<47:40>(v5601)
  t315 = extract<39:32>(v5601)
  t316 = extract<31:24>(v5601)
  t317 = extract<23:16>(v5601)
  t318 = extract<15:8>(v5601)
  t319 = extract<63:56>(v5609)
  t320 = extract<55:48>(v5609)
  t321 = extract<47:40>(v5609)
  t322 = extract<39:32>(v5609)
  t323 = extract<31:24>(v5609)
  t324 = extract<23:16>(v5609)
  t325 = extract<15:8>(v5609)
  t326 = extract<63:56>(v5861)
  t327 = extract<55:48>(v5861)
  t328 = extract<47:40>(v5861)
  t329 = extract<39:32>(v5861)
  t330 = extract<31:24>(v5861)
  t331 = extract<23:16>(v5861)
  t332 = extract<15:8>(v5861)
  t333 = concat(v5629, v5630, v5631, v5632, v5633, v5634, v5635, v5636, v5618, v5619, v5620, v5621, v5622, v5623, v5624, v5625)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180dccbe9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c3a58b: mov rbp, rsp
    rbp = v2791;

    // 0x180c3a595: mov r13, r12
    r13 = v2673;

    // 0x180c3a598: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c3a5a4: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180c3a5ac: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2752;

    // 0x180c3a5d8: mov r14, rsi
    r14 = v2863;

    // 0x180c3a602: mov r11, rax
    r11 = v2896;

    // 0x180c3a60f: mov rdi, rdx
    rdi = v2828;

    // 0x180c3a612: xor rdi, rax
    rdi = t1;

    // 0x180c3a615: imul rdi, rax
    rdi = t2;

    // 0x180c3a619: mov rcx, rdi
    rcx = v2917;

    // 0x180c3a61c: shr rcx, 0x3c
    rcx = t3;

    // 0x180c3a620: mov r10, rdi
    r10 = v2917;

    // 0x180c3a623: shr r10, 0x20
    r10 = t4;

    // 0x180c3a627: shr r10, cl
    r10 = t5;

    // 0x180c3a634: mov r9, rdx
    r9 = v2828;

    // 0x180c3a637: xor r9, r8
    r9 = t6;

    // 0x180c3a63a: imul r9, r8
    r9 = t7;

    // 0x180c3a63e: mov rcx, r9
    rcx = v2957;

    // 0x180c3a641: shr rcx, 0x3c
    rcx = t8;

    // 0x180c3a645: mov rsi, r9
    rsi = v2957;

    // 0x180c3a648: shr rsi, 0x20
    rsi = t9;

    // 0x180c3a64c: shr rsi, cl
    rsi = t10;

    // 0x180c3a64f: xor r10, rdi
    r10 = t11;

    // 0x180c3a652: imul r10, rax
    r10 = t12;

    // 0x180c3a656: xor rsi, r9
    rsi = t13;

    // 0x180c3a659: imul rsi, r8
    rsi = t14;

    // 0x180c3a667: mov rax, rdx
    rax = v2828;

    // 0x180c3a66a: xor rax, rdi
    rax = t15;

    // 0x180c3a66d: imul rax, rdi
    rax = t16;

    // 0x180c3a671: mov rcx, rax
    rcx = v3019;

    // 0x180c3a674: shr rcx, 0x3c
    rcx = t17;

    // 0x180c3a678: mov r8, rax
    r8 = v3019;

    // 0x180c3a67b: shr r8, 0x20
    r8 = t18;

    // 0x180c3a67f: shr r8, cl
    r8 = t19;

    // 0x180c3a68a: xor r10, rsi
    r10 = t20;

    // 0x180c3a694: xor r8, rax
    r8 = t21;

    // 0x180c3a6a1: add rax, r10
    rax = t22;

    // 0x180c3a6a4: imul r8, rdi
    r8 = t23;

    // 0x180c3a6a8: xor r8, rsi
    r8 = t24;

    // 0x180c3a6ba: sete dil
    rdi = t25;

    // 0x180c3a6be: mov r10, rdi
    r10 = v3126;

    // 0x180c3a6cf: mov r8, rdx
    r8 = v2828;

    // 0x180c3a6d2: xor r8, rdi
    r8 = t26;

    // 0x180c3a6d5: imul r8, rdi
    r8 = t27;

    // 0x180c3a6d9: mov rcx, r8
    rcx = v3152;

    // 0x180c3a6dc: shr rcx, 0x3c
    rcx = t28;

    // 0x180c3a6e0: mov r9, r8
    r9 = v3152;

    // 0x180c3a6e3: shr r9, 0x20
    r9 = t29;

    // 0x180c3a6e7: shr r9, cl
    r9 = t30;

    // 0x180c3a6ea: xor r9, r8
    r9 = t31;

    // 0x180c3a6ed: imul r9, rdi
    r9 = t32;

    // 0x180c3a6f1: xor r9, rsi
    r9 = t33;

    // 0x180c3a701: sete bl
    rbx = t34;

    // 0x180c3a711: xor rdx, rdi
    rdx = t35;

    // 0x180c3a714: imul rdx, rdi
    rdx = t36;

    // 0x180c3a718: mov rcx, rdx
    rcx = v3224;

    // 0x180c3a71b: shr rcx, 0x3c
    rcx = t37;

    // 0x180c3a71f: mov r8, rdx
    r8 = v3224;

    // 0x180c3a722: shr r8, 0x20
    r8 = t38;

    // 0x180c3a726: shr r8, cl
    r8 = t39;

    // 0x180c3a729: xor r8, rdx
    r8 = t40;

    // 0x180c3a72c: imul r8, rdi
    r8 = t41;

    // 0x180c3a730: mov ecx, ebx
    rcx = t42;

    // 0x180c3a732: and cl, r10b
    rcx = t43;

    // 0x180c3a735: xor r8, rsi
    r8 = t44;

    // 0x180c3a74a: sete dl
    rdx = t45;

    // 0x180c3a750: movzx ecx, cl
    rcx = t46;

    // 0x180c3a753: and ecx, edx
    rcx = t47;

    // 0x180c3a75c: imul rax, rcx
    rax = t48;

    // 0x180c3a773: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180c3a785: mov r9, rdx
    r9 = v3348;

    // 0x180c3a788: xor r9, rdi
    r9 = t49;

    // 0x180c3a78b: imul r9, rdi
    r9 = t50;

    // 0x180c3a78f: mov rcx, r9
    rcx = v3361;

    // 0x180c3a792: shr rcx, 0x3c
    rcx = t51;

    // 0x180c3a796: mov r8, r9
    r8 = v3361;

    // 0x180c3a799: shr r8, 0x20
    r8 = t52;

    // 0x180c3a79d: shr r8, cl
    r8 = t53;

    // 0x180c3a7a0: xor r8, r9
    r8 = t54;

    // 0x180c3a7a3: imul r8, rdi
    r8 = t55;

    // 0x180c3a7b1: mov r9, rdx
    r9 = v3348;

    // 0x180c3a7b4: xor r9, rdi
    r9 = t56;

    // 0x180c3a7b7: imul r9, rdi
    r9 = t57;

    // 0x180c3a7bb: mov rcx, r9
    rcx = v3412;

    // 0x180c3a7be: shr rcx, 0x3c
    rcx = t58;

    // 0x180c3a7c2: mov r10, r9
    r10 = v3412;

    // 0x180c3a7c5: shr r10, 0x20
    r10 = t59;

    // 0x180c3a7c9: shr r10, cl
    r10 = t60;

    // 0x180c3a7cc: xor r10, r9
    r10 = t61;

    // 0x180c3a7cf: imul r10, rdi
    r10 = t62;

    // 0x180c3a7d3: xor r10, r8
    r10 = t63;

    // 0x180c3a7e0: xor rdi, r10
    rdi = t64;

    // 0x180c3a7ed: mov r10, rdx
    r10 = v3348;

    // 0x180c3a7f0: xor r10, r9
    r10 = t65;

    // 0x180c3a7f3: imul r10, r9
    r10 = t66;

    // 0x180c3a7f7: mov rcx, r10
    rcx = v3479;

    // 0x180c3a7fa: shr rcx, 0x3c
    rcx = t67;

    // 0x180c3a7fe: mov r11, r10
    r11 = v3479;

    // 0x180c3a801: shr r11, 0x20
    r11 = t68;

    // 0x180c3a805: shr r11, cl
    r11 = t69;

    // 0x180c3a808: xor r11, r10
    r11 = t70;

    // 0x180c3a80b: imul r11, r9
    r11 = t71;

    // 0x180c3a80f: xor r11, r8
    r11 = t72;

    // 0x180c3a81c: xor rcx, r11
    rcx = t73;

    // 0x180c3a829: sub r9, rax
    r9 = t74;

    // 0x180c3a82c: add r9, 0x41399
    r9 = t75;

    // 0x180c3a848: imul r9, r10
    r9 = v3545;

    // 0x180c3a84c: or rcx, rdi
    rcx = t76;

    // 0x180c3a84f: sete bl
    rbx = t77;

    // 0x180c3a85c: mov r10, rdx
    r10 = v3348;

    // 0x180c3a85f: xor r10, rdi
    r10 = t78;

    // 0x180c3a862: imul r10, rdi
    r10 = t79;

    // 0x180c3a866: mov rcx, r10
    rcx = v3617;

    // 0x180c3a869: shr rcx, 0x3c
    rcx = t80;

    // 0x180c3a86d: mov r11, r10
    r11 = v3617;

    // 0x180c3a870: shr r11, 0x20
    r11 = t81;

    // 0x180c3a874: shr r11, cl
    r11 = t82;

    // 0x180c3a877: xor r11, r10
    r11 = t83;

    // 0x180c3a87a: imul r11, rdi
    r11 = t84;

    // 0x180c3a87e: and sil, bl
    rsi = t85;

    // 0x180c3a881: xor r11, r8
    r11 = t86;

    // 0x180c3a893: sete dil
    rdi = t87;

    // 0x180c3a897: mov r11, rdi
    r11 = v3688;

    // 0x180c3a89a: movzx esi, sil
    rsi = t88;

    // 0x180c3a8a8: xor rdx, rdi
    rdx = t89;

    // 0x180c3a8ab: imul rdx, rdi
    rdx = t90;

    // 0x180c3a8af: mov rcx, rdx
    rcx = v3705;

    // 0x180c3a8b2: shr rcx, 0x3c
    rcx = t91;

    // 0x180c3a8b6: mov r10, rdx
    r10 = v3705;

    // 0x180c3a8b9: shr r10, 0x20
    r10 = t92;

    // 0x180c3a8bd: shr r10, cl
    r10 = t93;

    // 0x180c3a8c0: and r11d, esi
    r11 = t94;

    // 0x180c3a8ca: xor r10, rdx
    r10 = t95;

    // 0x180c3a8cd: imul r10, rdi
    r10 = t96;

    // 0x180c3a8d1: xor r10, r8
    r10 = t97;

    // 0x180c3a8d4: add r9, rax
    r9 = t98;

    // 0x180c3a8d7: sub r10, r9
    r10 = t99;

    // 0x180c3a8e4: add r12, r10
    r12 = t100;

    // 0x180c3a8e7: imul r12, r11
    r12 = t101;

    // 0x180c3a909: seta sil
    rsi = t102;

    // 0x180c3a90d: add r12, r9
    r12 = t103;

    // 0x180c3a910: mov r11, r13
    r11 = v2813;

    // 0x180c3a913: mov rax, qword ptr [r13 + 0x170]
    rax = v2411;

    // 0x180c3a924: mov rdi, rax
    rdi = v3837;

    // 0x180c3a927: mov r8, rax
    r8 = v3837;

    // 0x180c3a92a: xor rdi, rdx
    rdi = v3839;

    // 0x180c3a931: mov rcx, rdi
    rcx = v3852;

    // 0x180c3a938: mov rax, rdi
    rax = v3852;

    // 0x180c3a94f: mov r10, r8
    r10 = v3843;

    // 0x180c3a952: xor r10, r9
    r10 = v3888;

    // 0x180c3a959: mov rcx, r10
    rcx = v3899;

    // 0x180c3a960: mov rdi, r10
    rdi = v3899;

    // 0x180c3a967: shr rdi, cl
    rdi = v3914;

    // 0x180c3a982: mov r9, r8
    r9 = v3843;

    // 0x180c3a985: xor r9, rdx
    r9 = v3950;

    // 0x180c3a98c: mov rcx, r9
    rcx = v3961;

    // 0x180c3a993: mov r10, r9
    r10 = v3961;

    // 0x180c3a9d5: sub r9, r12
    r9 = t104;

    // 0x180c3a9e6: mov r10, r9
    r10 = v4069;

    // 0x180c3a9fa: mov rdi, r8
    rdi = v3843;

    // 0x180c3a9fd: xor rdi, rdx
    rdi = v4084;

    // 0x180c3aa04: mov rcx, rdi
    rcx = v4095;

    // 0x180c3aa0b: mov rbx, rdi
    rbx = v4095;

    // 0x180c3aa34: mov rbx, rdx
    rbx = v4166;

    // 0x180c3aa41: mov rsi, r8
    rsi = v3843;

    // 0x180c3aa44: xor rsi, rdx
    rsi = v4170;

    // 0x180c3aa4b: mov rcx, rsi
    rcx = v4181;

    // 0x180c3aa52: mov rdi, rsi
    rdi = v4181;

    // 0x180c3aa6d: mov rax, rdi
    rax = v4221;

    // 0x180c3aa70: sub rax, r12
    rax = t105;

    // 0x180c3aa73: sub rax, r10
    rax = v4241;

    // 0x180c3aa76: mov rdi, r10
    rdi = v4073;

    // 0x180c3aa87: add r10, rax
    r10 = t106;

    // 0x180c3aa94: mov rdx, r8
    rdx = v3843;

    // 0x180c3aa97: xor rdx, rax
    rdx = v4280;

    // 0x180c3aa9e: mov rcx, rdx
    rcx = v4291;

    // 0x180c3aaa5: mov r13, rdx
    r13 = v4291;

    // 0x180c3aaca: mov rdx, r8
    rdx = v3843;

    // 0x180c3aacd: xor rdx, rax
    rdx = v4351;

    // 0x180c3aad4: mov rcx, rdx
    rcx = v4362;

    // 0x180c3aadb: mov rsi, rdx
    rsi = v4362;

    // 0x180c3ab06: mov rsi, r8
    rsi = v3843;

    // 0x180c3ab09: xor rsi, rdx
    rsi = v4418;

    // 0x180c3ab10: mov rcx, rsi
    rcx = v4429;

    // 0x180c3ab17: mov r9, rsi
    r9 = v4429;

    // 0x180c3ab4a: add rdx, r12
    rdx = v3827;

    // 0x180c3ab57: sub rsi, rdx
    rsi = t107;

    // 0x180c3ab7a: mov r9, r8
    r9 = v3843;

    // 0x180c3ab7d: mov rdi, r8
    rdi = v3843;

    // 0x180c3ab84: xor r9, rax
    r9 = v4555;

    // 0x180c3ab8b: mov rcx, r9
    rcx = v4579;

    // 0x180c3ab92: mov rbx, r9
    rbx = v4579;

    // 0x180c3abc0: mov r14, qword ptr [r11]
    r14 = v2710;

    // 0x180c3abf6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3048;

    // 0x180c3ac0c: xor rdi, r9
    rdi = v4723;

    // 0x180c3ac13: mov rcx, rdi
    rcx = v4732;

    // 0x180c3ac1a: mov rbx, rdi
    rbx = v4732;

    // 0x180c3ac35: mov rcx, rbx
    rcx = v4772;

    // 0x180c3ac38: sub rcx, r12
    rcx = t108;

    // 0x180c3ac3b: sub rcx, qword ptr [rbp - 0x10]
    rcx = v4792;

    // 0x180c3ac3f: sub rcx, r10
    rcx = v4800;

    // 0x180c3ac42: sub rcx, rsi
    rcx = v4808;

    // 0x180c3ac4f: add rdi, rcx
    rdi = t109;

    // 0x180c3ac59: add rdx, r14
    rdx = t110;

    // 0x180c3ac5c: add rdx, rsi
    rdx = v4843;

    // 0x180c3ac69: add rcx, rdx
    rcx = t111;

    // 0x180c3ac70: add rcx, rdi
    rcx = v4861;

    // 0x180c3ac81: mov rdx, rax
    rdx = v4719;

    // 0x180c3ac9c: or rax, rsi
    rax = v4905;

    // 0x180c3aca9: imul rcx, rax
    rcx = v4949;

    // 0x180c3acb7: imul rdx, rax
    rdx = v4955;

    // 0x180c3acbb: add rdx, qword ptr [rbp - 0x58]
    rdx = v4957;

    // 0x180c3acbf: mov rax, qword ptr [rbp - 0x20]
    rax = v2830;

    // 0x180c3acd4: or r9, r8
    r9 = v4989;

    // 0x180c3acd7: mov r10, r8
    r10 = v4836;

    // 0x180c3acde: imul r9, rdx
    r9 = v4961;

    // 0x180c3acef: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4676;

    // 0x180c3acf3: mov rdi, rsi
    rdi = v5030;

    // 0x180c3acf9: mov r12, qword ptr [rbp - 0x68]
    r12 = v4702;

    // 0x180c3ad00: or rdi, rdx
    rdi = v5043;

    // 0x180c3ad03: mov r11, rdx
    r11 = v5043;

    // 0x180c3ad0a: mov rdx, rsi
    rdx = v5030;

    // 0x180c3ad0d: mov rbx, rsi
    rbx = v5030;

    // 0x180c3ad13: mov r13, qword ptr [rbp - 0x70]
    r13 = v4663;

    // 0x180c3ad17: mov rsi, r13
    rsi = v5077;

    // 0x180c3ad1d: mov r8, qword ptr [rbp - 0x30]
    r8 = v3555;

    // 0x180c3ad32: or rax, r8
    rax = v5118;

    // 0x180c3ad35: mov r15, qword ptr [rbp - 0x48]
    r15 = v4322;

    // 0x180c3ad39: or rax, r15
    rax = v5125;

    // 0x180c3ad3c: or rax, r10
    rax = v5134;

    // 0x180c3ad3f: imul rsi, rax
    rsi = v5081;

    // 0x180c3ad43: mul rdx
    rax = v5069;

    // 0x180c3ad46: mov r10, rdx
    r10 = v5153;

    // 0x180c3ad49: or r10, rsi
    r10 = v5148;

    // 0x180c3ad56: mov rdi, r11
    rdi = v5052;

    // 0x180c3ad64: mov r8, r12
    r8 = v5041;

    // 0x180c3ad6a: mov ecx, dword ptr [rbp - 0x3c]
    rcx = t112;

    // 0x180c3ad6d: and cl, byte ptr [rbp - 2]
    rcx = t113;

    // 0x180c3ad70: movzx ecx, cl
    rcx = t114;

    // 0x180c3ad73: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3126;

    // 0x180c3ad77: and esi, ecx
    rsi = t115;

    // 0x180c3ad7c: mov r11, rsi
    r11 = v5239;

    // 0x180c3ad7f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4689;

    // 0x180c3ad83: imul r11, rbx
    r11 = t116;

    // 0x180c3ad87: imul rsi, r8
    rsi = t117;

    // 0x180c3ad8f: mov rcx, rsi
    rcx = v5256;

    // 0x180c3ad92: neg rcx
    rcx = t118;

    // 0x180c3ad9a: sbb rdx, r11
    rdx = t119;

    // 0x180c3ad9d: sub rdi, rsi
    rdi = t120;

    // 0x180c3ada0: sbb rax, r11
    rax = t121;

    // 0x180c3ada3: add r12, rdi
    r12 = v5291;

    // 0x180c3ada6: mov r13, rax
    r13 = v5299;

    // 0x180c3ada9: adc r13, 0
    r13 = t122;

    // 0x180c3adad: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3575;

    // 0x180c3adb1: imul r13, rsi
    r13 = v5317;

    // 0x180c3adb5: imul r12, rsi
    r12 = v5307;

    // 0x180c3adb9: sub rcx, r12
    rcx = t123;

    // 0x180c3adbc: sbb rdx, r13
    rdx = t124;

    // 0x180c3adbf: add rcx, r8
    rcx = t125;

    // 0x180c3adc2: adc rdx, rbx
    rdx = t126;

    // 0x180c3adc5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4873;

    // 0x180c3adc9: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3835;

    // 0x180c3addb: sub rdi, r12
    rdi = t127;

    // 0x180c3adde: sbb rax, r13
    rax = t128;

    // 0x180c3ade1: sub rdi, rcx
    rdi = v5390;

    // 0x180c3ade4: sbb rax, rdx
    rax = t129;

    // 0x180c3adf1: add r8, rdi
    r8 = t130;

    // 0x180c3adfe: adc rsi, rax
    rsi = t131;

    // 0x180c3ae08: mov r9, qword ptr [rbp - 0x30]
    r9 = v5091;

    // 0x180c3ae14: sub rdi, r8
    rdi = v5406;

    // 0x180c3ae17: sbb rax, rsi
    rax = t132;

    // 0x180c3ae24: add r9, rdi
    r9 = t133;

    // 0x180c3ae31: adc rdi, rax
    rdi = t134;

    // 0x180c3ae34: mov rax, qword ptr [rbp - 0x10]
    rax = v4836;

    // 0x180c3ae40: mov r15, qword ptr [rbp - 0x20]
    r15 = v5043;

    // 0x180c3ae44: add r12, r15
    r12 = t135;

    // 0x180c3ae47: adc r13, 0
    r13 = t136;

    // 0x180c3ae4b: mov rax, rbx
    rax = v5369;

    // 0x180c3ae4e: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5166;

    // 0x180c3ae59: add r12, qword ptr [rbp - 0x38]
    r12 = t137;

    // 0x180c3ae5d: adc r13, r11
    r13 = t138;

    // 0x180c3ae67: add r12, rcx
    r12 = v5542;

    // 0x180c3ae6a: adc r13, rdx
    r13 = t139;

    // 0x180c3ae6d: add r12, r8
    r12 = v5569;

    // 0x180c3ae70: adc r13, rsi
    r13 = t140;

    // 0x180c3ae73: add r12, r9
    r12 = v5585;

    // 0x180c3ae76: adc r13, rdi
    r13 = t141;

    // 0x180c3ae87: mov r12, rax
    r12 = v5527;

    // 0x180c3ae8a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2815;

    // 0x180c3ae95: mov rax, rdx
    rax = v5643;

    // 0x180c3aea8: add rcx, qword ptr [rbp - 0xc0]
    rcx = t142;

    // 0x180c3aec3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3307;

    // 0x180c3aeca: imul rcx, r8
    rcx = t143;

    // 0x180c3aece: mov rdi, rax
    rdi = v5647;

    // 0x180c3aed1: sub rdi, rcx
    rdi = t144;

    // 0x180c3aed4: add rdi, rsi
    rdi = t145;

    // 0x180c3aed7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3575;

    // 0x180c3aedb: imul rdi, rbx
    rdi = v5707;

    // 0x180c3aedf: add rdi, rcx
    rdi = t146;

    // 0x180c3aef3: sub rax, rdi
    rax = t147;

    // 0x180c3aef6: add rcx, rax
    rcx = t148;

    // 0x180c3aefc: lea rax, [rdi + r15]
    rax = t149;

    // 0x180c3af00: sub r14, rdi
    r14 = t150;

    // 0x180c3af03: mov r10, qword ptr [rbp - 0x48]
    r10 = v4322;

    // 0x180c3af0b: mov rsi, r14
    rsi = v5765;

    // 0x180c3af0e: sub rsi, rcx
    rsi = v5779;

    // 0x180c3af1b: add rdi, rsi
    rdi = t151;

    // 0x180c3af1e: add r14, qword ptr [rbp - 0x90]
    r14 = t152;

    // 0x180c3af25: add rax, rcx
    rax = v5763;

    // 0x180c3af28: sub r14, rcx
    r14 = v5799;

    // 0x180c3af2b: mov r11, qword ptr [rbp - 0x98]
    r11 = v4529;

    // 0x180c3af36: add rax, rdi
    rax = v5807;

    // 0x180c3af39: sub r14, rdi
    r14 = v5815;

    // 0x180c3af46: add rcx, r14
    rcx = t153;

    // 0x180c3af49: mov r14, qword ptr [rbp - 0x10]
    r14 = v4836;

    // 0x180c3af51: add rcx, rax
    rcx = v5829;

    // 0x180c3af6e: mov rdi, r8
    rdi = v5691;

    // 0x180c3af71: or rdi, rbx
    rdi = t154;

    // 0x180c3af74: mov rax, rdi
    rax = v5911;

    // 0x180c3af81: imul rdi, rcx
    rdi = t155;

    // 0x180c3af8f: add rcx, rdi
    rcx = t156;

    // 0x180c3af92: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t157;

    // 0x180c3af9a: sub rdi, rcx
    rdi = t158;

    // 0x180c3afa7: add rdx, rdi
    rdx = t159;

    // 0x180c3afaa: imul rdx, qword ptr [rbp - 0xa8]
    rdx = 0x0;

    // 0x180c3afbc: imul rax, rsi
    rax = t160;

    // 0x180c3afc0: sub rdi, rdx
    rdi = v5940;

    // 0x180c3afc3: add rsi, rdi
    rsi = t161;

    // 0x180c3afc6: imul rsi, r10
    rsi = 0x0;

    // 0x180c3afca: sub rdi, rsi
    rdi = v5968;

    // 0x180c3afcd: mov r10, rdi
    r10 = v5988;

    // 0x180c3afda: add rdi, r10
    rdi = t162;

    // 0x180c3afdd: imul rdi, r11
    rdi = 0x0;

    // 0x180c3afe1: sub r10, rdi
    r10 = v5996;

    // 0x180c3afee: add r8, r10
    r8 = t163;

    // 0x180c3aff1: imul r8, r14
    r8 = 0x0;

    // 0x180c3aff5: add rax, r9
    rax = t164;

    // 0x180c3aff8: add rax, rcx
    rax = t165;

    // 0x180c3affb: add rax, rdx
    rax = v6042;

    // 0x180c3affe: add rax, rsi
    rax = v6050;

    // 0x180c3b001: add rax, rdi
    rax = v6058;

    // 0x180c3b004: add rax, r8
    rax = v6066;

    // 0x180c3b011: add rcx, rax
    rcx = t166;

    // 0x180c3b014: add rcx, qword ptr [rbp - 0x18]
    rcx = t167;

    // 0x180c3b01f: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803de8ca: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v5861;

    // 0x1803de8d2: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t168;

    // 0x180399246: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x18039924b;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t169;
    *(uint8_t*)0x7fff001fee4e = t170;
    *(uint8_t*)0x7fff001fee4d = t171;
    *(uint8_t*)0x7fff001fee4c = t172;
    *(uint8_t*)0x7fff001fee4b = t173;
    *(uint8_t*)0x7fff001fee4a = t174;
    *(uint8_t*)0x7fff001fee49 = t175;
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
    *(uint8_t*)0x7fff001fee7f = t176;
    *(uint8_t*)0x7fff001fee7e = t177;
    *(uint8_t*)0x7fff001fee7d = t178;
    *(uint8_t*)0x7fff001fee7c = t179;
    *(uint8_t*)0x7fff001fee7b = t180;
    *(uint8_t*)0x7fff001fee7a = t181;
    *(uint8_t*)0x7fff001fee79 = t182;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001feebf = t190;
    *(uint8_t*)0x7fff001feebe = t191;
    *(uint8_t*)0x7fff001feebd = t192;
    *(uint8_t*)0x7fff001feebc = t193;
    *(uint8_t*)0x7fff001feebb = t194;
    *(uint8_t*)0x7fff001feeba = t195;
    *(uint8_t*)0x7fff001feeb9 = t196;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t197;
    *(uint8_t*)0x7fff001feec6 = t198;
    *(uint8_t*)0x7fff001feec5 = t199;
    *(uint8_t*)0x7fff001feec4 = t200;
    *(uint8_t*)0x7fff001feec3 = t201;
    *(uint8_t*)0x7fff001feec2 = t202;
    *(uint8_t*)0x7fff001feec1 = t203;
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
    *(uint8_t*)0x7fff001feee7 = t204;
    *(uint8_t*)0x7fff001feee6 = t205;
    *(uint8_t*)0x7fff001feee5 = t206;
    *(uint8_t*)0x7fff001feee4 = t207;
    *(uint8_t*)0x7fff001feee3 = t208;
    *(uint8_t*)0x7fff001feee2 = t209;
    *(uint8_t*)0x7fff001feee1 = t210;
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
    *(uint8_t*)0x7fff001feeff = t211;
    *(uint8_t*)0x7fff001feefe = t212;
    *(uint8_t*)0x7fff001feefd = t213;
    *(uint8_t*)0x7fff001feefc = t214;
    *(uint8_t*)0x7fff001feefb = t215;
    *(uint8_t*)0x7fff001feefa = t216;
    *(uint8_t*)0x7fff001feef9 = t217;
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
    *(uint8_t*)0x7fff001fef0f = t218;
    *(uint8_t*)0x7fff001fef0e = t219;
    *(uint8_t*)0x7fff001fef0d = t220;
    *(uint8_t*)0x7fff001fef0c = t221;
    *(uint8_t*)0x7fff001fef0b = t222;
    *(uint8_t*)0x7fff001fef0a = t223;
    *(uint8_t*)0x7fff001fef09 = t224;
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
    *(uint8_t*)0x7fff001fef37 = t225;
    *(uint8_t*)0x7fff001fef36 = t226;
    *(uint8_t*)0x7fff001fef35 = t227;
    *(uint8_t*)0x7fff001fef34 = t228;
    *(uint8_t*)0x7fff001fef33 = t229;
    *(uint8_t*)0x7fff001fef32 = t230;
    *(uint8_t*)0x7fff001fef31 = t231;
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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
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
    *(uint8_t*)0x7fff001fef7f = t239;
    *(uint8_t*)0x7fff001fef7e = t240;
    *(uint8_t*)0x7fff001fef7d = t241;
    *(uint8_t*)0x7fff001fef7c = t242;
    *(uint8_t*)0x7fff001fef7b = t243;
    *(uint8_t*)0x7fff001fef7a = t244;
    *(uint8_t*)0x7fff001fef79 = t245;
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
    *(uint8_t*)0x7fff001fefbf = t246;
    *(uint8_t*)0x7fff001fefbe = t247;
    *(uint8_t*)0x7fff001fefbd = t248;
    *(uint8_t*)0x7fff001fefbc = t249;
    *(uint8_t*)0x7fff001fefbb = t250;
    *(uint8_t*)0x7fff001fefba = t251;
    *(uint8_t*)0x7fff001fefb9 = t252;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x180399255: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180dccbfa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180dccc05: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x98e5a84675da29f1ec32cc2ac5512b4f;

    // 0x180dccc1b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180c3a58a: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c3a59d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2815;

    // 0x180c3a5be: cmp r15, rax
    *(bytes<0>*)<sym> = 0x77e8fe0485ab87d9;

    // 0x180c3a5d1: cmp r15, rax
    *(bytes<0>*)<sym> = 0x77e8fe0485ab87da;

    // 0x180c3a686: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3048;

    // 0x180c3a68d: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t253;
    *(uint8_t*)0x7fff001fed76 = t254;
    *(uint8_t*)0x7fff001fed75 = t255;
    *(uint8_t*)0x7fff001fed74 = t256;
    *(uint8_t*)0x7fff001fed73 = t257;
    *(uint8_t*)0x7fff001fed72 = t258;
    *(uint8_t*)0x7fff001fed71 = t259;
    *(uint64_t*)0x7fff001fed70 = v3063;

    // 0x180c3a6b7: cmp r8, rcx
    *(bytes<0>*)<sym> = t260;

    // 0x180c3a6c1: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3126;

    // 0x180c3a6fe: cmp r9, rcx
    *(bytes<0>*)<sym> = t261;

    // 0x180c3a704: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t262;
    *(uint8_t*)0x7fff001fee2e = t262;

    // 0x180c3a730: mov ecx, ebx
    *(bytes<0>*)<sym> = t263;

    // 0x180c3a742: cmp r8, rdx
    *(bytes<0>*)<sym> = t264;

    // 0x180c3a74d: mov dword ptr [rbp - 0x3c], edx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t265;
    *(uint32_t*)0x7fff001fedf4 = t266;

    // 0x180c3a750: movzx ecx, cl
    *(bytes<0>*)<sym> = t267;
    *(bytes<0>*)<sym> = t268;

    // 0x180c3a753: and ecx, edx
    *(bytes<0>*)<sym> = t269;

    // 0x180c3a755: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t270;
    *(uint8_t*)0x7fff001fed7e = t271;
    *(uint8_t*)0x7fff001fed7d = t272;
    *(uint8_t*)0x7fff001fed7c = t273;
    *(uint8_t*)0x7fff001fed7b = t274;
    *(uint8_t*)0x7fff001fed7a = t275;
    *(uint8_t*)0x7fff001fed79 = t276;
    *(uint64_t*)0x7fff001fed78 = v3307;

    // 0x180c3a76c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2bddff17df8f2ca;

    // 0x180c3a83a: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3555;

    // 0x180c3a844: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3575;

    // 0x180c3a890: cmp r11, rcx
    *(bytes<0>*)<sym> = t277;

    // 0x180c3a89a: movzx esi, sil
    *(bytes<0>*)<sym> = t278;
    *(bytes<0>*)<sym> = t279;

    // 0x180c3a8c0: and r11d, esi
    *(bytes<0>*)<sym> = t280;

    // 0x180c3a8c3: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t281;
    *(uint8_t*)0x7fff001fed86 = t282;
    *(uint8_t*)0x7fff001fed85 = t283;
    *(uint8_t*)0x7fff001fed84 = t284;
    *(uint8_t*)0x7fff001fed83 = t285;
    *(uint8_t*)0x7fff001fed82 = t286;
    *(uint8_t*)0x7fff001fed81 = t287;
    *(uint64_t*)0x7fff001fed80 = v3735;

    // 0x180c3a8f5: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbbdd598ba3d17f71;

    // 0x180c3a8f8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180c3a906: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbbdd598ba3d17f72;

    // 0x180c3a9c4: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2830;

    // 0x180c3a9db: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4056;

    // 0x180c3aa2e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xad7ee7002f5529aa;

    // 0x180c3aa66: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x4d;
    *(uint8_t*)0x7fff001fed96 = 0xf;
    *(uint8_t*)0x7fff001fed95 = 0xce;
    *(uint8_t*)0x7fff001fed94 = 0x3;
    *(uint8_t*)0x7fff001fed93 = 0x12;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0x22;
    *(uint64_t*)0x7fff001fed90 = v4221;

    // 0x180c3aa79: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4073;

    // 0x180c3aab5: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4322;

    // 0x180c3ab3f: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2865;

    // 0x180c3ab5e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4529;

    // 0x180c3ab80: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3843;

    // 0x180c3abb6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8c0d186ff40d3d24;

    // 0x180c3abb9: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v3835;

    // 0x180c3abca: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4663;

    // 0x180c3abd5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4676;

    // 0x180c3abe0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x98;
    *(uint8_t*)0x7fff001fedb6 = 0xe5;
    *(uint8_t*)0x7fff001fedb5 = 0xa8;
    *(uint8_t*)0x7fff001fedb4 = 0x46;
    *(uint8_t*)0x7fff001fedb3 = 0x75;
    *(uint8_t*)0x7fff001fedb2 = 0xda;
    *(uint8_t*)0x7fff001fedb1 = 0x29;
    *(uint64_t*)0x7fff001fedb0 = v4689;

    // 0x180c3abeb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xec;
    *(uint8_t*)0x7fff001fedce = 0x32;
    *(uint8_t*)0x7fff001fedcd = 0xcc;
    *(uint8_t*)0x7fff001fedcc = 0x2a;
    *(uint8_t*)0x7fff001fedcb = 0xc5;
    *(uint8_t*)0x7fff001fedca = 0x51;
    *(uint8_t*)0x7fff001fedc9 = 0x2b;
    *(uint64_t*)0x7fff001fedc8 = v4702;

    // 0x180c3ac2e: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0xb7;
    *(uint8_t*)0x7fff001feda6 = 0x41;
    *(uint8_t*)0x7fff001feda5 = 0x12;
    *(uint8_t*)0x7fff001feda4 = 0x6e;
    *(uint8_t*)0x7fff001feda3 = 0x1d;
    *(uint8_t*)0x7fff001feda2 = 0x71;
    *(uint8_t*)0x7fff001feda1 = 0x78;
    *(uint64_t*)0x7fff001feda0 = v4772;

    // 0x180c3ac73: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t288;
    *(uint8_t*)0x7fff001fee1e = t289;
    *(uint8_t*)0x7fff001fee1d = t290;
    *(uint8_t*)0x7fff001fee1c = t291;
    *(uint8_t*)0x7fff001fee1b = t292;
    *(uint8_t*)0x7fff001fee1a = t293;
    *(uint8_t*)0x7fff001fee19 = t294;
    *(uint64_t*)0x7fff001fee18 = v4873;

    // 0x180c3ac92: cmp rsi, rdx
    *(bytes<0>*)<sym> = v4905;

    // 0x180c3acda: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4836;

    // 0x180c3ad06: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0xc5;
    *(uint8_t*)0x7fff001fee12 = 0x51;
    *(uint8_t*)0x7fff001fee11 = 0x2b;
    *(uint64_t*)0x7fff001fee10 = v5043;

    // 0x180c3ad25: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5091;

    // 0x180c3ad4f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5166;

    // 0x180c3ad6a: mov ecx, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t266;

    // 0x180c3ad70: movzx ecx, cl
    *(bytes<0>*)<sym> = t295;
    *(bytes<0>*)<sym> = t296;

    // 0x180c3ad77: and esi, ecx
    *(bytes<0>*)<sym> = t297;

    // 0x180c3ad8b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t298;
    *(uint8_t*)0x7fff001fedfe = t299;
    *(uint8_t*)0x7fff001fedfd = t300;
    *(uint8_t*)0x7fff001fedfc = t301;
    *(uint8_t*)0x7fff001fedfb = t302;
    *(uint8_t*)0x7fff001fedfa = t303;
    *(uint8_t*)0x7fff001fedf9 = t304;
    *(uint64_t*)0x7fff001fedf8 = v5256;

    // 0x180c3add0: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t305;
    *(uint8_t*)0x7fff001fee46 = t306;
    *(uint8_t*)0x7fff001fee45 = t307;
    *(uint8_t*)0x7fff001fee44 = t308;
    *(uint8_t*)0x7fff001fee43 = t309;
    *(uint8_t*)0x7fff001fee42 = t310;
    *(uint8_t*)0x7fff001fee41 = t311;
    *(uint64_t*)0x7fff001fee40 = v5367;

    // 0x180c3ae01: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5020;

    // 0x180c3ae52: mov qword ptr [rax + 0x180], rbx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v5529;

    // 0x180c3ae60: mov qword ptr [rax + 0x188], r10
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v5185;

    // 0x180c3ae79: mov qword ptr [rax + 0x198], r12
    *(uint8_t*)0x7fff001fefdf = t312;
    *(uint8_t*)0x7fff001fefde = t313;
    *(uint8_t*)0x7fff001fefdd = t314;
    *(uint8_t*)0x7fff001fefdc = t315;
    *(uint8_t*)0x7fff001fefdb = t316;
    *(uint8_t*)0x7fff001fefda = t317;
    *(uint8_t*)0x7fff001fefd9 = t318;
    *(uint64_t*)0x7fff001fefd8 = v5601;

    // 0x180c3ae80: mov qword ptr [rax + 0x1a0], r13
    *(uint8_t*)0x7fff001fefe7 = t319;
    *(uint8_t*)0x7fff001fefe6 = t320;
    *(uint8_t*)0x7fff001fefe5 = t321;
    *(uint8_t*)0x7fff001fefe4 = t322;
    *(uint8_t*)0x7fff001fefe3 = t323;
    *(uint8_t*)0x7fff001fefe2 = t324;
    *(uint8_t*)0x7fff001fefe1 = t325;
    *(uint64_t*)0x7fff001fefe0 = v5609;

    // 0x180c3af54: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t326;
    *(uint8_t*)0x7fff001fefee = t327;
    *(uint8_t*)0x7fff001fefed = t328;
    *(uint8_t*)0x7fff001fefec = t329;
    *(uint8_t*)0x7fff001fefeb = t330;
    *(uint8_t*)0x7fff001fefea = t331;
    *(uint8_t*)0x7fff001fefe9 = t332;
    *(uint64_t*)0x7fff001fefe8 = v5861;

    // 0x180c3af5e: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v5880;

    // 0x180c3af66: mov qword ptr [r12 + 0x1b8], rdx
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = v5683;

    // 0x1803de8d2: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t333;
```
