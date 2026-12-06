# Devirtualized pseudocode — chain driver_1403f1df5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f1df5` |
| seed | `0x2cfd5e3f309f0cdf` |
| insns_emulated | `4000` |
| expected_insns | `863` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25dce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 856 |
| raw mem_writes | 7176 |
| stmts after lifting | 8032 |
| constant-only writes before fold | 7222 |
| constant-only writes after fold  | 7222 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 6617 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25dd0
```

## CSE common sub-expressions

```
    t1 = (v3018 * v2928)
    t2 = (v3026 ^ v3024)
    t3 = (v3030 * v3024)
    t4 = (v3041 >> 0x3c)
    t5 = (v3063 >> 0x20)
    t6 = (v3065 >> (zext<64>(extract<7:0>(v3043)) & 0x3f))
    t7 = (v3072 ^ v3037)
    t8 = (v3088 ^ v3086)
    t9 = (v3090 * v3086)
   t10 = (v3101 >> 0x3c)
   t11 = (v3110 >> 0x20)
   t12 = (v3112 >> (zext<64>(extract<7:0>(v3103)) & 0x3f))
   t13 = (v3079 * v3024)
   t14 = (v3119 ^ v3097)
   t15 = (v3130 * v3086)
   t16 = (v3137 ^ v3126)
   t17 = (v3150 ^ v3148)
   t18 = (v3163 * v3148)
   t19 = (v3174 >> 0x3c)
   t20 = (v3183 >> 0x20)
   t21 = (v3185 >> (zext<64>(extract<7:0>(v3176)) & 0x3f))
   t22 = (v3199 ^ v3141)
   t23 = (v3192 ^ v3170)
   t24 = (v3219 * v3148)
   t25 = (v3226 ^ v3126)
   t26 = (v3237 ^ v3230)
   t27 = (v3259 ^ v3257)
   t28 = (v3261 * v3257)
   t29 = (v3272 >> 0x3c)
   t30 = (v3281 >> 0x20)
   t31 = (v3283 >> (zext<64>(extract<7:0>(v3274)) & 0x3f))
   t32 = (v3290 ^ v3268)
   t33 = (v3297 * v3257)
   t34 = (v3304 ^ v3126)
   t35 = (v3315 ^ v3308)
   t36 = concat(0x0, ((v3329 == 1) ? 0x1 : 0x0))
   t37 = (v3348 ^ v3346)
   t38 = (v3350 * v3346)
   t39 = (v3361 >> 0x3c)
   t40 = (v3370 >> 0x20)
   t41 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t42 = (v3379 ^ v3357)
   t43 = (v3395 ^ v3393)
   t44 = (v3397 * v3393)
   t45 = (v3408 >> 0x3c)
   t46 = (v3417 >> 0x20)
   t47 = (v3419 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
   t48 = (v3386 * v3346)
   t49 = (v3426 ^ v3404)
   t50 = (v3437 * v3393)
   t51 = (v3433 ^ v3444)
   t52 = (v3457 ^ v3455)
   t53 = (v3459 * v3455)
   t54 = (v3470 >> 0x3c)
   t55 = (v3479 >> 0x20)
   t56 = (v3481 >> (zext<64>(extract<7:0>(v3472)) & 0x3f))
   t57 = (v3495 ^ v3448)
   t58 = (v3488 ^ v3466)
   t59 = (v3504 * v3455)
   t60 = (v3511 ^ v3444)
   t61 = (v3533 ^ v3515)
   t62 = (v3535 | v3497)
   t63 = (v3551 ^ v3549)
   t64 = (v3553 * v3549)
   t65 = (v3564 >> 0x3c)
   t66 = (v3573 >> 0x20)
   t67 = (v3575 >> (zext<64>(extract<7:0>(v3566)) & 0x3f))
   t68 = (v3582 ^ v3560)
   t69 = (v3589 * v3549)
   t70 = (v3596 ^ v3444)
   t71 = (v3607 ^ v3600)
   t72 = (v3609 | v3542)
   t73 = concat(0x0, ((v3641 == 1) ? 0x1 : 0x0))
   t74 = (v3686 ^ v3684)
   t75 = (v3688 * v3684)
   t76 = (v3699 >> 0x3c)
   t77 = (v3708 >> 0x20)
   t78 = (v3710 >> (zext<64>(extract<7:0>(v3701)) & 0x3f))
   t79 = (v3717 ^ v3695)
   t80 = (v3724 * v3684)
   t81 = (v3737 ^ v3735)
   t82 = (v3739 * v3735)
   t83 = (v3750 >> 0x3c)
   t84 = (v3759 >> 0x20)
   t85 = (v3761 >> (zext<64>(extract<7:0>(v3752)) & 0x3f))
   t86 = (v3768 ^ v3746)
   t87 = (v3775 * v3735)
   t88 = (v3731 ^ v3782)
   t89 = (v3795 ^ v3793)
   t90 = (v3797 * v3793)
   t91 = (v3808 >> 0x3c)
   t92 = (v3817 >> 0x20)
   t93 = (v3819 >> (zext<64>(extract<7:0>(v3810)) & 0x3f))
   t94 = (v3833 ^ v3786)
   t95 = (v3826 ^ v3804)
   t96 = (v3842 * v3793)
   t97 = (v3849 ^ v3782)
   t98 = (v3871 ^ v3853)
   t99 = (v3873 | v3835)
  t100 = (v3889 ^ v3887)
  t101 = (v3891 * v3887)
  t102 = (v3902 >> 0x3c)
  t103 = (v3911 >> 0x20)
  t104 = (v3913 >> (zext<64>(extract<7:0>(v3904)) & 0x3f))
  t105 = (v3920 ^ v3898)
  t106 = (v3927 * v3887)
  t107 = (v3934 ^ v3782)
  t108 = (v3945 ^ v3938)
  t109 = (v3947 | v3880)
  t110 = concat(0x0, ((v3968 == 1) ? 0x1 : 0x0))
  t111 = (v3324 | v3239)
  t112 = (v4105 | v3201)
  t113 = concat(0x5f8f3b, ((v4117 == 0) ? 0x1 : 0x0))
  t114 = concat(0x5f8f3b, (((v4117 == 0) ? 0x1 : 0x0) | 0x1))
  t115 = zext<?>(v4129)
  t116 = zext<?>(v4132)
  t117 = (v4158 * v4140)
  t118 = (v4164 + v4160)
  t119 = (v4174 * v2059)
  t120 = (v4938 | v3201)
  t121 = concat(0xea9185cd8705ad, ((v4945 == 1) ? 0x1 : 0x0))
  t122 = (v5046 ^ v5044)
  t123 = (v5048 * v5044)
  t124 = (v5059 >> 0x3c)
  t125 = (v5068 >> 0x20)
  t126 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
  t127 = (v5077 ^ v5055)
  t128 = (v5084 * v5044)
  t129 = (v5091 ^ v3126)
  t130 = (v5131 + v5123)
  t131 = (v5147 ^ v5145)
  t132 = (v5149 * v5145)
  t133 = (v5160 >> 0x3c)
  t134 = (v5169 >> 0x20)
  t135 = (v5171 >> (zext<64>(extract<7:0>(v5162)) & 0x3f))
  t136 = (v5178 ^ v5156)
  t137 = (v5193 * v5145)
  t138 = (v5200 ^ v3444)
  t139 = (v3344 ^ v5241)
  t140 = (v5243 * v5241)
  t141 = (v5254 >> 0x3c)
  t142 = (v5263 >> 0x20)
  t143 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
  t144 = (v5279 + v5233)
  t145 = (v5272 ^ v5250)
  t146 = (v5289 * v5241)
  t147 = (v5296 ^ v3782)
  t148 = (v5382 + v5374)
  t149 = (v5630 - v5003)
  t150 = (v6695 * v2928)
  t151 = (v6697 * v4140)
  t152 = (v6701 + v3028)
  t153 = (v6772 - v6770)
  t154 = (v6782 + v6774)
  t155 = (v6820 - v6796)
  t156 = (v6870 + v6868)
  t157 = (v7283 * v7281)
  t158 = (v7289 >> 0x20)
  t159 = (v7298 >> 0x3c)
  t160 = (v7291 >> (zext<64>(extract<7:0>(v7300)) & 0x3f))
  t161 = (v7307 ^ v7285)
  t162 = (v7316 * v7281)
  t163 = (v7323 ^ v7277)
  t164 = (v7348 * v7327)
  t165 = -(v7350)
  t166 = (v7366 * v7327)
  t167 = (v7372 ^ v7277)
  t168 = (v7374 ^ v7368)
  t169 = (v7388 * v7327)
  t170 = (v7394 - v7390)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2050)
  t179 = extract<55:48>(v2050)
  t180 = extract<47:40>(v2050)
  t181 = extract<39:32>(v2050)
  t182 = extract<31:24>(v2050)
  t183 = extract<23:16>(v2050)
  t184 = extract<15:8>(v2050)
  t185 = extract<63:56>(v2054)
  t186 = extract<55:48>(v2054)
  t187 = extract<47:40>(v2054)
  t188 = extract<39:32>(v2054)
  t189 = extract<31:24>(v2054)
  t190 = extract<23:16>(v2054)
  t191 = extract<15:8>(v2054)
  t192 = extract<63:56>(v2058)
  t193 = extract<55:48>(v2058)
  t194 = extract<47:40>(v2058)
  t195 = extract<39:32>(v2058)
  t196 = extract<31:24>(v2058)
  t197 = extract<23:16>(v2058)
  t198 = extract<15:8>(v2058)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2051)
  t207 = extract<55:48>(v2051)
  t208 = extract<47:40>(v2051)
  t209 = extract<39:32>(v2051)
  t210 = extract<31:24>(v2051)
  t211 = extract<23:16>(v2051)
  t212 = extract<15:8>(v2051)
  t213 = extract<63:56>(v2053)
  t214 = extract<55:48>(v2053)
  t215 = extract<47:40>(v2053)
  t216 = extract<39:32>(v2053)
  t217 = extract<31:24>(v2053)
  t218 = extract<23:16>(v2053)
  t219 = extract<15:8>(v2053)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2057)
  t228 = extract<55:48>(v2057)
  t229 = extract<47:40>(v2057)
  t230 = extract<39:32>(v2057)
  t231 = extract<31:24>(v2057)
  t232 = extract<23:16>(v2057)
  t233 = extract<15:8>(v2057)
  t234 = extract<63:56>(v2403)
  t235 = extract<55:48>(v2403)
  t236 = extract<47:40>(v2403)
  t237 = extract<39:32>(v2403)
  t238 = extract<31:24>(v2403)
  t239 = extract<23:16>(v2403)
  t240 = extract<15:8>(v2403)
  t241 = extract<63:56>(v2059)
  t242 = extract<55:48>(v2059)
  t243 = extract<47:40>(v2059)
  t244 = extract<39:32>(v2059)
  t245 = extract<31:24>(v2059)
  t246 = extract<23:16>(v2059)
  t247 = extract<15:8>(v2059)
  t248 = extract<63:56>(v2049)
  t249 = extract<55:48>(v2049)
  t250 = extract<47:40>(v2049)
  t251 = extract<39:32>(v2049)
  t252 = extract<31:24>(v2049)
  t253 = extract<23:16>(v2049)
  t254 = extract<15:8>(v2049)
  t255 = extract<63:56>(v2928)
  t256 = extract<55:48>(v2928)
  t257 = extract<47:40>(v2928)
  t258 = extract<39:32>(v2928)
  t259 = extract<31:24>(v2928)
  t260 = extract<23:16>(v2928)
  t261 = extract<15:8>(v2928)
  t262 = extract<63:56>(v3028)
  t263 = extract<55:48>(v3028)
  t264 = extract<47:40>(v3028)
  t265 = extract<39:32>(v3028)
  t266 = extract<31:24>(v3028)
  t267 = extract<23:16>(v3028)
  t268 = extract<15:8>(v3028)
  t269 = extract<63:56>(v3201)
  t270 = extract<55:48>(v3201)
  t271 = extract<47:40>(v3201)
  t272 = extract<39:32>(v3201)
  t273 = extract<31:24>(v3201)
  t274 = extract<23:16>(v3201)
  t275 = extract<15:8>(v3201)
  t276 = extract<63:56>(v3239)
  t277 = extract<55:48>(v3239)
  t278 = extract<47:40>(v3239)
  t279 = extract<39:32>(v3239)
  t280 = extract<31:24>(v3239)
  t281 = extract<23:16>(v3239)
  t282 = extract<15:8>(v3239)
  t283 = extract<63:56>(v3444)
  t284 = extract<55:48>(v3444)
  t285 = extract<47:40>(v3444)
  t286 = extract<39:32>(v3444)
  t287 = extract<31:24>(v3444)
  t288 = extract<23:16>(v3444)
  t289 = extract<15:8>(v3444)
  t290 = extract<63:56>(v3782)
  t291 = extract<55:48>(v3782)
  t292 = extract<47:40>(v3782)
  t293 = extract<39:32>(v3782)
  t294 = extract<31:24>(v3782)
  t295 = extract<23:16>(v3782)
  t296 = extract<15:8>(v3782)
  t297 = (((v4117 == 0) ? 0x1 : 0x0) | 0x1)
  t298 = zext<?>(v4128)
  t299 = (v4129 & 0x1)
  t300 = extract<63:56>(v4140)
  t301 = extract<55:48>(v4140)
  t302 = extract<47:40>(v4140)
  t303 = extract<39:32>(v4140)
  t304 = extract<31:24>(v4132)
  t305 = extract<23:16>(v4132)
  t306 = extract<15:8>(v4132)
  t307 = extract<63:56>(v4737)
  t308 = extract<55:48>(v4737)
  t309 = extract<47:40>(v4737)
  t310 = extract<39:32>(v4737)
  t311 = extract<31:24>(v4737)
  t312 = extract<23:16>(v4737)
  t313 = extract<15:8>(v4737)
  t314 = extract<63:56>(v4962)
  t315 = extract<55:48>(v4962)
  t316 = extract<47:40>(v4962)
  t317 = extract<39:32>(v4962)
  t318 = extract<31:24>(v4962)
  t319 = extract<23:16>(v4962)
  t320 = extract<15:8>(v4962)
  t321 = extract<63:56>(v4975)
  t322 = extract<55:48>(v4975)
  t323 = extract<47:40>(v4975)
  t324 = extract<39:32>(v4975)
  t325 = extract<31:24>(v4975)
  t326 = extract<23:16>(v4975)
  t327 = extract<15:8>(v4975)
  t328 = extract<63:56>(v4990)
  t329 = extract<55:48>(v4990)
  t330 = extract<47:40>(v4990)
  t331 = extract<39:32>(v4990)
  t332 = extract<31:24>(v4990)
  t333 = extract<23:16>(v4990)
  t334 = extract<15:8>(v4990)
  t335 = extract<63:56>(v5005)
  t336 = extract<55:48>(v5005)
  t337 = extract<47:40>(v5005)
  t338 = extract<39:32>(v5005)
  t339 = extract<31:24>(v5005)
  t340 = extract<23:16>(v5005)
  t341 = extract<15:8>(v5005)
  t342 = extract<63:56>(v5095)
  t343 = extract<55:48>(v5095)
  t344 = extract<47:40>(v5095)
  t345 = extract<39:32>(v5095)
  t346 = extract<31:24>(v5095)
  t347 = extract<23:16>(v5095)
  t348 = extract<15:8>(v5095)
  t349 = extract<63:56>(v5300)
  t350 = extract<55:48>(v5300)
  t351 = extract<47:40>(v5300)
  t352 = extract<39:32>(v5300)
  t353 = extract<31:24>(v5300)
  t354 = extract<23:16>(v5300)
  t355 = extract<15:8>(v5300)
  t356 = extract<63:56>(v5675)
  t357 = extract<55:48>(v5675)
  t358 = extract<47:40>(v5675)
  t359 = extract<39:32>(v5675)
  t360 = extract<31:24>(v5675)
  t361 = extract<23:16>(v5675)
  t362 = extract<15:8>(v5675)
  t363 = extract<63:56>(v6173)
  t364 = extract<55:48>(v6173)
  t365 = extract<47:40>(v6173)
  t366 = extract<39:32>(v6173)
  t367 = extract<31:24>(v6173)
  t368 = extract<23:16>(v6173)
  t369 = extract<15:8>(v6173)
  t370 = extract<63:56>(v6372)
  t371 = extract<55:48>(v6372)
  t372 = extract<47:40>(v6372)
  t373 = extract<39:32>(v6372)
  t374 = extract<31:24>(v6372)
  t375 = extract<23:16>(v6372)
  t376 = extract<15:8>(v6372)
  t377 = extract<63:56>(v6705)
  t378 = extract<55:48>(v6705)
  t379 = extract<47:40>(v6705)
  t380 = extract<39:32>(v6705)
  t381 = extract<31:24>(v6705)
  t382 = extract<23:16>(v6705)
  t383 = extract<15:8>(v6705)
  t384 = extract<63:56>(v6724)
  t385 = extract<55:48>(v6724)
  t386 = extract<47:40>(v6724)
  t387 = extract<39:32>(v6724)
  t388 = extract<31:24>(v6724)
  t389 = extract<23:16>(v6724)
  t390 = extract<15:8>(v6724)
  t391 = extract<63:56>(v7155)
  t392 = extract<55:48>(v7155)
  t393 = extract<47:40>(v7155)
  t394 = extract<39:32>(v7155)
  t395 = extract<31:24>(v7155)
  t396 = extract<23:16>(v7155)
  t397 = extract<15:8>(v7155)
  t398 = extract<63:56>(v7163)
  t399 = extract<55:48>(v7163)
  t400 = extract<47:40>(v7163)
  t401 = extract<39:32>(v7163)
  t402 = extract<31:24>(v7163)
  t403 = extract<23:16>(v7163)
  t404 = extract<15:8>(v7163)
  t405 = extract<63:56>(v7195)
  t406 = extract<55:48>(v7195)
  t407 = extract<47:40>(v7195)
  t408 = extract<39:32>(v7195)
  t409 = extract<31:24>(v7195)
  t410 = extract<23:16>(v7195)
  t411 = extract<15:8>(v7195)
  t412 = extract<63:56>(v7193)
  t413 = extract<55:48>(v7193)
  t414 = extract<47:40>(v7193)
  t415 = extract<39:32>(v7193)
  t416 = extract<31:24>(v7193)
  t417 = extract<23:16>(v7193)
  t418 = extract<15:8>(v7193)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428b333d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417cd999: mov rbp, rsp
    rbp = v2770;

    // 0x1417cd9a3: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1417cd9e0: mov rsi, rcx
    rsi = v2850;

    // 0x1417cd9ea: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1417cda2e: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1417cda47: mov rax, r11
    rax = v2943;

    // 0x1417cda4d: sub rax, rcx
    rax = v2953;

    // 0x1417cda64: add r9, rcx
    r9 = v2983;

    // 0x1417cda67: add r9, rsi
    r9 = v2991;

    // 0x1417cda78: imul rcx, r8
    rcx = t1;

    // 0x1417cda86: mov rsi, rcx
    rsi = v3020;

    // 0x1417cda89: mov rdi, rcx
    rdi = v3020;

    // 0x1417cda8c: xor rsi, rax
    rsi = t2;

    // 0x1417cda8f: imul rsi, rax
    rsi = t3;

    // 0x1417cda93: mov rcx, rsi
    rcx = v3037;

    // 0x1417cda96: shr rcx, 0x3c
    rcx = t4;

    // 0x1417cda9a: mov rbx, r12
    rbx = v2673;

    // 0x1417cdaa1: mov r12, rsi
    r12 = v3037;

    // 0x1417cdaa4: shr r12, 0x20
    r12 = t5;

    // 0x1417cdaa8: shr r12, cl
    r12 = t6;

    // 0x1417cdaab: xor r12, rsi
    r12 = t7;

    // 0x1417cdab8: mov r10, rdi
    r10 = v3028;

    // 0x1417cdabb: xor r10, r8
    r10 = t8;

    // 0x1417cdabe: imul r10, r8
    r10 = t9;

    // 0x1417cdac2: mov rcx, r10
    rcx = v3097;

    // 0x1417cdac5: shr rcx, 0x3c
    rcx = t10;

    // 0x1417cdac9: mov rsi, r10
    rsi = v3097;

    // 0x1417cdacc: shr rsi, 0x20
    rsi = t11;

    // 0x1417cdad0: shr rsi, cl
    rsi = t12;

    // 0x1417cdad3: imul r12, rax
    r12 = t13;

    // 0x1417cdad7: xor rsi, r10
    rsi = t14;

    // 0x1417cdada: imul rsi, r8
    rsi = t15;

    // 0x1417cdade: xor rsi, r12
    rsi = t16;

    // 0x1417cdaeb: mov r8, rdi
    r8 = v3028;

    // 0x1417cdaf5: xor r8, rax
    r8 = t17;

    // 0x1417cdaf8: imul r8, rax
    r8 = t18;

    // 0x1417cdafc: mov rcx, r8
    rcx = v3170;

    // 0x1417cdaff: shr rcx, 0x3c
    rcx = t19;

    // 0x1417cdb03: mov r10, r8
    r10 = v3170;

    // 0x1417cdb06: shr r10, 0x20
    r10 = t20;

    // 0x1417cdb0a: shr r10, cl
    r10 = t21;

    // 0x1417cdb17: xor rcx, rsi
    rcx = t22;

    // 0x1417cdb1e: xor r10, r8
    r10 = t23;

    // 0x1417cdb21: imul r10, rax
    r10 = t24;

    // 0x1417cdb25: xor r10, r12
    r10 = t25;

    // 0x1417cdb32: xor r9, r10
    r9 = t26;

    // 0x1417cdb43: mov rsi, rdi
    rsi = v3028;

    // 0x1417cdb46: xor rsi, rax
    rsi = t27;

    // 0x1417cdb49: imul rsi, rax
    rsi = t28;

    // 0x1417cdb4d: mov rcx, rsi
    rcx = v3268;

    // 0x1417cdb50: shr rcx, 0x3c
    rcx = t29;

    // 0x1417cdb54: mov r8, rsi
    r8 = v3268;

    // 0x1417cdb57: shr r8, 0x20
    r8 = t30;

    // 0x1417cdb5b: shr r8, cl
    r8 = t31;

    // 0x1417cdb5e: xor r8, rsi
    r8 = t32;

    // 0x1417cdb61: imul r8, rax
    r8 = t33;

    // 0x1417cdb65: xor r8, r12
    r8 = t34;

    // 0x1417cdb74: xor r10, r8
    r10 = t35;

    // 0x1417cdb77: sete al
    rax = t36;

    // 0x1417cdb7e: mov rbx, qword ptr [rbx + 0x88]
    rbx = v2058;

    // 0x1417cdb8f: mov r8, rbx
    r8 = v3344;

    // 0x1417cdb92: xor r8, rsi
    r8 = t37;

    // 0x1417cdb95: imul r8, rsi
    r8 = t38;

    // 0x1417cdb99: mov rcx, r8
    rcx = v3357;

    // 0x1417cdb9c: shr rcx, 0x3c
    rcx = t39;

    // 0x1417cdba0: mov rax, r8
    rax = v3357;

    // 0x1417cdba3: shr rax, 0x20
    rax = t40;

    // 0x1417cdba7: shr rax, cl
    rax = t41;

    // 0x1417cdbaa: xor rax, r8
    rax = t42;

    // 0x1417cdbb7: mov r14, rbx
    r14 = v3344;

    // 0x1417cdbba: xor r14, r8
    r14 = t43;

    // 0x1417cdbbd: imul r14, r8
    r14 = t44;

    // 0x1417cdbc1: mov rcx, r14
    rcx = v3404;

    // 0x1417cdbc4: shr rcx, 0x3c
    rcx = t45;

    // 0x1417cdbc8: mov rdi, r14
    rdi = v3404;

    // 0x1417cdbcb: shr rdi, 0x20
    rdi = t46;

    // 0x1417cdbcf: shr rdi, cl
    rdi = t47;

    // 0x1417cdbd2: imul rax, rsi
    rax = t48;

    // 0x1417cdbd6: xor rdi, r14
    rdi = t49;

    // 0x1417cdbd9: imul rdi, r8
    rdi = t50;

    // 0x1417cdbdd: xor rax, rdi
    rax = t51;

    // 0x1417cdbea: mov r8, rbx
    r8 = v3344;

    // 0x1417cdbed: xor r8, rsi
    r8 = t52;

    // 0x1417cdbf0: imul r8, rsi
    r8 = t53;

    // 0x1417cdbf4: mov rcx, r8
    rcx = v3466;

    // 0x1417cdbf7: shr rcx, 0x3c
    rcx = t54;

    // 0x1417cdbfb: mov r14, r8
    r14 = v3466;

    // 0x1417cdbfe: shr r14, 0x20
    r14 = t55;

    // 0x1417cdc02: shr r14, cl
    r14 = t56;

    // 0x1417cdc0f: xor rcx, rax
    rcx = t57;

    // 0x1417cdc12: xor r14, r8
    r14 = t58;

    // 0x1417cdc15: imul r14, rsi
    r14 = t59;

    // 0x1417cdc19: xor r14, rdi
    r14 = t60;

    // 0x1417cdc2a: xor rax, r14
    rax = t61;

    // 0x1417cdc2d: or rax, rcx
    rax = t62;

    // 0x1417cdc3a: mov r8, rbx
    r8 = v3344;

    // 0x1417cdc3d: xor r8, rsi
    r8 = t63;

    // 0x1417cdc40: imul r8, rsi
    r8 = t64;

    // 0x1417cdc44: mov rcx, r8
    rcx = v3560;

    // 0x1417cdc47: shr rcx, 0x3c
    rcx = t65;

    // 0x1417cdc4b: mov r14, r8
    r14 = v3560;

    // 0x1417cdc4e: shr r14, 0x20
    r14 = t66;

    // 0x1417cdc52: shr r14, cl
    r14 = t67;

    // 0x1417cdc55: xor r14, r8
    r14 = t68;

    // 0x1417cdc58: imul r14, rsi
    r14 = t69;

    // 0x1417cdc5c: xor r14, rdi
    r14 = t70;

    // 0x1417cdc69: xor rcx, r14
    rcx = t71;

    // 0x1417cdc6c: mov rsi, r15
    rsi = v2926;

    // 0x1417cdc76: or rcx, rax
    rcx = t72;

    // 0x1417cdc7e: sete al
    rax = t73;

    // 0x1417cdca3: mov r14, rbx
    r14 = v3344;

    // 0x1417cdca6: xor r14, r8
    r14 = t74;

    // 0x1417cdca9: imul r14, r8
    r14 = t75;

    // 0x1417cdcad: mov rcx, r14
    rcx = v3695;

    // 0x1417cdcb0: shr rcx, 0x3c
    rcx = t76;

    // 0x1417cdcb4: mov rsi, r14
    rsi = v3695;

    // 0x1417cdcb7: shr rsi, 0x20
    rsi = t77;

    // 0x1417cdcbb: shr rsi, cl
    rsi = t78;

    // 0x1417cdcbe: xor rsi, r14
    rsi = t79;

    // 0x1417cdcc1: imul rsi, r8
    rsi = t80;

    // 0x1417cdccf: mov r8, rbx
    r8 = v3344;

    // 0x1417cdcd2: xor r8, r14
    r8 = t81;

    // 0x1417cdcd5: imul r8, r14
    r8 = t82;

    // 0x1417cdcd9: mov rcx, r8
    rcx = v3746;

    // 0x1417cdcdc: shr rcx, 0x3c
    rcx = t83;

    // 0x1417cdce0: mov rdi, r8
    rdi = v3746;

    // 0x1417cdce3: shr rdi, 0x20
    rdi = t84;

    // 0x1417cdce7: shr rdi, cl
    rdi = t85;

    // 0x1417cdcea: xor rdi, r8
    rdi = t86;

    // 0x1417cdced: imul rdi, r14
    rdi = t87;

    // 0x1417cdcf1: xor rsi, rdi
    rsi = t88;

    // 0x1417cdcfe: mov r13, rbx
    r13 = v3344;

    // 0x1417cdd01: xor r13, r8
    r13 = t89;

    // 0x1417cdd04: imul r13, r8
    r13 = t90;

    // 0x1417cdd08: mov rcx, r13
    rcx = v3804;

    // 0x1417cdd0b: shr rcx, 0x3c
    rcx = t91;

    // 0x1417cdd0f: mov r14, r13
    r14 = v3804;

    // 0x1417cdd12: shr r14, 0x20
    r14 = t92;

    // 0x1417cdd16: shr r14, cl
    r14 = t93;

    // 0x1417cdd23: xor rcx, rsi
    rcx = t94;

    // 0x1417cdd26: xor r14, r13
    r14 = t95;

    // 0x1417cdd29: imul r14, r8
    r14 = t96;

    // 0x1417cdd2d: xor r14, rdi
    r14 = t97;

    // 0x1417cdd41: xor rsi, r14
    rsi = t98;

    // 0x1417cdd44: or rsi, rcx
    rsi = t99;

    // 0x1417cdd51: mov r14, rbx
    r14 = v3344;

    // 0x1417cdd54: xor r14, r8
    r14 = t100;

    // 0x1417cdd57: imul r14, r8
    r14 = t101;

    // 0x1417cdd5b: mov rcx, r14
    rcx = v3898;

    // 0x1417cdd5e: shr rcx, 0x3c
    rcx = t102;

    // 0x1417cdd62: mov r13, r14
    r13 = v3898;

    // 0x1417cdd65: shr r13, 0x20
    r13 = t103;

    // 0x1417cdd69: shr r13, cl
    r13 = t104;

    // 0x1417cdd6c: xor r13, r14
    r13 = t105;

    // 0x1417cdd6f: imul r13, r8
    r13 = t106;

    // 0x1417cdd73: xor r13, rdi
    r13 = t107;

    // 0x1417cdd80: xor rcx, r13
    rcx = t108;

    // 0x1417cdd89: or rcx, rsi
    rcx = t109;

    // 0x1417cdd91: sete cl
    rcx = t110;

    // 0x1417cddad: mov r8, qword ptr [rbp - 0x50]
    r8 = v3647;

    // 0x1417cddb1: or r8, rsi
    r8 = v4005;

    // 0x1417cddbb: mov rsi, rcx
    rsi = v3974;

    // 0x1417cddbe: or rsi, rax
    rsi = v3992;

    // 0x1417cddc1: or rsi, r8
    rsi = v4020;

    // 0x1417cddc4: mov rdi, rsi
    rdi = v4047;

    // 0x1417cddd5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x1417cdde4: or r10, r9
    r10 = t111;

    // 0x1417cdde7: or r10, qword ptr [rbp - 0x10]
    r10 = t112;

    // 0x1417cddeb: setne al
    rax = t113;

    // 0x1417cddee: or al, cl
    rax = t114;

    // 0x1417cddf0: movzx ecx, al
    rcx = t115;

    // 0x1417cddf3: and ecx, esi
    rcx = t116;

    // 0x1417cddf5: or rcx, rdi
    rcx = v4133;

    // 0x1417cde09: imul rax, rcx
    rax = t117;

    // 0x1417cde17: add rcx, rax
    rcx = t118;

    // 0x1417cde1a: mov r15, rcx
    r15 = v4166;

    // 0x1417cde47: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2850;

    // 0x1417cde55: sub r11, rcx
    r11 = v4218;

    // 0x1417cde65: mov r8, qword ptr [rbp - 0x90]
    r8 = v2865;

    // 0x1417cde6f: add rsi, rcx
    rsi = v4246;

    // 0x1417cde72: mov r11, qword ptr [rbp - 0x18]
    r11 = v2926;

    // 0x1417cde7a: add rsi, rax
    rsi = v4254;

    // 0x1417cdebc: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x1417cdec0: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x1417cdec7: sub r10, rcx
    r10 = v4329;

    // 0x1417cdee1: add rdi, rcx
    rdi = v4371;

    // 0x1417cdee4: add rdi, rsi
    rdi = v4379;

    // 0x1417cdef8: mov rax, rdx
    rax = v2792;

    // 0x1417cdf2f: mov rdi, rdx
    rdi = v4465;

    // 0x1417cdf36: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x1417cdf47: mov rsi, rcx
    rsi = v4479;

    // 0x1417cdf4a: mov r10, rcx
    r10 = v4479;

    // 0x1417cdf4d: xor rsi, rdx
    rsi = v4481;

    // 0x1417cdf54: mov rcx, rsi
    rcx = v4494;

    // 0x1417cdf5b: mov r8, rsi
    r8 = v4494;

    // 0x1417cdf65: add rdi, rax
    rdi = v4473;

    // 0x1417cdf76: mov r11, r8
    r11 = v4549;

    // 0x1417cdf83: mov rsi, r10
    rsi = v4485;

    // 0x1417cdf86: mov rdx, r10
    rdx = v4485;

    // 0x1417cdf89: xor rsi, rdi
    rsi = v4555;

    // 0x1417cdf90: mov rcx, rsi
    rcx = v4568;

    // 0x1417cdf97: mov rax, rsi
    rax = v4568;

    // 0x1417cdfae: xor r10, r8
    r10 = v4604;

    // 0x1417cdfb5: mov rcx, r10
    rcx = v4613;

    // 0x1417cdfbc: mov rsi, r10
    rsi = v4613;

    // 0x1417cdfde: mov r8, rdx
    r8 = v4559;

    // 0x1417cdfe1: mov rdi, rdx
    rdi = v4559;

    // 0x1417cdfeb: xor r8, r9
    r8 = v4664;

    // 0x1417cdff2: mov rcx, r8
    rcx = v4688;

    // 0x1417cdff9: mov r10, r8
    r10 = v4688;

    // 0x1417ce017: imul r15, qword ptr [r13 + 0x158]
    r15 = t119;

    // 0x1417ce05f: xor rdi, r8
    rdi = v4812;

    // 0x1417ce066: mov rcx, rdi
    rcx = v4821;

    // 0x1417ce06d: mov r11, rdi
    r11 = v4821;

    // 0x1417ce0a0: mov rax, qword ptr [rbp - 0x28]
    rax = v2792;

    // 0x1417ce0b5: sub rdx, rsi
    rdx = v4924;

    // 0x1417ce0bc: mov rax, qword ptr [rbp - 0x20]
    rax = v3239;

    // 0x1417ce0c0: or rax, qword ptr [rbp - 0x10]
    rax = t120;

    // 0x1417ce0c4: mov rax, r13
    rax = v4337;

    // 0x1417ce0c7: mov rdi, qword ptr [r13]
    rdi = v2710;

    // 0x1417ce0d2: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x1417ce0da: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x1417ce0e6: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1417ce0f1: mov r11, qword ptr [rax + 0x150]
    r11 = v2403;

    // 0x1417ce0f8: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1417ce110: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2999;

    // 0x1417ce118: sete al
    rax = t121;

    // 0x1417ce122: mov r10, qword ptr [rbp - 0x48]
    r10 = v3331;

    // 0x1417ce133: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3028;

    // 0x1417ce13a: xor r8, rax
    r8 = t122;

    // 0x1417ce13d: imul r8, rax
    r8 = t123;

    // 0x1417ce141: mov rcx, r8
    rcx = v5055;

    // 0x1417ce144: shr rcx, 0x3c
    rcx = t124;

    // 0x1417ce148: mov r9, r8
    r9 = v5055;

    // 0x1417ce14b: shr r9, 0x20
    r9 = t125;

    // 0x1417ce14f: shr r9, cl
    r9 = t126;

    // 0x1417ce152: xor r9, r8
    r9 = t127;

    // 0x1417ce155: imul r9, rax
    r9 = t128;

    // 0x1417ce159: xor r9, r12
    r9 = t129;

    // 0x1417ce160: add rdx, rsi
    rdx = v4900;

    // 0x1417ce163: mov rcx, r9
    rcx = v5095;

    // 0x1417ce166: sub rcx, rdx
    rcx = v5121;

    // 0x1417ce173: add rax, rcx
    rax = t130;

    // 0x1417ce184: mov r8, rbx
    r8 = v3344;

    // 0x1417ce187: xor r8, rsi
    r8 = t131;

    // 0x1417ce18a: imul r8, rsi
    r8 = t132;

    // 0x1417ce18e: mov rcx, r8
    rcx = v5156;

    // 0x1417ce191: shr rcx, 0x3c
    rcx = t133;

    // 0x1417ce195: mov r12, r8
    r12 = v5156;

    // 0x1417ce198: shr r12, 0x20
    r12 = t134;

    // 0x1417ce19c: shr r12, cl
    r12 = t135;

    // 0x1417ce19f: add rax, rdx
    rax = v5113;

    // 0x1417ce1a2: xor r12, r8
    r12 = t136;

    // 0x1417ce1a5: imul r12, rsi
    r12 = t137;

    // 0x1417ce1a9: xor r12, qword ptr [rbp - 0x38]
    r12 = t138;

    // 0x1417ce1b7: sub rdx, rax
    rdx = v5211;

    // 0x1417ce1c2: sub r12, rax
    r12 = v5204;

    // 0x1417ce1c5: sub r12, rdx
    r12 = v5225;

    // 0x1417ce1d2: xor rbx, rsi
    rbx = t139;

    // 0x1417ce1d5: imul rbx, rsi
    rbx = t140;

    // 0x1417ce1d9: mov rcx, rbx
    rcx = v5250;

    // 0x1417ce1dc: shr rcx, 0x3c
    rcx = t141;

    // 0x1417ce1e0: mov r8, rbx
    r8 = v5250;

    // 0x1417ce1e3: shr r8, 0x20
    r8 = t142;

    // 0x1417ce1e7: shr r8, cl
    r8 = t143;

    // 0x1417ce1f4: add rcx, r12
    rcx = t144;

    // 0x1417ce1f7: xor r8, rbx
    r8 = t145;

    // 0x1417ce1fa: imul r8, rsi
    r8 = t146;

    // 0x1417ce1fe: xor r8, qword ptr [rbp - 0xb0]
    r8 = t147;

    // 0x1417ce212: add r14, rax
    r14 = v5185;

    // 0x1417ce215: mov rsi, r8
    rsi = v5300;

    // 0x1417ce218: sub rsi, rax
    rsi = v5332;

    // 0x1417ce21b: sub rsi, rdx
    rsi = v5334;

    // 0x1417ce21e: sub rsi, rcx
    rsi = v5342;

    // 0x1417ce22b: sub rax, r14
    rax = v5358;

    // 0x1417ce22e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3992;

    // 0x1417ce236: sub rsi, rax
    rsi = v5350;

    // 0x1417ce243: add rcx, rsi
    rcx = t148;

    // 0x1417ce246: add r14, rdi
    r14 = v4949;

    // 0x1417ce249: add r14, rax
    r14 = v5392;

    // 0x1417ce24c: mov r8, qword ptr [rbp - 0x70]
    r8 = v3974;

    // 0x1417ce254: add r14, rcx
    r14 = v5400;

    // 0x1417ce261: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2792;

    // 0x1417ce26a: mov rsi, rdx
    rsi = v5424;

    // 0x1417ce273: mov rdx, r15
    rdx = v5022;

    // 0x1417ce27b: mov r12, qword ptr [rbp - 0x18]
    r12 = v4962;

    // 0x1417ce27f: sub r12, rdx
    r12 = v5463;

    // 0x1417ce282: mov rsi, r12
    rsi = v5465;

    // 0x1417ce285: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4882;

    // 0x1417ce293: mov rdi, r15
    rdi = v5022;

    // 0x1417ce299: sub rdi, rdx
    rdi = v5498;

    // 0x1417ce2a0: sub rdi, rsi
    rdi = v5505;

    // 0x1417ce2a3: sub r12, rsi
    r12 = v5465;

    // 0x1417ce2ab: add rcx, rdi
    rcx = v5531;

    // 0x1417ce2ae: sub r12, rdi
    r12 = v5523;

    // 0x1417ce2b1: mov rdx, r10
    rdx = v5037;

    // 0x1417ce2b4: mov rdi, r10
    rdi = v5037;

    // 0x1417ce2b7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4047;

    // 0x1417ce2be: or rdi, rsi
    rdi = v5555;

    // 0x1417ce2c9: add r12, rcx
    r12 = v5535;

    // 0x1417ce2d7: or rcx, qword ptr [rbp - 0x30]
    rcx = v2820;

    // 0x1417ce2e2: or r10, rsi
    r10 = v5555;

    // 0x1417ce2e5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4975;

    // 0x1417ce2e9: sub rsi, r11
    rsi = t149;

    // 0x1417ce2ec: or r10, rdx
    r10 = v5551;

    // 0x1417ce2f3: mov rdi, rdx
    rdi = v5551;

    // 0x1417ce2fe: add rsi, r11
    rsi = v5003;

    // 0x1417ce305: mov rdx, r13
    rdx = v4988;

    // 0x1417ce318: or rcx, r9
    rcx = v5607;

    // 0x1417ce31b: or rcx, r8
    rcx = v5714;

    // 0x1417ce31e: or rcx, qword ptr [rbp - 0x98]
    rcx = v5721;

    // 0x1417ce325: or rcx, rdi
    rcx = v5728;

    // 0x1417ce328: imul rcx, rsi
    rcx = v5706;

    // 0x1417ce33f: mov r11, r13
    r11 = v4988;

    // 0x1417ce35b: mov rcx, r15
    rcx = v5022;

    // 0x1417ce398: or rsi, r9
    rsi = v5920;

    // 0x1417ce39f: mov r9, r15
    r9 = v5022;

    // 0x1417ce401: or rcx, rax
    rcx = v6092;

    // 0x1417ce404: mov rsi, r15
    rsi = v5022;

    // 0x1417ce428: or rdx, rax
    rdx = v6144;

    // 0x1417ce432: mov rax, qword ptr [rbp - 0x10]
    rax = v4990;

    // 0x1417ce436: sub rax, rcx
    rax = v6171;

    // 0x1417ce43d: mov r11, qword ptr [rbp - 0x60]
    r11 = v4882;

    // 0x1417ce469: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4268;

    // 0x1417ce4a3: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4387;

    // 0x1417ce4aa: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4523;

    // 0x1417ce4cc: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2673;

    // 0x1417ce4d3: mov r10, qword ptr [rbp - 0x18]
    r10 = v5579;

    // 0x1417ce4db: mov r10, qword ptr [rbp - 0x20]
    r10 = v5675;

    // 0x1417ce4e7: mov r12, rdi
    r12 = v6346;

    // 0x1417ce503: or rdi, rdx
    rdi = v6425;

    // 0x1417ce506: sub rdi, rcx
    rdi = v6432;

    // 0x1417ce509: add rcx, rax
    rcx = v6194;

    // 0x1417ce50c: sub rdi, rax
    rdi = v6439;

    // 0x1417ce50f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6173;

    // 0x1417ce513: sub rdx, rax
    rdx = v6463;

    // 0x1417ce516: mov r10, qword ptr [rbp - 0x80]
    r10 = v4906;

    // 0x1417ce51e: add rcx, rdi
    rcx = v6475;

    // 0x1417ce521: sub rdx, rdi
    rdx = v6465;

    // 0x1417ce529: add rdx, rcx
    rdx = v6479;

    // 0x1417ce53e: mov r15, r11
    r15 = v6192;

    // 0x1417ce54f: add rax, rdx
    rax = v6526;

    // 0x1417ce552: mov rcx, r10
    rcx = v6473;

    // 0x1417ce559: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4559;

    // 0x1417ce580: add rdi, rbx
    rdi = v6542;

    // 0x1417ce591: add rcx, r10
    rcx = v6556;

    // 0x1417ce594: mov r13, qword ptr [rbp - 0x48]
    r13 = v5551;

    // 0x1417ce59c: add rdi, rcx
    rdi = v6584;

    // 0x1417ce59f: sub r10, rcx
    r10 = v6556;

    // 0x1417ce5b0: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4020;

    // 0x1417ce5bb: add rdi, rbx
    rdi = v6612;

    // 0x1417ce5be: add rcx, r10
    rcx = v6596;

    // 0x1417ce5c1: sub rcx, rbx
    rcx = v6624;

    // 0x1417ce5c4: sub r10, rbx
    r10 = v6596;

    // 0x1417ce5c7: mov r14, qword ptr [rbp - 0x68]
    r14 = v3992;

    // 0x1417ce5cf: add rdi, rcx
    rdi = v6650;

    // 0x1417ce5d2: sub r10, rcx
    r10 = v6640;

    // 0x1417ce5d5: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3974;

    // 0x1417ce5dd: add r10, rdi
    r10 = v6654;

    // 0x1417ce5f2: imul rcx, qword ptr [rbp - 0x108]
    rcx = t150;

    // 0x1417ce5fa: imul rcx, qword ptr [rbp - 0x100]
    rcx = t151;

    // 0x1417ce602: add rcx, qword ptr [rbp - 0xa0]
    rcx = t152;

    // 0x1417ce611: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4737;

    // 0x1417ce620: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5005;

    // 0x1417ce627: sub rcx, r9
    rcx = v6737;

    // 0x1417ce62f: add rcx, r9
    rcx = v6249;

    // 0x1417ce63a: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4768;

    // 0x1417ce641: mov r9, qword ptr [rbp - 0x40]
    r9 = v5095;

    // 0x1417ce645: sub r9, rdi
    r9 = t153;

    // 0x1417ce652: add rcx, r9
    rcx = t154;

    // 0x1417ce659: add rcx, rdi
    rcx = v6770;

    // 0x1417ce669: mov r10, qword ptr [rbp - 0x88]
    r10 = v4005;

    // 0x1417ce674: mov r9, qword ptr [rbp - 0x38]
    r9 = v5300;

    // 0x1417ce678: sub r9, rcx
    r9 = t155;

    // 0x1417ce67b: add rcx, rdi
    rcx = v6796;

    // 0x1417ce67e: sub r9, rdi
    r9 = v6822;

    // 0x1417ce692: sub r9, rdi
    r9 = v6838;

    // 0x1417ce695: mov r11, r9
    r11 = v6860;

    // 0x1417ce6a2: add r9, r11
    r9 = t156;

    // 0x1417ce6ac: add rcx, rdi
    rcx = v6880;

    // 0x1417ce6c0: add rdi, r9
    rdi = v6898;

    // 0x1417ce6d9: sub rdx, rax
    rdx = v6522;

    // 0x1417ce6e6: add rdi, rdx
    rdi = v6943;

    // 0x1417ce6ed: sub rdx, rdi
    rdx = v6935;

    // 0x1417ce6fa: add r9, rdx
    r9 = v6965;

    // 0x1417ce701: sub rdx, r9
    rdx = v6957;

    // 0x1417ce70e: add r10, rdx
    r10 = v6987;

    // 0x1417ce716: sub rdx, r10
    rdx = v6979;

    // 0x1417ce723: add r11, rdx
    r11 = v7009;

    // 0x1417ce72a: sub rdx, r11
    rdx = v7001;

    // 0x1417ce72d: add rdx, rsi
    rdx = v6342;

    // 0x1417ce734: add rcx, qword ptr [rbp - 0x90]
    rcx = v2865;

    // 0x1417ce73b: add rcx, rax
    rcx = v7043;

    // 0x1417ce73e: add rcx, rdi
    rcx = v7051;

    // 0x1417ce741: add rcx, r9
    rcx = v7059;

    // 0x1417ce744: add rcx, r10
    rcx = v7067;

    // 0x1417ce747: add rcx, r11
    rcx = v7075;

    // 0x1417ce74a: add rcx, rdx
    rcx = v7083;

    // 0x1417ce764: pop rbp
    rbp = v2057;

    // 0x14043b8ea: mov rsp, r12
    rsp = v6396;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6359;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6372;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5756;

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
    r9 = v6499;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6676;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6705;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6724;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6751;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7149;

    // 0x14014ff7b: mov rax, rcx
    rax = v7143;

    // 0x14014ff88: mov r10, rsi
    r10 = v7277;

    // 0x14014ff8b: imul r10, r8
    r10 = t157;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7285;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t158;

    // 0x14014ff96: mov rcx, r10
    rcx = v7285;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t159;

    // 0x14014ff9d: shr rbx, cl
    rbx = t160;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7199;

    // 0x14014ffa3: xor rbx, r10
    rbx = t161;

    // 0x14014ffa6: imul rbx, r8
    rbx = t162;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t163;

    // 0x14014ffb1: or rax, r9
    rax = v7173;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t164;

    // 0x14014ffc9: neg rcx
    rcx = t165;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t166;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t167;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t168;

    // 0x14014fff8: imul rdx, rbx
    rdx = t169;

    // 0x140150003: sub r9, rdx
    r9 = t170;

    // 0x140150006: mov rdx, rax
    rdx = v7341;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t171;
    *(uint8_t*)0x7fff001fee4e = t172;
    *(uint8_t*)0x7fff001fee4d = t173;
    *(uint8_t*)0x7fff001fee4c = t174;
    *(uint8_t*)0x7fff001fee4b = t175;
    *(uint8_t*)0x7fff001fee4a = t176;
    *(uint8_t*)0x7fff001fee49 = t177;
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
    *(uint8_t*)0x7fff001fee77 = t178;
    *(uint8_t*)0x7fff001fee76 = t179;
    *(uint8_t*)0x7fff001fee75 = t180;
    *(uint8_t*)0x7fff001fee74 = t181;
    *(uint8_t*)0x7fff001fee73 = t182;
    *(uint8_t*)0x7fff001fee72 = t183;
    *(uint8_t*)0x7fff001fee71 = t184;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t185;
    *(uint8_t*)0x7fff001fee96 = t186;
    *(uint8_t*)0x7fff001fee95 = t187;
    *(uint8_t*)0x7fff001fee94 = t188;
    *(uint8_t*)0x7fff001fee93 = t189;
    *(uint8_t*)0x7fff001fee92 = t190;
    *(uint8_t*)0x7fff001fee91 = t191;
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
    *(uint8_t*)0x7fff001feecf = t192;
    *(uint8_t*)0x7fff001feece = t193;
    *(uint8_t*)0x7fff001feecd = t194;
    *(uint8_t*)0x7fff001feecc = t195;
    *(uint8_t*)0x7fff001feecb = t196;
    *(uint8_t*)0x7fff001feeca = t197;
    *(uint8_t*)0x7fff001feec9 = t198;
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
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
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
    *(uint8_t*)0x7fff001fef2f = t206;
    *(uint8_t*)0x7fff001fef2e = t207;
    *(uint8_t*)0x7fff001fef2d = t208;
    *(uint8_t*)0x7fff001fef2c = t209;
    *(uint8_t*)0x7fff001fef2b = t210;
    *(uint8_t*)0x7fff001fef2a = t211;
    *(uint8_t*)0x7fff001fef29 = t212;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t213;
    *(uint8_t*)0x7fff001fef3e = t214;
    *(uint8_t*)0x7fff001fef3d = t215;
    *(uint8_t*)0x7fff001fef3c = t216;
    *(uint8_t*)0x7fff001fef3b = t217;
    *(uint8_t*)0x7fff001fef3a = t218;
    *(uint8_t*)0x7fff001fef39 = t219;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t220;
    *(uint8_t*)0x7fff001fef46 = t221;
    *(uint8_t*)0x7fff001fef45 = t222;
    *(uint8_t*)0x7fff001fef44 = t223;
    *(uint8_t*)0x7fff001fef43 = t224;
    *(uint8_t*)0x7fff001fef42 = t225;
    *(uint8_t*)0x7fff001fef41 = t226;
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
    *(uint8_t*)0x7fff001fef67 = t227;
    *(uint8_t*)0x7fff001fef66 = t228;
    *(uint8_t*)0x7fff001fef65 = t229;
    *(uint8_t*)0x7fff001fef64 = t230;
    *(uint8_t*)0x7fff001fef63 = t231;
    *(uint8_t*)0x7fff001fef62 = t232;
    *(uint8_t*)0x7fff001fef61 = t233;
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
    *(uint8_t*)0x7fff001fef97 = t234;
    *(uint8_t*)0x7fff001fef96 = t235;
    *(uint8_t*)0x7fff001fef95 = t236;
    *(uint8_t*)0x7fff001fef94 = t237;
    *(uint8_t*)0x7fff001fef93 = t238;
    *(uint8_t*)0x7fff001fef92 = t239;
    *(uint8_t*)0x7fff001fef91 = t240;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t241;
    *(uint8_t*)0x7fff001fef9e = t242;
    *(uint8_t*)0x7fff001fef9d = t243;
    *(uint8_t*)0x7fff001fef9c = t244;
    *(uint8_t*)0x7fff001fef9b = t245;
    *(uint8_t*)0x7fff001fef9a = t246;
    *(uint8_t*)0x7fff001fef99 = t247;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t248;
    *(uint8_t*)0x7fff001fefb6 = t249;
    *(uint8_t*)0x7fff001fefb5 = t250;
    *(uint8_t*)0x7fff001fefb4 = t251;
    *(uint8_t*)0x7fff001fefb3 = t252;
    *(uint8_t*)0x7fff001fefb2 = t253;
    *(uint8_t*)0x7fff001fefb1 = t254;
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

    // 0x1403f1e0c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428b334e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428b335f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417cd998: push rbp
    *(uint8_t*)0x7fff001fee37 = t227;
    *(uint8_t*)0x7fff001fee36 = t228;
    *(uint8_t*)0x7fff001fee35 = t229;
    *(uint8_t*)0x7fff001fee34 = t230;
    *(uint8_t*)0x7fff001fee33 = t231;
    *(uint8_t*)0x7fff001fee32 = t232;
    *(uint8_t*)0x7fff001fee31 = t233;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417cd9c4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe275a890ba7e3f17;

    // 0x1417cd9ca: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x1417cd9da: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe275a890ba7e3f18;

    // 0x1417cd9e3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2850;

    // 0x1417cd9f2: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2865;

    // 0x1417cda27: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc134fac13f2528e6;

    // 0x1417cda36: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t255;
    *(uint8_t*)0x7fff001fed2e = t256;
    *(uint8_t*)0x7fff001fed2d = t257;
    *(uint8_t*)0x7fff001fed2c = t258;
    *(uint8_t*)0x7fff001fed2b = t259;
    *(uint8_t*)0x7fff001fed2a = t260;
    *(uint8_t*)0x7fff001fed29 = t261;
    *(uint64_t*)0x7fff001fed28 = v2928;

    // 0x1417cda6a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2999;

    // 0x1417cda9d: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1417cdaee: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t262;
    *(uint8_t*)0x7fff001fed96 = t263;
    *(uint8_t*)0x7fff001fed95 = t264;
    *(uint8_t*)0x7fff001fed94 = t265;
    *(uint8_t*)0x7fff001fed93 = t266;
    *(uint8_t*)0x7fff001fed92 = t267;
    *(uint8_t*)0x7fff001fed91 = t268;
    *(uint64_t*)0x7fff001fed90 = v3028;

    // 0x1417cdb1a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
    *(uint64_t*)0x7fff001fee20 = v3201;

    // 0x1417cdb35: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t276;
    *(uint8_t*)0x7fff001fee16 = t277;
    *(uint8_t*)0x7fff001fee15 = t278;
    *(uint8_t*)0x7fff001fee14 = t279;
    *(uint8_t*)0x7fff001fee13 = t280;
    *(uint8_t*)0x7fff001fee12 = t281;
    *(uint8_t*)0x7fff001fee11 = t282;
    *(uint64_t*)0x7fff001fee10 = v3239;

    // 0x1417cdb7a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3331;

    // 0x1417cdc1c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t283;
    *(uint8_t*)0x7fff001fedfe = t284;
    *(uint8_t*)0x7fff001fedfd = t285;
    *(uint8_t*)0x7fff001fedfc = t286;
    *(uint8_t*)0x7fff001fedfb = t287;
    *(uint8_t*)0x7fff001fedfa = t288;
    *(uint8_t*)0x7fff001fedf9 = t289;
    *(uint64_t*)0x7fff001fedf8 = v3444;

    // 0x1417cdc6f: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2926;

    // 0x1417cdc83: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3647;

    // 0x1417cdc93: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5b6c916639bbd59e;

    // 0x1417cdd30: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t290;
    *(uint8_t*)0x7fff001fed86 = t291;
    *(uint8_t*)0x7fff001fed85 = t292;
    *(uint8_t*)0x7fff001fed84 = t293;
    *(uint8_t*)0x7fff001fed83 = t294;
    *(uint8_t*)0x7fff001fed82 = t295;
    *(uint8_t*)0x7fff001fed81 = t296;
    *(uint64_t*)0x7fff001fed80 = v3782;

    // 0x1417cdd96: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3974;

    // 0x1417cdd9e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3992;

    // 0x1417cdda6: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4005;

    // 0x1417cddb4: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4020;

    // 0x1417cddc7: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4047;

    // 0x1417cddd2: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xac;

    // 0x1417cdde1: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x1417cddf0: movzx ecx, al
    *(bytes<0>*)<sym> = t297;
    *(bytes<0>*)<sym> = t298;

    // 0x1417cddf3: and ecx, esi
    *(bytes<0>*)<sym> = t299;

    // 0x1417cddf8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t300;
    *(uint8_t*)0x7fff001fed36 = t301;
    *(uint8_t*)0x7fff001fed35 = t302;
    *(uint8_t*)0x7fff001fed34 = t303;
    *(uint8_t*)0x7fff001fed33 = t304;
    *(uint8_t*)0x7fff001fed32 = t305;
    *(uint8_t*)0x7fff001fed31 = t306;
    *(uint64_t*)0x7fff001fed30 = v4140;

    // 0x1417cde7d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x11;
    *(uint8_t*)0x7fff001fed5e = 0x1e;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0x17;
    *(uint8_t*)0x7fff001fed5a = 0x9f;
    *(uint8_t*)0x7fff001fed59 = 0x5e;
    *(uint64_t*)0x7fff001fed58 = v4268;

    // 0x1417cdee7: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xb;
    *(uint8_t*)0x7fff001fed66 = 0xb2;
    *(uint8_t*)0x7fff001fed65 = 0x67;
    *(uint8_t*)0x7fff001fed64 = 0x2b;
    *(uint8_t*)0x7fff001fed63 = 0xe5;
    *(uint8_t*)0x7fff001fed62 = 0xce;
    *(uint8_t*)0x7fff001fed61 = 0xe3;
    *(uint64_t*)0x7fff001fed60 = v4387;

    // 0x1417cdefb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1417cdf68: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v4523;

    // 0x1417cdfe4: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4559;

    // 0x1417ce01f: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t307;
    *(uint8_t*)0x7fff001fed3e = t308;
    *(uint8_t*)0x7fff001fed3d = t309;
    *(uint8_t*)0x7fff001fed3c = t310;
    *(uint8_t*)0x7fff001fed3b = t311;
    *(uint8_t*)0x7fff001fed3a = t312;
    *(uint8_t*)0x7fff001fed39 = t313;
    *(uint64_t*)0x7fff001fed38 = v4737;

    // 0x1417ce039: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xca;
    *(uint8_t*)0x7fff001fed46 = 0x29;
    *(uint8_t*)0x7fff001fed45 = 0xbe;
    *(uint8_t*)0x7fff001fed44 = 0xf;
    *(uint8_t*)0x7fff001fed43 = 0x52;
    *(uint8_t*)0x7fff001fed42 = 0xb3;
    *(uint8_t*)0x7fff001fed41 = 0x5c;
    *(uint64_t*)0x7fff001fed40 = v4768;

    // 0x1417ce08b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc59390cb92cf58f1;

    // 0x1417ce098: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4882;

    // 0x1417ce0a7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4906;

    // 0x1417ce0cb: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x4c;
    *(uint8_t*)0x7fff001fed76 = 0x5b;
    *(uint8_t*)0x7fff001fed75 = 0x38;
    *(uint8_t*)0x7fff001fed74 = 0xaa;
    *(uint8_t*)0x7fff001fed73 = 0xc2;
    *(uint8_t*)0x7fff001fed72 = 0xfe;
    *(uint8_t*)0x7fff001fed71 = 0x53;
    *(uint64_t*)0x7fff001fed70 = v4949;

    // 0x1417ce0d6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t314;
    *(uint8_t*)0x7fff001fee1e = t315;
    *(uint8_t*)0x7fff001fee1d = t316;
    *(uint8_t*)0x7fff001fee1c = t317;
    *(uint8_t*)0x7fff001fee1b = t318;
    *(uint8_t*)0x7fff001fee1a = t319;
    *(uint8_t*)0x7fff001fee19 = t320;
    *(uint64_t*)0x7fff001fee18 = v4962;

    // 0x1417ce0de: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t321;
    *(uint8_t*)0x7fff001fee16 = t322;
    *(uint8_t*)0x7fff001fee15 = t323;
    *(uint8_t*)0x7fff001fee14 = t324;
    *(uint8_t*)0x7fff001fee13 = t325;
    *(uint8_t*)0x7fff001fee12 = t326;
    *(uint8_t*)0x7fff001fee11 = t327;
    *(uint64_t*)0x7fff001fee10 = v4975;

    // 0x1417ce0ed: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
    *(uint64_t*)0x7fff001fee20 = v4990;

    // 0x1417ce0ff: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t335;
    *(uint8_t*)0x7fff001fed56 = t336;
    *(uint8_t*)0x7fff001fed55 = t337;
    *(uint8_t*)0x7fff001fed54 = t338;
    *(uint8_t*)0x7fff001fed53 = t339;
    *(uint8_t*)0x7fff001fed52 = t340;
    *(uint8_t*)0x7fff001fed51 = t341;
    *(uint64_t*)0x7fff001fed50 = v5005;

    // 0x1417ce15c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t342;
    *(uint8_t*)0x7fff001fedf6 = t343;
    *(uint8_t*)0x7fff001fedf5 = t344;
    *(uint8_t*)0x7fff001fedf4 = t345;
    *(uint8_t*)0x7fff001fedf3 = t346;
    *(uint8_t*)0x7fff001fedf2 = t347;
    *(uint8_t*)0x7fff001fedf1 = t348;
    *(uint64_t*)0x7fff001fedf0 = v5095;

    // 0x1417ce205: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t349;
    *(uint8_t*)0x7fff001fedfe = t350;
    *(uint8_t*)0x7fff001fedfd = t351;
    *(uint8_t*)0x7fff001fedfc = t352;
    *(uint8_t*)0x7fff001fedfb = t353;
    *(uint8_t*)0x7fff001fedfa = t354;
    *(uint8_t*)0x7fff001fedf9 = t355;
    *(uint64_t*)0x7fff001fedf8 = v5300;

    // 0x1417ce2c1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5557;

    // 0x1417ce2cc: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5579;

    // 0x1417ce2ef: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5640;

    // 0x1417ce2f6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5551;

    // 0x1417ce301: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t356;
    *(uint8_t*)0x7fff001fee16 = t357;
    *(uint8_t*)0x7fff001fee15 = t358;
    *(uint8_t*)0x7fff001fee14 = t359;
    *(uint8_t*)0x7fff001fee13 = t360;
    *(uint8_t*)0x7fff001fee12 = t361;
    *(uint8_t*)0x7fff001fee11 = t362;
    *(uint64_t*)0x7fff001fee10 = v5675;

    // 0x1417ce375: cmp edi, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1417ce37d: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1417ce3ac: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x1417ce3b6: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x1417ce3c7: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x1417ce3d1: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffe8000;

    // 0x1417ce439: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v6173;

    // 0x1417ce45c: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1417ce487: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1417ce493: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1417ce4b1: mov qword ptr [r8 + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6314;

    // 0x1417ce4b8: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1417ce4d0: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = 0x54;
    *(uint8_t*)0x7fff001fee46 = 0x1;
    *(uint8_t*)0x7fff001fee45 = 0x83;
    *(uint8_t*)0x7fff001fee44 = 0x15;
    *(uint8_t*)0x7fff001fee43 = 0xfa;
    *(uint8_t*)0x7fff001fee42 = 0x58;
    *(uint8_t*)0x7fff001fee41 = 0x1b;
    *(uint64_t*)0x7fff001fee40 = v6344;

    // 0x1417ce4d7: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6359;

    // 0x1417ce4df: mov qword ptr [rdi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t370;
    *(uint8_t*)0x7fff001fee76 = t371;
    *(uint8_t*)0x7fff001fee75 = t372;
    *(uint8_t*)0x7fff001fee74 = t373;
    *(uint8_t*)0x7fff001fee73 = t374;
    *(uint8_t*)0x7fff001fee72 = t375;
    *(uint8_t*)0x7fff001fee71 = t376;
    *(uint64_t*)0x7fff001fee70 = v6372;

    // 0x1417ce4e3: mov qword ptr [rdi + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5756;

    // 0x1417ce52c: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6499;

    // 0x1417ce5e0: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6676;

    // 0x1417ce609: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t377;
    *(uint8_t*)0x7fff001fef46 = t378;
    *(uint8_t*)0x7fff001fef45 = t379;
    *(uint8_t*)0x7fff001fef44 = t380;
    *(uint8_t*)0x7fff001fef43 = t381;
    *(uint8_t*)0x7fff001fef42 = t382;
    *(uint8_t*)0x7fff001fef41 = t383;
    *(uint64_t*)0x7fff001fef40 = v6705;

    // 0x1417ce618: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
    *(uint64_t*)0x7fff001fef98 = v6724;

    // 0x1417ce632: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6751;

    // 0x1417ce6c3: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6910;

    // 0x14043b8ed: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xb8;
    *(uint64_t*)0x7fff001fee38 = 0x14043b8f2;

    // 0x14043b8fa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xb8;
    *(uint64_t*)0x7fff001feff8 = 0x14043b8fe;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t391;
    *(uint8_t*)0x7fff001feff6 = t392;
    *(uint8_t*)0x7fff001feff5 = t393;
    *(uint8_t*)0x7fff001feff4 = t394;
    *(uint8_t*)0x7fff001feff3 = t395;
    *(uint8_t*)0x7fff001feff2 = t396;
    *(uint8_t*)0x7fff001feff1 = t397;
    *(uint64_t*)0x7fff001feff0 = v7155;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t398;
    *(uint8_t*)0x7fff001fefee = t399;
    *(uint8_t*)0x7fff001fefed = t400;
    *(uint8_t*)0x7fff001fefec = t401;
    *(uint8_t*)0x7fff001fefeb = t402;
    *(uint8_t*)0x7fff001fefea = t403;
    *(uint8_t*)0x7fff001fefe9 = t404;
    *(uint64_t*)0x7fff001fefe8 = v7163;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t405;
    *(uint8_t*)0x7fff001fefe6 = t406;
    *(uint8_t*)0x7fff001fefe5 = t407;
    *(uint8_t*)0x7fff001fefe4 = t408;
    *(uint8_t*)0x7fff001fefe3 = t409;
    *(uint8_t*)0x7fff001fefe2 = t410;
    *(uint8_t*)0x7fff001fefe1 = t411;
    *(uint64_t*)0x7fff001fefe0 = v7195;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t412;
    *(uint8_t*)0x7fff001fefde = t413;
    *(uint8_t*)0x7fff001fefdd = t414;
    *(uint8_t*)0x7fff001fefdc = t415;
    *(uint8_t*)0x7fff001fefdb = t416;
    *(uint8_t*)0x7fff001fefda = t417;
    *(uint8_t*)0x7fff001fefd9 = t418;
    *(uint64_t*)0x7fff001fefd8 = v7193;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25dce: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
