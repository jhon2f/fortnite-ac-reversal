# Devirtualized pseudocode — chain driver_14043a0b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043a0b0` |
| seed | `0xa79660c26e89953e` |
| insns_emulated | `4000` |
| expected_insns | `1365` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1278 |
| raw mem_writes | 6816 |
| stmts after lifting | 3102 |
| constant-only writes before fold | 1797 |
| constant-only writes after fold  | 1797 |
| byte-stores coalesced | 177 |
| stmts killed by DCE | 1000 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259e4
```

## CSE common sub-expressions

```
    t1 = (v2992 ^ v2990)
    t2 = (v2996 * v2990)
    t3 = (v3007 >> 0x3c)
    t4 = (v3016 >> 0x20)
    t5 = (v3018 >> (zext<64>(extract<7:0>(v3009)) & 0x3f))
    t6 = (v3025 ^ v3003)
    t7 = (v3032 * v2990)
    t8 = (v3045 ^ v3043)
    t9 = (v3047 * v3043)
   t10 = (v3058 >> 0x3c)
   t11 = (v3067 >> 0x20)
   t12 = (v3069 >> (zext<64>(extract<7:0>(v3060)) & 0x3f))
   t13 = (v3076 ^ v3054)
   t14 = (v3083 * v3043)
   t15 = (v3039 ^ v3090)
   t16 = (v3114 ^ v3107)
   t17 = (v3140 ^ v3138)
   t18 = (v3155 * v3138)
   t19 = (v3166 >> 0x3c)
   t20 = (v3175 >> 0x20)
   t21 = (v3177 >> (zext<64>(extract<7:0>(v3168)) & 0x3f))
   t22 = (v3184 ^ v3162)
   t23 = (v3191 * v3138)
   t24 = (v3198 ^ v3090)
   t25 = (v3222 ^ v3202)
   t26 = (v3142 ^ v3246)
   t27 = (v3248 * v3246)
   t28 = (v3259 >> 0x3c)
   t29 = (v3268 >> 0x20)
   t30 = (v3270 >> (zext<64>(extract<7:0>(v3261)) & 0x3f))
   t31 = (v3277 ^ v3255)
   t32 = (v3284 * v3246)
   t33 = (v3299 ^ v3297)
   t34 = (v3303 * v3297)
   t35 = (v3314 >> 0x3c)
   t36 = (v3323 >> 0x20)
   t37 = (v3325 >> (zext<64>(extract<7:0>(v3316)) & 0x3f))
   t38 = (v3332 ^ v3310)
   t39 = (v3348 ^ v3346)
   t40 = (v3350 * v3346)
   t41 = (v3361 >> 0x3c)
   t42 = (v3370 >> 0x20)
   t43 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t44 = (v3339 * v3297)
   t45 = (v3379 ^ v3357)
   t46 = (v3390 * v3346)
   t47 = (v3291 ^ v3209)
   t48 = (v3397 ^ v3386)
   t49 = concat(0x0, ((v3437 == 1) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v3437 == 0) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v3476 == 1) ? 0x1 : 0x0))
   t52 = (v3508 ^ v3495)
   t53 = (v3510 * v3495)
   t54 = (v3521 >> 0x3c)
   t55 = (v3530 >> 0x20)
   t56 = (v3532 >> (zext<64>(extract<7:0>(v3523)) & 0x3f))
   t57 = (v3539 ^ v3517)
   t58 = (v3546 * v3495)
   t59 = (v3553 ^ v3386)
   t60 = (v3575 ^ v3568)
   t61 = concat(0x0, ((v3589 == 0) ? 0x1 : 0x0))
   t62 = (v3613 ^ v3611)
   t63 = (v3615 * v3611)
   t64 = (v3626 >> 0x3c)
   t65 = (v3635 >> 0x20)
   t66 = (v3637 >> (zext<64>(extract<7:0>(v3628)) & 0x3f))
   t67 = (v3644 ^ v3622)
   t68 = (v3651 * v3611)
   t69 = (v3658 ^ v3386)
   t70 = (v3669 ^ v3662)
   t71 = concat(0x0, ((v3683 == 0) ? 0x1 : 0x0))
   t72 = (v3709 ^ v3707)
   t73 = (v3711 * v3707)
   t74 = (v3722 >> 0x3c)
   t75 = (v3731 >> 0x20)
   t76 = (v3733 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t77 = (v3749 ^ v3747)
   t78 = (v3751 * v3747)
   t79 = (v3762 >> 0x3c)
   t80 = (v3771 >> 0x20)
   t81 = (v3773 >> (zext<64>(extract<7:0>(v3764)) & 0x3f))
   t82 = (v3740 ^ v3718)
   t83 = (v3787 * v3707)
   t84 = (v3780 ^ v3758)
   t85 = (v3798 * v3747)
   t86 = (v3805 ^ v3794)
   t87 = (v3816 ^ v3809)
   t88 = (v3838 ^ v3825)
   t89 = (v3840 * v3825)
   t90 = (v3851 >> 0x3c)
   t91 = (v3860 >> 0x20)
   t92 = (v3862 >> (zext<64>(extract<7:0>(v3853)) & 0x3f))
   t93 = (v3869 ^ v3847)
   t94 = (v3876 * v3825)
   t95 = (v3883 ^ v3794)
   t96 = (v3905 ^ v3887)
   t97 = (v3705 ^ v3914)
   t98 = (v3916 * v3914)
   t99 = (v3927 >> 0x3c)
  t100 = (v3936 >> 0x20)
  t101 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
  t102 = (v3907 | v3818)
  t103 = (v3945 ^ v3923)
  t104 = (v3959 * v3914)
  t105 = (v3966 ^ v3794)
  t106 = (v3977 ^ v3970)
  t107 = (v3979 | v3952)
  t108 = concat(0x0, ((v3998 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v4022)
  t110 = zext<?>(v4030)
  t111 = zext<?>(v4035)
  t112 = zext<?>(v4043)
  t113 = zext<?>(v4071)
  t114 = concat(0x0, ((v3229 == 0) ? 0x1 : 0x0))
  t115 = concat(0x0, (((v3229 == 0) ? 0x1 : 0x0) | ((v3121 == 0) ? 0x1 : 0x0)))
  t116 = concat(extract<63:8>(v3584), ((v3476 == 0) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v3584), (((v3476 == 0) ? 0x1 : 0x0) | 0x1))
  t118 = concat(0x0, ((((v3229 == 0) ? 0x1 : 0x0) | ((v3121 == 0) ? 0x1 : 0x0)) | (((v3476 == 0) ? 0x1 : 0x0) | 0x1)))
  t119 = zext<?>(v4104)
  t120 = zext<?>(v4107)
  t121 = zext<?>(v4136)
  t122 = zext<?>(v4146)
  t123 = (v4161 * v4154)
  t124 = (v4167 * v4154)
  t125 = (v4173 + v4169)
  t126 = ((v4196 + v4163) + zext<?>(v4177))
  t127 = (v4522 & v4520)
  t128 = (v4531 >> 0x26)
  t129 = (v4288 + v4540)
  t130 = (v4544 & v4520)
  t131 = zext<?>(v4561)
  t132 = zext<?>(v4564)
  t133 = (v4565 << 0x26)
  t134 = (v4546 - v4409)
  t135 = (v4580 + v4573)
  t136 = (v4678 & v4676)
  t137 = (v4542 & v4676)
  t138 = (v4694 >> 0x24)
  t139 = zext<?>(v4711)
  t140 = (v4712 << 0x24)
  t141 = (v4720 | v4687)
  t142 = (v4764 - v4727)
  t143 = (v4288 + 0x598)
  t144 = (v4789 & v4797)
  t145 = zext<?>(v4816)
  t146 = (v4817 << 0x26)
  t147 = (v4836 | v4799)
  t148 = (v4843 - v4727)
  t149 = (v6303 + v6312)
  t150 = (v6025 - v6314)
  t151 = (v6330 + v6322)
  t152 = (v6353 + v6314)
  t153 = (v6839 | v3116)
  t154 = concat(extract<63:8>(v6841), ((v6846 == 1) ? 0x1 : 0x0))
  t155 = (v6870 ^ v6868)
  t156 = (v6872 * v6868)
  t157 = (v6883 >> 0x3c)
  t158 = (v6892 >> 0x20)
  t159 = (v6894 >> (zext<64>(extract<7:0>(v6885)) & 0x3f))
  t160 = (v6901 ^ v6879)
  t161 = (v6908 * v6868)
  t162 = (v6915 ^ v3090)
  t163 = (v6955 + v6947)
  t164 = (v7028 | v3584)
  t165 = concat(0xc36e53893191e2, ((v7035 == 1) ? 0x1 : 0x0))
  t166 = (v7048 ^ v7046)
  t167 = (v7050 * v7046)
  t168 = (v7061 >> 0x3c)
  t169 = (v7070 >> 0x20)
  t170 = (v7072 >> (zext<64>(extract<7:0>(v7063)) & 0x3f))
  t171 = (v7079 ^ v7057)
  t172 = (v7097 * v7046)
  t173 = (v7104 ^ v3386)
  t174 = (v7144 + v7136)
  t175 = (v7174 ^ v7172)
  t176 = (v7176 * v7172)
  t177 = (v7187 >> 0x3c)
  t178 = (v7196 >> 0x20)
  t179 = (v7198 >> (zext<64>(extract<7:0>(v7189)) & 0x3f))
  t180 = (v7205 ^ v7183)
  t181 = (v7212 * v7172)
  t182 = (v7219 ^ v3794)
  t183 = (v7318 + v7310)
  t184 = (v7661 & v7663)
  t185 = (v7665 * 0x2)
  t186 = (v7663 + v7683)
  t187 = (v7685 - v7681)
  t188 = (v7699 - v7697)
  t189 = (v7687 & v7731)
  t190 = (v7740 >> 0x26)
  t191 = (v7663 >> 0x25)
  t192 = zext<?>(v7756)
  t193 = zext<?>(v7772)
  t194 = (v7689 & v7731)
  t195 = zext<?>(v7796)
  t196 = zext<?>(v7805)
  t197 = (v7806 << 0x26)
  t198 = (v7781 - v7697)
  t199 = (v7821 + v7814)
  t200 = (v7970 & v7982)
  t201 = (v7959 >> 0x24)
  t202 = zext<?>(v8016)
  t203 = zext<?>(v8032)
  t204 = zext<?>(v8056)
  t205 = (v8057 << 0x24)
  t206 = (v8096 - v8089)
  t207 = -(v8089)
  t208 = (v8359 - v8369)
  t209 = (v8371 + v4880)
  t210 = -(v8485)
  t211 = (v9155 + v8555)
  t212 = (v9215 - v9222)
  t213 = (v9232 + v9224)
  t214 = -(v9331)
  t215 = zext<?>(v9574)
  t216 = concat(extract<63:8>(v9575), (((v3589 == 0) ? 0x1 : 0x0) | v3458))
  t217 = zext<?>(v9584)
  t218 = concat(extract<63:8>(v9585), (((v3683 == 0) ? 0x1 : 0x0) | 0x1))
  t219 = concat(extract<63:8>(v9585), ((((v3683 == 0) ? 0x1 : 0x0) | 0x1) | (((v3589 == 0) ? 0x1 : 0x0) | v3458)))
  t220 = concat(extract<63:8>(v9585), (((((v3683 == 0) ? 0x1 : 0x0) | 0x1) | (((v3589 == 0) ? 0x1 : 0x0) | v3458)) & 0x27))
  t221 = concat(extract<63:8>(v9608), (v4135 & (((((v3683 == 0) ? 0x1 : 0x0) | 0x1) | (((v3589 == 0) ? 0x1 : 0x0) | v3458)) & 0x27)))
  t222 = zext<?>(v9618)
  t223 = zext<?>(v9621)
  t224 = (v9629 * v9335)
  t225 = (v9636 + v9331)
  t226 = (v9661 - v9659)
  t227 = (v9671 + v9663)
  t228 = (v9707 - v9685)
  t229 = (v9727 + v9725)
  t230 = (v10102 * v10100)
  t231 = (v10108 >> 0x20)
  t232 = (v10117 >> 0x3c)
  t233 = (v10110 >> (zext<64>(extract<7:0>(v10119)) & 0x3f))
  t234 = (v10126 ^ v10104)
  t235 = (v10135 * v10100)
  t236 = (v10142 ^ v10096)
  t237 = (v10167 * v10146)
  t238 = -(v10169)
  t239 = (v10185 * v10146)
  t240 = (v10191 ^ v10096)
  t241 = (v10193 ^ v10187)
  t242 = (v10207 * v10146)
  t243 = (v10213 - v10209)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v3116)
  t329 = extract<55:48>(v3116)
  t330 = extract<47:40>(v3116)
  t331 = extract<39:32>(v3116)
  t332 = extract<31:24>(v3116)
  t333 = extract<23:16>(v3116)
  t334 = extract<15:8>(v3116)
  t335 = extract<63:56>(v2994)
  t336 = extract<55:48>(v2994)
  t337 = extract<47:40>(v2994)
  t338 = extract<39:32>(v2994)
  t339 = extract<31:24>(v2994)
  t340 = extract<23:16>(v2994)
  t341 = extract<15:8>(v2994)
  t342 = extract<63:56>(v3090)
  t343 = extract<55:48>(v3090)
  t344 = extract<47:40>(v3090)
  t345 = extract<39:32>(v3090)
  t346 = extract<31:24>(v3090)
  t347 = extract<23:16>(v3090)
  t348 = extract<15:8>(v3090)
  t349 = extract<63:56>(v3224)
  t350 = extract<55:48>(v3224)
  t351 = extract<47:40>(v3224)
  t352 = extract<39:32>(v3224)
  t353 = extract<31:24>(v3224)
  t354 = extract<23:16>(v3224)
  t355 = extract<15:8>(v3224)
  t356 = (v3408 - v3415)
  t357 = ((v3437 == 0) ? 0x1 : 0x0)
  t358 = extract<31:0>(v3452)
  t359 = (v3401 - v3461)
  t360 = extract<63:56>(v3301)
  t361 = extract<55:48>(v3301)
  t362 = extract<47:40>(v3301)
  t363 = extract<39:32>(v3301)
  t364 = extract<31:24>(v3301)
  t365 = extract<23:16>(v3301)
  t366 = extract<15:8>(v3301)
  t367 = extract<63:56>(v3386)
  t368 = extract<55:48>(v3386)
  t369 = extract<47:40>(v3386)
  t370 = extract<39:32>(v3386)
  t371 = extract<31:24>(v3386)
  t372 = extract<23:16>(v3386)
  t373 = extract<15:8>(v3386)
  t374 = extract<63:56>(v3584)
  t375 = extract<55:48>(v3584)
  t376 = extract<47:40>(v3584)
  t377 = extract<39:32>(v3584)
  t378 = extract<31:24>(v3584)
  t379 = extract<23:16>(v3584)
  t380 = extract<15:8>(v3584)
  t381 = ((v3589 == 0) ? 0x1 : 0x0)
  t382 = extract<31:0>(v3602)
  t383 = extract<63:56>(v3678)
  t384 = extract<55:48>(v3678)
  t385 = extract<47:40>(v3678)
  t386 = extract<39:32>(v3678)
  t387 = extract<31:24>(v3678)
  t388 = extract<23:16>(v3678)
  t389 = extract<15:8>(v3678)
  t390 = ((v3683 == 0) ? 0x1 : 0x0)
  t391 = extract<31:0>(v3696)
  t392 = extract<63:56>(v3705)
  t393 = extract<55:48>(v3705)
  t394 = extract<47:40>(v3705)
  t395 = extract<39:32>(v3705)
  t396 = extract<31:24>(v3705)
  t397 = extract<23:16>(v3705)
  t398 = extract<15:8>(v3705)
  t399 = extract<63:56>(v3794)
  t400 = extract<55:48>(v3794)
  t401 = extract<47:40>(v3794)
  t402 = extract<39:32>(v3794)
  t403 = extract<31:24>(v3794)
  t404 = extract<23:16>(v3794)
  t405 = extract<15:8>(v3794)
  t406 = (extract<31:0>(v3696) | 0x1)
  t407 = (v4030 | extract<31:0>(v3602))
  t408 = (v4035 | v4022)
  t409 = (v4043 & 0x27)
  t410 = extract<31:0>(v4002)
  t411 = (v4104 | 0x5a717227)
  t412 = ((((v3229 == 0) ? 0x1 : 0x0) | ((v3121 == 0) ? 0x1 : 0x0)) | (((v3476 == 0) ? 0x1 : 0x0) | 0x1))
  t413 = zext<?>(v4135)
  t414 = extract<31:24>(v4136)
  t415 = extract<23:16>(v4136)
  t416 = extract<15:8>(v4136)
  t417 = (v4071 & v4136)
  t418 = extract<63:56>(v4175)
  t419 = extract<55:48>(v4175)
  t420 = extract<47:40>(v4175)
  t421 = extract<39:32>(v4175)
  t422 = extract<31:24>(v4175)
  t423 = extract<23:16>(v4175)
  t424 = extract<15:8>(v4175)
  t425 = extract<63:56>(v4198)
  t426 = extract<55:48>(v4198)
  t427 = extract<47:40>(v4198)
  t428 = extract<39:32>(v4198)
  t429 = extract<31:24>(v4198)
  t430 = extract<23:16>(v4198)
  t431 = extract<15:8>(v4198)
  t432 = extract<63:56>(v4236)
  t433 = extract<55:48>(v4236)
  t434 = extract<47:40>(v4236)
  t435 = extract<39:32>(v4236)
  t436 = extract<31:24>(v4236)
  t437 = extract<23:16>(v4236)
  t438 = extract<15:8>(v4236)
  t439 = extract<63:56>(v4275)
  t440 = extract<55:48>(v4275)
  t441 = extract<47:40>(v4275)
  t442 = extract<39:32>(v4275)
  t443 = extract<31:24>(v4275)
  t444 = extract<23:16>(v4275)
  t445 = extract<15:8>(v4275)
  t446 = extract<63:56>(v4316)
  t447 = extract<55:48>(v4316)
  t448 = extract<47:40>(v4316)
  t449 = extract<39:32>(v4316)
  t450 = extract<31:24>(v4316)
  t451 = extract<23:16>(v4316)
  t452 = extract<15:8>(v4316)
  t453 = extract<63:56>(v4329)
  t454 = extract<55:48>(v4329)
  t455 = extract<47:40>(v4329)
  t456 = extract<39:32>(v4329)
  t457 = extract<31:24>(v4329)
  t458 = extract<23:16>(v4329)
  t459 = extract<15:8>(v4329)
  t460 = extract<63:56>(v4342)
  t461 = extract<55:48>(v4342)
  t462 = extract<47:40>(v4342)
  t463 = extract<39:32>(v4342)
  t464 = extract<31:24>(v4342)
  t465 = extract<23:16>(v4342)
  t466 = extract<15:8>(v4342)
  t467 = extract<63:56>(v4355)
  t468 = extract<55:48>(v4355)
  t469 = extract<47:40>(v4355)
  t470 = extract<39:32>(v4355)
  t471 = extract<31:24>(v4355)
  t472 = extract<23:16>(v4355)
  t473 = extract<15:8>(v4355)
  t474 = extract<63:56>(v4394)
  t475 = extract<55:48>(v4394)
  t476 = extract<47:40>(v4394)
  t477 = extract<39:32>(v4394)
  t478 = extract<31:24>(v4394)
  t479 = extract<23:16>(v4394)
  t480 = extract<15:8>(v4394)
  t481 = (v4546 - v4540)
  t482 = extract<31:0>(v4533)
  t483 = (v4561 + zext<?>(v4555))
  t484 = (v4687 - v4680)
  t485 = (extract<31:0>(v4696) + zext<?>(v4705))
  t486 = extract<63:56>(v4727)
  t487 = extract<55:48>(v4727)
  t488 = extract<47:40>(v4727)
  t489 = extract<39:32>(v4727)
  t490 = extract<31:24>(v4727)
  t491 = extract<23:16>(v4727)
  t492 = extract<15:8>(v4727)
  t493 = (v4799 - v4524)
  t494 = (extract<31:0>(v4533) + zext<?>(v4808))
  t495 = extract<63:56>(v6357)
  t496 = extract<55:48>(v6357)
  t497 = extract<47:40>(v6357)
  t498 = extract<39:32>(v6357)
  t499 = extract<31:24>(v6357)
  t500 = extract<23:16>(v6357)
  t501 = extract<15:8>(v6357)
  t502 = extract<63:56>(v6919)
  t503 = extract<55:48>(v6919)
  t504 = extract<47:40>(v6919)
  t505 = extract<39:32>(v6919)
  t506 = extract<31:24>(v6919)
  t507 = extract<23:16>(v6919)
  t508 = extract<15:8>(v6919)
  t509 = extract<63:56>(v7108)
  t510 = extract<55:48>(v7108)
  t511 = extract<47:40>(v7108)
  t512 = extract<39:32>(v7108)
  t513 = extract<31:24>(v7108)
  t514 = extract<23:16>(v7108)
  t515 = extract<15:8>(v7108)
  t516 = (extract<31:0>(v7749) & 0x3592299)
  t517 = (v7733 - v7683)
  t518 = (extract<31:0>(v7742) + zext<?>(v7766))
  t519 = (v7733 - v7781)
  t520 = (v7772 - (v7756 + zext<?>(v7790)))
  t521 = (v7796 + 0x3ac914c)
  t522 = extract<63:56>(v7859)
  t523 = extract<55:48>(v7859)
  t524 = extract<47:40>(v7859)
  t525 = extract<39:32>(v7859)
  t526 = extract<31:24>(v7859)
  t527 = extract<23:16>(v7859)
  t528 = extract<15:8>(v7859)
  t529 = extract<31:0>(v7998)
  t530 = (extract<31:0>(v7998) + zext<?>(v8026))
  t531 = (v8032 - (v8016 + zext<?>(v8050)))
  t532 = extract<63:56>(v8391)
  t533 = extract<55:48>(v8391)
  t534 = extract<47:40>(v8391)
  t535 = extract<39:32>(v8391)
  t536 = extract<31:24>(v8391)
  t537 = extract<23:16>(v8391)
  t538 = extract<15:8>(v8391)
  t539 = extract<63:56>(v8555)
  t540 = extract<55:48>(v8555)
  t541 = extract<47:40>(v8555)
  t542 = extract<39:32>(v8555)
  t543 = extract<31:24>(v8555)
  t544 = extract<23:16>(v8555)
  t545 = extract<15:8>(v8555)
  t546 = extract<63:56>(v9428)
  t547 = extract<55:48>(v9428)
  t548 = extract<47:40>(v9428)
  t549 = extract<39:32>(v9428)
  t550 = extract<31:24>(v9428)
  t551 = extract<23:16>(v9428)
  t552 = extract<15:8>(v9428)
  t553 = extract<63:56>(v8239)
  t554 = extract<55:48>(v8239)
  t555 = extract<47:40>(v8239)
  t556 = extract<39:32>(v8239)
  t557 = extract<31:24>(v8239)
  t558 = extract<23:16>(v8239)
  t559 = extract<15:8>(v8239)
  t560 = extract<63:56>(v9491)
  t561 = extract<55:48>(v9491)
  t562 = extract<47:40>(v9491)
  t563 = extract<39:32>(v9491)
  t564 = extract<31:24>(v9491)
  t565 = extract<23:16>(v9491)
  t566 = extract<15:8>(v9491)
  t567 = extract<63:56>(v9193)
  t568 = extract<55:48>(v9193)
  t569 = extract<47:40>(v9193)
  t570 = extract<39:32>(v9193)
  t571 = extract<31:24>(v9193)
  t572 = extract<23:16>(v9193)
  t573 = extract<15:8>(v9193)
  t574 = extract<63:56>(v9205)
  t575 = extract<55:48>(v9205)
  t576 = extract<47:40>(v9205)
  t577 = extract<39:32>(v9205)
  t578 = extract<31:24>(v9205)
  t579 = extract<23:16>(v9205)
  t580 = extract<15:8>(v9205)
  t581 = extract<63:56>(v9246)
  t582 = extract<55:48>(v9246)
  t583 = extract<47:40>(v9246)
  t584 = extract<39:32>(v9246)
  t585 = extract<31:24>(v9246)
  t586 = extract<23:16>(v9246)
  t587 = extract<15:8>(v9246)
  t588 = (v4135 & (((((v3683 == 0) ? 0x1 : 0x0) | 0x1) | (((v3589 == 0) ? 0x1 : 0x0) | v3458)) & 0x27))
  t589 = zext<?>(v9617)
  t590 = (v9618 & 0x1)
  t591 = extract<63:56>(v9640)
  t592 = extract<55:48>(v9640)
  t593 = extract<47:40>(v9640)
  t594 = extract<39:32>(v9640)
  t595 = extract<31:24>(v9640)
  t596 = extract<23:16>(v9640)
  t597 = extract<15:8>(v9640)
  t598 = extract<63:56>(v9974)
  t599 = extract<55:48>(v9974)
  t600 = extract<47:40>(v9974)
  t601 = extract<39:32>(v9974)
  t602 = extract<31:24>(v9974)
  t603 = extract<23:16>(v9974)
  t604 = extract<15:8>(v9974)
  t605 = extract<63:56>(v9982)
  t606 = extract<55:48>(v9982)
  t607 = extract<47:40>(v9982)
  t608 = extract<39:32>(v9982)
  t609 = extract<31:24>(v9982)
  t610 = extract<23:16>(v9982)
  t611 = extract<15:8>(v9982)
  t612 = extract<63:56>(v10014)
  t613 = extract<55:48>(v10014)
  t614 = extract<47:40>(v10014)
  t615 = extract<39:32>(v10014)
  t616 = extract<31:24>(v10014)
  t617 = extract<23:16>(v10014)
  t618 = extract<15:8>(v10014)
  t619 = extract<63:56>(v10012)
  t620 = extract<55:48>(v10012)
  t621 = extract<47:40>(v10012)
  t622 = extract<39:32>(v10012)
  t623 = extract<31:24>(v10012)
  t624 = extract<23:16>(v10012)
  t625 = extract<15:8>(v10012)
  t626 = extract<7:0>(v10160)
  t627 = (0x2 * extract<7:0>(v10160))
  t628 = (0x3 * extract<7:0>(v10160))
  t629 = (0x4 * extract<7:0>(v10160))
  t630 = (0x5 * extract<7:0>(v10160))
  t631 = (0x6 * extract<7:0>(v10160))
  t632 = (0x7 * extract<7:0>(v10160))
  t633 = (0x8 * extract<7:0>(v10160))
  t634 = (0x9 * extract<7:0>(v10160))
  t635 = (0xa * extract<7:0>(v10160))
  t636 = (0xb * extract<7:0>(v10160))
  t637 = (0xc * extract<7:0>(v10160))
  t638 = (0xd * extract<7:0>(v10160))
  t639 = (0xe * extract<7:0>(v10160))
  t640 = (0xf * extract<7:0>(v10160))
  t641 = (0x10 * extract<7:0>(v10160))
  t642 = (0x11 * extract<7:0>(v10160))
  t643 = (0x12 * extract<7:0>(v10160))
  t644 = (0x13 * extract<7:0>(v10160))
  t645 = (0x14 * extract<7:0>(v10160))
  t646 = (0x15 * extract<7:0>(v10160))
  t647 = (0x16 * extract<7:0>(v10160))
  t648 = (0x17 * extract<7:0>(v10160))
  t649 = (0x18 * extract<7:0>(v10160))
  t650 = (0x19 * extract<7:0>(v10160))
  t651 = (0x1a * extract<7:0>(v10160))
  t652 = (0x1b * extract<7:0>(v10160))
  t653 = (0x1c * extract<7:0>(v10160))
  t654 = (0x1d * extract<7:0>(v10160))
  t655 = (0x1e * extract<7:0>(v10160))
  t656 = (0x1f * extract<7:0>(v10160))
  t657 = (0x20 * extract<7:0>(v10160))
  t658 = (0x21 * extract<7:0>(v10160))
  t659 = (0x22 * extract<7:0>(v10160))
  t660 = (0x23 * extract<7:0>(v10160))
  t661 = (0x24 * extract<7:0>(v10160))
  t662 = (0x25 * extract<7:0>(v10160))
  t663 = (0x26 * extract<7:0>(v10160))
  t664 = (0x27 * extract<7:0>(v10160))
  t665 = (0x28 * extract<7:0>(v10160))
  t666 = (0x29 * extract<7:0>(v10160))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14000f0dd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ae34d8: mov rbp, rsp
    rbp = v2770;

    // 0x140ae34e2: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140ae34f1: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140ae350b: mov rax, rcx
    rax = v2824;

    // 0x140ae357d: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140ae35b5: mov rdi, rsi
    rdi = v2953;

    // 0x140ae35b8: mov r10, rsi
    r10 = v2953;

    // 0x140ae35bb: xor rdi, rdx
    rdi = t1;

    // 0x140ae35be: imul rdi, rdx
    rdi = t2;

    // 0x140ae35c2: mov rcx, rdi
    rcx = v3003;

    // 0x140ae35c5: shr rcx, 0x3c
    rcx = t3;

    // 0x140ae35c9: mov rsi, rdi
    rsi = v3003;

    // 0x140ae35cc: shr rsi, 0x20
    rsi = t4;

    // 0x140ae35d0: shr rsi, cl
    rsi = t5;

    // 0x140ae35d3: xor rsi, rdi
    rsi = t6;

    // 0x140ae35d6: imul rsi, rdx
    rsi = t7;

    // 0x140ae35e4: mov rdi, r10
    rdi = v2994;

    // 0x140ae35e7: xor rdi, rdx
    rdi = t8;

    // 0x140ae35ea: imul rdi, rdx
    rdi = t9;

    // 0x140ae35ee: mov rcx, rdi
    rcx = v3054;

    // 0x140ae35f1: shr rcx, 0x3c
    rcx = t10;

    // 0x140ae35f5: mov rax, rdi
    rax = v3054;

    // 0x140ae35f8: shr rax, 0x20
    rax = t11;

    // 0x140ae35fc: shr rax, cl
    rax = t12;

    // 0x140ae35ff: xor rax, rdi
    rax = t13;

    // 0x140ae3602: imul rax, rdx
    rax = t14;

    // 0x140ae360f: xor rsi, rax
    rsi = t15;

    // 0x140ae361c: xor rcx, rsi
    rcx = t16;

    // 0x140ae3631: mov rdi, r10
    rdi = v2994;

    // 0x140ae3634: mov r11, r10
    r11 = v2994;

    // 0x140ae363b: xor rdi, rsi
    rdi = t17;

    // 0x140ae363e: imul rdi, rsi
    rdi = t18;

    // 0x140ae3642: mov rcx, rdi
    rcx = v3162;

    // 0x140ae3645: shr rcx, 0x3c
    rcx = t19;

    // 0x140ae3649: mov r10, rdi
    r10 = v3162;

    // 0x140ae364c: shr r10, 0x20
    r10 = t20;

    // 0x140ae3650: shr r10, cl
    r10 = t21;

    // 0x140ae3653: xor r10, rdi
    r10 = t22;

    // 0x140ae3656: imul r10, rsi
    r10 = t23;

    // 0x140ae365a: xor r10, rax
    r10 = t24;

    // 0x140ae365d: mov rdx, rax
    rdx = v3090;

    // 0x140ae3671: xor rax, r10
    rax = t25;

    // 0x140ae3689: xor r11, r10
    r11 = t26;

    // 0x140ae368c: imul r11, r10
    r11 = t27;

    // 0x140ae3690: mov rcx, r11
    rcx = v3255;

    // 0x140ae3693: shr rcx, 0x3c
    rcx = t28;

    // 0x140ae3697: mov rdi, r11
    rdi = v3255;

    // 0x140ae369a: shr rdi, 0x20
    rdi = t29;

    // 0x140ae369e: shr rdi, cl
    rdi = t30;

    // 0x140ae36a1: xor rdi, r11
    rdi = t31;

    // 0x140ae36a4: imul rdi, r10
    rdi = t32;

    // 0x140ae36a8: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140ae36ba: mov r11, rcx
    r11 = v3295;

    // 0x140ae36bd: mov r15, rcx
    r15 = v3295;

    // 0x140ae36c0: xor r11, r10
    r11 = t33;

    // 0x140ae36c3: imul r11, r10
    r11 = t34;

    // 0x140ae36c7: mov rcx, r11
    rcx = v3310;

    // 0x140ae36ca: shr rcx, 0x3c
    rcx = t35;

    // 0x140ae36ce: mov rax, r11
    rax = v3310;

    // 0x140ae36d1: shr rax, 0x20
    rax = t36;

    // 0x140ae36d5: shr rax, cl
    rax = t37;

    // 0x140ae36d8: xor rax, r11
    rax = t38;

    // 0x140ae36e5: mov rbx, r15
    rbx = v3301;

    // 0x140ae36e8: xor rbx, r11
    rbx = t39;

    // 0x140ae36eb: imul rbx, r11
    rbx = t40;

    // 0x140ae36ef: mov rcx, rbx
    rcx = v3357;

    // 0x140ae36f2: shr rcx, 0x3c
    rcx = t41;

    // 0x140ae36f6: mov r14, rbx
    r14 = v3357;

    // 0x140ae36f9: shr r14, 0x20
    r14 = t42;

    // 0x140ae36fd: shr r14, cl
    r14 = t43;

    // 0x140ae3700: imul rax, r10
    rax = t44;

    // 0x140ae3704: xor r14, rbx
    r14 = t45;

    // 0x140ae3707: imul r14, r11
    r14 = t46;

    // 0x140ae370b: xor rdi, rdx
    rdi = t47;

    // 0x140ae370e: xor r14, rax
    r14 = t48;

    // 0x140ae3723: sete r10b
    r10 = t49;

    // 0x140ae372e: setne dl
    rdx = t50;

    // 0x140ae3743: sete dl
    rdx = t51;

    // 0x140ae3762: mov r11, r15
    r11 = v3301;

    // 0x140ae3765: xor r11, r10
    r11 = t52;

    // 0x140ae3768: imul r11, r10
    r11 = t53;

    // 0x140ae376c: mov rcx, r11
    rcx = v3517;

    // 0x140ae376f: shr rcx, 0x3c
    rcx = t54;

    // 0x140ae3773: mov rbx, r11
    rbx = v3517;

    // 0x140ae3776: shr rbx, 0x20
    rbx = t55;

    // 0x140ae377a: shr rbx, cl
    rbx = t56;

    // 0x140ae377d: xor rbx, r11
    rbx = t57;

    // 0x140ae3780: imul rbx, r10
    rbx = t58;

    // 0x140ae378b: xor rbx, rax
    rbx = t59;

    // 0x140ae379a: xor rdx, rbx
    rdx = t60;

    // 0x140ae37a4: setne cl
    rcx = t61;

    // 0x140ae37b4: mov r11, r15
    r11 = v3301;

    // 0x140ae37b7: xor r11, r10
    r11 = t62;

    // 0x140ae37ba: imul r11, r10
    r11 = t63;

    // 0x140ae37be: mov rcx, r11
    rcx = v3622;

    // 0x140ae37c1: shr rcx, 0x3c
    rcx = t64;

    // 0x140ae37c5: mov rbx, r11
    rbx = v3622;

    // 0x140ae37c8: shr rbx, 0x20
    rbx = t65;

    // 0x140ae37cc: shr rbx, cl
    rbx = t66;

    // 0x140ae37cf: xor rbx, r11
    rbx = t67;

    // 0x140ae37d2: imul rbx, r10
    rbx = t68;

    // 0x140ae37d6: xor rbx, rax
    rbx = t69;

    // 0x140ae37e5: xor rax, rbx
    rax = t70;

    // 0x140ae37ef: setne dil
    rdi = t71;

    // 0x140ae37f9: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140ae3808: mov r11, rsi
    r11 = v3705;

    // 0x140ae380b: xor r11, r10
    r11 = t72;

    // 0x140ae380e: imul r11, r10
    r11 = t73;

    // 0x140ae3812: mov rcx, r11
    rcx = v3718;

    // 0x140ae3815: shr rcx, 0x3c
    rcx = t74;

    // 0x140ae3819: mov rax, r11
    rax = v3718;

    // 0x140ae381c: shr rax, 0x20
    rax = t75;

    // 0x140ae3820: shr rax, cl
    rax = t76;

    // 0x140ae382d: mov r14, rsi
    r14 = v3705;

    // 0x140ae3830: xor r14, rbx
    r14 = t77;

    // 0x140ae3833: imul r14, rbx
    r14 = t78;

    // 0x140ae3837: mov rcx, r14
    rcx = v3758;

    // 0x140ae383a: shr rcx, 0x3c
    rcx = t79;

    // 0x140ae383e: mov r15, r14
    r15 = v3758;

    // 0x140ae3841: shr r15, 0x20
    r15 = t80;

    // 0x140ae3845: shr r15, cl
    r15 = t81;

    // 0x140ae3848: xor rax, r11
    rax = t82;

    // 0x140ae384b: imul rax, r10
    rax = t83;

    // 0x140ae384f: xor r15, r14
    r15 = t84;

    // 0x140ae3852: imul r15, rbx
    r15 = t85;

    // 0x140ae3856: xor r15, rax
    r15 = t86;

    // 0x140ae3863: xor r10, r15
    r10 = t87;

    // 0x140ae3874: mov rbx, rsi
    rbx = v3705;

    // 0x140ae3877: xor rbx, r11
    rbx = t88;

    // 0x140ae387a: imul rbx, r11
    rbx = t89;

    // 0x140ae387e: mov rcx, rbx
    rcx = v3847;

    // 0x140ae3881: shr rcx, 0x3c
    rcx = t90;

    // 0x140ae3885: mov r14, rbx
    r14 = v3847;

    // 0x140ae3888: shr r14, 0x20
    r14 = t91;

    // 0x140ae388c: shr r14, cl
    r14 = t92;

    // 0x140ae388f: xor r14, rbx
    r14 = t93;

    // 0x140ae3892: imul r14, r11
    r14 = t94;

    // 0x140ae3896: xor r14, rax
    r14 = t95;

    // 0x140ae38aa: xor r11, r14
    r11 = t96;

    // 0x140ae38b7: xor rsi, rbx
    rsi = t97;

    // 0x140ae38ba: imul rsi, rbx
    rsi = t98;

    // 0x140ae38be: mov rcx, rsi
    rcx = v3923;

    // 0x140ae38c1: shr rcx, 0x3c
    rcx = t99;

    // 0x140ae38c5: mov r15, rsi
    r15 = v3923;

    // 0x140ae38c8: shr r15, 0x20
    r15 = t100;

    // 0x140ae38cc: shr r15, cl
    r15 = t101;

    // 0x140ae38cf: or r11, r10
    r11 = t102;

    // 0x140ae38d2: xor r15, rsi
    r15 = t103;

    // 0x140ae38d5: imul r15, rbx
    r15 = t104;

    // 0x140ae38d9: xor r15, rax
    r15 = t105;

    // 0x140ae38e6: xor rcx, r15
    rcx = t106;

    // 0x140ae38ec: or rcx, r11
    rcx = t107;

    // 0x140ae38ef: sete r10b
    r10 = t108;

    // 0x140ae38f3: mov rax, r10
    rax = v4000;

    // 0x140ae3901: or edi, r13d
    rdi = t109;

    // 0x140ae3904: mov ebx, dword ptr [rbp - 0x5c]
    rbx = t110;

    // 0x140ae3907: mov r10d, ebx
    r10 = t110;

    // 0x140ae390a: or r10d, dword ptr [rbp - 0x58]
    r10 = t111;

    // 0x140ae390e: or r10d, edi
    r10 = t112;

    // 0x140ae391f: and r10d, ecx
    r10 = t113;

    // 0x140ae3922: mov cl, byte ptr [rbp - 0x38]
    rcx = t114;

    // 0x140ae3925: or cl, byte ptr [rbp - 0x40]
    rcx = t115;

    // 0x140ae3928: mov dl, byte ptr [rbp - 0x10]
    rdx = t116;

    // 0x140ae392b: or dl, byte ptr [rbp - 1]
    rdx = t117;

    // 0x140ae392e: or cl, dl
    rcx = t118;

    // 0x140ae3930: mov edx, eax
    rdx = t119;

    // 0x140ae3932: or edx, r9d
    rdx = t120;

    // 0x140ae3935: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2824;

    // 0x140ae3942: movzx ecx, cl
    rcx = t121;

    // 0x140ae394b: and r10d, ecx
    r10 = t122;

    // 0x140ae394e: or r10d, edx
    r10 = t122;

    // 0x140ae395b: imul rcx, r10
    rcx = t123;

    // 0x140ae3969: imul rdx, r10
    rdx = t124;

    // 0x140ae3977: add rax, rdx
    rax = t125;

    // 0x140ae397a: mov rdi, rax
    rdi = v4175;

    // 0x140ae398e: adc rax, rcx
    rax = t126;

    // 0x140ae39ab: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140ae39b6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ae39da: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140ae39e6: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140ae39ee: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140ae39fd: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140ae3a09: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140ae3a18: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140ae3a27: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140ae3a33: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140ae3a60: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140ae3a7b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2882;

    // 0x140ae3ac8: mov rax, rcx
    rax = v4288;

    // 0x140ae3acb: and rax, r8
    rax = t127;

    // 0x140ae3ace: mov r11, rcx
    r11 = v4288;

    // 0x140ae3ad1: shr r11, 0x26
    r11 = t128;

    // 0x140ae3ada: lea rsi, [rcx + rdi]
    rsi = t129;

    // 0x140ae3ade: mov rdx, rsi
    rdx = v4542;

    // 0x140ae3ae1: and rdx, r8
    rdx = t130;

    // 0x140ae3ae7: mov edi, r11d
    rdi = t131;

    // 0x140ae3aea: adc edi, 0
    rdi = t132;

    // 0x140ae3aed: shl rdi, 0x26
    rdi = t133;

    // 0x140ae3af1: sub rdx, r10
    rdx = t134;

    // 0x140ae3af4: add rdx, rdi
    rdx = t135;

    // 0x140ae3b13: mov r14, rdi
    r14 = v4609;

    // 0x140ae3b48: mov r8, rcx
    r8 = v4288;

    // 0x140ae3b4b: and r8, r15
    r8 = t136;

    // 0x140ae3b4e: and rsi, r15
    rsi = t137;

    // 0x140ae3b51: mov r15, rcx
    r15 = v4288;

    // 0x140ae3b54: shr r15, 0x24
    r15 = t138;

    // 0x140ae3b5b: adc r15d, 0
    r15 = t139;

    // 0x140ae3b5f: shl r15, 0x24
    r15 = t140;

    // 0x140ae3b63: or r15, rsi
    r15 = t141;

    // 0x140ae3b7e: mov rsi, r10
    rsi = v4409;

    // 0x140ae3b81: sub rsi, r15
    rsi = t142;

    // 0x140ae3b8c: add rcx, 0x598
    rcx = t143;

    // 0x140ae3b9d: and rcx, rsi
    rcx = t144;

    // 0x140ae3ba7: adc r11d, 0
    r11 = t145;

    // 0x140ae3baf: shl r11, 0x26
    r11 = t146;

    // 0x140ae3bb3: or r11, rcx
    r11 = t147;

    // 0x140ae3c1c: mov rax, r10
    rax = v4409;

    // 0x140ae3c1f: mov r10, qword ptr [rbp - 0x50]
    r10 = v4303;

    // 0x140ae3c26: mov rcx, rax
    rcx = v4942;

    // 0x140ae3c4d: sub rcx, rdx
    rcx = v4983;

    // 0x140ae3c60: add r15, rdx
    r15 = v5009;

    // 0x140ae3c67: add r15, rsi
    r15 = v5017;

    // 0x140ae3ca6: sub rax, rcx
    rax = v5099;

    // 0x140ae3cb9: add rsi, rcx
    rsi = v5125;

    // 0x140ae3cc0: add rsi, rdx
    rsi = v5133;

    // 0x140ae3ce4: mov rsi, r9
    rsi = v2805;

    // 0x140ae3cf7: sub r11, qword ptr [rbp - 0x28]
    r11 = t148;

    // 0x140ae3cfb: sub r11, qword ptr [rbp - 0x10]
    r11 = v5202;

    // 0x140ae3d26: mov rdi, rbx
    rdi = v4115;

    // 0x140ae3d39: mov r8, rsi
    r8 = v5182;

    // 0x140ae3d42: mov rsi, rdx
    rsi = v5304;

    // 0x140ae3d4c: add r9, rax
    r9 = v5166;

    // 0x140ae3d59: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4290;

    // 0x140ae3da0: sub rdx, rcx
    rdx = v5402;

    // 0x140ae3db3: add r9, rcx
    r9 = v5432;

    // 0x140ae3dba: add r9, rax
    r9 = v5440;

    // 0x140ae3dc6: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2792;

    // 0x140ae3dcd: mov rbx, rdi
    rbx = v5473;

    // 0x140ae3de1: mov rax, r13
    rax = v5498;

    // 0x140ae3df6: mov r12, r9
    r12 = v5511;

    // 0x140ae3e0b: add r12, rcx
    r12 = v5535;

    // 0x140ae3e0e: mov rsi, r12
    rsi = v5550;

    // 0x140ae3e11: add r12, rax
    r12 = v5504;

    // 0x140ae3e1e: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4051;

    // 0x140ae3e6f: mov rdx, r8
    rdx = v5630;

    // 0x140ae3ec4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2792;

    // 0x140ae3eee: mov rcx, r8
    rcx = v5630;

    // 0x140ae3ef7: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5612;

    // 0x140ae3f33: mov r14, qword ptr [rbp - 0x120]
    r14 = v5294;

    // 0x140ae3f58: mov r8, qword ptr [rbp - 0x10]
    r8 = v4774;

    // 0x140ae3f5c: mov r10, qword ptr [rbp - 0x28]
    r10 = v4727;

    // 0x140ae3f60: lea r8, [r8 + r10]
    r8 = v6006;

    // 0x140ae3f64: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5218;

    // 0x140ae3f7d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5241;

    // 0x140ae3f88: mov r8, qword ptr [rbp - 0x18]
    r8 = v4910;

    // 0x140ae3f8c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5264;

    // 0x140ae3fa1: mov r10, qword ptr [rbp - 0x70]
    r10 = v5029;

    // 0x140ae3fb7: mov r8, qword ptr [rbp - 0x98]
    r8 = v5145;

    // 0x140ae400f: mov rax, qword ptr [rbp - 0x50]
    rax = v4303;

    // 0x140ae4013: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5592;

    // 0x140ae4037: mov rdi, r14
    rdi = v5961;

    // 0x140ae4040: mov r14, qword ptr [rbp - 0x188]
    r14 = v4762;

    // 0x140ae404b: sub rcx, rdx
    rcx = v6237;

    // 0x140ae405b: add rdx, rax
    rdx = v6200;

    // 0x140ae406b: mov r9, qword ptr [rbp - 0x20]
    r9 = v2824;

    // 0x140ae4073: add rax, rsi
    rax = v6279;

    // 0x140ae4083: mov r15, rdi
    r15 = v6228;

    // 0x140ae4086: mov r12, qword ptr [rbp - 0x78]
    r12 = v4342;

    // 0x140ae408a: add rcx, r12
    rcx = t149;

    // 0x140ae408d: sub r13, rcx
    r13 = t150;

    // 0x140ae409a: add rdx, r13
    rdx = t151;

    // 0x140ae40a8: imul rsi, rdx
    rsi = v6332;

    // 0x140ae40ac: add rsi, rcx
    rsi = t152;

    // 0x140ae40c0: mov rdi, r8
    rdi = v6076;

    // 0x140ae40c3: xor rdi, rsi
    rdi = v6376;

    // 0x140ae40ca: mov rcx, rdi
    rcx = v6387;

    // 0x140ae40d1: mov rdx, rdi
    rdx = v6387;

    // 0x140ae40e8: mov r10, r8
    r10 = v6076;

    // 0x140ae40eb: mov r11, r8
    r11 = v6076;

    // 0x140ae40ee: xor r10, rdi
    r10 = v6423;

    // 0x140ae40f5: mov rcx, r10
    rcx = v6436;

    // 0x140ae40fc: mov r8, r10
    r8 = v6436;

    // 0x140ae4111: mov rbx, r8
    rbx = v6476;

    // 0x140ae411e: mov r8, r11
    r8 = v6427;

    // 0x140ae4121: mov rdi, r11
    rdi = v6427;

    // 0x140ae4124: xor rdi, rsi
    rdi = v6482;

    // 0x140ae412b: mov rcx, rdi
    rcx = v6495;

    // 0x140ae4132: mov r11, rdi
    r11 = v6495;

    // 0x140ae415d: mov rdi, r8
    rdi = v6484;

    // 0x140ae4167: xor rdi, rsi
    rdi = v6551;

    // 0x140ae416e: mov rcx, rdi
    rcx = v6573;

    // 0x140ae4175: mov r11, rdi
    r11 = v6573;

    // 0x140ae41c7: mov r11, r8
    r11 = v6484;

    // 0x140ae41ca: xor r11, r10
    r11 = v6684;

    // 0x140ae41d1: mov rcx, r11
    rcx = v6695;

    // 0x140ae41d8: mov rbx, r11
    rbx = v6695;

    // 0x140ae41ec: mov r8, qword ptr [rbp - 0x80]
    r8 = v5452;

    // 0x140ae4227: mov rcx, r14
    rcx = v6245;

    // 0x140ae423a: sub rdx, rsi
    rdx = v6825;

    // 0x140ae4241: mov rax, qword ptr [rbp - 0x110]
    rax = v3224;

    // 0x140ae4248: or rax, qword ptr [rbp - 0x68]
    rax = t153;

    // 0x140ae424c: sete al
    rax = t154;

    // 0x140ae4254: mov r13, qword ptr [rbp - 0x90]
    r13 = v3478;

    // 0x140ae4268: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2994;

    // 0x140ae426c: xor rdi, rax
    rdi = t155;

    // 0x140ae426f: imul rdi, rax
    rdi = t156;

    // 0x140ae4273: mov rcx, rdi
    rcx = v6879;

    // 0x140ae4276: shr rcx, 0x3c
    rcx = t157;

    // 0x140ae427a: mov r10, rdi
    r10 = v6879;

    // 0x140ae427d: shr r10, 0x20
    r10 = t158;

    // 0x140ae4281: shr r10, cl
    r10 = t159;

    // 0x140ae4284: xor r10, rdi
    r10 = t160;

    // 0x140ae4287: imul r10, rax
    r10 = t161;

    // 0x140ae428b: xor r10, qword ptr [rbp - 0x108]
    r10 = t162;

    // 0x140ae4299: add rdx, rsi
    rdx = v6799;

    // 0x140ae429c: mov rcx, r10
    rcx = v6919;

    // 0x140ae429f: sub rcx, rdx
    rcx = v6945;

    // 0x140ae42ac: add rax, rcx
    rax = t163;

    // 0x140ae42ba: add rax, rdx
    rax = v6937;

    // 0x140ae42c0: mov r14, r15
    r14 = v6310;

    // 0x140ae42c3: mov rsi, qword ptr [rbp - 0x190]
    rsi = v5304;

    // 0x140ae42d7: sub rdx, rax
    rdx = v7001;

    // 0x140ae42e5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3678;

    // 0x140ae42ec: or rcx, qword ptr [rbp - 0xf0]
    rcx = t164;

    // 0x140ae42f3: sete bl
    rbx = t165;

    // 0x140ae4303: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3301;

    // 0x140ae430a: xor rdi, rsi
    rdi = t166;

    // 0x140ae430d: imul rdi, rsi
    rdi = t167;

    // 0x140ae4311: mov rcx, rdi
    rcx = v7057;

    // 0x140ae4314: shr rcx, 0x3c
    rcx = t168;

    // 0x140ae4318: mov r10, rdi
    r10 = v7057;

    // 0x140ae431b: shr r10, 0x20
    r10 = t169;

    // 0x140ae431f: shr r10, cl
    r10 = t170;

    // 0x140ae4325: mov r8, qword ptr [rbp - 0x140]
    r8 = v3439;

    // 0x140ae432f: xor r10, rdi
    r10 = t171;

    // 0x140ae4332: imul r10, rsi
    r10 = t172;

    // 0x140ae4336: xor r10, qword ptr [rbp - 0x100]
    r10 = t173;

    // 0x140ae4344: mov rcx, r10
    rcx = v7108;

    // 0x140ae4347: sub rcx, rax
    rcx = v7126;

    // 0x140ae434a: sub rcx, rdx
    rcx = v7128;

    // 0x140ae4357: add rsi, rcx
    rsi = t174;

    // 0x140ae4360: mov r15, qword ptr [rbp - 0x130]
    r15 = v4000;

    // 0x140ae4374: mov r10, qword ptr [rbp - 0x30]
    r10 = v3705;

    // 0x140ae4378: xor r10, rdi
    r10 = t175;

    // 0x140ae437b: imul r10, rdi
    r10 = t176;

    // 0x140ae437f: mov rcx, r10
    rcx = v7183;

    // 0x140ae4382: shr rcx, 0x3c
    rcx = t177;

    // 0x140ae4386: mov r11, r10
    r11 = v7183;

    // 0x140ae4389: shr r11, 0x20
    r11 = t178;

    // 0x140ae438d: shr r11, cl
    r11 = t179;

    // 0x140ae4390: xor r11, r10
    r11 = t180;

    // 0x140ae4393: imul r11, rdi
    r11 = t181;

    // 0x140ae4397: xor r11, qword ptr [rbp - 0xd0]
    r11 = t182;

    // 0x140ae43a2: mov r9, r8
    r9 = v7090;

    // 0x140ae43b0: add rdi, rax
    rdi = v6980;

    // 0x140ae43b3: sub r11, rax
    r11 = v7223;

    // 0x140ae43b6: sub r11, rdx
    r11 = v7257;

    // 0x140ae43b9: sub r11, rsi
    r11 = v7265;

    // 0x140ae43c6: sub rax, rdi
    rax = v7281;

    // 0x140ae43d0: mov r10, rcx
    r10 = v7291;

    // 0x140ae43da: sub r11, rax
    r11 = v7273;

    // 0x140ae43e7: add rcx, r11
    rcx = t183;

    // 0x140ae43ea: add rdi, qword ptr [rbp - 0x158]
    rdi = v4223;

    // 0x140ae43f1: add rdi, rax
    rdi = v7328;

    // 0x140ae43ff: add rdi, rcx
    rdi = v7336;

    // 0x140ae4409: mov rsi, r14
    rsi = v6990;

    // 0x140ae4414: mov r8, qword ptr [rbp - 0x70]
    r8 = v6059;

    // 0x140ae4418: mov rax, r8
    rax = v7397;

    // 0x140ae441e: mov rdi, qword ptr [rbp - 0x198]
    rdi = v4236;

    // 0x140ae4425: sub rdi, rax
    rdi = v7408;

    // 0x140ae4428: mov r14, qword ptr [rbp - 0x80]
    r14 = v6781;

    // 0x140ae442c: mov rdx, r14
    rdx = v7418;

    // 0x140ae4433: add rax, rdx
    rax = v7422;

    // 0x140ae4436: mov rcx, r12
    rcx = v6312;

    // 0x140ae4439: sub rcx, rax
    rcx = v7434;

    // 0x140ae443c: mov r11, qword ptr [rbp - 0x10]
    r11 = v6807;

    // 0x140ae4444: add rdx, rcx
    rdx = v7446;

    // 0x140ae4447: mov rbx, rcx
    rbx = v7446;

    // 0x140ae444c: mov r12, rsi
    r12 = v7378;

    // 0x140ae4458: sub rdi, rdx
    rdi = v7410;

    // 0x140ae445b: sub r8, rax
    r8 = v7479;

    // 0x140ae445e: sub r8, rbx
    r8 = v7494;

    // 0x140ae4461: add rbx, rax
    rbx = v7426;

    // 0x140ae4464: or r9, qword ptr [rbp - 0x28]
    r9 = v7011;

    // 0x140ae446f: or r9, r13
    r9 = v6861;

    // 0x140ae4472: mov rax, rdi
    rax = v7486;

    // 0x140ae447d: sub r8, rax
    r8 = v7502;

    // 0x140ae4480: add rbx, rax
    rbx = v7545;

    // 0x140ae4483: mov r13, r15
    r13 = v7165;

    // 0x140ae4486: or r13, r10
    r13 = v7297;

    // 0x140ae448d: add rbx, r8
    rbx = v7585;

    // 0x140ae4497: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4198;

    // 0x140ae449e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4249;

    // 0x140ae44a9: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4175;

    // 0x140ae44ba: add rdx, rcx
    rdx = v7612;

    // 0x140ae44bd: add rdx, qword ptr [rbp - 0x1a8]
    rdx = v4505;

    // 0x140ae44d5: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4275;

    // 0x140ae44dc: and rax, r10
    rax = t184;

    // 0x140ae44df: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4051;

    // 0x140ae44e9: lea rax, [rcx + rax*2]
    rax = t185;

    // 0x140ae44f7: lea r15, [r10 + rdx]
    r15 = t186;

    // 0x140ae44fb: mov rsi, r15
    rsi = v7685;

    // 0x140ae44fe: sub r15, rax
    r15 = t187;

    // 0x140ae4501: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3301;

    // 0x140ae4508: mov rax, qword ptr [rbp - 0x30]
    rax = v3705;

    // 0x140ae450c: sub rax, rdi
    rax = t188;

    // 0x140ae450f: mov rcx, r9
    rcx = v7536;

    // 0x140ae4512: or rcx, r11
    rcx = v7444;

    // 0x140ae4515: or rcx, r14
    rcx = v7418;

    // 0x140ae451c: mov r8, rax
    r8 = v7725;

    // 0x140ae4529: and rsi, r11
    rsi = t189;

    // 0x140ae452c: mov rax, r10
    rax = v7663;

    // 0x140ae452f: shr rax, 0x26
    rax = t190;

    // 0x140ae4533: shr r10, 0x25
    r10 = t191;

    // 0x140ae4537: and r10d, 0x3592299
    r10 = t192;

    // 0x140ae4541: adc eax, 0
    rax = t193;

    // 0x140ae4544: and r15, r11
    r15 = t194;

    // 0x140ae454a: sbb eax, r10d
    rax = t195;

    // 0x140ae454d: add eax, 0x3ac914c
    rax = t196;

    // 0x140ae4552: shl rax, 0x26
    rax = t197;

    // 0x140ae4556: sub r15, rdi
    r15 = t198;

    // 0x140ae4559: add r15, rax
    r15 = t199;

    // 0x140ae455c: mov rsi, r15
    rsi = v7829;

    // 0x140ae455f: sub rsi, r8
    rsi = v7837;

    // 0x140ae4566: add rsi, r8
    rsi = v7729;

    // 0x140ae4569: add rsi, rdi
    rsi = v7697;

    // 0x140ae4580: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4262;

    // 0x140ae459b: add rsi, rdx
    rsi = v7887;

    // 0x140ae45a5: mov rax, qword ptr [rbp - 0x38]
    rax = v5359;

    // 0x140ae45ad: add rax, qword ptr [rbp - 0x88]
    rax = v4290;

    // 0x140ae45b8: mov r9, qword ptr [rbp - 0x70]
    r9 = v6059;

    // 0x140ae45bc: mov rax, r9
    rax = v7955;

    // 0x140ae45bf: mov r10, qword ptr [rbp - 0x48]
    r10 = v2994;

    // 0x140ae45c3: or rax, r10
    rax = v7959;

    // 0x140ae45c6: lea rdx, [r9 + r10]
    rdx = v7959;

    // 0x140ae45ca: mov rsi, rdx
    rsi = v7968;

    // 0x140ae45d0: mov rdi, r9
    rdi = v7955;

    // 0x140ae45e0: and rsi, r12
    rsi = t200;

    // 0x140ae45e3: shr r10, 0x24
    r10 = t201;

    // 0x140ae45e7: mov rax, r9
    rax = v7955;

    // 0x140ae45f0: or ebx, r10d
    rbx = t202;

    // 0x140ae45f6: adc eax, r10d
    rax = t203;

    // 0x140ae45ff: sbb eax, ebx
    rax = t204;

    // 0x140ae460b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6357;

    // 0x140ae4619: shl rax, 0x24
    rax = t205;

    // 0x140ae461d: or rax, rdx
    rax = v8082;

    // 0x140ae4620: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v4316;

    // 0x140ae4627: sub rdi, rax
    rdi = t206;

    // 0x140ae462e: mov rdx, r9
    rdx = v7955;

    // 0x140ae4642: mov r8, r11
    r8 = v7731;

    // 0x140ae4645: and r10, r11
    r10 = v7731;

    // 0x140ae4665: or r11, r9
    r11 = v8166;

    // 0x140ae4668: sub r11, rax
    r11 = t207;

    // 0x140ae466b: add rax, rdi
    rax = v8089;

    // 0x140ae466e: sub r11, rdi
    r11 = v8211;

    // 0x140ae4675: add r11, rax
    r11 = v8219;

    // 0x140ae4678: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2792;

    // 0x140ae467f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6178;

    // 0x140ae4686: sub rdx, rdi
    rdx = v8249;

    // 0x140ae469c: sub rax, rdx
    rax = v8265;

    // 0x140ae469f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4910;

    // 0x140ae46a3: sub rsi, rdi
    rsi = v8277;

    // 0x140ae46a6: sub rsi, rdx
    rsi = v8279;

    // 0x140ae46a9: add rdx, rdi
    rdx = v8247;

    // 0x140ae46b1: add rdx, rax
    rdx = v8303;

    // 0x140ae46b4: sub rsi, rax
    rsi = v8287;

    // 0x140ae46bf: add rsi, rdx
    rsi = v8307;

    // 0x140ae46c6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4636;

    // 0x140ae46ca: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v4609;

    // 0x140ae46d4: mov rax, qword ptr [rbp - 0x1c8]
    rax = v4329;

    // 0x140ae46db: sub rsi, rax
    rsi = t208;

    // 0x140ae46de: add rsi, qword ptr [rbp - 0x1b0]
    rsi = t209;

    // 0x140ae46e9: add rsi, rax
    rsi = v8369;

    // 0x140ae46f3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4342;

    // 0x140ae46f7: mov rax, qword ptr [rbp - 0xa8]
    rax = v6012;

    // 0x140ae46fe: sub rsi, rax
    rsi = v8410;

    // 0x140ae4705: sub rdx, rax
    rdx = v8361;

    // 0x140ae4708: add rax, rsi
    rax = v8422;

    // 0x140ae470b: sub rdx, rsi
    rdx = v8426;

    // 0x140ae471f: add rdx, rax
    rdx = v8434;

    // 0x140ae4726: mov r12, qword ptr [rbp - 0x90]
    r12 = v6861;

    // 0x140ae472d: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v4355;

    // 0x140ae4754: add r12, r8
    r12 = v8485;

    // 0x140ae4761: mov r9, qword ptr [rbp - 0x30]
    r9 = v8069;

    // 0x140ae4765: mov rsi, r9
    rsi = v8513;

    // 0x140ae476f: mov rcx, rsi
    rcx = v8524;

    // 0x140ae4776: mov rdx, rsi
    rdx = v8524;

    // 0x140ae4780: mov rcx, r14
    rcx = v8493;

    // 0x140ae4783: sub rcx, r8
    rcx = t210;

    // 0x140ae479b: mov rbx, r9
    rbx = v8513;

    // 0x140ae47a5: mov rcx, rbx
    rcx = v8596;

    // 0x140ae47ac: mov rax, rbx
    rax = v8596;

    // 0x140ae47d7: mov rsi, r9
    rsi = v8513;

    // 0x140ae47e1: mov rcx, rsi
    rcx = v8663;

    // 0x140ae47e8: mov r13, rsi
    r13 = v8663;

    // 0x140ae4809: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5294;

    // 0x140ae483e: mov rcx, r9
    rcx = v8771;

    // 0x140ae4845: mov rbx, r9
    rbx = v8771;

    // 0x140ae487b: mov rax, r8
    rax = v8837;

    // 0x140ae487e: xor rax, rbx
    rax = v8839;

    // 0x140ae4885: mov rcx, rax
    rcx = v8850;

    // 0x140ae488c: mov rdx, rax
    rdx = v8850;

    // 0x140ae48aa: mov rbx, r8
    rbx = v8837;

    // 0x140ae48ad: xor rbx, rax
    rbx = v8897;

    // 0x140ae48b4: mov rcx, rbx
    rcx = v8908;

    // 0x140ae48bb: mov rsi, rbx
    rsi = v8908;

    // 0x140ae48d9: mov rdi, r8
    rdi = v8837;

    // 0x140ae48dc: xor rdi, rax
    rdi = v8955;

    // 0x140ae48e3: mov rcx, rdi
    rcx = v8966;

    // 0x140ae48ea: mov rbx, rdi
    rbx = v8966;

    // 0x140ae491a: or rax, rcx
    rax = v8997;

    // 0x140ae492b: xor r8, rax
    r8 = v9047;

    // 0x140ae4932: mov rcx, r8
    rcx = v9056;

    // 0x140ae4939: mov rdi, r8
    rdi = v9056;

    // 0x140ae4972: add r10, qword ptr [rbp - 0x78]
    r10 = t211;

    // 0x140ae497e: add r12, r10
    r12 = v8503;

    // 0x140ae4981: sub r14, r10
    r14 = v8493;

    // 0x140ae4984: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7578;

    // 0x140ae498c: add r14, r12
    r14 = v9171;

    // 0x140ae4993: add r15, qword ptr [rbp - 0x138]
    r15 = v3301;

    // 0x140ae49ab: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2994;

    // 0x140ae49af: sub rcx, rdx
    rcx = t212;

    // 0x140ae49bc: add rax, rcx
    rax = t213;

    // 0x140ae49c3: add rax, rdx
    rax = v9222;

    // 0x140ae49c6: mov rdi, qword ptr [rbp - 0x168]
    rdi = v2915;

    // 0x140ae49cd: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v4381;

    // 0x140ae49d4: sub rdi, rsi
    rdi = v9254;

    // 0x140ae49d7: mov r8, qword ptr [rbp - 0x160]
    r8 = v2934;

    // 0x140ae49de: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v4368;

    // 0x140ae49e5: sbb r8, rdx
    r8 = v9266;

    // 0x140ae49e8: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v4117;

    // 0x140ae49f7: add rdi, rsi
    rdi = v9256;

    // 0x140ae4a00: mov r9, qword ptr [rbp - 0x148]
    r9 = v4051;

    // 0x140ae4a13: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v4394;

    // 0x140ae4a1a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6484;

    // 0x140ae4a21: sub r13, r10
    r13 = t214;

    // 0x140ae4a26: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6759;

    // 0x140ae4a3e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7359;

    // 0x140ae4a51: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v2673;

    // 0x140ae4a5c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7589;

    // 0x140ae4a68: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7642;

    // 0x140ae4a74: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7618;

    // 0x140ae4a80: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7859;

    // 0x140ae4a8c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7911;

    // 0x140ae4a98: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7936;

    // 0x140ae4aac: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8338;

    // 0x140ae4ab8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8391;

    // 0x140ae4ac7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8464;

    // 0x140ae4aff: mov eax, dword ptr [rbp - 0x58]
    rax = t215;

    // 0x140ae4b02: or al, byte ptr [rbp - 0x5c]
    rax = t216;

    // 0x140ae4b05: mov edi, dword ptr [rbp - 0x150]
    rdi = t217;

    // 0x140ae4b0b: or dil, bl
    rdi = t218;

    // 0x140ae4b0e: or dil, al
    rdi = t219;

    // 0x140ae4b11: and dil, r9b
    rdi = t220;

    // 0x140ae4b14: mov eax, dword ptr [rbp - 0x14c]
    rax = t121;

    // 0x140ae4b1a: and al, dil
    rax = t221;

    // 0x140ae4b1d: movzx eax, al
    rax = t222;

    // 0x140ae4b20: and eax, esi
    rax = t223;

    // 0x140ae4b22: or rax, qword ptr [rbp - 0x68]
    rax = v9622;

    // 0x140ae4b26: imul rax, r13
    rax = t224;

    // 0x140ae4b2a: add rax, r10
    rax = t225;

    // 0x140ae4b35: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6629;

    // 0x140ae4b3c: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6919;

    // 0x140ae4b43: sub rdi, rsi
    rdi = t226;

    // 0x140ae4b50: add rax, rdi
    rax = t227;

    // 0x140ae4b5b: add rax, rsi
    rax = v9659;

    // 0x140ae4b70: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7108;

    // 0x140ae4b77: sub rdi, rax
    rdi = t228;

    // 0x140ae4b7a: sub rdi, rsi
    rdi = v9709;

    // 0x140ae4b7d: mov r8, rdi
    r8 = v9717;

    // 0x140ae4b8a: add rdi, r8
    rdi = t229;

    // 0x140ae4b9c: add rax, rsi
    rax = v9741;

    // 0x140ae4bac: add rsi, rdi
    rsi = v9759;

    // 0x140ae4bb7: mov rax, qword ptr [rbp - 0x80]
    rax = v6781;

    // 0x140ae4bd7: add rax, rsi
    rax = v9798;

    // 0x140ae4bdf: sub rsi, rax
    rsi = v9794;

    // 0x140ae4bec: add rdi, rsi
    rdi = v9820;

    // 0x140ae4bf4: sub rsi, rdi
    rsi = v9812;

    // 0x140ae4c01: add r8, rsi
    r8 = v9842;

    // 0x140ae4c0c: sub rsi, r8
    rsi = v9834;

    // 0x140ae4c19: add r9, rsi
    r9 = v9864;

    // 0x140ae4c24: add rdx, qword ptr [rbp - 0x50]
    rdx = v4303;

    // 0x140ae4c28: add rdx, rax
    rdx = v9878;

    // 0x140ae4c2b: add rdx, rdi
    rdx = v9886;

    // 0x140ae4c2e: add rdx, r8
    rdx = v9894;

    // 0x140ae4c31: add rdx, r9
    rdx = v9902;

    // 0x140ae4c4c: pop rbp
    rbp = v2057;

    // 0x140442043: mov rsp, r12
    rsp = v9376;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9389;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9428;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9441;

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
    r9 = v8239;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9478;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9491;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9504;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9193;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9205;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9246;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9640;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9968;

    // 0x14014ff7b: mov rax, rcx
    rax = v9962;

    // 0x14014ff88: mov r10, rsi
    r10 = v10096;

    // 0x14014ff8b: imul r10, r8
    r10 = t230;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10104;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t231;

    // 0x14014ff96: mov rcx, r10
    rcx = v10104;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t232;

    // 0x14014ff9d: shr rbx, cl
    rbx = t233;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10018;

    // 0x14014ffa3: xor rbx, r10
    rbx = t234;

    // 0x14014ffa6: imul rbx, r8
    rbx = t235;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t236;

    // 0x14014ffb1: or rax, r9
    rax = v9992;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t237;

    // 0x14014ffc9: neg rcx
    rcx = t238;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t239;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t240;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t241;

    // 0x14014fff8: imul rdx, rbx
    rdx = t242;

    // 0x140150003: sub r9, rdx
    r9 = t243;

    // 0x140150006: mov rdx, rax
    rdx = v10160;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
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

    // 0x14043a0c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14000f0ee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14000f0ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ae34d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ae34ea: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x140ae3505: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa8bd34dfe899e38c;

    // 0x140ae350e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2824;

    // 0x140ae354b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2882;

    // 0x140ae356b: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x95;
    *(uint8_t*)0x7fff001fecce = 0x4b;
    *(uint8_t*)0x7fff001feccd = 0x43;
    *(uint8_t*)0x7fff001feccc = 0xb6;
    *(uint8_t*)0x7fff001feccb = 0x59;
    *(uint8_t*)0x7fff001fecca = 0x8a;
    *(uint8_t*)0x7fff001fecc9 = 0x6;
    *(uint64_t*)0x7fff001fecc8 = v2915;

    // 0x140ae3576: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xff;
    *(uint8_t*)0x7fff001fecd6 = 0xff;
    *(uint8_t*)0x7fff001fecd5 = 0xff;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v2934;

    // 0x140ae358f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd6da3d57848bff8d;

    // 0x140ae3592: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140ae35a2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb602e1a240f3bf9f;

    // 0x140ae361f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t328;
    *(uint8_t*)0x7fff001fedce = t329;
    *(uint8_t*)0x7fff001fedcd = t330;
    *(uint8_t*)0x7fff001fedcc = t331;
    *(uint8_t*)0x7fff001fedcb = t332;
    *(uint8_t*)0x7fff001fedca = t333;
    *(uint8_t*)0x7fff001fedc9 = t334;
    *(uint64_t*)0x7fff001fedc8 = v3116;

    // 0x140ae3637: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t335;
    *(uint8_t*)0x7fff001fedee = t336;
    *(uint8_t*)0x7fff001feded = t337;
    *(uint8_t*)0x7fff001fedec = t338;
    *(uint8_t*)0x7fff001fedeb = t339;
    *(uint8_t*)0x7fff001fedea = t340;
    *(uint8_t*)0x7fff001fede9 = t341;
    *(uint64_t*)0x7fff001fede8 = v2994;

    // 0x140ae3660: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t342;
    *(uint8_t*)0x7fff001fed2e = t343;
    *(uint8_t*)0x7fff001fed2d = t344;
    *(uint8_t*)0x7fff001fed2c = t345;
    *(uint8_t*)0x7fff001fed2b = t346;
    *(uint8_t*)0x7fff001fed2a = t347;
    *(uint8_t*)0x7fff001fed29 = t348;
    *(uint64_t*)0x7fff001fed28 = v3090;

    // 0x140ae3674: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t349;
    *(uint8_t*)0x7fff001fed26 = t350;
    *(uint8_t*)0x7fff001fed25 = t351;
    *(uint8_t*)0x7fff001fed24 = t352;
    *(uint8_t*)0x7fff001fed23 = t353;
    *(uint8_t*)0x7fff001fed22 = t354;
    *(uint8_t*)0x7fff001fed21 = t355;
    *(uint64_t*)0x7fff001fed20 = v3224;

    // 0x140ae3720: cmp r14, rcx
    *(bytes<0>*)<sym> = t356;

    // 0x140ae3727: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v3439;

    // 0x140ae3731: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t357;
    *(uint32_t*)0x7fff001fedd4 = t358;

    // 0x140ae3740: cmp rdi, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x140ae3746: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3478;

    // 0x140ae375b: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = t360;
    *(uint8_t*)0x7fff001fecfe = t361;
    *(uint8_t*)0x7fff001fecfd = t362;
    *(uint8_t*)0x7fff001fecfc = t363;
    *(uint8_t*)0x7fff001fecfb = t364;
    *(uint8_t*)0x7fff001fecfa = t365;
    *(uint8_t*)0x7fff001fecf9 = t366;
    *(uint64_t*)0x7fff001fecf8 = v3301;

    // 0x140ae3784: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t367;
    *(uint8_t*)0x7fff001fed36 = t368;
    *(uint8_t*)0x7fff001fed35 = t369;
    *(uint8_t*)0x7fff001fed34 = t370;
    *(uint8_t*)0x7fff001fed33 = t371;
    *(uint8_t*)0x7fff001fed32 = t372;
    *(uint8_t*)0x7fff001fed31 = t373;
    *(uint64_t*)0x7fff001fed30 = v3386;

    // 0x140ae379d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t374;
    *(uint8_t*)0x7fff001fed46 = t375;
    *(uint8_t*)0x7fff001fed45 = t376;
    *(uint8_t*)0x7fff001fed44 = t377;
    *(uint8_t*)0x7fff001fed43 = t378;
    *(uint8_t*)0x7fff001fed42 = t379;
    *(uint8_t*)0x7fff001fed41 = t380;
    *(uint64_t*)0x7fff001fed40 = v3584;

    // 0x140ae37a7: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = t381;
    *(uint32_t*)0x7fff001fedd8 = t382;

    // 0x140ae37e8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t383;
    *(uint8_t*)0x7fff001fed5e = t384;
    *(uint8_t*)0x7fff001fed5d = t385;
    *(uint8_t*)0x7fff001fed5c = t386;
    *(uint8_t*)0x7fff001fed5b = t387;
    *(uint8_t*)0x7fff001fed5a = t388;
    *(uint8_t*)0x7fff001fed59 = t389;
    *(uint64_t*)0x7fff001fed58 = v3678;

    // 0x140ae37f3: mov dword ptr [rbp - 0x150], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = t390;
    *(uint32_t*)0x7fff001fece0 = t391;

    // 0x140ae3870: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t392;
    *(uint8_t*)0x7fff001fee06 = t393;
    *(uint8_t*)0x7fff001fee05 = t394;
    *(uint8_t*)0x7fff001fee04 = t395;
    *(uint8_t*)0x7fff001fee03 = t396;
    *(uint8_t*)0x7fff001fee02 = t397;
    *(uint8_t*)0x7fff001fee01 = t398;
    *(uint64_t*)0x7fff001fee00 = v3705;

    // 0x140ae3899: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t399;
    *(uint8_t*)0x7fff001fed66 = t400;
    *(uint8_t*)0x7fff001fed65 = t401;
    *(uint8_t*)0x7fff001fed64 = t402;
    *(uint8_t*)0x7fff001fed63 = t403;
    *(uint8_t*)0x7fff001fed62 = t404;
    *(uint8_t*)0x7fff001fed61 = t405;
    *(uint64_t*)0x7fff001fed60 = v3794;

    // 0x140ae38f6: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v4000;

    // 0x140ae38fd: mov dword ptr [rbp - 0x54], r13d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x140ae3901: or edi, r13d
    *(bytes<0>*)<sym> = t406;

    // 0x140ae3904: mov ebx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t358;

    // 0x140ae390a: or r10d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t407;

    // 0x140ae390e: or r10d, edi
    *(bytes<0>*)<sym> = t408;

    // 0x140ae3915: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4051;

    // 0x140ae391f: and r10d, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x140ae3930: mov edx, eax
    *(bytes<0>*)<sym> = t410;

    // 0x140ae3932: or edx, r9d
    *(bytes<0>*)<sym> = t411;

    // 0x140ae393b: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4117;

    // 0x140ae3942: movzx ecx, cl
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x140ae3945: mov dword ptr [rbp - 0x14c], ecx
    *(uint8_t*)0x7fff001fece7 = t414;
    *(uint8_t*)0x7fff001fece6 = t415;
    *(uint8_t*)0x7fff001fece5 = t416;
    *(uint8_t*)0x7fff001fece4 = v4135;
    *(uint32_t*)0x7fff001fece4 = v4136;

    // 0x140ae394b: and r10d, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x140ae397d: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t418;
    *(uint8_t*)0x7fff001fec96 = t419;
    *(uint8_t*)0x7fff001fec95 = t420;
    *(uint8_t*)0x7fff001fec94 = t421;
    *(uint8_t*)0x7fff001fec93 = t422;
    *(uint8_t*)0x7fff001fec92 = t423;
    *(uint8_t*)0x7fff001fec91 = t424;
    *(uint64_t*)0x7fff001fec90 = v4175;

    // 0x140ae3991: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t425;
    *(uint8_t*)0x7fff001fed4e = t426;
    *(uint8_t*)0x7fff001fed4d = t427;
    *(uint8_t*)0x7fff001fed4c = t428;
    *(uint8_t*)0x7fff001fed4b = t429;
    *(uint8_t*)0x7fff001fed4a = t430;
    *(uint8_t*)0x7fff001fed49 = t431;
    *(uint64_t*)0x7fff001fed48 = v4198;

    // 0x140ae39af: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xe5;
    *(uint8_t*)0x7fff001fecde = 0xbe;
    *(uint8_t*)0x7fff001fecdd = 0x65;
    *(uint8_t*)0x7fff001fecdc = 0xe5;
    *(uint8_t*)0x7fff001fecdb = 0xb1;
    *(uint8_t*)0x7fff001fecda = 0x46;
    *(uint8_t*)0x7fff001fecd9 = 0x83;
    *(uint64_t*)0x7fff001fecd8 = v4223;

    // 0x140ae39bb: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t432;
    *(uint8_t*)0x7fff001fec9e = t433;
    *(uint8_t*)0x7fff001fec9d = t434;
    *(uint8_t*)0x7fff001fec9c = t435;
    *(uint8_t*)0x7fff001fec9b = t436;
    *(uint8_t*)0x7fff001fec9a = t437;
    *(uint8_t*)0x7fff001fec99 = t438;
    *(uint64_t*)0x7fff001fec98 = v4236;

    // 0x140ae39c7: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4249;

    // 0x140ae39d3: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4262;

    // 0x140ae39df: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t439;
    *(uint8_t*)0x7fff001fed3e = t440;
    *(uint8_t*)0x7fff001fed3d = t441;
    *(uint8_t*)0x7fff001fed3c = t442;
    *(uint8_t*)0x7fff001fed3b = t443;
    *(uint8_t*)0x7fff001fed3a = t444;
    *(uint8_t*)0x7fff001fed39 = t445;
    *(uint64_t*)0x7fff001fed38 = v4275;

    // 0x140ae39f6: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4290;

    // 0x140ae3a05: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v4303;

    // 0x140ae3a11: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t446;
    *(uint8_t*)0x7fff001fec7e = t447;
    *(uint8_t*)0x7fff001fec7d = t448;
    *(uint8_t*)0x7fff001fec7c = t449;
    *(uint8_t*)0x7fff001fec7b = t450;
    *(uint8_t*)0x7fff001fec7a = t451;
    *(uint8_t*)0x7fff001fec79 = t452;
    *(uint64_t*)0x7fff001fec78 = v4316;

    // 0x140ae3a20: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t453;
    *(uint8_t*)0x7fff001fec6e = t454;
    *(uint8_t*)0x7fff001fec6d = t455;
    *(uint8_t*)0x7fff001fec6c = t456;
    *(uint8_t*)0x7fff001fec6b = t457;
    *(uint8_t*)0x7fff001fec6a = t458;
    *(uint8_t*)0x7fff001fec69 = t459;
    *(uint64_t*)0x7fff001fec68 = v4329;

    // 0x140ae3a2f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t460;
    *(uint8_t*)0x7fff001fedbe = t461;
    *(uint8_t*)0x7fff001fedbd = t462;
    *(uint8_t*)0x7fff001fedbc = t463;
    *(uint8_t*)0x7fff001fedbb = t464;
    *(uint8_t*)0x7fff001fedba = t465;
    *(uint8_t*)0x7fff001fedb9 = t466;
    *(uint64_t*)0x7fff001fedb8 = v4342;

    // 0x140ae3a3b: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t467;
    *(uint8_t*)0x7fff001fec66 = t468;
    *(uint8_t*)0x7fff001fec65 = t469;
    *(uint8_t*)0x7fff001fec64 = t470;
    *(uint8_t*)0x7fff001fec63 = t471;
    *(uint8_t*)0x7fff001fec62 = t472;
    *(uint8_t*)0x7fff001fec61 = t473;
    *(uint64_t*)0x7fff001fec60 = v4355;

    // 0x140ae3a4a: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4368;

    // 0x140ae3a59: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4381;

    // 0x140ae3a68: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t474;
    *(uint8_t*)0x7fff001fec46 = t475;
    *(uint8_t*)0x7fff001fec45 = t476;
    *(uint8_t*)0x7fff001fec44 = t477;
    *(uint8_t*)0x7fff001fec43 = t478;
    *(uint8_t*)0x7fff001fec42 = t479;
    *(uint8_t*)0x7fff001fec41 = t480;
    *(uint64_t*)0x7fff001fec40 = v4394;

    // 0x140ae3aae: movups xmmword ptr [r8 + r10], xmm0
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffff954b43b6598a06ea;

    // 0x140ae3ab7: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4505;

    // 0x140ae3ae4: cmp rdx, rdi
    *(bytes<0>*)<sym> = t481;

    // 0x140ae3ae7: mov edi, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x140ae3aea: adc edi, 0
    *(bytes<0>*)<sym> = t483;

    // 0x140ae3b0c: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x42;
    *(uint8_t*)0x7fff001fec76 = 0xe5;
    *(uint8_t*)0x7fff001fec75 = 0xf;
    *(uint8_t*)0x7fff001fec74 = 0x37;
    *(uint8_t*)0x7fff001fec73 = 0xef;
    *(uint8_t*)0x7fff001fec72 = 0x40;
    *(uint8_t*)0x7fff001fec71 = 0x30;
    *(uint64_t*)0x7fff001fec70 = v4609;

    // 0x140ae3b26: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4636;

    // 0x140ae3b58: cmp rsi, r8
    *(bytes<0>*)<sym> = t484;

    // 0x140ae3b5b: adc r15d, 0
    *(bytes<0>*)<sym> = t485;

    // 0x140ae3b66: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t486;
    *(uint8_t*)0x7fff001fee0e = t487;
    *(uint8_t*)0x7fff001fee0d = t488;
    *(uint8_t*)0x7fff001fee0c = t489;
    *(uint8_t*)0x7fff001fee0b = t490;
    *(uint8_t*)0x7fff001fee0a = t491;
    *(uint8_t*)0x7fff001fee09 = t492;
    *(uint64_t*)0x7fff001fee08 = v4727;

    // 0x140ae3b77: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xd6da3d57848bff8e;

    // 0x140ae3b88: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4774;

    // 0x140ae3ba0: cmp rcx, rax
    *(bytes<0>*)<sym> = t493;

    // 0x140ae3ba7: adc r11d, 0
    *(bytes<0>*)<sym> = t494;

    // 0x140ae3bab: mov qword ptr [rdi + r10], rax
    *(uint64_t*)0x7fff001fecb0 = v4814;

    // 0x140ae3bea: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = 0x8;
    *(uint8_t*)0x7fff001fec86 = 0xaa;
    *(uint8_t*)0x7fff001fec85 = 0x2c;
    *(uint8_t*)0x7fff001fec84 = 0x52;
    *(uint8_t*)0x7fff001fec83 = 0x14;
    *(uint8_t*)0x7fff001fec82 = 0x7a;
    *(uint8_t*)0x7fff001fec81 = 0x1b;
    *(uint64_t*)0x7fff001fec80 = v4880;

    // 0x140ae3c0b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4910;

    // 0x140ae3c6a: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v5029;

    // 0x140ae3c8b: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4762;

    // 0x140ae3cc3: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5145;

    // 0x140ae3d03: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v5218;

    // 0x140ae3d11: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5241;

    // 0x140ae3d1f: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v5264;

    // 0x140ae3d3c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb602e1a240f3bfa0;

    // 0x140ae3d45: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5304;

    // 0x140ae3d7e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5359;

    // 0x140ae3d8f: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x25;
    *(uint8_t*)0x7fff001fed16 = 0x3c;
    *(uint8_t*)0x7fff001fed15 = 0x7d;
    *(uint8_t*)0x7fff001fed14 = 0xa;
    *(uint8_t*)0x7fff001fed13 = 0x5a;
    *(uint8_t*)0x7fff001fed12 = 0x71;
    *(uint8_t*)0x7fff001fed11 = 0x72;
    *(uint64_t*)0x7fff001fed10 = v5294;

    // 0x140ae3dbd: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v5452;

    // 0x140ae3def: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xee;
    *(uint64_t*)0x7fff001fec58 = v2673;

    // 0x140ae3e04: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5535;

    // 0x140ae3e38: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5592;

    // 0x140ae3e4c: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v5612;

    // 0x140ae3e83: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae3e8c: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae3efe: cmp qword ptr [rbp - 0xa8], r14
    *(bytes<0>*)<sym> = v5535;

    // 0x140ae3f0f: cmp r14, r8
    *(bytes<0>*)<sym> = v5881;

    // 0x140ae3f19: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae3f2a: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae3f55: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae3f6f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6012;

    // 0x140ae3f84: mov qword ptr [r10 + r13], r8
    *(uint64_t*)0x7fff001fecb0 = v6012;

    // 0x140ae3f93: mov qword ptr [r10 + r13], r8
    *(uint8_t*)0x7fff001fecb7 = 0xce;
    *(uint8_t*)0x7fff001fecb6 = 0xc9;
    *(uint8_t*)0x7fff001fecb5 = 0xec;
    *(uint8_t*)0x7fff001fecb4 = 0x48;
    *(uint8_t*)0x7fff001fecb3 = 0xe5;
    *(uint8_t*)0x7fff001fecb2 = 0xb5;
    *(uint8_t*)0x7fff001fecb1 = 0xb8;
    *(uint64_t*)0x7fff001fecb0 = v6040;

    // 0x140ae3fa9: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6059;

    // 0x140ae3fcc: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae4008: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xb4;
    *(uint8_t*)0x7fff001fed96 = 0x73;
    *(uint8_t*)0x7fff001fed95 = 0xee;
    *(uint8_t*)0x7fff001fed94 = 0x7a;
    *(uint8_t*)0x7fff001fed93 = 0xc7;
    *(uint8_t*)0x7fff001fed92 = 0xc8;
    *(uint8_t*)0x7fff001fed91 = 0xba;
    *(uint64_t*)0x7fff001fed90 = v6178;

    // 0x140ae40af: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t495;
    *(uint8_t*)0x7fff001fed9e = t496;
    *(uint8_t*)0x7fff001fed9d = t497;
    *(uint8_t*)0x7fff001fed9c = t498;
    *(uint8_t*)0x7fff001fed9b = t499;
    *(uint8_t*)0x7fff001fed9a = t500;
    *(uint8_t*)0x7fff001fed99 = t501;
    *(uint64_t*)0x7fff001fed98 = v6357;

    // 0x140ae4160: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6484;

    // 0x140ae4199: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x96;
    *(uint8_t*)0x7fff001fed6e = 0xa7;
    *(uint8_t*)0x7fff001fed6d = 0xe9;
    *(uint8_t*)0x7fff001fed6c = 0xd3;
    *(uint8_t*)0x7fff001fed6b = 0x65;
    *(uint8_t*)0x7fff001fed6a = 0x67;
    *(uint8_t*)0x7fff001fed69 = 0x9;
    *(uint64_t*)0x7fff001fed68 = v6629;

    // 0x140ae41b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5d;
    *(uint8_t*)0x7fff001fed76 = 0x6f;
    *(uint8_t*)0x7fff001fed75 = 0xfd;
    *(uint8_t*)0x7fff001fed74 = 0xfd;
    *(uint8_t*)0x7fff001fed73 = 0xd3;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xac;
    *(uint64_t*)0x7fff001fed70 = v6664;

    // 0x140ae41f0: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6293;

    // 0x140ae420b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x5;
    *(uint8_t*)0x7fff001fed86 = 0x71;
    *(uint8_t*)0x7fff001fed85 = 0xdc;
    *(uint8_t*)0x7fff001fed84 = 0x6;
    *(uint8_t*)0x7fff001fed83 = 0x2a;
    *(uint8_t*)0x7fff001fed82 = 0x3e;
    *(uint8_t*)0x7fff001fed81 = 0x4f;
    *(uint64_t*)0x7fff001fed80 = v6759;

    // 0x140ae421c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6781;

    // 0x140ae422c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6807;

    // 0x140ae4292: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t502;
    *(uint8_t*)0x7fff001fed26 = t503;
    *(uint8_t*)0x7fff001fed25 = t504;
    *(uint8_t*)0x7fff001fed24 = t505;
    *(uint8_t*)0x7fff001fed23 = t506;
    *(uint8_t*)0x7fff001fed22 = t507;
    *(uint8_t*)0x7fff001fed21 = t508;
    *(uint64_t*)0x7fff001fed20 = v6919;

    // 0x140ae42b3: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6861;

    // 0x140ae42dd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7011;

    // 0x140ae433d: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t509;
    *(uint8_t*)0x7fff001fed2e = t510;
    *(uint8_t*)0x7fff001fed2d = t511;
    *(uint8_t*)0x7fff001fed2c = t512;
    *(uint8_t*)0x7fff001fed2b = t513;
    *(uint8_t*)0x7fff001fed2a = t514;
    *(uint8_t*)0x7fff001fed29 = t515;
    *(uint64_t*)0x7fff001fed28 = v7108;

    // 0x140ae43a5: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7090;

    // 0x140ae43d3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7291;

    // 0x140ae43f8: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7165;

    // 0x140ae4402: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xe5;
    *(uint8_t*)0x7fff001fed46 = 0xbe;
    *(uint8_t*)0x7fff001fed45 = 0x65;
    *(uint8_t*)0x7fff001fed44 = 0xe5;
    *(uint8_t*)0x7fff001fed43 = 0xb1;
    *(uint8_t*)0x7fff001fed42 = 0x46;
    *(uint8_t*)0x7fff001fed41 = 0x83;
    *(uint64_t*)0x7fff001fed40 = v7359;

    // 0x140ae4468: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7518;

    // 0x140ae4479: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7536;

    // 0x140ae4490: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7589;

    // 0x140ae44b3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7618;

    // 0x140ae44c4: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7642;

    // 0x140ae4537: and r10d, 0x3592299
    *(bytes<0>*)<sym> = t516;

    // 0x140ae453e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t517;

    // 0x140ae4541: adc eax, 0
    *(bytes<0>*)<sym> = t518;

    // 0x140ae4547: cmp rsi, r15
    *(bytes<0>*)<sym> = t519;

    // 0x140ae454a: sbb eax, r10d
    *(bytes<0>*)<sym> = t520;

    // 0x140ae454d: add eax, 0x3ac914c
    *(bytes<0>*)<sym> = t521;

    // 0x140ae456c: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t522;
    *(uint8_t*)0x7fff001fed3e = t523;
    *(uint8_t*)0x7fff001fed3d = t524;
    *(uint8_t*)0x7fff001fed3c = t525;
    *(uint8_t*)0x7fff001fed3b = t526;
    *(uint8_t*)0x7fff001fed3a = t527;
    *(uint8_t*)0x7fff001fed39 = t528;
    *(uint64_t*)0x7fff001fed38 = v7859;

    // 0x140ae459e: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v7911;

    // 0x140ae45b4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v7936;

    // 0x140ae45f0: or ebx, r10d
    *(bytes<0>*)<sym> = t529;

    // 0x140ae45f3: cmp rsi, rdi
    *(bytes<0>*)<sym> = v7991;

    // 0x140ae45f6: adc eax, r10d
    *(bytes<0>*)<sym> = t530;

    // 0x140ae45fc: cmp rsi, rdx
    *(bytes<0>*)<sym> = v7991;

    // 0x140ae45ff: sbb eax, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x140ae4615: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0xe5;
    *(uint8_t*)0x7fff001fee02 = 0xb5;
    *(uint8_t*)0x7fff001fee01 = 0xb8;
    *(uint64_t*)0x7fff001fee00 = v8069;

    // 0x140ae464b: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae4658: cmp r10, r9
    *(bytes<0>*)<sym> = v8134;

    // 0x140ae46bb: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7578;

    // 0x140ae46c2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8338;

    // 0x140ae46ec: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t532;
    *(uint8_t*)0x7fff001fedae = t533;
    *(uint8_t*)0x7fff001fedad = t534;
    *(uint8_t*)0x7fff001fedac = t535;
    *(uint8_t*)0x7fff001fedab = t536;
    *(uint8_t*)0x7fff001fedaa = t537;
    *(uint8_t*)0x7fff001feda9 = t538;
    *(uint64_t*)0x7fff001feda8 = v8391;

    // 0x140ae4722: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8464;

    // 0x140ae4786: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t539;
    *(uint8_t*)0x7fff001fedbe = t540;
    *(uint8_t*)0x7fff001fedbd = t541;
    *(uint8_t*)0x7fff001fedbc = t542;
    *(uint8_t*)0x7fff001fedbb = t543;
    *(uint8_t*)0x7fff001fedba = t544;
    *(uint8_t*)0x7fff001fedb9 = t545;
    *(uint64_t*)0x7fff001fedb8 = v8555;

    // 0x140ae4866: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8cd0d56fab5b050c;

    // 0x140ae4959: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae4a4d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x87;
    *(uint8_t*)0x7fff001fedee = 0xc7;
    *(uint8_t*)0x7fff001feded = 0xc5;
    *(uint8_t*)0x7fff001fedec = 0x59;
    *(uint8_t*)0x7fff001fedeb = 0xf6;
    *(uint8_t*)0x7fff001fedea = 0xd5;
    *(uint8_t*)0x7fff001fede9 = 0xbe;
    *(uint64_t*)0x7fff001fede8 = v9363;

    // 0x140ae4a58: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x87;
    *(uint8_t*)0x7fff001fee46 = 0xc7;
    *(uint8_t*)0x7fff001fee45 = 0xc5;
    *(uint8_t*)0x7fff001fee44 = 0x59;
    *(uint8_t*)0x7fff001fee43 = 0xf6;
    *(uint8_t*)0x7fff001fee42 = 0xd5;
    *(uint8_t*)0x7fff001fee41 = 0xbe;
    *(uint64_t*)0x7fff001fee40 = v9363;

    // 0x140ae4a63: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9389;

    // 0x140ae4a6f: mov qword ptr [r12 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9402;

    // 0x140ae4a7b: mov qword ptr [r12 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9415;

    // 0x140ae4a87: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t546;
    *(uint8_t*)0x7fff001fee76 = t547;
    *(uint8_t*)0x7fff001fee75 = t548;
    *(uint8_t*)0x7fff001fee74 = t549;
    *(uint8_t*)0x7fff001fee73 = t550;
    *(uint8_t*)0x7fff001fee72 = t551;
    *(uint8_t*)0x7fff001fee71 = t552;
    *(uint64_t*)0x7fff001fee70 = v9428;

    // 0x140ae4a93: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9441;

    // 0x140ae4a9c: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9454;

    // 0x140ae4aa4: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t553;
    *(uint8_t*)0x7fff001fef2e = t554;
    *(uint8_t*)0x7fff001fef2d = t555;
    *(uint8_t*)0x7fff001fef2c = t556;
    *(uint8_t*)0x7fff001fef2b = t557;
    *(uint8_t*)0x7fff001fef2a = t558;
    *(uint8_t*)0x7fff001fef29 = t559;
    *(uint64_t*)0x7fff001fef28 = v8239;

    // 0x140ae4ab0: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9478;

    // 0x140ae4abf: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t560;
    *(uint8_t*)0x7fff001fef3e = t561;
    *(uint8_t*)0x7fff001fef3d = t562;
    *(uint8_t*)0x7fff001fef3c = t563;
    *(uint8_t*)0x7fff001fef3b = t564;
    *(uint8_t*)0x7fff001fef3a = t565;
    *(uint8_t*)0x7fff001fef39 = t566;
    *(uint64_t*)0x7fff001fef38 = v9491;

    // 0x140ae4acb: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v9504;

    // 0x140ae4ad3: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t567;
    *(uint8_t*)0x7fff001fef66 = t568;
    *(uint8_t*)0x7fff001fef65 = t569;
    *(uint8_t*)0x7fff001fef64 = t570;
    *(uint8_t*)0x7fff001fef63 = t571;
    *(uint8_t*)0x7fff001fef62 = t572;
    *(uint8_t*)0x7fff001fef61 = t573;
    *(uint64_t*)0x7fff001fef60 = v9193;

    // 0x140ae4adb: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t574;
    *(uint8_t*)0x7fff001fef96 = t575;
    *(uint8_t*)0x7fff001fef95 = t576;
    *(uint8_t*)0x7fff001fef94 = t577;
    *(uint8_t*)0x7fff001fef93 = t578;
    *(uint8_t*)0x7fff001fef92 = t579;
    *(uint8_t*)0x7fff001fef91 = t580;
    *(uint64_t*)0x7fff001fef90 = v9205;

    // 0x140ae4ae3: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t581;
    *(uint8_t*)0x7fff001fef9e = t582;
    *(uint8_t*)0x7fff001fef9d = t583;
    *(uint8_t*)0x7fff001fef9c = t584;
    *(uint8_t*)0x7fff001fef9b = t585;
    *(uint8_t*)0x7fff001fef9a = t586;
    *(uint8_t*)0x7fff001fef99 = t587;
    *(uint64_t*)0x7fff001fef98 = v9246;

    // 0x140ae4aeb: mov qword ptr [r12 + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v9296;

    // 0x140ae4af3: mov qword ptr [r12 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9288;

    // 0x140ae4aff: mov eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t382;

    // 0x140ae4b05: mov edi, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t391;

    // 0x140ae4b1d: movzx eax, al
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x140ae4b20: and eax, esi
    *(bytes<0>*)<sym> = t590;

    // 0x140ae4b2d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t591;
    *(uint8_t*)0x7fff001fefb6 = t592;
    *(uint8_t*)0x7fff001fefb5 = t593;
    *(uint8_t*)0x7fff001fefb4 = t594;
    *(uint8_t*)0x7fff001fefb3 = t595;
    *(uint8_t*)0x7fff001fefb2 = t596;
    *(uint8_t*)0x7fff001fefb1 = t597;
    *(uint64_t*)0x7fff001fefb0 = v9640;

    // 0x140ae4baf: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9767;

    // 0x140442046: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x14044204b;

    // 0x140442053: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x140442057;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t598;
    *(uint8_t*)0x7fff001feff6 = t599;
    *(uint8_t*)0x7fff001feff5 = t600;
    *(uint8_t*)0x7fff001feff4 = t601;
    *(uint8_t*)0x7fff001feff3 = t602;
    *(uint8_t*)0x7fff001feff2 = t603;
    *(uint8_t*)0x7fff001feff1 = t604;
    *(uint64_t*)0x7fff001feff0 = v9974;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t605;
    *(uint8_t*)0x7fff001fefee = t606;
    *(uint8_t*)0x7fff001fefed = t607;
    *(uint8_t*)0x7fff001fefec = t608;
    *(uint8_t*)0x7fff001fefeb = t609;
    *(uint8_t*)0x7fff001fefea = t610;
    *(uint8_t*)0x7fff001fefe9 = t611;
    *(uint64_t*)0x7fff001fefe8 = v9982;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t612;
    *(uint8_t*)0x7fff001fefe6 = t613;
    *(uint8_t*)0x7fff001fefe5 = t614;
    *(uint8_t*)0x7fff001fefe4 = t615;
    *(uint8_t*)0x7fff001fefe3 = t616;
    *(uint8_t*)0x7fff001fefe2 = t617;
    *(uint8_t*)0x7fff001fefe1 = t618;
    *(uint64_t*)0x7fff001fefe0 = v10014;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t619;
    *(uint8_t*)0x7fff001fefde = t620;
    *(uint8_t*)0x7fff001fefdd = t621;
    *(uint8_t*)0x7fff001fefdc = t622;
    *(uint8_t*)0x7fff001fefdb = t623;
    *(uint8_t*)0x7fff001fefda = t624;
    *(uint8_t*)0x7fff001fefd9 = t625;
    *(uint64_t*)0x7fff001fefd8 = v10012;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;
```
