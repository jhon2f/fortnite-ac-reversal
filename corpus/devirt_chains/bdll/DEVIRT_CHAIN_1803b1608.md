# Devirtualized pseudocode — chain bdll_1803b1608

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b1608` |
| seed | `0x4584d853a7482caa` |
| insns_emulated | `3308` |
| expected_insns | `862` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b206e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 847 |
| raw mem_writes | 5852 |
| stmts after lifting | 2103 |
| constant-only writes before fold | 1086 |
| constant-only writes after fold  | 1086 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 526 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b2070
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2247)
    t2 = (v2870 - v2860)
    t3 = (v2880 + v2872)
    t4 = (v2944 ^ v2942)
    t5 = (v2946 * v2942)
    t6 = (v2957 >> 0x3c)
    t7 = (v2966 >> 0x20)
    t8 = (v2968 >> (zext<64>(extract<7:0>(v2959)) & 0x3f))
    t9 = (v2984 ^ v2982)
   t10 = (v2986 * v2982)
   t11 = (v2997 >> 0x3c)
   t12 = (v3006 >> 0x20)
   t13 = (v3008 >> (zext<64>(extract<7:0>(v2999)) & 0x3f))
   t14 = (v2975 ^ v2953)
   t15 = (v3022 * v2942)
   t16 = (v3015 ^ v2993)
   t17 = (v3033 * v2982)
   t18 = (v3029 ^ v3040)
   t19 = (v3051 ^ v3044)
   t20 = (v3073 ^ v3071)
   t21 = (v3075 * v3071)
   t22 = (v3086 >> 0x3c)
   t23 = (v3095 >> 0x20)
   t24 = (v3097 >> (zext<64>(extract<7:0>(v3088)) & 0x3f))
   t25 = (v3104 ^ v3082)
   t26 = (v3111 * v3071)
   t27 = (v3118 ^ v3040)
   t28 = (v3142 ^ v3122)
   t29 = (v3153 ^ v3151)
   t30 = (v3157 * v3151)
   t31 = (v3168 >> 0x3c)
   t32 = (v3177 >> 0x20)
   t33 = (v3179 >> (zext<64>(extract<7:0>(v3170)) & 0x3f))
   t34 = (v3186 ^ v3164)
   t35 = (v3193 * v3151)
   t36 = (v3200 ^ v3129)
   t37 = (v3215 ^ v3213)
   t38 = (v3219 * v3213)
   t39 = (v3230 >> 0x3c)
   t40 = (v3239 >> 0x20)
   t41 = (v3241 >> (zext<64>(extract<7:0>(v3232)) & 0x3f))
   t42 = (v3255 ^ v3206)
   t43 = (v3248 ^ v3226)
   t44 = (v3275 * v3213)
   t45 = (v3288 ^ v3286)
   t46 = (v3290 * v3286)
   t47 = (v3301 >> 0x3c)
   t48 = (v3310 >> 0x20)
   t49 = (v3312 >> (zext<64>(extract<7:0>(v3303)) & 0x3f))
   t50 = (v3319 ^ v3297)
   t51 = (v3326 * v3286)
   t52 = (v3282 ^ v3333)
   t53 = (v3346 ^ v3344)
   t54 = (v3359 * v3344)
   t55 = (v3370 >> 0x3c)
   t56 = (v3379 >> 0x20)
   t57 = (v3381 >> (zext<64>(extract<7:0>(v3372)) & 0x3f))
   t58 = (v3395 ^ v3337)
   t59 = (v3388 ^ v3366)
   t60 = (v3404 * v3344)
   t61 = (v3411 ^ v3333)
   t62 = (v3433 ^ v3415)
   t63 = (v3435 | v3397)
   t64 = (v3451 ^ v3449)
   t65 = (v3453 * v3449)
   t66 = (v3464 >> 0x3c)
   t67 = (v3473 >> 0x20)
   t68 = (v3475 >> (zext<64>(extract<7:0>(v3466)) & 0x3f))
   t69 = (v3482 ^ v3460)
   t70 = (v3489 * v3449)
   t71 = (v3496 ^ v3333)
   t72 = (v3507 ^ v3500)
   t73 = (v3509 | v3442)
   t74 = concat(0x0, ((v3565 == 1) ? 0x1 : 0x0))
   t75 = (v3627 ^ v3625)
   t76 = (v3629 * v3625)
   t77 = (v3640 >> 0x3c)
   t78 = (v3649 >> 0x20)
   t79 = (v3651 >> (zext<64>(extract<7:0>(v3642)) & 0x3f))
   t80 = (v3658 ^ v3636)
   t81 = (v3665 * v3625)
   t82 = (v3678 ^ v3676)
   t83 = (v3680 * v3676)
   t84 = (v3691 >> 0x3c)
   t85 = (v3700 >> 0x20)
   t86 = (v3702 >> (zext<64>(extract<7:0>(v3693)) & 0x3f))
   t87 = (v3709 ^ v3687)
   t88 = (v3716 * v3676)
   t89 = (v3672 ^ v3723)
   t90 = (v3734 ^ v3727)
   t91 = (v3155 ^ v3743)
   t92 = (v3756 * v3743)
   t93 = (v3767 >> 0x3c)
   t94 = (v3776 >> 0x20)
   t95 = (v3778 >> (zext<64>(extract<7:0>(v3769)) & 0x3f))
   t96 = (v3785 ^ v3763)
   t97 = (v3792 * v3743)
   t98 = (v3799 ^ v3723)
   t99 = (v3823 ^ v3821)
  t100 = (v3825 * v3821)
  t101 = (v3836 >> 0x3c)
  t102 = (v3847 >> 0x20)
  t103 = (v3849 >> (zext<64>(extract<7:0>(v3838)) & 0x3f))
  t104 = (v3863 ^ v3803)
  t105 = (v3865 | v3736)
  t106 = (v3856 ^ v3832)
  t107 = (v3879 * v3821)
  t108 = (v3886 ^ v3723)
  t109 = (v3897 ^ v3890)
  t110 = (v3899 | v3872)
  t111 = concat(0x0, ((v3944 == 1) ? 0x1 : 0x0))
  t112 = (v3144 | v3053)
  t113 = (v3990 ^ v2058)
  t114 = (v3998 | v3257)
  t115 = concat(0x0, ((v4077 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((v4077 == 0) ? 0x1 : 0x0))
  t117 = concat(0x0, (((v4077 == 0) ? 0x1 : 0x0) | 0x1))
  t118 = concat(0x0, ((((v4077 == 0) ? 0x1 : 0x0) | 0x1) & 0x89))
  t119 = zext<?>(v4151)
  t120 = (v4161 * v4154)
  t121 = (v4178 + v4163)
  t122 = (v4188 * v4154)
  t123 = (v4194 + v4190)
  t124 = zext<?>(v4361)
  t125 = zext<?>(v4364)
  t126 = zext<?>(v4379)
  t127 = zext<?>(v4382)
  t128 = (v4390 >> 0x1f)
  t129 = zext<?>(v4412)
  t130 = zext<?>(v4426)
  t131 = concat(0x0, ((v4450 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v4458)
  t133 = (v4461 << 0x1f)
  t134 = (v4463 | v4383)
  t135 = (v4392 >> 0x3e)
  t136 = concat(extract<63:8>(v4383), ((v4500 == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((v4450 == 1) ? 0x1 : 0x0) & ((v4500 == 1) ? 0x1 : 0x0)))
  t138 = concat(0x0, ((((v4450 == 1) ? 0x1 : 0x0) & ((v4500 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4477)))
  t139 = zext<?>(v4520)
  t140 = (v4521 << 0x3e)
  t141 = (v4470 & v4530)
  t142 = (v4532 | v4523)
  t143 = (v4582 - v4539)
  t144 = zext<?>(v5013)
  t145 = zext<?>(v5024)
  t146 = zext<?>(v5042)
  t147 = zext<?>(v5053)
  t148 = (v5043 << 0x1f)
  t149 = (v5061 | v5025)
  t150 = concat(extract<63:8>(v5083), (extract<7:0>(v5083) + zext<?>(v5077)))
  t151 = (v5068 & v5093)
  t152 = zext<?>(v5103)
  t153 = (v5104 << 0x3e)
  t154 = (v5095 | v5106)
  t155 = (v5131 - v5113)
  t156 = zext<?>(v5158)
  t157 = zext<?>(v5188)
  t158 = zext<?>(v5196)
  t159 = zext<?>(v5204)
  t160 = zext<?>(v5207)
  t161 = concat(0x0, (((~(v5259) & ~(v5263)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v5284)
  t163 = zext<?>(v5295)
  t164 = zext<?>(v5319)
  t165 = zext<?>(v5327)
  t166 = zext<?>(v5335)
  t167 = zext<?>(v5350)
  t168 = zext<?>(v5353)
  t169 = concat(0x0, (((~(v5377) & ~(v5381)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5385)
  t171 = concat(0x0, ((v5406 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v5410)
  t173 = zext<?>(v5418)
  t174 = zext<?>(v5505)
  t175 = zext<?>(v5524)
  t176 = zext<?>(v5532)
  t177 = zext<?>(v5540)
  t178 = concat(0x0, 0x0, 0x0, 0x0, v5962, v5963, v5964, v5965)
  t179 = (v6024 ^ v6020)
  t180 = (v6026 * v6020)
  t181 = (v6037 >> 0x3c)
  t182 = (v6046 >> 0x20)
  t183 = (v6048 >> (zext<64>(extract<7:0>(v6039)) & 0x3f))
  t184 = (v6055 ^ v6033)
  t185 = (v6082 * v6020)
  t186 = (v6089 ^ v3040)
  t187 = (v6154 + v6146)
  t188 = (v6178 ^ v6176)
  t189 = (v6180 * v6176)
  t190 = (v6191 >> 0x3c)
  t191 = (v6200 >> 0x20)
  t192 = (v6202 >> (zext<64>(extract<7:0>(v6193)) & 0x3f))
  t193 = (v6209 ^ v6187)
  t194 = (v6230 * v6176)
  t195 = (v6237 ^ v3333)
  t196 = (v6266 ^ v6264)
  t197 = (v6268 * v6264)
  t198 = (v6279 >> 0x3c)
  t199 = (v6288 >> 0x20)
  t200 = (v6290 >> (zext<64>(extract<7:0>(v6281)) & 0x3f))
  t201 = (v6304 + v6256)
  t202 = (v6297 ^ v6275)
  t203 = (v6318 * v6264)
  t204 = (v6325 ^ v3723)
  t205 = (v6394 + v6386)
  t206 = (v6506 - v6508)
  t207 = (v6532 - v6524)
  t208 = (v6562 - v6524)
  t209 = (v6693 - v6695)
  t210 = concat(0x0, ((v3565 == 0) ? 0x1 : 0x0))
  t211 = concat(0x0, (((v3565 == 0) ? 0x1 : 0x0) | 0x1))
  t212 = concat(0x0, ((((v3565 == 0) ? 0x1 : 0x0) | 0x1) & 0x89))
  t213 = zext<?>(v6881)
  t214 = (v6891 - v6893)
  t215 = (v6895 * v6903)
  t216 = (v6905 + v6893)
  t217 = (v6919 - v6921)
  t218 = (v6884 * v6923)
  t219 = (v6931 + v6921)
  t220 = -(v6969)
  t221 = (v6971 * v6903)
  t222 = (v6979 + v6969)
  t223 = (v7352 * v7350)
  t224 = (v7358 >> 0x20)
  t225 = (v7367 >> 0x3c)
  t226 = (v7360 >> (zext<64>(extract<7:0>(v7369)) & 0x3f))
  t227 = (v7376 ^ v7354)
  t228 = (v7385 * v7350)
  t229 = (v7392 ^ v7348)
  t230 = (v7403 * v7396)
  t231 = -(v7405)
  t232 = (v7421 * v7396)
  t233 = -(v7423)
  t234 = (v7439 * v7396)
  t235 = -(v7441)
  t236 = (v7457 * v7396)
  t237 = (v7463 ^ v7348)
  t238 = (v7465 ^ v7459)
  t239 = (v7479 * v7396)
  t240 = (v7485 - v7481)
  t241 = extract<63:56>(v2059)
  t242 = extract<55:48>(v2059)
  t243 = extract<47:40>(v2059)
  t244 = extract<39:32>(v2059)
  t245 = extract<31:24>(v2059)
  t246 = extract<23:16>(v2059)
  t247 = extract<15:8>(v2059)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2048)
  t263 = extract<55:48>(v2048)
  t264 = extract<47:40>(v2048)
  t265 = extract<39:32>(v2048)
  t266 = extract<31:24>(v2048)
  t267 = extract<23:16>(v2048)
  t268 = extract<15:8>(v2048)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2247)
  t298 = extract<55:48>(v2247)
  t299 = extract<47:40>(v2247)
  t300 = extract<39:32>(v2247)
  t301 = extract<31:24>(v2247)
  t302 = extract<23:16>(v2247)
  t303 = extract<15:8>(v2247)
  t304 = extract<63:56>(v2058)
  t305 = extract<55:48>(v2058)
  t306 = extract<47:40>(v2058)
  t307 = extract<39:32>(v2058)
  t308 = extract<31:24>(v2058)
  t309 = extract<23:16>(v2058)
  t310 = extract<15:8>(v2058)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2057)
  t319 = extract<55:48>(v2057)
  t320 = extract<47:40>(v2057)
  t321 = extract<39:32>(v2057)
  t322 = extract<31:24>(v2057)
  t323 = extract<23:16>(v2057)
  t324 = extract<15:8>(v2057)
  t325 = extract<63:56>(v3053)
  t326 = extract<55:48>(v3053)
  t327 = extract<47:40>(v3053)
  t328 = extract<39:32>(v3053)
  t329 = extract<31:24>(v3053)
  t330 = extract<23:16>(v3053)
  t331 = extract<15:8>(v3053)
  t332 = extract<63:56>(v3040)
  t333 = extract<55:48>(v3040)
  t334 = extract<47:40>(v3040)
  t335 = extract<39:32>(v3040)
  t336 = extract<31:24>(v3040)
  t337 = extract<23:16>(v3040)
  t338 = extract<15:8>(v3040)
  t339 = extract<63:56>(v3257)
  t340 = extract<55:48>(v3257)
  t341 = extract<47:40>(v3257)
  t342 = extract<39:32>(v3257)
  t343 = extract<31:24>(v3257)
  t344 = extract<23:16>(v3257)
  t345 = extract<15:8>(v3257)
  t346 = extract<63:56>(v3217)
  t347 = extract<55:48>(v3217)
  t348 = extract<47:40>(v3217)
  t349 = extract<39:32>(v3217)
  t350 = extract<31:24>(v3217)
  t351 = extract<23:16>(v3217)
  t352 = extract<15:8>(v3217)
  t353 = extract<63:56>(v3333)
  t354 = extract<55:48>(v3333)
  t355 = extract<47:40>(v3333)
  t356 = extract<39:32>(v3333)
  t357 = extract<31:24>(v3333)
  t358 = extract<23:16>(v3333)
  t359 = extract<15:8>(v3333)
  t360 = ((v3565 == 0) ? 0x1 : 0x0)
  t361 = extract<63:56>(v2868)
  t362 = extract<55:48>(v2868)
  t363 = extract<47:40>(v2868)
  t364 = extract<39:32>(v2868)
  t365 = extract<31:24>(v2868)
  t366 = extract<23:16>(v2868)
  t367 = extract<15:8>(v2868)
  t368 = extract<63:56>(v3723)
  t369 = extract<55:48>(v3723)
  t370 = extract<47:40>(v3723)
  t371 = extract<39:32>(v3723)
  t372 = extract<31:24>(v3723)
  t373 = extract<23:16>(v3723)
  t374 = extract<15:8>(v3723)
  t375 = extract<63:56>(v4005)
  t376 = extract<55:48>(v4005)
  t377 = extract<47:40>(v4005)
  t378 = extract<39:32>(v4005)
  t379 = extract<31:24>(v4005)
  t380 = extract<23:16>(v4005)
  t381 = extract<15:8>(v4005)
  t382 = ((((v4077 == 0) ? 0x1 : 0x0) | 0x1) & 0x89)
  t383 = zext<?>(v4150)
  t384 = extract<63:56>(v4154)
  t385 = extract<55:48>(v4154)
  t386 = extract<47:40>(v4154)
  t387 = extract<39:32>(v4154)
  t388 = extract<31:24>(v4151)
  t389 = extract<23:16>(v4151)
  t390 = extract<15:8>(v4151)
  t391 = extract<63:56>(v4271)
  t392 = extract<55:48>(v4271)
  t393 = extract<47:40>(v4271)
  t394 = extract<39:32>(v4271)
  t395 = extract<31:24>(v4271)
  t396 = extract<23:16>(v4271)
  t397 = extract<15:8>(v4271)
  t398 = extract<63:56>(v4286)
  t399 = extract<55:48>(v4286)
  t400 = extract<47:40>(v4286)
  t401 = extract<39:32>(v4286)
  t402 = extract<31:24>(v4286)
  t403 = extract<23:16>(v4286)
  t404 = extract<15:8>(v4286)
  t405 = extract<63:56>(v4312)
  t406 = extract<55:48>(v4312)
  t407 = extract<47:40>(v4312)
  t408 = extract<39:32>(v4312)
  t409 = extract<31:24>(v4312)
  t410 = extract<23:16>(v4312)
  t411 = extract<15:8>(v4312)
  t412 = extract<31:0>(v4284)
  t413 = (v4361 & 0x7fffffff)
  t414 = extract<31:24>(v4364)
  t415 = extract<23:16>(v4364)
  t416 = extract<15:8>(v4364)
  t417 = extract<7:0>(v4364)
  t418 = extract<31:0>((0x1c + v4284))
  t419 = (v4379 & 0x7fffffff)
  t420 = extract<63:56>(v4284)
  t421 = extract<55:48>(v4284)
  t422 = extract<47:40>(v4284)
  t423 = extract<39:32>(v4284)
  t424 = extract<31:24>(v4284)
  t425 = extract<23:16>(v4284)
  t426 = extract<15:8>(v4284)
  t427 = extract<31:0>(v4405)
  t428 = extract<63:56>(v4405)
  t429 = extract<55:48>(v4405)
  t430 = extract<47:40>(v4405)
  t431 = extract<39:32>(v4405)
  t432 = extract<31:24>(v4405)
  t433 = extract<23:16>(v4405)
  t434 = extract<15:8>(v4405)
  t435 = (v4412 & 0x7fffffff)
  t436 = extract<31:24>(v4426)
  t437 = extract<23:16>(v4426)
  t438 = extract<15:8>(v4426)
  t439 = extract<7:0>(v4426)
  t440 = (v4382 - 0x1c)
  t441 = extract<31:0>((v4456 + v4405))
  t442 = extract<63:56>(v4477)
  t443 = extract<55:48>(v4477)
  t444 = extract<47:40>(v4477)
  t445 = extract<39:32>(v4477)
  t446 = extract<31:24>(v4477)
  t447 = extract<23:16>(v4477)
  t448 = extract<15:8>(v4477)
  t449 = (v4458 & 0x7fffffff)
  t450 = ((((v4450 == 1) ? 0x1 : 0x0) & ((v4500 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4477))
  t451 = zext<?>(v4519)
  t452 = extract<63:56>(v4592)
  t453 = extract<55:48>(v4592)
  t454 = extract<47:40>(v4592)
  t455 = extract<39:32>(v4592)
  t456 = extract<31:24>(v4592)
  t457 = extract<23:16>(v4592)
  t458 = extract<15:8>(v4592)
  t459 = (extract<31:0>(v5011) + 0x20)
  t460 = (v5013 & 0x7fffffff)
  t461 = (v5024 - v4364)
  t462 = (extract<31:0>(v5040) + zext<?>(v5034))
  t463 = (v5042 & 0x7fffffff)
  t464 = (v5053 - v4426)
  t465 = (extract<7:0>(v5083) + zext<?>(v5077))
  t466 = zext<?>(v5102)
  t467 = extract<63:56>(v5113)
  t468 = extract<55:48>(v5113)
  t469 = extract<47:40>(v5113)
  t470 = extract<39:32>(v5113)
  t471 = extract<31:24>(v5113)
  t472 = extract<23:16>(v5113)
  t473 = extract<15:8>(v5113)
  t474 = extract<31:0>(v5149)
  t475 = (v5158 & 0x7ff)
  t476 = (v5204 >> 0xb)
  t477 = -(extract<15:0>(v5188))
  t478 = (v5207 + extract<31:0>(v5265))
  t479 = (v5284 & 0x7ff)
  t480 = (0x7ff & v5284)
  t481 = (v5284 << 0xb)
  t482 = (v5327 | v5196)
  t483 = (v5350 >> 0x16)
  t484 = -(extract<15:0>(v5295))
  t485 = (v5385 & 0x7ff)
  t486 = (extract<31:0>(v5408) & extract<31:0>(v5265))
  t487 = (v5410 | extract<31:0>(v5383))
  t488 = (v5353 + v5418)
  t489 = (v5335 & 0x3fffff)
  t490 = (v5505 << 0x16)
  t491 = (v5524 | v5532)
  t492 = extract<31:24>(v5540)
  t493 = extract<23:16>(v5540)
  t494 = extract<15:8>(v5540)
  t495 = extract<63:56>(v6646)
  t496 = extract<55:48>(v6646)
  t497 = extract<47:40>(v6646)
  t498 = extract<39:32>(v6646)
  t499 = extract<31:24>(v6646)
  t500 = extract<23:16>(v6646)
  t501 = extract<15:8>(v6646)
  t502 = ((((v3565 == 0) ? 0x1 : 0x0) | 0x1) & 0x89)
  t503 = zext<?>(v6880)
  t504 = extract<63:56>(v6935)
  t505 = extract<55:48>(v6935)
  t506 = extract<47:40>(v6935)
  t507 = extract<39:32>(v6935)
  t508 = extract<31:24>(v6935)
  t509 = extract<23:16>(v6935)
  t510 = extract<15:8>(v6935)
  t511 = extract<63:56>(v6917)
  t512 = extract<55:48>(v6917)
  t513 = extract<47:40>(v6917)
  t514 = extract<39:32>(v6917)
  t515 = extract<31:24>(v6917)
  t516 = extract<23:16>(v6917)
  t517 = extract<15:8>(v6917)
  t518 = extract<63:56>(v6983)
  t519 = extract<55:48>(v6983)
  t520 = extract<47:40>(v6983)
  t521 = extract<39:32>(v6983)
  t522 = extract<31:24>(v6983)
  t523 = extract<23:16>(v6983)
  t524 = extract<15:8>(v6983)
  t525 = extract<63:56>(v7224)
  t526 = extract<55:48>(v7224)
  t527 = extract<47:40>(v7224)
  t528 = extract<39:32>(v7224)
  t529 = extract<31:24>(v7224)
  t530 = extract<23:16>(v7224)
  t531 = extract<15:8>(v7224)
  t532 = extract<63:56>(v7228)
  t533 = extract<55:48>(v7228)
  t534 = extract<47:40>(v7228)
  t535 = extract<39:32>(v7228)
  t536 = extract<31:24>(v7228)
  t537 = extract<23:16>(v7228)
  t538 = extract<15:8>(v7228)
  t539 = extract<63:56>(v7244)
  t540 = extract<55:48>(v7244)
  t541 = extract<47:40>(v7244)
  t542 = extract<39:32>(v7244)
  t543 = extract<31:24>(v7244)
  t544 = extract<23:16>(v7244)
  t545 = extract<15:8>(v7244)
  t546 = extract<63:56>(v7202)
  t547 = extract<55:48>(v7202)
  t548 = extract<47:40>(v7202)
  t549 = extract<39:32>(v7202)
  t550 = extract<31:24>(v7202)
  t551 = extract<23:16>(v7202)
  t552 = extract<15:8>(v7202)
  t553 = extract<63:56>(v7236)
  t554 = extract<55:48>(v7236)
  t555 = extract<47:40>(v7236)
  t556 = extract<39:32>(v7236)
  t557 = extract<31:24>(v7236)
  t558 = extract<23:16>(v7236)
  t559 = extract<15:8>(v7236)
  t560 = extract<7:0>(v7481)
  t561 = (0x2 * extract<7:0>(v7481))
  t562 = (0x3 * extract<7:0>(v7481))
  t563 = (0x4 * extract<7:0>(v7481))
  t564 = (0x5 * extract<7:0>(v7481))
  t565 = (0x6 * extract<7:0>(v7481))
  t566 = (0x7 * extract<7:0>(v7481))
  t567 = (0x8 * extract<7:0>(v7481))
  t568 = (0x9 * extract<7:0>(v7481))
  t569 = (0xa * extract<7:0>(v7481))
  t570 = (0xb * extract<7:0>(v7481))
  t571 = (0xc * extract<7:0>(v7481))
  t572 = (0xd * extract<7:0>(v7481))
  t573 = (0xe * extract<7:0>(v7481))
  t574 = (0xf * extract<7:0>(v7481))
  t575 = (0x10 * extract<7:0>(v7481))
  t576 = (0x11 * extract<7:0>(v7481))
  t577 = (0x12 * extract<7:0>(v7481))
  t578 = (0x13 * extract<7:0>(v7481))
  t579 = (0x14 * extract<7:0>(v7481))
  t580 = (0x15 * extract<7:0>(v7481))
  t581 = (0x16 * extract<7:0>(v7481))
  t582 = (0x17 * extract<7:0>(v7481))
  t583 = (0x18 * extract<7:0>(v7481))
  t584 = (0x19 * extract<7:0>(v7481))
  t585 = (0x1a * extract<7:0>(v7481))
  t586 = (0x1b * extract<7:0>(v7481))
  t587 = (0x1c * extract<7:0>(v7481))
  t588 = (0x1d * extract<7:0>(v7481))
  t589 = (0x1e * extract<7:0>(v7481))
  t590 = (0x1f * extract<7:0>(v7481))
  t591 = (0x20 * extract<7:0>(v7481))
  t592 = (0x21 * extract<7:0>(v7481))
  t593 = (0x22 * extract<7:0>(v7481))
  t594 = (0x23 * extract<7:0>(v7481))
  t595 = (0x24 * extract<7:0>(v7481))
  t596 = (0x25 * extract<7:0>(v7481))
  t597 = (0x26 * extract<7:0>(v7481))
  t598 = (0x27 * extract<7:0>(v7481))
  t599 = (0x28 * extract<7:0>(v7481))
  t600 = (0x29 * extract<7:0>(v7481))
  t601 = (0x2a * extract<7:0>(v7481))
  t602 = (0x2b * extract<7:0>(v7481))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180efbdcc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181280c10: mov rbp, rsp
    rbp = v2783;

    // 0x181280c1a: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x181280c57: add rax, qword ptr [r12 + 0xf0]
    rax = t1;

    // 0x181280c5f: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x181280c68: sub rcx, rax
    rcx = t2;

    // 0x181280c75: add r15, rcx
    r15 = t3;

    // 0x181280c7c: add r15, rax
    r15 = v2860;

    // 0x181280ca6: mov rsi, r10
    rsi = v2868;

    // 0x181280ca9: xor rsi, rdx
    rsi = t4;

    // 0x181280cac: imul rsi, rdx
    rsi = t5;

    // 0x181280cb0: mov rcx, rsi
    rcx = v2953;

    // 0x181280cb3: shr rcx, 0x3c
    rcx = t6;

    // 0x181280cb7: mov rax, rsi
    rax = v2953;

    // 0x181280cba: shr rax, 0x20
    rax = t7;

    // 0x181280cbe: shr rax, cl
    rax = t8;

    // 0x181280ccb: mov r9, r10
    r9 = v2868;

    // 0x181280cce: xor r9, r8
    r9 = t9;

    // 0x181280cd1: imul r9, r8
    r9 = t10;

    // 0x181280cd5: mov rcx, r9
    rcx = v2993;

    // 0x181280cd8: shr rcx, 0x3c
    rcx = t11;

    // 0x181280cdc: mov r11, r9
    r11 = v2993;

    // 0x181280cdf: shr r11, 0x20
    r11 = t12;

    // 0x181280ce3: shr r11, cl
    r11 = t13;

    // 0x181280ce6: xor rax, rsi
    rax = t14;

    // 0x181280ce9: imul rax, rdx
    rax = t15;

    // 0x181280ced: xor r11, r9
    r11 = t16;

    // 0x181280cf0: imul r11, r8
    r11 = t17;

    // 0x181280cf4: xor rax, r11
    rax = t18;

    // 0x181280d01: xor rcx, rax
    rcx = t19;

    // 0x181280d12: mov rdx, r10
    rdx = v2868;

    // 0x181280d15: xor rdx, rax
    rdx = t20;

    // 0x181280d18: imul rdx, rax
    rdx = t21;

    // 0x181280d1c: mov rcx, rdx
    rcx = v3082;

    // 0x181280d1f: shr rcx, 0x3c
    rcx = t22;

    // 0x181280d23: mov rsi, rdx
    rsi = v3082;

    // 0x181280d26: shr rsi, 0x20
    rsi = t23;

    // 0x181280d2a: shr rsi, cl
    rsi = t24;

    // 0x181280d2d: xor rsi, rdx
    rsi = t25;

    // 0x181280d30: imul rsi, rax
    rsi = t26;

    // 0x181280d34: xor rsi, r11
    rsi = t27;

    // 0x181280d37: mov r9, r11
    r9 = v3040;

    // 0x181280d4b: xor rbx, rsi
    rbx = t28;

    // 0x181280d58: mov rdx, r10
    rdx = v2868;

    // 0x181280d5b: mov r11, r10
    r11 = v2868;

    // 0x181280d5e: xor rdx, rax
    rdx = t29;

    // 0x181280d61: imul rdx, rax
    rdx = t30;

    // 0x181280d65: mov rcx, rdx
    rcx = v3164;

    // 0x181280d68: shr rcx, 0x3c
    rcx = t31;

    // 0x181280d6c: mov rsi, rdx
    rsi = v3164;

    // 0x181280d6f: shr rsi, 0x20
    rsi = t32;

    // 0x181280d73: shr rsi, cl
    rsi = t33;

    // 0x181280d76: xor rsi, rdx
    rsi = t34;

    // 0x181280d79: imul rsi, rax
    rsi = t35;

    // 0x181280d7d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181280d85: xor rsi, r9
    rsi = t36;

    // 0x181280d92: mov r9, rax
    r9 = v3204;

    // 0x181280d95: mov r13, rax
    r13 = v3204;

    // 0x181280d98: xor r9, r8
    r9 = t37;

    // 0x181280d9b: imul r9, r8
    r9 = t38;

    // 0x181280d9f: mov rcx, r9
    rcx = v3226;

    // 0x181280da2: shr rcx, 0x3c
    rcx = t39;

    // 0x181280da6: mov rdx, r9
    rdx = v3226;

    // 0x181280da9: shr rdx, 0x20
    rdx = t40;

    // 0x181280dad: shr rdx, cl
    rdx = t41;

    // 0x181280dba: xor rax, rsi
    rax = t42;

    // 0x181280dc1: xor rdx, r9
    rdx = t43;

    // 0x181280dc4: imul rdx, r8
    rdx = t44;

    // 0x181280dd2: mov r8, r13
    r8 = v3217;

    // 0x181280dd5: xor r8, rsi
    r8 = t45;

    // 0x181280dd8: imul r8, rsi
    r8 = t46;

    // 0x181280ddc: mov rcx, r8
    rcx = v3297;

    // 0x181280ddf: shr rcx, 0x3c
    rcx = t47;

    // 0x181280de3: mov rax, r8
    rax = v3297;

    // 0x181280de6: shr rax, 0x20
    rax = t48;

    // 0x181280dea: shr rax, cl
    rax = t49;

    // 0x181280ded: xor rax, r8
    rax = t50;

    // 0x181280df0: imul rax, rsi
    rax = t51;

    // 0x181280df4: xor rdx, rax
    rdx = t52;

    // 0x181280e01: mov r8, r13
    r8 = v3217;

    // 0x181280e08: xor r8, rsi
    r8 = t53;

    // 0x181280e0b: imul r8, rsi
    r8 = t54;

    // 0x181280e0f: mov rcx, r8
    rcx = v3366;

    // 0x181280e12: shr rcx, 0x3c
    rcx = t55;

    // 0x181280e16: mov r9, r8
    r9 = v3366;

    // 0x181280e19: shr r9, 0x20
    r9 = t56;

    // 0x181280e1d: shr r9, cl
    r9 = t57;

    // 0x181280e2a: xor rcx, rdx
    rcx = t58;

    // 0x181280e2d: xor r9, r8
    r9 = t59;

    // 0x181280e30: imul r9, rsi
    r9 = t60;

    // 0x181280e34: xor r9, rax
    r9 = t61;

    // 0x181280e48: xor rsi, r9
    rsi = t62;

    // 0x181280e4b: or rsi, rcx
    rsi = t63;

    // 0x181280e58: mov r8, r13
    r8 = v3217;

    // 0x181280e5b: xor r8, rdx
    r8 = t64;

    // 0x181280e5e: imul r8, rdx
    r8 = t65;

    // 0x181280e62: mov rcx, r8
    rcx = v3460;

    // 0x181280e65: shr rcx, 0x3c
    rcx = t66;

    // 0x181280e69: mov r9, r8
    r9 = v3460;

    // 0x181280e6c: shr r9, 0x20
    r9 = t67;

    // 0x181280e70: shr r9, cl
    r9 = t68;

    // 0x181280e73: xor r9, r8
    r9 = t69;

    // 0x181280e76: imul r9, rdx
    r9 = t70;

    // 0x181280e7a: xor r9, rax
    r9 = t71;

    // 0x181280e87: xor rcx, r9
    rcx = t72;

    // 0x181280eaf: or rcx, rsi
    rcx = t73;

    // 0x181280eb7: sete al
    rax = t74;

    // 0x181280ec1: mov r14, rax
    r14 = v3575;

    // 0x181280eeb: mov r9, r10
    r9 = v2868;

    // 0x181280eee: xor r9, rsi
    r9 = t75;

    // 0x181280ef1: imul r9, rsi
    r9 = t76;

    // 0x181280ef5: mov rcx, r9
    rcx = v3636;

    // 0x181280ef8: shr rcx, 0x3c
    rcx = t77;

    // 0x181280efc: mov r8, r9
    r8 = v3636;

    // 0x181280eff: shr r8, 0x20
    r8 = t78;

    // 0x181280f03: shr r8, cl
    r8 = t79;

    // 0x181280f06: xor r8, r9
    r8 = t80;

    // 0x181280f09: imul r8, rsi
    r8 = t81;

    // 0x181280f17: mov r9, r10
    r9 = v2868;

    // 0x181280f1a: xor r9, rsi
    r9 = t82;

    // 0x181280f1d: imul r9, rsi
    r9 = t83;

    // 0x181280f21: mov rcx, r9
    rcx = v3687;

    // 0x181280f24: shr rcx, 0x3c
    rcx = t84;

    // 0x181280f28: mov rax, r9
    rax = v3687;

    // 0x181280f2b: shr rax, 0x20
    rax = t85;

    // 0x181280f2f: shr rax, cl
    rax = t86;

    // 0x181280f32: xor rax, r9
    rax = t87;

    // 0x181280f35: imul rax, rsi
    rax = t88;

    // 0x181280f39: xor r8, rax
    r8 = t89;

    // 0x181280f46: xor rsi, r8
    rsi = t90;

    // 0x181280f5a: xor r11, r9
    r11 = t91;

    // 0x181280f5d: imul r11, r9
    r11 = t92;

    // 0x181280f61: mov rcx, r11
    rcx = v3763;

    // 0x181280f64: shr rcx, 0x3c
    rcx = t93;

    // 0x181280f68: mov r8, r11
    r8 = v3763;

    // 0x181280f6b: shr r8, 0x20
    r8 = t94;

    // 0x181280f6f: shr r8, cl
    r8 = t95;

    // 0x181280f72: xor r8, r11
    r8 = t96;

    // 0x181280f75: imul r8, r9
    r8 = t97;

    // 0x181280f79: xor r8, rax
    r8 = t98;

    // 0x181280f8d: mov r11, r10
    r11 = v2868;

    // 0x181280f90: xor r11, r9
    r11 = t99;

    // 0x181280f93: imul r11, r9
    r11 = t100;

    // 0x181280f97: mov rcx, r11
    rcx = v3832;

    // 0x181280f9a: shr rcx, 0x3c
    rcx = t101;

    // 0x181280f9e: mov r10, r12
    r10 = v2673;

    // 0x181280fa1: mov r12, r11
    r12 = v3832;

    // 0x181280fa4: shr r12, 0x20
    r12 = t102;

    // 0x181280fa8: shr r12, cl
    r12 = t103;

    // 0x181280fb5: xor r13, r8
    r13 = t104;

    // 0x181280fb8: or r13, rsi
    r13 = t105;

    // 0x181280fbb: xor r12, r11
    r12 = t106;

    // 0x181280fbe: imul r12, r9
    r12 = t107;

    // 0x181280fc2: xor r12, rax
    r12 = t108;

    // 0x181280fcf: xor rsi, r12
    rsi = t109;

    // 0x181280fdf: mov rax, qword ptr [rbp - 0x40]
    rax = v3612;

    // 0x181280fe8: or rsi, r13
    rsi = t110;

    // 0x181280feb: sete r8b
    r8 = t111;

    // 0x181280ff2: mov r8, rax
    r8 = v3948;

    // 0x181281017: or rbx, qword ptr [rbp - 0x28]
    rbx = t112;

    // 0x18128101b: xor rax, qword ptr [r10 + 0x120]
    rax = t113;

    // 0x181281033: or r14, rdx
    r14 = v4023;

    // 0x181281049: or rbx, qword ptr [rbp - 0x20]
    rbx = t114;

    // 0x18128104d: sete al
    rax = t115;

    // 0x181281057: setne al
    rax = t116;

    // 0x18128105a: or al, r9b
    rax = t117;

    // 0x181281060: and al, dl
    rax = t118;

    // 0x18128106c: mov rdx, rcx
    rdx = v4110;

    // 0x18128106f: or rdx, r8
    rdx = v3955;

    // 0x181281079: or r14, rdx
    r14 = v4125;

    // 0x18128107c: movzx eax, al
    rax = t119;

    // 0x18128107f: or r14, rax
    r14 = v4152;

    // 0x18128108c: imul rax, r14
    rax = t120;

    // 0x1812810a1: add rdx, rax
    rdx = t121;

    // 0x1812810ae: imul rax, r14
    rax = t122;

    // 0x1812810bc: add rcx, rax
    rcx = t123;

    // 0x1812810e4: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x1812810eb: mov rax, qword ptr [r10 + 0x50]
    rax = v2234;

    // 0x1812810f3: mov rax, qword ptr [r10 + 0x78]
    rax = v2048;

    // 0x1812810fe: mov rcx, qword ptr [r10 + 0xa0]
    rcx = v2055;

    // 0x181281105: mov rax, qword ptr [r10 + 0xc8]
    rax = v2051;

    // 0x18128111e: mov rax, qword ptr [r10 + 0x138]
    rax = v2053;

    // 0x18128112c: mov r8, qword ptr [r10 + 0x170]
    r8 = v2411;

    // 0x181281137: mov rax, qword ptr [r10 + 0x198]
    rax = v2729;

    // 0x18128115b: mov eax, ecx
    rax = t124;

    // 0x18128115d: and eax, edx
    rax = t125;

    // 0x181281162: lea eax, [rcx + 0x1c]
    rax = t126;

    // 0x181281165: and eax, edx
    rax = t127;

    // 0x181281167: mov r9, rcx
    r9 = v4284;

    // 0x18128116a: mov rsi, rcx
    rsi = v4284;

    // 0x181281171: shr r9, 0x1f
    r9 = t128;

    // 0x181281175: mov ecx, r9d
    rcx = t129;

    // 0x18128117c: and ecx, edx
    rcx = t130;

    // 0x181281186: setb cl
    rcx = t131;

    // 0x181281189: lea edx, [rcx + r9]
    rdx = t132;

    // 0x18128118d: mov r15, rdx
    r15 = v4459;

    // 0x181281190: shl r15, 0x1f
    r15 = t133;

    // 0x181281194: or r15, rax
    r15 = t134;

    // 0x181281197: shr rsi, 0x3e
    rsi = t135;

    // 0x1812811a8: sete al
    rax = t136;

    // 0x1812811ab: and cl, al
    rcx = t137;

    // 0x1812811ad: add cl, sil
    rcx = t138;

    // 0x1812811b0: movzx eax, cl
    rax = t139;

    // 0x1812811b3: shl rax, 0x3e
    rax = t140;

    // 0x1812811c1: and r15, rcx
    r15 = t141;

    // 0x1812811c4: or r15, rax
    r15 = t142;

    // 0x1812811e8: sub rax, r15
    rax = t143;

    // 0x1812811eb: imul rax, rcx
    rax = v4584;

    // 0x181281207: mov rsi, rax
    rsi = v4607;

    // 0x181281228: mov rbx, rsi
    rbx = v4624;

    // 0x1812812d0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4592;

    // 0x1812812d8: mov rax, qword ptr [rbp - 0x78]
    rax = v4284;

    // 0x1812812dc: add eax, 0x20
    rax = t144;

    // 0x1812812e4: and eax, esi
    rax = t145;

    // 0x1812812e9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4405;

    // 0x1812812ed: adc edx, 0
    rdx = t146;

    // 0x1812812f0: mov ecx, edx
    rcx = t146;

    // 0x1812812f2: and ecx, esi
    rcx = t147;

    // 0x1812812f4: shl rdx, 0x1f
    rdx = t148;

    // 0x1812812f8: or rdx, rax
    rdx = t149;

    // 0x1812812fe: mov rax, qword ptr [rbp - 0x88]
    rax = v4477;

    // 0x181281305: adc al, 0
    rax = t150;

    // 0x181281311: and rdx, rcx
    rdx = t151;

    // 0x181281314: movzx eax, al
    rax = t152;

    // 0x181281317: shl rax, 0x3e
    rax = t153;

    // 0x18128131b: or rdx, rax
    rdx = t154;

    // 0x181281326: sub r13, rdx
    r13 = t155;

    // 0x181281329: imul r13, qword ptr [rbp - 0x18]
    r13 = v5133;

    // 0x181281335: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4286;

    // 0x18128133b: lea r8d, [rax + rdx]
    r8 = t156;

    // 0x18128133f: mov r14d, r8d
    r14 = t156;

    // 0x181281342: sub r8d, ecx
    r8 = t156;

    // 0x181281345: sub r8d, ecx
    r8 = t156;

    // 0x18128134d: and r14d, r12d
    r14 = t157;

    // 0x181281350: and r8d, r12d
    r8 = t158;

    // 0x181281353: mov r9d, edx
    r9 = t159;

    // 0x181281356: shr r9d, 0xb
    r9 = t160;

    // 0x181281365: add ebx, r9d
    rbx = t160;

    // 0x181281374: seta r10b
    r10 = t161;

    // 0x181281382: add ebx, r10d
    rbx = t162;

    // 0x181281385: mov r15d, ebx
    r15 = t162;

    // 0x181281388: and r15d, r12d
    r15 = t163;

    // 0x18128138b: sub ebx, esi
    rbx = t162;

    // 0x18128138d: sub ebx, edi
    rbx = t162;

    // 0x18128138f: and r12d, ebx
    r12 = t164;

    // 0x181281392: shl ebx, 0xb
    rbx = t165;

    // 0x181281395: or ebx, r8d
    rbx = t166;

    // 0x18128139b: mov r8d, edx
    r8 = t167;

    // 0x18128139e: shr r8d, 0x16
    r8 = t168;

    // 0x1812813ac: seta r14b
    r14 = t169;

    // 0x1812813b0: add r9d, r10d
    r9 = t170;

    // 0x1812813bd: sete r11b
    r11 = t171;

    // 0x1812813c1: and r11d, r10d
    r11 = t172;

    // 0x1812813c4: or r11d, r14d
    r11 = t173;

    // 0x1812813ec: add r8d, eax
    r8 = t168;

    // 0x1812813ef: add r8d, r11d
    r8 = t174;

    // 0x1812813f2: sub r8d, r10d
    r8 = t174;

    // 0x1812813fa: and ebx, eax
    rbx = t175;

    // 0x1812813fc: shl r8d, 0x16
    r8 = t176;

    // 0x181281400: or ebx, r8d
    rbx = t177;

    // 0x18128140d: mov r14, qword ptr [rbp - 0x58]
    r14 = v2805;

    // 0x18128141c: mov rcx, rsi
    rcx = v5567;

    // 0x18128142f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4569;

    // 0x181281433: imul rdi, rdx
    rdi = v5581;

    // 0x18128143a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3525;

    // 0x181281451: imul rax, rdx
    rax = v5615;

    // 0x181281462: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4325;

    // 0x181281466: mov r9, rsi
    r9 = v5637;

    // 0x181281469: xor r9, r8
    r9 = v5635;

    // 0x181281470: mov rcx, r9
    rcx = v5648;

    // 0x181281477: mov rdx, r9
    rdx = v5648;

    // 0x18128148b: mov r11, rsi
    r11 = v5637;

    // 0x18128148e: mov r15, rsi
    r15 = v5637;

    // 0x181281491: xor r11, r10
    r11 = v5677;

    // 0x181281498: mov rcx, r11
    rcx = v5690;

    // 0x18128149f: mov rsi, r11
    rsi = v5690;

    // 0x1812814c1: mov r9, r15
    r9 = v5681;

    // 0x1812814c4: xor r9, r8
    r9 = v5741;

    // 0x1812814cb: mov rcx, r9
    rcx = v5752;

    // 0x1812814d2: mov r10, r9
    r10 = v5752;

    // 0x1812814f0: mov r9, r15
    r9 = v5681;

    // 0x1812814f3: xor r9, r8
    r9 = v5799;

    // 0x1812814fa: mov rcx, r9
    rcx = v5810;

    // 0x181281501: mov r11, r9
    r11 = v5810;

    // 0x181281557: mov r11, r15
    r11 = v5681;

    // 0x18128155a: xor r11, r10
    r11 = v5919;

    // 0x181281561: mov rcx, r11
    rcx = v5930;

    // 0x181281568: mov r15, r11
    r15 = v5930;

    // 0x181281572: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5113;

    // 0x18128159e: mov rdx, qword ptr [rcx + rdi]
    rdx = t178;

    // 0x1812815b3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2868;

    // 0x1812815ba: mov rdi, r12
    rdi = v6022;

    // 0x1812815bd: xor rdi, rsi
    rdi = t179;

    // 0x1812815c0: imul rdi, rsi
    rdi = t180;

    // 0x1812815c4: mov rcx, rdi
    rcx = v6033;

    // 0x1812815c7: shr rcx, 0x3c
    rcx = t181;

    // 0x1812815cb: mov r10, rdi
    r10 = v6033;

    // 0x1812815ce: shr r10, 0x20
    r10 = t182;

    // 0x1812815d2: shr r10, cl
    r10 = t183;

    // 0x1812815e6: xor r10, rdi
    r10 = t184;

    // 0x1812815e9: imul r10, rsi
    r10 = t185;

    // 0x1812815ed: xor r10, qword ptr [rbp - 0xf0]
    r10 = t186;

    // 0x1812815f4: mov rax, qword ptr [rbp - 0x38]
    rax = v2847;

    // 0x1812815f8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4079;

    // 0x181281612: sub rcx, r8
    rcx = v6122;

    // 0x18128161d: add rcx, r8
    rcx = v6111;

    // 0x181281620: sub r10, rcx
    r10 = v6093;

    // 0x18128162d: add rax, r10
    rax = t187;

    // 0x181281634: add rax, rcx
    rax = v6138;

    // 0x181281641: mov r9, qword ptr [rbp - 0x70]
    r9 = v3217;

    // 0x181281645: xor r9, r8
    r9 = t188;

    // 0x181281648: imul r9, r8
    r9 = t189;

    // 0x18128164c: mov rcx, r9
    rcx = v6187;

    // 0x18128164f: shr rcx, 0x3c
    rcx = t190;

    // 0x181281653: mov rdi, r9
    rdi = v6187;

    // 0x181281656: shr rdi, 0x20
    rdi = t191;

    // 0x18128165a: shr rdi, cl
    rdi = t192;

    // 0x181281667: sub rsi, rax
    rsi = v6216;

    // 0x181281672: xor rdi, r9
    rdi = t193;

    // 0x181281675: imul rdi, r8
    rdi = t194;

    // 0x181281679: xor rdi, qword ptr [rbp - 0xc8]
    rdi = t195;

    // 0x181281680: sub rdi, rax
    rdi = v6241;

    // 0x181281683: sub rdi, rsi
    rdi = v6248;

    // 0x181281690: mov r10, r12
    r10 = v6022;

    // 0x181281693: xor r10, r9
    r10 = t196;

    // 0x181281696: imul r10, r9
    r10 = t197;

    // 0x18128169a: mov rcx, r10
    rcx = v6275;

    // 0x18128169d: shr rcx, 0x3c
    rcx = t198;

    // 0x1812816a1: mov r8, r10
    r8 = v6275;

    // 0x1812816a4: shr r8, 0x20
    r8 = t199;

    // 0x1812816a8: shr r8, cl
    r8 = t200;

    // 0x1812816b5: add rcx, rdi
    rcx = t201;

    // 0x1812816c0: xor r8, r10
    r8 = t202;

    // 0x1812816c3: imul r8, r9
    r8 = t203;

    // 0x1812816c7: xor r8, qword ptr [rbp - 0xc0]
    r8 = t204;

    // 0x1812816d2: add rdi, rax
    rdi = v6168;

    // 0x1812816d5: sub r8, rax
    r8 = v6329;

    // 0x1812816d8: sub r8, rsi
    r8 = v6346;

    // 0x1812816db: sub r8, rcx
    r8 = v6354;

    // 0x1812816e8: sub rax, rdi
    rax = v6370;

    // 0x1812816eb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4110;

    // 0x1812816f6: sub r8, rax
    r8 = v6362;

    // 0x181281703: add rsi, r8
    rsi = t205;

    // 0x181281706: add rdi, qword ptr [rbp - 0x20]
    rdi = v4245;

    // 0x18128170a: add rdi, rax
    rdi = v6404;

    // 0x18128171a: mov rax, qword ptr [rbp - 0x40]
    rax = v3948;

    // 0x181281722: add r11, rsi
    r11 = v6422;

    // 0x181281741: add r14, rsi
    r14 = v6461;

    // 0x181281748: sub rsi, r14
    rsi = v6457;

    // 0x181281755: add rdi, rsi
    rdi = v6483;

    // 0x181281758: mov r9, rdx
    r9 = v6104;

    // 0x18128175f: or r9, r15
    r9 = v6132;

    // 0x181281762: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4271;

    // 0x181281769: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4312;

    // 0x181281770: sub rdx, r13
    rdx = t206;

    // 0x181281773: mov r8, rbx
    r8 = v6075;

    // 0x18128177a: add r13, r8
    r13 = v6508;

    // 0x18128177d: mov r15, qword ptr [rbp - 0x100]
    r15 = v4005;

    // 0x181281784: sub r15, r13
    r15 = t207;

    // 0x18128178b: add r8, r15
    r8 = v6542;

    // 0x18128178e: sub rdx, r8
    rdx = v6510;

    // 0x181281791: mov r10, r12
    r10 = v6022;

    // 0x181281794: sub r10, r13
    r10 = t208;

    // 0x181281797: sub r10, r15
    r10 = v6564;

    // 0x18128179a: add r15, r13
    r15 = v6524;

    // 0x18128179d: mov r8, rdx
    r8 = v6554;

    // 0x1812817a0: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4036;

    // 0x1812817ab: sub r10, r8
    r10 = v6572;

    // 0x1812817ae: sub rdx, r8
    rdx = v6554;

    // 0x1812817b1: add r15, r8
    r15 = v6580;

    // 0x1812817b8: sub rdx, r10
    rdx = v6604;

    // 0x1812817bb: add r15, r10
    r15 = v6612;

    // 0x1812817be: mov r12, rax
    r12 = v6430;

    // 0x1812817c5: add r15, rdx
    r15 = v6632;

    // 0x1812817c8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3845;

    // 0x1812817f2: mov r15, qword ptr [rbp - 0x70]
    r15 = v3217;

    // 0x1812817f6: mov rax, qword ptr [rbp - 0xe8]
    rax = v4299;

    // 0x1812817fd: sub r15, rax
    r15 = t209;

    // 0x181281807: sub r10, rbx
    r10 = v6709;

    // 0x18128181b: add r11, rbx
    r11 = v6705;

    // 0x18128181e: sub r15, r11
    r15 = v6697;

    // 0x181281821: mov r9, r15
    r9 = v6747;

    // 0x181281828: add r11, r9
    r11 = v6757;

    // 0x18128182b: sub r15, r9
    r15 = v6747;

    // 0x18128182e: add rax, r11
    rax = v6695;

    // 0x181281838: add rax, r11
    rax = v6777;

    // 0x18128183b: sub r15, r11
    r15 = v6769;

    // 0x181281842: mov r11, r12
    r11 = v6640;

    // 0x181281845: add r15, rax
    r15 = v6797;

    // 0x18128184f: mov r9, qword ptr [rbp - 0x110]
    r9 = v4215;

    // 0x18128185d: mov rax, rdx
    rax = v6654;

    // 0x18128186a: mov bl, byte ptr [rbp - 3]
    rbx = t210;

    // 0x18128186d: or bl, dl
    rbx = t211;

    // 0x18128186f: and bl, r9b
    rbx = t212;

    // 0x181281872: movzx r9d, bl
    r9 = t213;

    // 0x181281876: or r9, qword ptr [rbp - 0x128]
    r9 = v6882;

    // 0x18128187d: mov r10, qword ptr [rbp - 0x68]
    r10 = v4286;

    // 0x181281881: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4284;

    // 0x181281885: sub r10, rdx
    r10 = t214;

    // 0x181281888: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4154;

    // 0x18128188f: imul r10, rbx
    r10 = t215;

    // 0x181281893: add r10, rdx
    r10 = t216;

    // 0x181281896: mov r15, r10
    r15 = v6909;

    // 0x181281899: mov r10, rdx
    r10 = v6893;

    // 0x18128189c: mov r12, qword ptr [rbp - 0x108]
    r12 = v4338;

    // 0x1812818a3: sub r10, r12
    r10 = t217;

    // 0x1812818a6: imul r9, r10
    r9 = t218;

    // 0x1812818aa: add r9, r12
    r9 = t219;

    // 0x1812818ad: mov r12, rax
    r12 = v6851;

    // 0x1812818be: mov r9, qword ptr [rbp - 0x60]
    r9 = v4325;

    // 0x1812818c2: mov rax, qword ptr [rbp - 0x10]
    rax = v6005;

    // 0x1812818c6: sub r9, rax
    r9 = t220;

    // 0x1812818c9: imul r9, rbx
    r9 = t221;

    // 0x1812818cd: add r9, rax
    r9 = t222;

    // 0x1812818d8: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4230;

    // 0x181281901: sub rsi, rdi
    rsi = v6475;

    // 0x18128190e: add rdx, rsi
    rdx = v7052;

    // 0x181281915: sub rsi, rdx
    rsi = v7044;

    // 0x181281922: add r9, rsi
    r9 = v7074;

    // 0x181281929: sub rsi, r9
    rsi = v7066;

    // 0x181281936: add r10, rsi
    r10 = v7096;

    // 0x18128193d: add r8, qword ptr [rbp - 0x28]
    r8 = v4258;

    // 0x181281941: add r8, r14
    r8 = v7110;

    // 0x181281944: add r8, rdi
    r8 = v7118;

    // 0x181281947: add r8, rdx
    r8 = v7126;

    // 0x18128194a: add r8, r9
    r8 = v7134;

    // 0x18128194d: add r8, r10
    r8 = v7142;

    // 0x181281968: pop rbp
    rbp = v2057;

    // 0x1803eb991: mov rsp, r12
    rsp = v6943;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6646;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6819;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6838;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6935;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6917;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6983;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7002;

    // 0x180198963: mov rdi, rcx
    rdi = v7216;

    // 0x180198970: mov r8, rcx
    r8 = v7216;

    // 0x180198973: imul r8, rax
    r8 = t223;

    // 0x180198977: mov r14, r8
    r14 = v7354;

    // 0x18019897a: shr r14, 0x20
    r14 = t224;

    // 0x18019897e: mov rcx, r8
    rcx = v7354;

    // 0x180198981: shr rcx, 0x3c
    rcx = t225;

    // 0x180198985: shr r14, cl
    r14 = t226;

    // 0x180198988: mov rsi, rdx
    rsi = v7218;

    // 0x18019898b: xor r14, r8
    r14 = t227;

    // 0x18019898e: imul r14, rax
    r14 = t228;

    // 0x180198992: xor r14, rdi
    r14 = t229;

    // 0x18019899f: imul rax, r14
    rax = t230;

    // 0x1801989aa: neg rax
    rax = t231;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t232;

    // 0x1801989c6: neg rax
    rax = t233;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t234;

    // 0x1801989e2: neg rax
    rax = t235;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t236;

    // 0x180198a01: xor r8, rdi
    r8 = t237;

    // 0x180198a04: xor r8, rax
    r8 = t238;

    // 0x180198a11: imul rax, r14
    rax = t239;

    // 0x180198a1c: sub r9, rax
    r9 = t240;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee7f = t248;
    *(uint8_t*)0x7fff001fee7e = t249;
    *(uint8_t*)0x7fff001fee7d = t250;
    *(uint8_t*)0x7fff001fee7c = t251;
    *(uint8_t*)0x7fff001fee7b = t252;
    *(uint8_t*)0x7fff001fee7a = t253;
    *(uint8_t*)0x7fff001fee79 = t254;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001feebf = t262;
    *(uint8_t*)0x7fff001feebe = t263;
    *(uint8_t*)0x7fff001feebd = t264;
    *(uint8_t*)0x7fff001feebc = t265;
    *(uint8_t*)0x7fff001feebb = t266;
    *(uint8_t*)0x7fff001feeba = t267;
    *(uint8_t*)0x7fff001feeb9 = t268;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t269;
    *(uint8_t*)0x7fff001feec6 = t270;
    *(uint8_t*)0x7fff001feec5 = t271;
    *(uint8_t*)0x7fff001feec4 = t272;
    *(uint8_t*)0x7fff001feec3 = t273;
    *(uint8_t*)0x7fff001feec2 = t274;
    *(uint8_t*)0x7fff001feec1 = t275;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t276;
    *(uint8_t*)0x7fff001feee6 = t277;
    *(uint8_t*)0x7fff001feee5 = t278;
    *(uint8_t*)0x7fff001feee4 = t279;
    *(uint8_t*)0x7fff001feee3 = t280;
    *(uint8_t*)0x7fff001feee2 = t281;
    *(uint8_t*)0x7fff001feee1 = t282;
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
    *(uint8_t*)0x7fff001feeff = t283;
    *(uint8_t*)0x7fff001feefe = t284;
    *(uint8_t*)0x7fff001feefd = t285;
    *(uint8_t*)0x7fff001feefc = t286;
    *(uint8_t*)0x7fff001feefb = t287;
    *(uint8_t*)0x7fff001feefa = t288;
    *(uint8_t*)0x7fff001feef9 = t289;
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
    *(uint8_t*)0x7fff001fef0f = t290;
    *(uint8_t*)0x7fff001fef0e = t291;
    *(uint8_t*)0x7fff001fef0d = t292;
    *(uint8_t*)0x7fff001fef0c = t293;
    *(uint8_t*)0x7fff001fef0b = t294;
    *(uint8_t*)0x7fff001fef0a = t295;
    *(uint8_t*)0x7fff001fef09 = t296;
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
    *(uint8_t*)0x7fff001fef37 = t297;
    *(uint8_t*)0x7fff001fef36 = t298;
    *(uint8_t*)0x7fff001fef35 = t299;
    *(uint8_t*)0x7fff001fef34 = t300;
    *(uint8_t*)0x7fff001fef33 = t301;
    *(uint8_t*)0x7fff001fef32 = t302;
    *(uint8_t*)0x7fff001fef31 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef7f = t311;
    *(uint8_t*)0x7fff001fef7e = t312;
    *(uint8_t*)0x7fff001fef7d = t313;
    *(uint8_t*)0x7fff001fef7c = t314;
    *(uint8_t*)0x7fff001fef7b = t315;
    *(uint8_t*)0x7fff001fef7a = t316;
    *(uint8_t*)0x7fff001fef79 = t317;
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
    *(uint8_t*)0x7fff001fefbf = t318;
    *(uint8_t*)0x7fff001fefbe = t319;
    *(uint8_t*)0x7fff001fefbd = t320;
    *(uint8_t*)0x7fff001fefbc = t321;
    *(uint8_t*)0x7fff001fefbb = t322;
    *(uint8_t*)0x7fff001fefba = t323;
    *(uint8_t*)0x7fff001fefb9 = t324;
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

    // 0x1803b161f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180efbddd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180efbdeb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180efbe00: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181280c0f: push rbp
    *(uint8_t*)0x7fff001fee37 = t318;
    *(uint8_t*)0x7fff001fee36 = t319;
    *(uint8_t*)0x7fff001fee35 = t320;
    *(uint8_t*)0x7fff001fee34 = t321;
    *(uint8_t*)0x7fff001fee33 = t322;
    *(uint8_t*)0x7fff001fee32 = t323;
    *(uint8_t*)0x7fff001fee31 = t324;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181280c39: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbd137581b3a1d35b;

    // 0x181280c4c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbd137581b3a1d35c;

    // 0x181280c53: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2847;

    // 0x181280c95: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x599a035ed7320a64;

    // 0x181280d04: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t325;
    *(uint8_t*)0x7fff001fee0e = t326;
    *(uint8_t*)0x7fff001fee0d = t327;
    *(uint8_t*)0x7fff001fee0c = t328;
    *(uint8_t*)0x7fff001fee0b = t329;
    *(uint8_t*)0x7fff001fee0a = t330;
    *(uint8_t*)0x7fff001fee09 = t331;
    *(uint64_t*)0x7fff001fee08 = v3053;

    // 0x181280d3a: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t332;
    *(uint8_t*)0x7fff001fed46 = t333;
    *(uint8_t*)0x7fff001fed45 = t334;
    *(uint8_t*)0x7fff001fed44 = t335;
    *(uint8_t*)0x7fff001fed43 = t336;
    *(uint8_t*)0x7fff001fed42 = t337;
    *(uint8_t*)0x7fff001fed41 = t338;
    *(uint64_t*)0x7fff001fed40 = v3040;

    // 0x181280dbd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t339;
    *(uint8_t*)0x7fff001fee16 = t340;
    *(uint8_t*)0x7fff001fee15 = t341;
    *(uint8_t*)0x7fff001fee14 = t342;
    *(uint8_t*)0x7fff001fee13 = t343;
    *(uint8_t*)0x7fff001fee12 = t344;
    *(uint8_t*)0x7fff001fee11 = t345;
    *(uint64_t*)0x7fff001fee10 = v3257;

    // 0x181280e04: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t346;
    *(uint8_t*)0x7fff001fedc6 = t347;
    *(uint8_t*)0x7fff001fedc5 = t348;
    *(uint8_t*)0x7fff001fedc4 = t349;
    *(uint8_t*)0x7fff001fedc3 = t350;
    *(uint8_t*)0x7fff001fedc2 = t351;
    *(uint8_t*)0x7fff001fedc1 = t352;
    *(uint64_t*)0x7fff001fedc0 = v3217;

    // 0x181280e37: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t353;
    *(uint8_t*)0x7fff001fed6e = t354;
    *(uint8_t*)0x7fff001fed6d = t355;
    *(uint8_t*)0x7fff001fed6c = t356;
    *(uint8_t*)0x7fff001fed6b = t357;
    *(uint8_t*)0x7fff001fed6a = t358;
    *(uint8_t*)0x7fff001fed69 = t359;
    *(uint64_t*)0x7fff001fed68 = v3333;

    // 0x181280e9f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc5;
    *(uint8_t*)0x7fff001feda6 = 0x25;
    *(uint8_t*)0x7fff001feda5 = 0xc2;
    *(uint8_t*)0x7fff001feda4 = 0x3e;
    *(uint8_t*)0x7fff001feda3 = 0x71;
    *(uint8_t*)0x7fff001feda2 = 0x22;
    *(uint8_t*)0x7fff001feda1 = 0xf4;
    *(uint64_t*)0x7fff001feda0 = v3525;

    // 0x181280ea8: mov dword ptr [rbp - 0x30], r14d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x181280eba: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t360;
    *(uint8_t*)0x7fff001fee2d = t360;

    // 0x181280ec4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3575;

    // 0x181280ed7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2c5832c1cf19c55e;

    // 0x181280edd: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3612;

    // 0x181280f53: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t361;
    *(uint8_t*)0x7fff001fed96 = t362;
    *(uint8_t*)0x7fff001fed95 = t363;
    *(uint8_t*)0x7fff001fed94 = t364;
    *(uint8_t*)0x7fff001fed93 = t365;
    *(uint8_t*)0x7fff001fed92 = t366;
    *(uint8_t*)0x7fff001fed91 = t367;
    *(uint64_t*)0x7fff001fed90 = v2868;

    // 0x181280f7c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t368;
    *(uint8_t*)0x7fff001fed76 = t369;
    *(uint8_t*)0x7fff001fed75 = t370;
    *(uint8_t*)0x7fff001fed74 = t371;
    *(uint8_t*)0x7fff001fed73 = t372;
    *(uint8_t*)0x7fff001fed72 = t373;
    *(uint8_t*)0x7fff001fed71 = t374;
    *(uint64_t*)0x7fff001fed70 = v3723;

    // 0x181280fda: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x88;

    // 0x181280ff5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3948;

    // 0x181281006: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x6;
    *(uint8_t*)0x7fff001fedde = 0xe4;
    *(uint8_t*)0x7fff001feddd = 0x6f;
    *(uint8_t*)0x7fff001feddc = 0xf9;
    *(uint8_t*)0x7fff001feddb = 0xea;
    *(uint8_t*)0x7fff001fedda = 0x7b;
    *(uint8_t*)0x7fff001fedd9 = 0xec;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x181281022: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t375;
    *(uint8_t*)0x7fff001fed36 = t376;
    *(uint8_t*)0x7fff001fed35 = t377;
    *(uint8_t*)0x7fff001fed34 = t378;
    *(uint8_t*)0x7fff001fed33 = t379;
    *(uint8_t*)0x7fff001fed32 = t380;
    *(uint8_t*)0x7fff001fed31 = t381;
    *(uint64_t*)0x7fff001fed30 = v4005;

    // 0x18128102c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4023;

    // 0x181281036: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4036;

    // 0x181281050: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4079;

    // 0x181281065: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4110;

    // 0x181281072: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4125;

    // 0x18128107c: movzx eax, al
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x181281090: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t384;
    *(uint8_t*)0x7fff001fed1e = t385;
    *(uint8_t*)0x7fff001fed1d = t386;
    *(uint8_t*)0x7fff001fed1c = t387;
    *(uint8_t*)0x7fff001fed1b = t388;
    *(uint8_t*)0x7fff001fed1a = t389;
    *(uint8_t*)0x7fff001fed19 = t390;
    *(uint64_t*)0x7fff001fed18 = v4154;

    // 0x1812810bf: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v3845;

    // 0x1812810ce: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4215;

    // 0x1812810dd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4230;

    // 0x1812810e7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x2b;
    *(uint8_t*)0x7fff001fee16 = 0x2;
    *(uint8_t*)0x7fff001fee15 = 0x15;
    *(uint8_t*)0x7fff001fee14 = 0x14;
    *(uint8_t*)0x7fff001fee13 = 0xb7;
    *(uint8_t*)0x7fff001fee12 = 0x8f;
    *(uint8_t*)0x7fff001fee11 = 0x41;
    *(uint64_t*)0x7fff001fee10 = v4245;

    // 0x1812810ef: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint64_t*)0x7fff001fee08 = v4258;

    // 0x1812810f7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t391;
    *(uint8_t*)0x7fff001fed5e = t392;
    *(uint8_t*)0x7fff001fed5d = t393;
    *(uint8_t*)0x7fff001fed5c = t394;
    *(uint8_t*)0x7fff001fed5b = t395;
    *(uint8_t*)0x7fff001fed5a = t396;
    *(uint8_t*)0x7fff001fed59 = t397;
    *(uint64_t*)0x7fff001fed58 = v4271;

    // 0x18128110c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t398;
    *(uint8_t*)0x7fff001fedce = t399;
    *(uint8_t*)0x7fff001fedcd = t400;
    *(uint8_t*)0x7fff001fedcc = t401;
    *(uint8_t*)0x7fff001fedcb = t402;
    *(uint8_t*)0x7fff001fedca = t403;
    *(uint8_t*)0x7fff001fedc9 = t404;
    *(uint64_t*)0x7fff001fedc8 = v4286;

    // 0x181281117: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v4299;

    // 0x181281125: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t405;
    *(uint8_t*)0x7fff001fed66 = t406;
    *(uint8_t*)0x7fff001fed65 = t407;
    *(uint8_t*)0x7fff001fed64 = t408;
    *(uint8_t*)0x7fff001fed63 = t409;
    *(uint8_t*)0x7fff001fed62 = t410;
    *(uint8_t*)0x7fff001fed61 = t411;
    *(uint64_t*)0x7fff001fed60 = v4312;

    // 0x181281133: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4325;

    // 0x18128113e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x76;
    *(uint8_t*)0x7fff001fed2e = 0xdd;
    *(uint8_t*)0x7fff001fed2d = 0x5c;
    *(uint8_t*)0x7fff001fed2c = 0xa9;
    *(uint8_t*)0x7fff001fed2b = 0x94;
    *(uint8_t*)0x7fff001fed2a = 0xc5;
    *(uint8_t*)0x7fff001fed29 = 0x62;
    *(uint64_t*)0x7fff001fed28 = v4338;

    // 0x181281152: mov byte ptr [rax + r15], dl
    *(uint8_t*)0x2408 = 0x1;

    // 0x18128115b: mov eax, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x18128115d: and eax, edx
    *(bytes<0>*)<sym> = t413;

    // 0x18128115f: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = t414;
    *(uint8_t*)0x7fff001fede6 = t415;
    *(uint8_t*)0x7fff001fede5 = t416;
    *(uint8_t*)0x7fff001fede4 = t417;
    *(uint32_t*)0x7fff001fede4 = v4364;

    // 0x181281162: lea eax, [rcx + 0x1c]
    *(bytes<0>*)<sym> = t418;

    // 0x181281165: and eax, edx
    *(bytes<0>*)<sym> = t419;

    // 0x18128116d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t420;
    *(uint8_t*)0x7fff001fedbe = t421;
    *(uint8_t*)0x7fff001fedbd = t422;
    *(uint8_t*)0x7fff001fedbc = t423;
    *(uint8_t*)0x7fff001fedbb = t424;
    *(uint8_t*)0x7fff001fedba = t425;
    *(uint8_t*)0x7fff001fedb9 = t426;
    *(uint64_t*)0x7fff001fedb8 = v4284;

    // 0x181281175: mov ecx, r9d
    *(bytes<0>*)<sym> = t427;

    // 0x181281178: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t428;
    *(uint8_t*)0x7fff001fee26 = t429;
    *(uint8_t*)0x7fff001fee25 = t430;
    *(uint8_t*)0x7fff001fee24 = t431;
    *(uint8_t*)0x7fff001fee23 = t432;
    *(uint8_t*)0x7fff001fee22 = t433;
    *(uint8_t*)0x7fff001fee21 = t434;
    *(uint64_t*)0x7fff001fee20 = v4405;

    // 0x18128117c: and ecx, edx
    *(bytes<0>*)<sym> = t435;

    // 0x18128117e: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t436;
    *(uint8_t*)0x7fff001fede2 = t437;
    *(uint8_t*)0x7fff001fede1 = t438;
    *(uint8_t*)0x7fff001fede0 = t439;
    *(uint32_t*)0x7fff001fede0 = v4426;

    // 0x181281183: cmp eax, 0x1c
    *(bytes<0>*)<sym> = t440;

    // 0x181281189: lea edx, [rcx + r9]
    *(bytes<0>*)<sym> = t441;

    // 0x18128119b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t442;
    *(uint8_t*)0x7fff001fedae = t443;
    *(uint8_t*)0x7fff001fedad = t444;
    *(uint8_t*)0x7fff001fedac = t445;
    *(uint8_t*)0x7fff001fedab = t446;
    *(uint8_t*)0x7fff001fedaa = t447;
    *(uint8_t*)0x7fff001feda9 = t448;
    *(uint64_t*)0x7fff001feda8 = v4477;

    // 0x1812811a2: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t449;

    // 0x1812811b0: movzx eax, cl
    *(bytes<0>*)<sym> = t450;
    *(bytes<0>*)<sym> = t451;

    // 0x1812811d1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x599a035ed7320a63;

    // 0x1812811d4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1812811e0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4569;

    // 0x1812811ef: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t452;
    *(uint8_t*)0x7fff001fee06 = t453;
    *(uint8_t*)0x7fff001fee05 = t454;
    *(uint8_t*)0x7fff001fee04 = t455;
    *(uint8_t*)0x7fff001fee03 = t456;
    *(uint8_t*)0x7fff001fee02 = t457;
    *(uint8_t*)0x7fff001fee01 = t458;
    *(uint64_t*)0x7fff001fee00 = v4592;

    // 0x181281244: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18128124f: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181281273: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4797;

    // 0x181281280: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18128128c: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18128129d: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812812ac: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812812dc: add eax, 0x20
    *(bytes<0>*)<sym> = t459;

    // 0x1812812e4: and eax, esi
    *(bytes<0>*)<sym> = t460;

    // 0x1812812e6: cmp eax, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t461;

    // 0x1812812ed: adc edx, 0
    *(bytes<0>*)<sym> = t462;

    // 0x1812812f2: and ecx, esi
    *(bytes<0>*)<sym> = t463;

    // 0x1812812fb: cmp ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t464;

    // 0x181281314: movzx eax, al
    *(bytes<0>*)<sym> = t465;
    *(bytes<0>*)<sym> = t466;

    // 0x18128131e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint64_t*)0x7fff001fee20 = v5113;

    // 0x18128133b: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t474;

    // 0x18128134d: and r14d, r12d
    *(bytes<0>*)<sym> = t475;

    // 0x181281350: and r8d, r12d
    *(bytes<0>*)<sym> = t475;

    // 0x181281353: mov r9d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x181281356: shr r9d, 0xb
    *(bytes<0>*)<sym> = t476;

    // 0x181281370: cmp di, r14w
    *(bytes<0>*)<sym> = t477;

    // 0x18128137a: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181281382: add ebx, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x181281388: and r15d, r12d
    *(bytes<0>*)<sym> = t479;

    // 0x18128138f: and r12d, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x181281392: shl ebx, 0xb
    *(bytes<0>*)<sym> = t481;

    // 0x181281395: or ebx, r8d
    *(bytes<0>*)<sym> = t482;

    // 0x18128139b: mov r8d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x18128139e: shr r8d, 0x16
    *(bytes<0>*)<sym> = t483;

    // 0x1812813a8: cmp r11w, r15w
    *(bytes<0>*)<sym> = t484;

    // 0x1812813b0: add r9d, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x1812813b6: test r9d, 0x7ff
    *(bytes<0>*)<sym> = t485;

    // 0x1812813c1: and r11d, r10d
    *(bytes<0>*)<sym> = t486;

    // 0x1812813c4: or r11d, r14d
    *(bytes<0>*)<sym> = t487;

    // 0x1812813ca: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812813d9: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812813ef: add r8d, r11d
    *(bytes<0>*)<sym> = t488;

    // 0x1812813fa: and ebx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1812813fc: shl r8d, 0x16
    *(bytes<0>*)<sym> = t490;

    // 0x181281400: or ebx, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x181281532: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x40;
    *(uint8_t*)0x7fff001fee1e = 0x49;
    *(uint8_t*)0x7fff001fee1d = 0xb9;
    *(uint8_t*)0x7fff001fee1c = 0xe4;
    *(uint8_t*)0x7fff001fee1b = 0x94;
    *(uint8_t*)0x7fff001fee1a = 0x93;
    *(uint8_t*)0x7fff001fee19 = 0x69;
    *(uint64_t*)0x7fff001fee18 = v5875;

    // 0x181281576: mov dword ptr [r13 + rcx], ebx
    *(uint8_t*)0x7fff001fedeb = t492;
    *(uint8_t*)0x7fff001fedea = t493;
    *(uint8_t*)0x7fff001fede9 = t494;
    *(uint32_t*)0x7fff001fede8 = v5540;

    // 0x181281591: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x613bce0c803a57d6;

    // 0x1812815a2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = v5962;
    *(uint8_t*)0x7fff001fee22 = v5963;
    *(uint8_t*)0x7fff001fee21 = v5964;
    *(uint64_t*)0x7fff001fee20 = v6005;

    // 0x1812815df: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = v5962;
    *(uint8_t*)0x7fff001fedea = v5963;
    *(uint8_t*)0x7fff001fede9 = v5964;
    *(uint64_t*)0x7fff001fede8 = v6005;

    // 0x181281725: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x9;
    *(uint8_t*)0x7fff001fedfe = 0xab;
    *(uint8_t*)0x7fff001fedfd = 0x2f;
    *(uint8_t*)0x7fff001fedfc = 0x1c;
    *(uint8_t*)0x7fff001fedfb = 0x8c;
    *(uint8_t*)0x7fff001fedfa = 0x62;
    *(uint8_t*)0x7fff001fedf9 = 0xf4;
    *(uint64_t*)0x7fff001fedf8 = v6436;

    // 0x1812817cf: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = 0x9;
    *(uint8_t*)0x7fff001fee46 = 0xab;
    *(uint8_t*)0x7fff001fee45 = 0x2f;
    *(uint8_t*)0x7fff001fee44 = 0x1c;
    *(uint8_t*)0x7fff001fee43 = 0x8c;
    *(uint8_t*)0x7fff001fee42 = 0x62;
    *(uint8_t*)0x7fff001fee41 = 0xf4;
    *(uint64_t*)0x7fff001fee40 = v6436;

    // 0x1812817d2: mov qword ptr [rdx + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t495;
    *(uint8_t*)0x7fff001feebe = t496;
    *(uint8_t*)0x7fff001feebd = t497;
    *(uint8_t*)0x7fff001feebc = t498;
    *(uint8_t*)0x7fff001feebb = t499;
    *(uint8_t*)0x7fff001feeba = t500;
    *(uint8_t*)0x7fff001feeb9 = t501;
    *(uint64_t*)0x7fff001feeb8 = v6646;

    // 0x181281848: mov qword ptr [rdx + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint64_t*)0x7fff001feec0 = v6819;

    // 0x181281856: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6838;

    // 0x181281872: movzx r9d, bl
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x1812818b0: mov qword ptr [rax + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t504;
    *(uint8_t*)0x7fff001feee6 = t505;
    *(uint8_t*)0x7fff001feee5 = t506;
    *(uint8_t*)0x7fff001feee4 = t507;
    *(uint8_t*)0x7fff001feee3 = t508;
    *(uint8_t*)0x7fff001feee2 = t509;
    *(uint8_t*)0x7fff001feee1 = t510;
    *(uint64_t*)0x7fff001feee0 = v6935;

    // 0x1812818b7: mov qword ptr [rax + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t511;
    *(uint8_t*)0x7fff001fef0e = t512;
    *(uint8_t*)0x7fff001fef0d = t513;
    *(uint8_t*)0x7fff001fef0c = t514;
    *(uint8_t*)0x7fff001fef0b = t515;
    *(uint8_t*)0x7fff001fef0a = t516;
    *(uint8_t*)0x7fff001fef09 = t517;
    *(uint64_t*)0x7fff001fef08 = v6917;

    // 0x1812818d0: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
    *(uint64_t*)0x7fff001fefb0 = v6983;

    // 0x1812818df: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v7002;

    // 0x1812818f9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7025;

    // 0x1803eb994: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x1803eb999;

    // 0x1803eb9a1: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x1803eb9a6;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t525;
    *(uint8_t*)0x7fff001feff6 = t526;
    *(uint8_t*)0x7fff001feff5 = t527;
    *(uint8_t*)0x7fff001feff4 = t528;
    *(uint8_t*)0x7fff001feff3 = t529;
    *(uint8_t*)0x7fff001feff2 = t530;
    *(uint8_t*)0x7fff001feff1 = t531;
    *(uint64_t*)0x7fff001feff0 = v7224;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t532;
    *(uint8_t*)0x7fff001fefee = t533;
    *(uint8_t*)0x7fff001fefed = t534;
    *(uint8_t*)0x7fff001fefec = t535;
    *(uint8_t*)0x7fff001fefeb = t536;
    *(uint8_t*)0x7fff001fefea = t537;
    *(uint8_t*)0x7fff001fefe9 = t538;
    *(uint64_t*)0x7fff001fefe8 = v7228;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t539;
    *(uint8_t*)0x7fff001fefe6 = t540;
    *(uint8_t*)0x7fff001fefe5 = t541;
    *(uint8_t*)0x7fff001fefe4 = t542;
    *(uint8_t*)0x7fff001fefe3 = t543;
    *(uint8_t*)0x7fff001fefe2 = t544;
    *(uint8_t*)0x7fff001fefe1 = t545;
    *(uint64_t*)0x7fff001fefe0 = v7244;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t546;
    *(uint8_t*)0x7fff001fefde = t547;
    *(uint8_t*)0x7fff001fefdd = t548;
    *(uint8_t*)0x7fff001fefdc = t549;
    *(uint8_t*)0x7fff001fefdb = t550;
    *(uint8_t*)0x7fff001fefda = t551;
    *(uint8_t*)0x7fff001fefd9 = t552;
    *(uint64_t*)0x7fff001fefd8 = v7202;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t553;
    *(uint8_t*)0x7fff001fefd6 = t554;
    *(uint8_t*)0x7fff001fefd5 = t555;
    *(uint8_t*)0x7fff001fefd4 = t556;
    *(uint8_t*)0x7fff001fefd3 = t557;
    *(uint8_t*)0x7fff001fefd2 = t558;
    *(uint8_t*)0x7fff001fefd1 = t559;
    *(uint64_t*)0x7fff001fefd0 = v7236;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x53a4eff2cd5b0e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x53a4eff2cd5b0e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;
```
