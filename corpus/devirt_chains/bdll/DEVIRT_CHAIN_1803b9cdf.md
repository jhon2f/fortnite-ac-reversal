# Devirtualized pseudocode — chain bdll_1803b9cdf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b9cdf` |
| seed | `0x6fe54df981e8f0da` |
| insns_emulated | `3427` |
| expected_insns | `862` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d302f593a2b3807` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 847 |
| raw mem_writes | 6106 |
| stmts after lifting | 2119 |
| constant-only writes before fold | 990 |
| constant-only writes after fold  | 990 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 490 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8d302f593a2b3809
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2247)
    t2 = (v2870 - v2860)
    t3 = (v2880 + v2872)
    t4 = (v2890 + v2860)
    t5 = (v2944 ^ v2942)
    t6 = (v2946 * v2942)
    t7 = (v2957 >> 0x3c)
    t8 = (v2966 >> 0x20)
    t9 = (v2968 >> (zext<64>(extract<7:0>(v2959)) & 0x3f))
   t10 = (v2984 ^ v2982)
   t11 = (v2986 * v2982)
   t12 = (v2997 >> 0x3c)
   t13 = (v3006 >> 0x20)
   t14 = (v3008 >> (zext<64>(extract<7:0>(v2999)) & 0x3f))
   t15 = (v2975 ^ v2953)
   t16 = (v3022 * v2942)
   t17 = (v3015 ^ v2993)
   t18 = (v3033 * v2982)
   t19 = (v3029 ^ v3040)
   t20 = (v3051 ^ v3044)
   t21 = (v3073 ^ v3071)
   t22 = (v3075 * v3071)
   t23 = (v3086 >> 0x3c)
   t24 = (v3095 >> 0x20)
   t25 = (v3097 >> (zext<64>(extract<7:0>(v3088)) & 0x3f))
   t26 = (v3104 ^ v3082)
   t27 = (v3111 * v3071)
   t28 = (v3118 ^ v3040)
   t29 = (v3142 ^ v3122)
   t30 = (v3153 ^ v3151)
   t31 = (v3157 * v3151)
   t32 = (v3168 >> 0x3c)
   t33 = (v3177 >> 0x20)
   t34 = (v3179 >> (zext<64>(extract<7:0>(v3170)) & 0x3f))
   t35 = (v3186 ^ v3164)
   t36 = (v3193 * v3151)
   t37 = (v3200 ^ v3129)
   t38 = (v3215 ^ v3213)
   t39 = (v3219 * v3213)
   t40 = (v3230 >> 0x3c)
   t41 = (v3239 >> 0x20)
   t42 = (v3241 >> (zext<64>(extract<7:0>(v3232)) & 0x3f))
   t43 = (v3255 ^ v3206)
   t44 = (v3248 ^ v3226)
   t45 = (v3275 * v3213)
   t46 = (v3288 ^ v3286)
   t47 = (v3290 * v3286)
   t48 = (v3301 >> 0x3c)
   t49 = (v3310 >> 0x20)
   t50 = (v3312 >> (zext<64>(extract<7:0>(v3303)) & 0x3f))
   t51 = (v3319 ^ v3297)
   t52 = (v3326 * v3286)
   t53 = (v3282 ^ v3333)
   t54 = (v3346 ^ v3344)
   t55 = (v3359 * v3344)
   t56 = (v3370 >> 0x3c)
   t57 = (v3379 >> 0x20)
   t58 = (v3381 >> (zext<64>(extract<7:0>(v3372)) & 0x3f))
   t59 = (v3395 ^ v3337)
   t60 = (v3388 ^ v3366)
   t61 = (v3404 * v3344)
   t62 = (v3411 ^ v3333)
   t63 = (v3433 ^ v3415)
   t64 = (v3435 | v3397)
   t65 = (v3451 ^ v3449)
   t66 = (v3453 * v3449)
   t67 = (v3464 >> 0x3c)
   t68 = (v3473 >> 0x20)
   t69 = (v3475 >> (zext<64>(extract<7:0>(v3466)) & 0x3f))
   t70 = (v3482 ^ v3460)
   t71 = (v3489 * v3449)
   t72 = (v3496 ^ v3333)
   t73 = (v3507 ^ v3500)
   t74 = (v3509 | v3442)
   t75 = concat(0x0, ((v3565 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3575)
   t77 = (v3628 ^ v3626)
   t78 = (v3630 * v3626)
   t79 = (v3641 >> 0x3c)
   t80 = (v3650 >> 0x20)
   t81 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t82 = (v3659 ^ v3637)
   t83 = (v3666 * v3626)
   t84 = (v3679 ^ v3677)
   t85 = (v3681 * v3677)
   t86 = (v3692 >> 0x3c)
   t87 = (v3701 >> 0x20)
   t88 = (v3703 >> (zext<64>(extract<7:0>(v3694)) & 0x3f))
   t89 = (v3710 ^ v3688)
   t90 = (v3717 * v3677)
   t91 = (v3673 ^ v3724)
   t92 = (v3735 ^ v3728)
   t93 = (v3155 ^ v3744)
   t94 = (v3757 * v3744)
   t95 = (v3768 >> 0x3c)
   t96 = (v3777 >> 0x20)
   t97 = (v3779 >> (zext<64>(extract<7:0>(v3770)) & 0x3f))
   t98 = (v3786 ^ v3764)
   t99 = (v3793 * v3744)
  t100 = (v3800 ^ v3724)
  t101 = (v3824 ^ v3822)
  t102 = (v3826 * v3822)
  t103 = (v3837 >> 0x3c)
  t104 = (v3848 >> 0x20)
  t105 = (v3850 >> (zext<64>(extract<7:0>(v3839)) & 0x3f))
  t106 = (v3864 ^ v3804)
  t107 = (v3866 | v3737)
  t108 = (v3857 ^ v3833)
  t109 = (v3880 * v3822)
  t110 = (v3887 ^ v3724)
  t111 = (v3898 ^ v3891)
  t112 = (v3900 | v3873)
  t113 = concat(0x0, ((v3945 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v3949)
  t115 = (v3144 | v3053)
  t116 = (v3992 ^ v2058)
  t117 = (v3583 | v4025)
  t118 = (v4000 | v3257)
  t119 = concat(0x0, ((v4079 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, ((v4079 == 0) ? 0x1 : 0x0))
  t121 = concat(0x0, (((v4079 == 0) ? 0x1 : 0x0) & 0xde))
  t122 = (v4125 | v3957)
  t123 = (v4038 | v4127)
  t124 = zext<?>(v4153)
  t125 = (v4145 | v4154)
  t126 = (v4163 * v4156)
  t127 = (v4180 + v4165)
  t128 = (v4190 * v4156)
  t129 = (v4196 + v4192)
  t130 = zext<?>(v4363)
  t131 = zext<?>(v4366)
  t132 = zext<?>(v4381)
  t133 = zext<?>(v4384)
  t134 = (v4392 >> 0x1f)
  t135 = zext<?>(v4414)
  t136 = zext<?>(v4428)
  t137 = concat(0x0, ((v4452 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v4460)
  t139 = (v4463 << 0x1f)
  t140 = (v4465 | v4385)
  t141 = (v4394 >> 0x3e)
  t142 = concat(extract<63:8>(v4385), ((v4502 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((v4452 == 1) ? 0x1 : 0x0) & ((v4502 == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, ((((v4452 == 1) ? 0x1 : 0x0) & ((v4502 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4479)))
  t145 = zext<?>(v4522)
  t146 = (v4523 << 0x3e)
  t147 = (v4472 & v4532)
  t148 = (v4534 | v4525)
  t149 = (v4584 - v4541)
  t150 = zext<?>(v5015)
  t151 = zext<?>(v5026)
  t152 = zext<?>(v5044)
  t153 = zext<?>(v5055)
  t154 = (v5045 << 0x1f)
  t155 = (v5063 | v5027)
  t156 = concat(extract<63:8>(v5085), (extract<7:0>(v5085) + zext<?>(v5079)))
  t157 = (v5070 & v5095)
  t158 = zext<?>(v5105)
  t159 = (v5106 << 0x3e)
  t160 = (v5097 | v5108)
  t161 = (v5133 - v5115)
  t162 = zext<?>(v5153)
  t163 = zext<?>(v5161)
  t164 = zext<?>(v5166)
  t165 = zext<?>(v5175)
  t166 = zext<?>(v5193)
  t167 = zext<?>(v5201)
  t168 = zext<?>(v5209)
  t169 = zext<?>(v5212)
  t170 = zext<?>(v5248)
  t171 = concat(0x0, (((~(v5265) & ~(v5269)) == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, (((~(v5282) & ~(v5286)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5290)
  t174 = zext<?>(v5301)
  t175 = zext<?>(v5309)
  t176 = zext<?>(v5318)
  t177 = zext<?>(v5327)
  t178 = zext<?>(v5335)
  t179 = zext<?>(v5343)
  t180 = zext<?>(v5358)
  t181 = zext<?>(v5361)
  t182 = zext<?>(v5369)
  t183 = concat(0x0, (((~(v5386) & ~(v5390)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5394)
  t185 = concat(0x0, ((v5415 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v5419)
  t187 = zext<?>(v5427)
  t188 = concat(0x0, (((~(v5444) & ~(v5448)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v5452)
  t190 = zext<?>(v5461)
  t191 = concat(0x0, ((v5482 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v5486)
  t193 = zext<?>(v5494)
  t194 = zext<?>(v5502)
  t195 = zext<?>(v5519)
  t196 = zext<?>(v5528)
  t197 = zext<?>(v5539)
  t198 = zext<?>(v5547)
  t199 = zext<?>(v5555)
  t200 = concat(0x0, 0x0, 0x0, 0x0, v5977, v5978, v5979, v5980)
  t201 = (v6039 ^ v6035)
  t202 = (v6041 * v6035)
  t203 = (v6052 >> 0x3c)
  t204 = (v6061 >> 0x20)
  t205 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
  t206 = (v6070 ^ v6048)
  t207 = (v6097 * v6035)
  t208 = (v6104 ^ v3040)
  t209 = zext<?>(v6119)
  t210 = (v6108 - v6154)
  t211 = (v6170 + v6162)
  t212 = (v6172 * v6120)
  t213 = (v6180 + v6154)
  t214 = (v6194 ^ v6192)
  t215 = (v6196 * v6192)
  t216 = (v6207 >> 0x3c)
  t217 = (v6216 >> 0x20)
  t218 = (v6218 >> (zext<64>(extract<7:0>(v6209)) & 0x3f))
  t219 = (v6232 - v6184)
  t220 = (v6225 ^ v6203)
  t221 = (v6246 * v6192)
  t222 = (v6253 ^ v3333)
  t223 = (v6257 - v6184)
  t224 = (v6264 - v6242)
  t225 = (v6282 ^ v6280)
  t226 = (v6284 * v6280)
  t227 = (v6295 >> 0x3c)
  t228 = (v6304 >> 0x20)
  t229 = (v6306 >> (zext<64>(extract<7:0>(v6297)) & 0x3f))
  t230 = (v6320 + v6272)
  t231 = (v6322 * v3576)
  t232 = (v6313 ^ v6291)
  t233 = (v6334 * v6280)
  t234 = (v6341 ^ v3724)
  t235 = (v6242 + v6330)
  t236 = (v6352 + v6184)
  t237 = (v6345 - v6184)
  t238 = (v6362 - v6242)
  t239 = (v6370 - v6330)
  t240 = (v6386 - v6354)
  t241 = (v6378 - v6398)
  t242 = (v6410 + v6402)
  t243 = (v6354 + v4247)
  t244 = (v6420 + v6398)
  t245 = (v6436 + v6428)
  t246 = (v6412 * v6446)
  t247 = (v6438 + v6448)
  t248 = (v6501 * v6120)
  t249 = (v6509 | v6148)
  t250 = (v6522 - v6524)
  t251 = (v6548 - v6540)
  t252 = (v6550 * v6515)
  t253 = (v6526 - v6562)
  t254 = (v6578 - v6540)
  t255 = (v6580 - v6558)
  t256 = (v6558 + v6540)
  t257 = (v6604 * v6606)
  t258 = (v6588 - v6608)
  t259 = (v6570 - v6608)
  t260 = (v6596 + v6608)
  t261 = (v6620 - v6636)
  t262 = (v6628 + v6636)
  t263 = (v6640 * v6446)
  t264 = (v6648 + v6658)
  t265 = (v6709 - v6711)
  t266 = (v6743 * v6515)
  t267 = (v6713 - v6755)
  t268 = (v6771 * v6606)
  t269 = (v6755 + v6773)
  t270 = (v6763 - v6773)
  t271 = (v6711 + v6777)
  t272 = -(v6777)
  t273 = (v6793 + v6809)
  t274 = (v6785 - v6809)
  t275 = (v6821 * v6656)
  t276 = (v6829 + v6813)
  t277 = concat(0x0, ((v3565 == 0) ? 0x1 : 0x0))
  t278 = concat(0x0, (((v3565 == 0) ? 0x1 : 0x0) & 0xde))
  t279 = zext<?>(v6897)
  t280 = (v6898 | v4127)
  t281 = (v6907 - v6909)
  t282 = (v6911 * v6919)
  t283 = (v6921 + v6909)
  t284 = (v6935 - v6937)
  t285 = (v6900 * v6939)
  t286 = (v6947 + v6937)
  t287 = -(v6985)
  t288 = (v6987 * v6919)
  t289 = (v6995 + v6985)
  t290 = (v6491 - v6511)
  t291 = (v7068 + v7060)
  t292 = (v7070 * v6606)
  t293 = (v7060 - v7078)
  t294 = (v7090 + v7082)
  t295 = (v7082 - v7100)
  t296 = (v7112 + v7104)
  t297 = (v7114 * v6833)
  t298 = (v7134 + v6511)
  t299 = (v7142 + v7078)
  t300 = (v7150 + v7100)
  t301 = (v7158 + v7122)
  t302 = (v7174 + v7166)
  t303 = (v7176 + v6452)
  t304 = (v7368 * v7366)
  t305 = (v7374 >> 0x20)
  t306 = (v7383 >> 0x3c)
  t307 = (v7376 >> (zext<64>(extract<7:0>(v7385)) & 0x3f))
  t308 = (v7392 ^ v7370)
  t309 = (v7401 * v7366)
  t310 = (v7408 ^ v7364)
  t311 = (v7419 * v7412)
  t312 = -(v7421)
  t313 = (v7437 * v7412)
  t314 = -(v7439)
  t315 = (v7455 * v7412)
  t316 = -(v7457)
  t317 = (v7473 * v7412)
  t318 = (v7479 ^ v7364)
  t319 = (v7481 ^ v7475)
  t320 = (v7495 * v7412)
  t321 = (v7501 - v7497)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2050)
  t330 = extract<55:48>(v2050)
  t331 = extract<47:40>(v2050)
  t332 = extract<39:32>(v2050)
  t333 = extract<31:24>(v2050)
  t334 = extract<23:16>(v2050)
  t335 = extract<15:8>(v2050)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2054)
  t365 = extract<55:48>(v2054)
  t366 = extract<47:40>(v2054)
  t367 = extract<39:32>(v2054)
  t368 = extract<31:24>(v2054)
  t369 = extract<23:16>(v2054)
  t370 = extract<15:8>(v2054)
  t371 = extract<63:56>(v2051)
  t372 = extract<55:48>(v2051)
  t373 = extract<47:40>(v2051)
  t374 = extract<39:32>(v2051)
  t375 = extract<31:24>(v2051)
  t376 = extract<23:16>(v2051)
  t377 = extract<15:8>(v2051)
  t378 = extract<63:56>(v2247)
  t379 = extract<55:48>(v2247)
  t380 = extract<47:40>(v2247)
  t381 = extract<39:32>(v2247)
  t382 = extract<31:24>(v2247)
  t383 = extract<23:16>(v2247)
  t384 = extract<15:8>(v2247)
  t385 = extract<63:56>(v2058)
  t386 = extract<55:48>(v2058)
  t387 = extract<47:40>(v2058)
  t388 = extract<39:32>(v2058)
  t389 = extract<31:24>(v2058)
  t390 = extract<23:16>(v2058)
  t391 = extract<15:8>(v2058)
  t392 = extract<63:56>(v2053)
  t393 = extract<55:48>(v2053)
  t394 = extract<47:40>(v2053)
  t395 = extract<39:32>(v2053)
  t396 = extract<31:24>(v2053)
  t397 = extract<23:16>(v2053)
  t398 = extract<15:8>(v2053)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v3053)
  t407 = extract<55:48>(v3053)
  t408 = extract<47:40>(v3053)
  t409 = extract<39:32>(v3053)
  t410 = extract<31:24>(v3053)
  t411 = extract<23:16>(v3053)
  t412 = extract<15:8>(v3053)
  t413 = extract<63:56>(v3040)
  t414 = extract<55:48>(v3040)
  t415 = extract<47:40>(v3040)
  t416 = extract<39:32>(v3040)
  t417 = extract<31:24>(v3040)
  t418 = extract<23:16>(v3040)
  t419 = extract<15:8>(v3040)
  t420 = extract<63:56>(v3257)
  t421 = extract<55:48>(v3257)
  t422 = extract<47:40>(v3257)
  t423 = extract<39:32>(v3257)
  t424 = extract<31:24>(v3257)
  t425 = extract<23:16>(v3257)
  t426 = extract<15:8>(v3257)
  t427 = extract<63:56>(v3217)
  t428 = extract<55:48>(v3217)
  t429 = extract<47:40>(v3217)
  t430 = extract<39:32>(v3217)
  t431 = extract<31:24>(v3217)
  t432 = extract<23:16>(v3217)
  t433 = extract<15:8>(v3217)
  t434 = extract<63:56>(v3333)
  t435 = extract<55:48>(v3333)
  t436 = extract<47:40>(v3333)
  t437 = extract<39:32>(v3333)
  t438 = extract<31:24>(v3333)
  t439 = extract<23:16>(v3333)
  t440 = extract<15:8>(v3333)
  t441 = ((v3565 == 0) ? 0x1 : 0x0)
  t442 = (extract<31:0>(v3569) & 0x1)
  t443 = extract<63:56>(v3576)
  t444 = extract<55:48>(v3576)
  t445 = extract<47:40>(v3576)
  t446 = extract<39:32>(v3576)
  t447 = extract<31:24>(v3575)
  t448 = extract<23:16>(v3575)
  t449 = extract<15:8>(v3575)
  t450 = extract<63:56>(v2868)
  t451 = extract<55:48>(v2868)
  t452 = extract<47:40>(v2868)
  t453 = extract<39:32>(v2868)
  t454 = extract<31:24>(v2868)
  t455 = extract<23:16>(v2868)
  t456 = extract<15:8>(v2868)
  t457 = extract<63:56>(v3724)
  t458 = extract<55:48>(v3724)
  t459 = extract<47:40>(v3724)
  t460 = extract<39:32>(v3724)
  t461 = extract<31:24>(v3724)
  t462 = extract<23:16>(v3724)
  t463 = extract<15:8>(v3724)
  t464 = (0x1 & extract<31:0>(v3947))
  t465 = extract<63:56>(v3950)
  t466 = extract<55:48>(v3950)
  t467 = extract<47:40>(v3950)
  t468 = extract<39:32>(v3950)
  t469 = extract<31:24>(v3949)
  t470 = extract<23:16>(v3949)
  t471 = extract<15:8>(v3949)
  t472 = extract<63:56>(v4007)
  t473 = extract<55:48>(v4007)
  t474 = extract<47:40>(v4007)
  t475 = extract<39:32>(v4007)
  t476 = extract<31:24>(v4007)
  t477 = extract<23:16>(v4007)
  t478 = extract<15:8>(v4007)
  t479 = extract<63:56>(v4038)
  t480 = extract<55:48>(v4038)
  t481 = extract<47:40>(v4038)
  t482 = extract<39:32>(v4038)
  t483 = extract<31:24>(v4038)
  t484 = extract<23:16>(v4038)
  t485 = extract<15:8>(v4038)
  t486 = extract<63:56>(v4127)
  t487 = extract<55:48>(v4127)
  t488 = extract<47:40>(v4127)
  t489 = extract<39:32>(v4127)
  t490 = extract<31:24>(v4127)
  t491 = extract<23:16>(v4127)
  t492 = extract<15:8>(v4127)
  t493 = (((v4079 == 0) ? 0x1 : 0x0) & 0xde)
  t494 = zext<?>(v4152)
  t495 = extract<63:56>(v4156)
  t496 = extract<55:48>(v4156)
  t497 = extract<47:40>(v4156)
  t498 = extract<39:32>(v4156)
  t499 = extract<31:24>(v4156)
  t500 = extract<23:16>(v4156)
  t501 = extract<15:8>(v4156)
  t502 = extract<63:56>(v4273)
  t503 = extract<55:48>(v4273)
  t504 = extract<47:40>(v4273)
  t505 = extract<39:32>(v4273)
  t506 = extract<31:24>(v4273)
  t507 = extract<23:16>(v4273)
  t508 = extract<15:8>(v4273)
  t509 = extract<63:56>(v4288)
  t510 = extract<55:48>(v4288)
  t511 = extract<47:40>(v4288)
  t512 = extract<39:32>(v4288)
  t513 = extract<31:24>(v4288)
  t514 = extract<23:16>(v4288)
  t515 = extract<15:8>(v4288)
  t516 = extract<63:56>(v4314)
  t517 = extract<55:48>(v4314)
  t518 = extract<47:40>(v4314)
  t519 = extract<39:32>(v4314)
  t520 = extract<31:24>(v4314)
  t521 = extract<23:16>(v4314)
  t522 = extract<15:8>(v4314)
  t523 = extract<31:0>(v4286)
  t524 = (v4363 & 0x7fffffff)
  t525 = extract<31:24>(v4366)
  t526 = extract<23:16>(v4366)
  t527 = extract<15:8>(v4366)
  t528 = extract<7:0>(v4366)
  t529 = extract<31:0>((0x1c + v4286))
  t530 = (v4381 & 0x7fffffff)
  t531 = extract<63:56>(v4286)
  t532 = extract<55:48>(v4286)
  t533 = extract<47:40>(v4286)
  t534 = extract<39:32>(v4286)
  t535 = extract<31:24>(v4286)
  t536 = extract<23:16>(v4286)
  t537 = extract<15:8>(v4286)
  t538 = extract<31:0>(v4407)
  t539 = extract<63:56>(v4407)
  t540 = extract<55:48>(v4407)
  t541 = extract<47:40>(v4407)
  t542 = extract<39:32>(v4407)
  t543 = extract<31:24>(v4407)
  t544 = extract<23:16>(v4407)
  t545 = extract<15:8>(v4407)
  t546 = (v4414 & 0x7fffffff)
  t547 = extract<31:24>(v4428)
  t548 = extract<23:16>(v4428)
  t549 = extract<15:8>(v4428)
  t550 = extract<7:0>(v4428)
  t551 = (v4384 - 0x1c)
  t552 = extract<31:0>((v4458 + v4407))
  t553 = extract<63:56>(v4479)
  t554 = extract<55:48>(v4479)
  t555 = extract<47:40>(v4479)
  t556 = extract<39:32>(v4479)
  t557 = extract<31:24>(v4479)
  t558 = extract<23:16>(v4479)
  t559 = extract<15:8>(v4479)
  t560 = (v4460 & 0x7fffffff)
  t561 = ((((v4452 == 1) ? 0x1 : 0x0) & ((v4502 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4479))
  t562 = zext<?>(v4521)
  t563 = extract<63:56>(v4594)
  t564 = extract<55:48>(v4594)
  t565 = extract<47:40>(v4594)
  t566 = extract<39:32>(v4594)
  t567 = extract<31:24>(v4594)
  t568 = extract<23:16>(v4594)
  t569 = extract<15:8>(v4594)
  t570 = (extract<31:0>(v5013) + 0x20)
  t571 = (v5015 & 0x7fffffff)
  t572 = (v5026 - v4366)
  t573 = (extract<31:0>(v5042) + zext<?>(v5036))
  t574 = (v5044 & 0x7fffffff)
  t575 = (v5055 - v4428)
  t576 = (extract<7:0>(v5085) + zext<?>(v5079))
  t577 = zext<?>(v5104)
  t578 = extract<63:56>(v5115)
  t579 = extract<55:48>(v5115)
  t580 = extract<47:40>(v5115)
  t581 = extract<39:32>(v5115)
  t582 = extract<31:24>(v5115)
  t583 = extract<23:16>(v5115)
  t584 = extract<15:8>(v5115)
  t585 = (0x33 & extract<31:0>(v5151))
  t586 = extract<31:0>((v5147 + v5151))
  t587 = (v5161 - v5153)
  t588 = (v5166 - v5153)
  t589 = (v5161 & 0x7ff)
  t590 = (v5175 & 0x7ff)
  t591 = extract<31:0>(v5151)
  t592 = (v5209 >> 0xb)
  t593 = (v5153 >> 0xa)
  t594 = (0x33 - extract<15:0>(v5193))
  t595 = (extract<15:0>(v5201) - extract<15:0>(v5193))
  t596 = (v5212 + extract<31:0>(v5271))
  t597 = (v5290 & 0x7ff)
  t598 = (v5290 - v5248)
  t599 = (v5309 - extract<31:0>(v5288))
  t600 = (0x7ff & v5318)
  t601 = (v5318 << 0xb)
  t602 = (v5335 | v5201)
  t603 = (v5358 >> 0x16)
  t604 = (v5153 >> 0x15)
  t605 = -(extract<15:0>(v5301))
  t606 = (v5394 & 0x7ff)
  t607 = (extract<31:0>(v5417) & extract<31:0>(v5271))
  t608 = (v5419 | extract<31:0>(v5392))
  t609 = (extract<15:0>(v5327) - extract<15:0>(v5301))
  t610 = (v5248 + extract<31:0>(v5288))
  t611 = -(v5452)
  t612 = (v5461 & 0x7ff)
  t613 = (extract<31:0>(v5484) & extract<31:0>(v5288))
  t614 = (v5486 | extract<31:0>(v5450))
  t615 = (v5494 + v5369)
  t616 = (v5361 + v5427)
  t617 = (v5519 - v5502)
  t618 = (v5343 & 0x3fffff)
  t619 = (v5528 << 0x16)
  t620 = (v5539 | v5547)
  t621 = extract<31:24>(v5555)
  t622 = extract<23:16>(v5555)
  t623 = extract<15:8>(v5555)
  t624 = (extract<31:0>(v6117) & 0x1)
  t625 = extract<63:56>(v6452)
  t626 = extract<55:48>(v6452)
  t627 = extract<47:40>(v6452)
  t628 = extract<39:32>(v6452)
  t629 = extract<31:24>(v6452)
  t630 = extract<23:16>(v6452)
  t631 = extract<15:8>(v6452)
  t632 = extract<63:56>(v6662)
  t633 = extract<55:48>(v6662)
  t634 = extract<47:40>(v6662)
  t635 = extract<39:32>(v6662)
  t636 = extract<31:24>(v6662)
  t637 = extract<23:16>(v6662)
  t638 = extract<15:8>(v6662)
  t639 = extract<63:56>(v6835)
  t640 = extract<55:48>(v6835)
  t641 = extract<47:40>(v6835)
  t642 = extract<39:32>(v6835)
  t643 = extract<31:24>(v6835)
  t644 = extract<23:16>(v6835)
  t645 = extract<15:8>(v6835)
  t646 = (((v3565 == 0) ? 0x1 : 0x0) & 0xde)
  t647 = zext<?>(v6896)
  t648 = extract<63:56>(v6951)
  t649 = extract<55:48>(v6951)
  t650 = extract<47:40>(v6951)
  t651 = extract<39:32>(v6951)
  t652 = extract<31:24>(v6951)
  t653 = extract<23:16>(v6951)
  t654 = extract<15:8>(v6951)
  t655 = extract<63:56>(v6933)
  t656 = extract<55:48>(v6933)
  t657 = extract<47:40>(v6933)
  t658 = extract<39:32>(v6933)
  t659 = extract<31:24>(v6933)
  t660 = extract<23:16>(v6933)
  t661 = extract<15:8>(v6933)
  t662 = extract<63:56>(v6999)
  t663 = extract<55:48>(v6999)
  t664 = extract<47:40>(v6999)
  t665 = extract<39:32>(v6999)
  t666 = extract<31:24>(v6999)
  t667 = extract<23:16>(v6999)
  t668 = extract<15:8>(v6999)
  t669 = extract<63:56>(v7240)
  t670 = extract<55:48>(v7240)
  t671 = extract<47:40>(v7240)
  t672 = extract<39:32>(v7240)
  t673 = extract<31:24>(v7240)
  t674 = extract<23:16>(v7240)
  t675 = extract<15:8>(v7240)
  t676 = extract<63:56>(v7244)
  t677 = extract<55:48>(v7244)
  t678 = extract<47:40>(v7244)
  t679 = extract<39:32>(v7244)
  t680 = extract<31:24>(v7244)
  t681 = extract<23:16>(v7244)
  t682 = extract<15:8>(v7244)
  t683 = extract<63:56>(v7260)
  t684 = extract<55:48>(v7260)
  t685 = extract<47:40>(v7260)
  t686 = extract<39:32>(v7260)
  t687 = extract<31:24>(v7260)
  t688 = extract<23:16>(v7260)
  t689 = extract<15:8>(v7260)
  t690 = extract<63:56>(v7218)
  t691 = extract<55:48>(v7218)
  t692 = extract<47:40>(v7218)
  t693 = extract<39:32>(v7218)
  t694 = extract<31:24>(v7218)
  t695 = extract<23:16>(v7218)
  t696 = extract<15:8>(v7218)
  t697 = extract<63:56>(v7252)
  t698 = extract<55:48>(v7252)
  t699 = extract<47:40>(v7252)
  t700 = extract<39:32>(v7252)
  t701 = extract<31:24>(v7252)
  t702 = extract<23:16>(v7252)
  t703 = extract<15:8>(v7252)
  t704 = extract<7:0>(v7497)
  t705 = (0x2 * extract<7:0>(v7497))
  t706 = (0x3 * extract<7:0>(v7497))
  t707 = (0x4 * extract<7:0>(v7497))
  t708 = (0x5 * extract<7:0>(v7497))
  t709 = (0x6 * extract<7:0>(v7497))
  t710 = (0x7 * extract<7:0>(v7497))
  t711 = (0x8 * extract<7:0>(v7497))
  t712 = (0x9 * extract<7:0>(v7497))
  t713 = (0xa * extract<7:0>(v7497))
  t714 = (0xb * extract<7:0>(v7497))
  t715 = (0xc * extract<7:0>(v7497))
  t716 = (0xd * extract<7:0>(v7497))
  t717 = (0xe * extract<7:0>(v7497))
  t718 = (0xf * extract<7:0>(v7497))
  t719 = (0x10 * extract<7:0>(v7497))
  t720 = (0x11 * extract<7:0>(v7497))
  t721 = (0x12 * extract<7:0>(v7497))
  t722 = (0x13 * extract<7:0>(v7497))
  t723 = (0x14 * extract<7:0>(v7497))
  t724 = (0x15 * extract<7:0>(v7497))
  t725 = (0x16 * extract<7:0>(v7497))
  t726 = (0x17 * extract<7:0>(v7497))
  t727 = (0x18 * extract<7:0>(v7497))
  t728 = (0x19 * extract<7:0>(v7497))
  t729 = (0x1a * extract<7:0>(v7497))
  t730 = (0x1b * extract<7:0>(v7497))
  t731 = (0x1c * extract<7:0>(v7497))
  t732 = (0x1d * extract<7:0>(v7497))
  t733 = (0x1e * extract<7:0>(v7497))
  t734 = (0x1f * extract<7:0>(v7497))
  t735 = (0x20 * extract<7:0>(v7497))
  t736 = (0x21 * extract<7:0>(v7497))
  t737 = (0x22 * extract<7:0>(v7497))
  t738 = (0x23 * extract<7:0>(v7497))
  t739 = (0x24 * extract<7:0>(v7497))
  t740 = (0x25 * extract<7:0>(v7497))
  t741 = (0x26 * extract<7:0>(v7497))
  t742 = (0x27 * extract<7:0>(v7497))
  t743 = (0x28 * extract<7:0>(v7497))
  t744 = (0x29 * extract<7:0>(v7497))
  t745 = (0x2a * extract<7:0>(v7497))
  t746 = (0x2b * extract<7:0>(v7497))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801cf429: mov rax, qword ptr [r12]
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

    // 0x181280c78: imul r15, rsi
    r15 = v2882;

    // 0x181280c7c: add r15, rax
    r15 = t4;

    // 0x181280ca6: mov rsi, r10
    rsi = v2868;

    // 0x181280ca9: xor rsi, rdx
    rsi = t5;

    // 0x181280cac: imul rsi, rdx
    rsi = t6;

    // 0x181280cb0: mov rcx, rsi
    rcx = v2953;

    // 0x181280cb3: shr rcx, 0x3c
    rcx = t7;

    // 0x181280cb7: mov rax, rsi
    rax = v2953;

    // 0x181280cba: shr rax, 0x20
    rax = t8;

    // 0x181280cbe: shr rax, cl
    rax = t9;

    // 0x181280ccb: mov r9, r10
    r9 = v2868;

    // 0x181280cce: xor r9, r8
    r9 = t10;

    // 0x181280cd1: imul r9, r8
    r9 = t11;

    // 0x181280cd5: mov rcx, r9
    rcx = v2993;

    // 0x181280cd8: shr rcx, 0x3c
    rcx = t12;

    // 0x181280cdc: mov r11, r9
    r11 = v2993;

    // 0x181280cdf: shr r11, 0x20
    r11 = t13;

    // 0x181280ce3: shr r11, cl
    r11 = t14;

    // 0x181280ce6: xor rax, rsi
    rax = t15;

    // 0x181280ce9: imul rax, rdx
    rax = t16;

    // 0x181280ced: xor r11, r9
    r11 = t17;

    // 0x181280cf0: imul r11, r8
    r11 = t18;

    // 0x181280cf4: xor rax, r11
    rax = t19;

    // 0x181280d01: xor rcx, rax
    rcx = t20;

    // 0x181280d12: mov rdx, r10
    rdx = v2868;

    // 0x181280d15: xor rdx, rax
    rdx = t21;

    // 0x181280d18: imul rdx, rax
    rdx = t22;

    // 0x181280d1c: mov rcx, rdx
    rcx = v3082;

    // 0x181280d1f: shr rcx, 0x3c
    rcx = t23;

    // 0x181280d23: mov rsi, rdx
    rsi = v3082;

    // 0x181280d26: shr rsi, 0x20
    rsi = t24;

    // 0x181280d2a: shr rsi, cl
    rsi = t25;

    // 0x181280d2d: xor rsi, rdx
    rsi = t26;

    // 0x181280d30: imul rsi, rax
    rsi = t27;

    // 0x181280d34: xor rsi, r11
    rsi = t28;

    // 0x181280d37: mov r9, r11
    r9 = v3040;

    // 0x181280d4b: xor rbx, rsi
    rbx = t29;

    // 0x181280d58: mov rdx, r10
    rdx = v2868;

    // 0x181280d5b: mov r11, r10
    r11 = v2868;

    // 0x181280d5e: xor rdx, rax
    rdx = t30;

    // 0x181280d61: imul rdx, rax
    rdx = t31;

    // 0x181280d65: mov rcx, rdx
    rcx = v3164;

    // 0x181280d68: shr rcx, 0x3c
    rcx = t32;

    // 0x181280d6c: mov rsi, rdx
    rsi = v3164;

    // 0x181280d6f: shr rsi, 0x20
    rsi = t33;

    // 0x181280d73: shr rsi, cl
    rsi = t34;

    // 0x181280d76: xor rsi, rdx
    rsi = t35;

    // 0x181280d79: imul rsi, rax
    rsi = t36;

    // 0x181280d7d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181280d85: xor rsi, r9
    rsi = t37;

    // 0x181280d92: mov r9, rax
    r9 = v3204;

    // 0x181280d95: mov r13, rax
    r13 = v3204;

    // 0x181280d98: xor r9, r8
    r9 = t38;

    // 0x181280d9b: imul r9, r8
    r9 = t39;

    // 0x181280d9f: mov rcx, r9
    rcx = v3226;

    // 0x181280da2: shr rcx, 0x3c
    rcx = t40;

    // 0x181280da6: mov rdx, r9
    rdx = v3226;

    // 0x181280da9: shr rdx, 0x20
    rdx = t41;

    // 0x181280dad: shr rdx, cl
    rdx = t42;

    // 0x181280dba: xor rax, rsi
    rax = t43;

    // 0x181280dc1: xor rdx, r9
    rdx = t44;

    // 0x181280dc4: imul rdx, r8
    rdx = t45;

    // 0x181280dd2: mov r8, r13
    r8 = v3217;

    // 0x181280dd5: xor r8, rsi
    r8 = t46;

    // 0x181280dd8: imul r8, rsi
    r8 = t47;

    // 0x181280ddc: mov rcx, r8
    rcx = v3297;

    // 0x181280ddf: shr rcx, 0x3c
    rcx = t48;

    // 0x181280de3: mov rax, r8
    rax = v3297;

    // 0x181280de6: shr rax, 0x20
    rax = t49;

    // 0x181280dea: shr rax, cl
    rax = t50;

    // 0x181280ded: xor rax, r8
    rax = t51;

    // 0x181280df0: imul rax, rsi
    rax = t52;

    // 0x181280df4: xor rdx, rax
    rdx = t53;

    // 0x181280e01: mov r8, r13
    r8 = v3217;

    // 0x181280e08: xor r8, rsi
    r8 = t54;

    // 0x181280e0b: imul r8, rsi
    r8 = t55;

    // 0x181280e0f: mov rcx, r8
    rcx = v3366;

    // 0x181280e12: shr rcx, 0x3c
    rcx = t56;

    // 0x181280e16: mov r9, r8
    r9 = v3366;

    // 0x181280e19: shr r9, 0x20
    r9 = t57;

    // 0x181280e1d: shr r9, cl
    r9 = t58;

    // 0x181280e2a: xor rcx, rdx
    rcx = t59;

    // 0x181280e2d: xor r9, r8
    r9 = t60;

    // 0x181280e30: imul r9, rsi
    r9 = t61;

    // 0x181280e34: xor r9, rax
    r9 = t62;

    // 0x181280e48: xor rsi, r9
    rsi = t63;

    // 0x181280e4b: or rsi, rcx
    rsi = t64;

    // 0x181280e58: mov r8, r13
    r8 = v3217;

    // 0x181280e5b: xor r8, rdx
    r8 = t65;

    // 0x181280e5e: imul r8, rdx
    r8 = t66;

    // 0x181280e62: mov rcx, r8
    rcx = v3460;

    // 0x181280e65: shr rcx, 0x3c
    rcx = t67;

    // 0x181280e69: mov r9, r8
    r9 = v3460;

    // 0x181280e6c: shr r9, 0x20
    r9 = t68;

    // 0x181280e70: shr r9, cl
    r9 = t69;

    // 0x181280e73: xor r9, r8
    r9 = t70;

    // 0x181280e76: imul r9, rdx
    r9 = t71;

    // 0x181280e7a: xor r9, rax
    r9 = t72;

    // 0x181280e87: xor rcx, r9
    rcx = t73;

    // 0x181280eaf: or rcx, rsi
    rcx = t74;

    // 0x181280eb7: sete al
    rax = t75;

    // 0x181280ebe: and eax, r14d
    rax = t76;

    // 0x181280ec1: mov r14, rax
    r14 = v3576;

    // 0x181280eeb: mov r9, r10
    r9 = v2868;

    // 0x181280eee: xor r9, rsi
    r9 = t77;

    // 0x181280ef1: imul r9, rsi
    r9 = t78;

    // 0x181280ef5: mov rcx, r9
    rcx = v3637;

    // 0x181280ef8: shr rcx, 0x3c
    rcx = t79;

    // 0x181280efc: mov r8, r9
    r8 = v3637;

    // 0x181280eff: shr r8, 0x20
    r8 = t80;

    // 0x181280f03: shr r8, cl
    r8 = t81;

    // 0x181280f06: xor r8, r9
    r8 = t82;

    // 0x181280f09: imul r8, rsi
    r8 = t83;

    // 0x181280f17: mov r9, r10
    r9 = v2868;

    // 0x181280f1a: xor r9, rsi
    r9 = t84;

    // 0x181280f1d: imul r9, rsi
    r9 = t85;

    // 0x181280f21: mov rcx, r9
    rcx = v3688;

    // 0x181280f24: shr rcx, 0x3c
    rcx = t86;

    // 0x181280f28: mov rax, r9
    rax = v3688;

    // 0x181280f2b: shr rax, 0x20
    rax = t87;

    // 0x181280f2f: shr rax, cl
    rax = t88;

    // 0x181280f32: xor rax, r9
    rax = t89;

    // 0x181280f35: imul rax, rsi
    rax = t90;

    // 0x181280f39: xor r8, rax
    r8 = t91;

    // 0x181280f46: xor rsi, r8
    rsi = t92;

    // 0x181280f5a: xor r11, r9
    r11 = t93;

    // 0x181280f5d: imul r11, r9
    r11 = t94;

    // 0x181280f61: mov rcx, r11
    rcx = v3764;

    // 0x181280f64: shr rcx, 0x3c
    rcx = t95;

    // 0x181280f68: mov r8, r11
    r8 = v3764;

    // 0x181280f6b: shr r8, 0x20
    r8 = t96;

    // 0x181280f6f: shr r8, cl
    r8 = t97;

    // 0x181280f72: xor r8, r11
    r8 = t98;

    // 0x181280f75: imul r8, r9
    r8 = t99;

    // 0x181280f79: xor r8, rax
    r8 = t100;

    // 0x181280f8d: mov r11, r10
    r11 = v2868;

    // 0x181280f90: xor r11, r9
    r11 = t101;

    // 0x181280f93: imul r11, r9
    r11 = t102;

    // 0x181280f97: mov rcx, r11
    rcx = v3833;

    // 0x181280f9a: shr rcx, 0x3c
    rcx = t103;

    // 0x181280f9e: mov r10, r12
    r10 = v2673;

    // 0x181280fa1: mov r12, r11
    r12 = v3833;

    // 0x181280fa4: shr r12, 0x20
    r12 = t104;

    // 0x181280fa8: shr r12, cl
    r12 = t105;

    // 0x181280fb5: xor r13, r8
    r13 = t106;

    // 0x181280fb8: or r13, rsi
    r13 = t107;

    // 0x181280fbb: xor r12, r11
    r12 = t108;

    // 0x181280fbe: imul r12, r9
    r12 = t109;

    // 0x181280fc2: xor r12, rax
    r12 = t110;

    // 0x181280fcf: xor rsi, r12
    rsi = t111;

    // 0x181280fdf: mov rax, qword ptr [rbp - 0x40]
    rax = v3613;

    // 0x181280fe8: or rsi, r13
    rsi = t112;

    // 0x181280feb: sete r8b
    r8 = t113;

    // 0x181280fef: and eax, r8d
    rax = t114;

    // 0x181280ff2: mov r8, rax
    r8 = v3950;

    // 0x181281017: or rbx, qword ptr [rbp - 0x28]
    rbx = t115;

    // 0x18128101b: xor rax, qword ptr [r10 + 0x120]
    rax = t116;

    // 0x181281033: or r14, rdx
    r14 = t117;

    // 0x181281049: or rbx, qword ptr [rbp - 0x20]
    rbx = t118;

    // 0x18128104d: sete al
    rax = t119;

    // 0x181281057: setne al
    rax = t120;

    // 0x18128105a: or al, r9b
    rax = t120;

    // 0x181281060: and al, dl
    rax = t121;

    // 0x18128106c: mov rdx, rcx
    rdx = v4112;

    // 0x18128106f: or rdx, r8
    rdx = t122;

    // 0x181281079: or r14, rdx
    r14 = t123;

    // 0x18128107c: movzx eax, al
    rax = t124;

    // 0x18128107f: or r14, rax
    r14 = t125;

    // 0x18128108c: imul rax, r14
    rax = t126;

    // 0x1812810a1: add rdx, rax
    rdx = t127;

    // 0x1812810ae: imul rax, r14
    rax = t128;

    // 0x1812810bc: add rcx, rax
    rcx = t129;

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
    rax = t130;

    // 0x18128115d: and eax, edx
    rax = t131;

    // 0x181281162: lea eax, [rcx + 0x1c]
    rax = t132;

    // 0x181281165: and eax, edx
    rax = t133;

    // 0x181281167: mov r9, rcx
    r9 = v4286;

    // 0x18128116a: mov rsi, rcx
    rsi = v4286;

    // 0x181281171: shr r9, 0x1f
    r9 = t134;

    // 0x181281175: mov ecx, r9d
    rcx = t135;

    // 0x18128117c: and ecx, edx
    rcx = t136;

    // 0x181281186: setb cl
    rcx = t137;

    // 0x181281189: lea edx, [rcx + r9]
    rdx = t138;

    // 0x18128118d: mov r15, rdx
    r15 = v4461;

    // 0x181281190: shl r15, 0x1f
    r15 = t139;

    // 0x181281194: or r15, rax
    r15 = t140;

    // 0x181281197: shr rsi, 0x3e
    rsi = t141;

    // 0x1812811a8: sete al
    rax = t142;

    // 0x1812811ab: and cl, al
    rcx = t143;

    // 0x1812811ad: add cl, sil
    rcx = t144;

    // 0x1812811b0: movzx eax, cl
    rax = t145;

    // 0x1812811b3: shl rax, 0x3e
    rax = t146;

    // 0x1812811c1: and r15, rcx
    r15 = t147;

    // 0x1812811c4: or r15, rax
    r15 = t148;

    // 0x1812811e8: sub rax, r15
    rax = t149;

    // 0x1812811eb: imul rax, rcx
    rax = v4586;

    // 0x181281207: mov rsi, rax
    rsi = v4609;

    // 0x181281228: mov rbx, rsi
    rbx = v4626;

    // 0x1812812d0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4594;

    // 0x1812812d8: mov rax, qword ptr [rbp - 0x78]
    rax = v4286;

    // 0x1812812dc: add eax, 0x20
    rax = t150;

    // 0x1812812e4: and eax, esi
    rax = t151;

    // 0x1812812e9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4407;

    // 0x1812812ed: adc edx, 0
    rdx = t152;

    // 0x1812812f0: mov ecx, edx
    rcx = t152;

    // 0x1812812f2: and ecx, esi
    rcx = t153;

    // 0x1812812f4: shl rdx, 0x1f
    rdx = t154;

    // 0x1812812f8: or rdx, rax
    rdx = t155;

    // 0x1812812fe: mov rax, qword ptr [rbp - 0x88]
    rax = v4479;

    // 0x181281305: adc al, 0
    rax = t156;

    // 0x181281311: and rdx, rcx
    rdx = t157;

    // 0x181281314: movzx eax, al
    rax = t158;

    // 0x181281317: shl rax, 0x3e
    rax = t159;

    // 0x18128131b: or rdx, rax
    rdx = t160;

    // 0x181281326: sub r13, rdx
    r13 = t161;

    // 0x181281329: imul r13, qword ptr [rbp - 0x18]
    r13 = v5135;

    // 0x181281335: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4288;

    // 0x181281339: and ecx, edx
    rcx = t162;

    // 0x18128133b: lea r8d, [rax + rdx]
    r8 = t163;

    // 0x18128133f: mov r14d, r8d
    r14 = t163;

    // 0x181281342: sub r8d, ecx
    r8 = t164;

    // 0x181281345: sub r8d, ecx
    r8 = t165;

    // 0x18128134d: and r14d, r12d
    r14 = t166;

    // 0x181281350: and r8d, r12d
    r8 = t167;

    // 0x181281353: mov r9d, edx
    r9 = t168;

    // 0x181281356: shr r9d, 0xb
    r9 = t169;

    // 0x181281365: add ebx, r9d
    rbx = t169;

    // 0x181281368: mov esi, ecx
    rsi = t162;

    // 0x18128136a: shr esi, 0xa
    rsi = t170;

    // 0x181281374: seta r10b
    r10 = t171;

    // 0x18128137e: seta dil
    rdi = t172;

    // 0x181281382: add ebx, r10d
    rbx = t173;

    // 0x181281385: mov r15d, ebx
    r15 = t173;

    // 0x181281388: and r15d, r12d
    r15 = t174;

    // 0x18128138b: sub ebx, esi
    rbx = t175;

    // 0x18128138d: sub ebx, edi
    rbx = t176;

    // 0x18128138f: and r12d, ebx
    r12 = t177;

    // 0x181281392: shl ebx, 0xb
    rbx = t178;

    // 0x181281395: or ebx, r8d
    rbx = t179;

    // 0x18128139b: mov r8d, edx
    r8 = t180;

    // 0x18128139e: shr r8d, 0x16
    r8 = t181;

    // 0x1812813a2: shr ecx, 0x15
    rcx = t182;

    // 0x1812813ac: seta r14b
    r14 = t183;

    // 0x1812813b0: add r9d, r10d
    r9 = t184;

    // 0x1812813bd: sete r11b
    r11 = t185;

    // 0x1812813c1: and r11d, r10d
    r11 = t186;

    // 0x1812813c4: or r11d, r14d
    r11 = t187;

    // 0x1812813ce: seta r9b
    r9 = t188;

    // 0x1812813d2: add esi, edi
    rsi = t189;

    // 0x1812813d4: neg esi
    rsi = t190;

    // 0x1812813df: sete r10b
    r10 = t191;

    // 0x1812813e3: and r10d, edi
    r10 = t192;

    // 0x1812813e6: or r10d, r9d
    r10 = t193;

    // 0x1812813e9: add r10d, ecx
    r10 = t194;

    // 0x1812813ec: add r8d, eax
    r8 = t181;

    // 0x1812813ef: add r8d, r11d
    r8 = t195;

    // 0x1812813f2: sub r8d, r10d
    r8 = t196;

    // 0x1812813fa: and ebx, eax
    rbx = t197;

    // 0x1812813fc: shl r8d, 0x16
    r8 = t198;

    // 0x181281400: or ebx, r8d
    rbx = t199;

    // 0x18128140d: mov r14, qword ptr [rbp - 0x58]
    r14 = v2805;

    // 0x18128141c: mov rcx, rsi
    rcx = v5582;

    // 0x18128142f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4571;

    // 0x181281433: imul rdi, rdx
    rdi = v5596;

    // 0x18128143a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3525;

    // 0x181281451: imul rax, rdx
    rax = v5630;

    // 0x181281462: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4327;

    // 0x181281466: mov r9, rsi
    r9 = v5652;

    // 0x181281469: xor r9, r8
    r9 = v5650;

    // 0x181281470: mov rcx, r9
    rcx = v5663;

    // 0x181281477: mov rdx, r9
    rdx = v5663;

    // 0x18128148b: mov r11, rsi
    r11 = v5652;

    // 0x18128148e: mov r15, rsi
    r15 = v5652;

    // 0x181281491: xor r11, r10
    r11 = v5692;

    // 0x181281498: mov rcx, r11
    rcx = v5705;

    // 0x18128149f: mov rsi, r11
    rsi = v5705;

    // 0x1812814c1: mov r9, r15
    r9 = v5696;

    // 0x1812814c4: xor r9, r8
    r9 = v5756;

    // 0x1812814cb: mov rcx, r9
    rcx = v5767;

    // 0x1812814d2: mov r10, r9
    r10 = v5767;

    // 0x1812814f0: mov r9, r15
    r9 = v5696;

    // 0x1812814f3: xor r9, r8
    r9 = v5814;

    // 0x1812814fa: mov rcx, r9
    rcx = v5825;

    // 0x181281501: mov r11, r9
    r11 = v5825;

    // 0x181281557: mov r11, r15
    r11 = v5696;

    // 0x18128155a: xor r11, r10
    r11 = v5934;

    // 0x181281561: mov rcx, r11
    rcx = v5945;

    // 0x181281568: mov r15, r11
    r15 = v5945;

    // 0x181281572: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5115;

    // 0x18128159e: mov rdx, qword ptr [rcx + rdi]
    rdx = t200;

    // 0x1812815b3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2868;

    // 0x1812815ba: mov rdi, r12
    rdi = v6037;

    // 0x1812815bd: xor rdi, rsi
    rdi = t201;

    // 0x1812815c0: imul rdi, rsi
    rdi = t202;

    // 0x1812815c4: mov rcx, rdi
    rcx = v6048;

    // 0x1812815c7: shr rcx, 0x3c
    rcx = t203;

    // 0x1812815cb: mov r10, rdi
    r10 = v6048;

    // 0x1812815ce: shr r10, 0x20
    r10 = t204;

    // 0x1812815d2: shr r10, cl
    r10 = t205;

    // 0x1812815e6: xor r10, rdi
    r10 = t206;

    // 0x1812815e9: imul r10, rsi
    r10 = t207;

    // 0x1812815ed: xor r10, qword ptr [rbp - 0xf0]
    r10 = t208;

    // 0x1812815f4: mov rax, qword ptr [rbp - 0x38]
    rax = v2847;

    // 0x1812815f8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4081;

    // 0x1812815ff: and edx, eax
    rdx = t209;

    // 0x181281612: sub rcx, r8
    rcx = v6138;

    // 0x181281619: imul rcx, r15
    rcx = v6140;

    // 0x18128161d: add rcx, r8
    rcx = v6150;

    // 0x181281620: sub r10, rcx
    r10 = t210;

    // 0x18128162d: add rax, r10
    rax = t211;

    // 0x181281630: imul rax, rdx
    rax = t212;

    // 0x181281634: add rax, rcx
    rax = t213;

    // 0x181281641: mov r9, qword ptr [rbp - 0x70]
    r9 = v3217;

    // 0x181281645: xor r9, r8
    r9 = t214;

    // 0x181281648: imul r9, r8
    r9 = t215;

    // 0x18128164c: mov rcx, r9
    rcx = v6203;

    // 0x18128164f: shr rcx, 0x3c
    rcx = t216;

    // 0x181281653: mov rdi, r9
    rdi = v6203;

    // 0x181281656: shr rdi, 0x20
    rdi = t217;

    // 0x18128165a: shr rdi, cl
    rdi = t218;

    // 0x181281667: sub rsi, rax
    rsi = t219;

    // 0x18128166a: imul rsi, qword ptr [rbp - 0xa8]
    rsi = v6234;

    // 0x181281672: xor rdi, r9
    rdi = t220;

    // 0x181281675: imul rdi, r8
    rdi = t221;

    // 0x181281679: xor rdi, qword ptr [rbp - 0xc8]
    rdi = t222;

    // 0x181281680: sub rdi, rax
    rdi = t223;

    // 0x181281683: sub rdi, rsi
    rdi = t224;

    // 0x181281690: mov r10, r12
    r10 = v6037;

    // 0x181281693: xor r10, r9
    r10 = t225;

    // 0x181281696: imul r10, r9
    r10 = t226;

    // 0x18128169a: mov rcx, r10
    rcx = v6291;

    // 0x18128169d: shr rcx, 0x3c
    rcx = t227;

    // 0x1812816a1: mov r8, r10
    r8 = v6291;

    // 0x1812816a4: shr r8, 0x20
    r8 = t228;

    // 0x1812816a8: shr r8, cl
    r8 = t229;

    // 0x1812816b5: add rcx, rdi
    rcx = t230;

    // 0x1812816b8: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t231;

    // 0x1812816c0: xor r8, r10
    r8 = t232;

    // 0x1812816c3: imul r8, r9
    r8 = t233;

    // 0x1812816c7: xor r8, qword ptr [rbp - 0xc0]
    r8 = t234;

    // 0x1812816ce: lea rdi, [rsi + rcx]
    rdi = t235;

    // 0x1812816d2: add rdi, rax
    rdi = t236;

    // 0x1812816d5: sub r8, rax
    r8 = t237;

    // 0x1812816d8: sub r8, rsi
    r8 = t238;

    // 0x1812816db: sub r8, rcx
    r8 = t239;

    // 0x1812816e8: sub rax, rdi
    rax = t240;

    // 0x1812816eb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4112;

    // 0x1812816f2: imul rax, rcx
    rax = v6388;

    // 0x1812816f6: sub r8, rax
    r8 = t241;

    // 0x181281703: add rsi, r8
    rsi = t242;

    // 0x181281706: add rdi, qword ptr [rbp - 0x20]
    rdi = t243;

    // 0x18128170a: add rdi, rax
    rdi = t244;

    // 0x181281717: add r11, rdi
    r11 = t245;

    // 0x18128171a: mov rax, qword ptr [rbp - 0x40]
    rax = v3950;

    // 0x18128171e: imul rsi, rax
    rsi = t246;

    // 0x181281722: add r11, rsi
    r11 = t247;

    // 0x181281741: add r14, rsi
    r14 = v6477;

    // 0x181281744: imul r14, r15
    r14 = v6479;

    // 0x181281758: mov r9, rdx
    r9 = v6120;

    // 0x18128175b: imul rdi, rdx
    rdi = t248;

    // 0x18128175f: or r9, r15
    r9 = t249;

    // 0x181281762: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4273;

    // 0x181281769: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4314;

    // 0x181281770: sub rdx, r13
    rdx = t250;

    // 0x181281773: mov r8, rbx
    r8 = v6090;

    // 0x18128177a: add r13, r8
    r13 = v6524;

    // 0x18128177d: mov r15, qword ptr [rbp - 0x100]
    r15 = v4007;

    // 0x181281784: sub r15, r13
    r15 = t251;

    // 0x181281787: imul r15, r9
    r15 = t252;

    // 0x18128178b: add r8, r15
    r8 = v6558;

    // 0x18128178e: sub rdx, r8
    rdx = t253;

    // 0x181281791: mov r10, r12
    r10 = v6037;

    // 0x181281794: sub r10, r13
    r10 = t254;

    // 0x181281797: sub r10, r15
    r10 = t255;

    // 0x18128179a: add r15, r13
    r15 = t256;

    // 0x18128179d: mov r8, rdx
    r8 = v6570;

    // 0x1812817a0: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4038;

    // 0x1812817a7: imul r8, r13
    r8 = t257;

    // 0x1812817ab: sub r10, r8
    r10 = t258;

    // 0x1812817ae: sub rdx, r8
    rdx = t259;

    // 0x1812817b1: add r15, r8
    r15 = t260;

    // 0x1812817b4: imul r10, rcx
    r10 = v6612;

    // 0x1812817b8: sub rdx, r10
    rdx = t261;

    // 0x1812817bb: add r15, r10
    r15 = t262;

    // 0x1812817be: mov r12, rax
    r12 = v6446;

    // 0x1812817c1: imul rdx, rax
    rdx = t263;

    // 0x1812817c5: add r15, rdx
    r15 = t264;

    // 0x1812817c8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3846;

    // 0x1812817f2: mov r15, qword ptr [rbp - 0x70]
    r15 = v3217;

    // 0x1812817f6: mov rax, qword ptr [rbp - 0xe8]
    rax = v4301;

    // 0x1812817fd: sub r15, rax
    r15 = t265;

    // 0x181281807: sub r10, rbx
    r10 = v6725;

    // 0x181281817: imul r11, r9
    r11 = t266;

    // 0x18128181b: add r11, rbx
    r11 = v6751;

    // 0x18128181e: sub r15, r11
    r15 = t267;

    // 0x181281821: mov r9, r15
    r9 = v6763;

    // 0x181281824: imul r9, r13
    r9 = t268;

    // 0x181281828: add r11, r9
    r11 = t269;

    // 0x18128182b: sub r15, r9
    r15 = t270;

    // 0x18128182e: add rax, r11
    rax = t271;

    // 0x181281831: neg r11
    r11 = t272;

    // 0x181281834: imul r11, rcx
    r11 = v6801;

    // 0x181281838: add rax, r11
    rax = t273;

    // 0x18128183b: sub r15, r11
    r15 = t274;

    // 0x18128183e: imul r15, r12
    r15 = t275;

    // 0x181281842: mov r11, r12
    r11 = v6656;

    // 0x181281845: add r15, rax
    r15 = t276;

    // 0x18128184f: mov r9, qword ptr [rbp - 0x110]
    r9 = v4217;

    // 0x18128185d: mov rax, rdx
    rax = v6670;

    // 0x18128186a: mov bl, byte ptr [rbp - 3]
    rbx = t277;

    // 0x18128186d: or bl, dl
    rbx = t277;

    // 0x18128186f: and bl, r9b
    rbx = t278;

    // 0x181281872: movzx r9d, bl
    r9 = t279;

    // 0x181281876: or r9, qword ptr [rbp - 0x128]
    r9 = t280;

    // 0x18128187d: mov r10, qword ptr [rbp - 0x68]
    r10 = v4288;

    // 0x181281881: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4286;

    // 0x181281885: sub r10, rdx
    r10 = t281;

    // 0x181281888: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4156;

    // 0x18128188f: imul r10, rbx
    r10 = t282;

    // 0x181281893: add r10, rdx
    r10 = t283;

    // 0x181281896: mov r15, r10
    r15 = v6925;

    // 0x181281899: mov r10, rdx
    r10 = v6909;

    // 0x18128189c: mov r12, qword ptr [rbp - 0x108]
    r12 = v4340;

    // 0x1812818a3: sub r10, r12
    r10 = t284;

    // 0x1812818a6: imul r9, r10
    r9 = t285;

    // 0x1812818aa: add r9, r12
    r9 = t286;

    // 0x1812818ad: mov r12, rax
    r12 = v6867;

    // 0x1812818be: mov r9, qword ptr [rbp - 0x60]
    r9 = v4327;

    // 0x1812818c2: mov rax, qword ptr [rbp - 0x10]
    rax = v6020;

    // 0x1812818c6: sub r9, rax
    r9 = t287;

    // 0x1812818c9: imul r9, rbx
    r9 = t288;

    // 0x1812818cd: add r9, rax
    r9 = t289;

    // 0x1812818d8: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4232;

    // 0x181281901: sub rsi, rdi
    rsi = t290;

    // 0x18128190e: add rdx, rsi
    rdx = t291;

    // 0x181281911: imul rdx, r13
    rdx = t292;

    // 0x181281915: sub rsi, rdx
    rsi = t293;

    // 0x181281922: add r9, rsi
    r9 = t294;

    // 0x181281925: imul r9, rcx
    r9 = v7092;

    // 0x181281929: sub rsi, r9
    rsi = t295;

    // 0x181281936: add r10, rsi
    r10 = t296;

    // 0x181281939: imul r10, r11
    r10 = t297;

    // 0x18128193d: add r8, qword ptr [rbp - 0x28]
    r8 = v4260;

    // 0x181281944: add r8, rdi
    r8 = t298;

    // 0x181281947: add r8, rdx
    r8 = t299;

    // 0x18128194a: add r8, r9
    r8 = t300;

    // 0x18128194d: add r8, r10
    r8 = t301;

    // 0x18128195a: add rax, r8
    rax = t302;

    // 0x18128195d: add rax, qword ptr [rbp - 0x38]
    rax = t303;

    // 0x181281968: pop rbp
    rbp = v2057;

    // 0x1803e0b15: mov rsp, r12
    rsp = v6959;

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
    rcx = v6662;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6835;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6854;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6951;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6933;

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
    rax = v6999;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7018;

    // 0x1801987f6: mov rdi, rcx
    rdi = v7232;

    // 0x180198803: mov r8, rcx
    r8 = v7232;

    // 0x180198806: imul r8, rax
    r8 = t304;

    // 0x18019880a: mov r14, r8
    r14 = v7370;

    // 0x18019880d: shr r14, 0x20
    r14 = t305;

    // 0x180198811: mov rcx, r8
    rcx = v7370;

    // 0x180198814: shr rcx, 0x3c
    rcx = t306;

    // 0x180198818: shr r14, cl
    r14 = t307;

    // 0x18019881b: mov rsi, rdx
    rsi = v7234;

    // 0x18019881e: xor r14, r8
    r14 = t308;

    // 0x180198821: imul r14, rax
    r14 = t309;

    // 0x180198825: xor r14, rdi
    r14 = t310;

    // 0x180198832: imul rax, r14
    rax = t311;

    // 0x18019883d: neg rax
    rax = t312;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t313;

    // 0x180198859: neg rax
    rax = t314;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t315;

    // 0x180198875: neg rax
    rax = t316;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t317;

    // 0x180198894: xor r8, rdi
    r8 = t318;

    // 0x180198897: xor r8, rax
    r8 = t319;

    // 0x1801988a4: imul rax, r14
    rax = t320;

    // 0x1801988af: sub r9, rax
    r9 = t321;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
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
    *(uint8_t*)0x7fff001fee7f = t329;
    *(uint8_t*)0x7fff001fee7e = t330;
    *(uint8_t*)0x7fff001fee7d = t331;
    *(uint8_t*)0x7fff001fee7c = t332;
    *(uint8_t*)0x7fff001fee7b = t333;
    *(uint8_t*)0x7fff001fee7a = t334;
    *(uint8_t*)0x7fff001fee79 = t335;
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
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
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
    *(uint8_t*)0x7fff001feebf = t343;
    *(uint8_t*)0x7fff001feebe = t344;
    *(uint8_t*)0x7fff001feebd = t345;
    *(uint8_t*)0x7fff001feebc = t346;
    *(uint8_t*)0x7fff001feebb = t347;
    *(uint8_t*)0x7fff001feeba = t348;
    *(uint8_t*)0x7fff001feeb9 = t349;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t350;
    *(uint8_t*)0x7fff001feec6 = t351;
    *(uint8_t*)0x7fff001feec5 = t352;
    *(uint8_t*)0x7fff001feec4 = t353;
    *(uint8_t*)0x7fff001feec3 = t354;
    *(uint8_t*)0x7fff001feec2 = t355;
    *(uint8_t*)0x7fff001feec1 = t356;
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
    *(uint8_t*)0x7fff001feee7 = t357;
    *(uint8_t*)0x7fff001feee6 = t358;
    *(uint8_t*)0x7fff001feee5 = t359;
    *(uint8_t*)0x7fff001feee4 = t360;
    *(uint8_t*)0x7fff001feee3 = t361;
    *(uint8_t*)0x7fff001feee2 = t362;
    *(uint8_t*)0x7fff001feee1 = t363;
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
    *(uint8_t*)0x7fff001feeff = t364;
    *(uint8_t*)0x7fff001feefe = t365;
    *(uint8_t*)0x7fff001feefd = t366;
    *(uint8_t*)0x7fff001feefc = t367;
    *(uint8_t*)0x7fff001feefb = t368;
    *(uint8_t*)0x7fff001feefa = t369;
    *(uint8_t*)0x7fff001feef9 = t370;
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
    *(uint8_t*)0x7fff001fef0f = t371;
    *(uint8_t*)0x7fff001fef0e = t372;
    *(uint8_t*)0x7fff001fef0d = t373;
    *(uint8_t*)0x7fff001fef0c = t374;
    *(uint8_t*)0x7fff001fef0b = t375;
    *(uint8_t*)0x7fff001fef0a = t376;
    *(uint8_t*)0x7fff001fef09 = t377;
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
    *(uint8_t*)0x7fff001fef37 = t378;
    *(uint8_t*)0x7fff001fef36 = t379;
    *(uint8_t*)0x7fff001fef35 = t380;
    *(uint8_t*)0x7fff001fef34 = t381;
    *(uint8_t*)0x7fff001fef33 = t382;
    *(uint8_t*)0x7fff001fef32 = t383;
    *(uint8_t*)0x7fff001fef31 = t384;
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
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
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
    *(uint8_t*)0x7fff001fef7f = t392;
    *(uint8_t*)0x7fff001fef7e = t393;
    *(uint8_t*)0x7fff001fef7d = t394;
    *(uint8_t*)0x7fff001fef7c = t395;
    *(uint8_t*)0x7fff001fef7b = t396;
    *(uint8_t*)0x7fff001fef7a = t397;
    *(uint8_t*)0x7fff001fef79 = t398;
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
    *(uint8_t*)0x7fff001fefbf = t399;
    *(uint8_t*)0x7fff001fefbe = t400;
    *(uint8_t*)0x7fff001fefbd = t401;
    *(uint8_t*)0x7fff001fefbc = t402;
    *(uint8_t*)0x7fff001fefbb = t403;
    *(uint8_t*)0x7fff001fefba = t404;
    *(uint8_t*)0x7fff001fefb9 = t405;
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

    // 0x1803b9cf6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801cf43a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801cf448: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801cf45d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181280c0f: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181280c39: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa625172b819868b1;

    // 0x181280c4c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa625172b819868b2;

    // 0x181280c53: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2847;

    // 0x181280c95: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x42aba508a5289fba;

    // 0x181280d04: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t406;
    *(uint8_t*)0x7fff001fee0e = t407;
    *(uint8_t*)0x7fff001fee0d = t408;
    *(uint8_t*)0x7fff001fee0c = t409;
    *(uint8_t*)0x7fff001fee0b = t410;
    *(uint8_t*)0x7fff001fee0a = t411;
    *(uint8_t*)0x7fff001fee09 = t412;
    *(uint64_t*)0x7fff001fee08 = v3053;

    // 0x181280d3a: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t413;
    *(uint8_t*)0x7fff001fed46 = t414;
    *(uint8_t*)0x7fff001fed45 = t415;
    *(uint8_t*)0x7fff001fed44 = t416;
    *(uint8_t*)0x7fff001fed43 = t417;
    *(uint8_t*)0x7fff001fed42 = t418;
    *(uint8_t*)0x7fff001fed41 = t419;
    *(uint64_t*)0x7fff001fed40 = v3040;

    // 0x181280dbd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t420;
    *(uint8_t*)0x7fff001fee16 = t421;
    *(uint8_t*)0x7fff001fee15 = t422;
    *(uint8_t*)0x7fff001fee14 = t423;
    *(uint8_t*)0x7fff001fee13 = t424;
    *(uint8_t*)0x7fff001fee12 = t425;
    *(uint8_t*)0x7fff001fee11 = t426;
    *(uint64_t*)0x7fff001fee10 = v3257;

    // 0x181280e04: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t427;
    *(uint8_t*)0x7fff001fedc6 = t428;
    *(uint8_t*)0x7fff001fedc5 = t429;
    *(uint8_t*)0x7fff001fedc4 = t430;
    *(uint8_t*)0x7fff001fedc3 = t431;
    *(uint8_t*)0x7fff001fedc2 = t432;
    *(uint8_t*)0x7fff001fedc1 = t433;
    *(uint64_t*)0x7fff001fedc0 = v3217;

    // 0x181280e37: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t434;
    *(uint8_t*)0x7fff001fed6e = t435;
    *(uint8_t*)0x7fff001fed6d = t436;
    *(uint8_t*)0x7fff001fed6c = t437;
    *(uint8_t*)0x7fff001fed6b = t438;
    *(uint8_t*)0x7fff001fed6a = t439;
    *(uint8_t*)0x7fff001fed69 = t440;
    *(uint64_t*)0x7fff001fed68 = v3333;

    // 0x181280e9f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x2c;
    *(uint8_t*)0x7fff001feda6 = 0x37;
    *(uint8_t*)0x7fff001feda5 = 0xbc;
    *(uint8_t*)0x7fff001feda4 = 0x64;
    *(uint8_t*)0x7fff001feda3 = 0x23;
    *(uint8_t*)0x7fff001feda2 = 0x2a;
    *(uint8_t*)0x7fff001feda1 = 0x59;
    *(uint64_t*)0x7fff001feda0 = v3525;

    // 0x181280ea8: mov dword ptr [rbp - 0x30], r14d
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x181280eba: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t441;
    *(uint8_t*)0x7fff001fee2d = t441;

    // 0x181280ebe: and eax, r14d
    *(bytes<0>*)<sym> = t442;

    // 0x181280ec4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t443;
    *(uint8_t*)0x7fff001fed7e = t444;
    *(uint8_t*)0x7fff001fed7d = t445;
    *(uint8_t*)0x7fff001fed7c = t446;
    *(uint8_t*)0x7fff001fed7b = t447;
    *(uint8_t*)0x7fff001fed7a = t448;
    *(uint8_t*)0x7fff001fed79 = t449;
    *(uint64_t*)0x7fff001fed78 = v3576;

    // 0x181280ed7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1569d46b9d105ab4;

    // 0x181280edd: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3613;

    // 0x181280f53: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t450;
    *(uint8_t*)0x7fff001fed96 = t451;
    *(uint8_t*)0x7fff001fed95 = t452;
    *(uint8_t*)0x7fff001fed94 = t453;
    *(uint8_t*)0x7fff001fed93 = t454;
    *(uint8_t*)0x7fff001fed92 = t455;
    *(uint8_t*)0x7fff001fed91 = t456;
    *(uint64_t*)0x7fff001fed90 = v2868;

    // 0x181280f7c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t457;
    *(uint8_t*)0x7fff001fed76 = t458;
    *(uint8_t*)0x7fff001fed75 = t459;
    *(uint8_t*)0x7fff001fed74 = t460;
    *(uint8_t*)0x7fff001fed73 = t461;
    *(uint8_t*)0x7fff001fed72 = t462;
    *(uint8_t*)0x7fff001fed71 = t463;
    *(uint64_t*)0x7fff001fed70 = v3724;

    // 0x181280fda: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xde;

    // 0x181280fef: and eax, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x181280ff5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t465;
    *(uint8_t*)0x7fff001fedf6 = t466;
    *(uint8_t*)0x7fff001fedf5 = t467;
    *(uint8_t*)0x7fff001fedf4 = t468;
    *(uint8_t*)0x7fff001fedf3 = t469;
    *(uint8_t*)0x7fff001fedf2 = t470;
    *(uint8_t*)0x7fff001fedf1 = t471;
    *(uint64_t*)0x7fff001fedf0 = v3950;

    // 0x181281006: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xef;
    *(uint8_t*)0x7fff001fedde = 0xf6;
    *(uint8_t*)0x7fff001feddd = 0x11;
    *(uint8_t*)0x7fff001feddc = 0xa3;
    *(uint8_t*)0x7fff001feddb = 0xb8;
    *(uint8_t*)0x7fff001fedda = 0x72;
    *(uint8_t*)0x7fff001fedd9 = 0x81;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x181281022: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t472;
    *(uint8_t*)0x7fff001fed36 = t473;
    *(uint8_t*)0x7fff001fed35 = t474;
    *(uint8_t*)0x7fff001fed34 = t475;
    *(uint8_t*)0x7fff001fed33 = t476;
    *(uint8_t*)0x7fff001fed32 = t477;
    *(uint8_t*)0x7fff001fed31 = t478;
    *(uint64_t*)0x7fff001fed30 = v4007;

    // 0x18128102c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4025;

    // 0x181281036: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t479;
    *(uint8_t*)0x7fff001fed3e = t480;
    *(uint8_t*)0x7fff001fed3d = t481;
    *(uint8_t*)0x7fff001fed3c = t482;
    *(uint8_t*)0x7fff001fed3b = t483;
    *(uint8_t*)0x7fff001fed3a = t484;
    *(uint8_t*)0x7fff001fed39 = t485;
    *(uint64_t*)0x7fff001fed38 = v4038;

    // 0x181281050: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4081;

    // 0x181281065: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4112;

    // 0x181281072: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t486;
    *(uint8_t*)0x7fff001fed0e = t487;
    *(uint8_t*)0x7fff001fed0d = t488;
    *(uint8_t*)0x7fff001fed0c = t489;
    *(uint8_t*)0x7fff001fed0b = t490;
    *(uint8_t*)0x7fff001fed0a = t491;
    *(uint8_t*)0x7fff001fed09 = t492;
    *(uint64_t*)0x7fff001fed08 = v4127;

    // 0x18128107c: movzx eax, al
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x181281090: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t495;
    *(uint8_t*)0x7fff001fed1e = t496;
    *(uint8_t*)0x7fff001fed1d = t497;
    *(uint8_t*)0x7fff001fed1c = t498;
    *(uint8_t*)0x7fff001fed1b = t499;
    *(uint8_t*)0x7fff001fed1a = t500;
    *(uint8_t*)0x7fff001fed19 = t501;
    *(uint64_t*)0x7fff001fed18 = v4156;

    // 0x1812810bf: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v3846;

    // 0x1812810ce: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4217;

    // 0x1812810dd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4232;

    // 0x1812810e7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x2b;
    *(uint8_t*)0x7fff001fee16 = 0x2;
    *(uint8_t*)0x7fff001fee15 = 0x15;
    *(uint8_t*)0x7fff001fee14 = 0x14;
    *(uint8_t*)0x7fff001fee13 = 0xb7;
    *(uint8_t*)0x7fff001fee12 = 0x8f;
    *(uint8_t*)0x7fff001fee11 = 0x41;
    *(uint64_t*)0x7fff001fee10 = v4247;

    // 0x1812810ef: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint64_t*)0x7fff001fee08 = v4260;

    // 0x1812810f7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t502;
    *(uint8_t*)0x7fff001fed5e = t503;
    *(uint8_t*)0x7fff001fed5d = t504;
    *(uint8_t*)0x7fff001fed5c = t505;
    *(uint8_t*)0x7fff001fed5b = t506;
    *(uint8_t*)0x7fff001fed5a = t507;
    *(uint8_t*)0x7fff001fed59 = t508;
    *(uint64_t*)0x7fff001fed58 = v4273;

    // 0x18128110c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t509;
    *(uint8_t*)0x7fff001fedce = t510;
    *(uint8_t*)0x7fff001fedcd = t511;
    *(uint8_t*)0x7fff001fedcc = t512;
    *(uint8_t*)0x7fff001fedcb = t513;
    *(uint8_t*)0x7fff001fedca = t514;
    *(uint8_t*)0x7fff001fedc9 = t515;
    *(uint64_t*)0x7fff001fedc8 = v4288;

    // 0x181281117: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v4301;

    // 0x181281125: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t516;
    *(uint8_t*)0x7fff001fed66 = t517;
    *(uint8_t*)0x7fff001fed65 = t518;
    *(uint8_t*)0x7fff001fed64 = t519;
    *(uint8_t*)0x7fff001fed63 = t520;
    *(uint8_t*)0x7fff001fed62 = t521;
    *(uint8_t*)0x7fff001fed61 = t522;
    *(uint64_t*)0x7fff001fed60 = v4314;

    // 0x181281133: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4327;

    // 0x18128113e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x14;
    *(uint8_t*)0x7fff001fed2e = 0x4d;
    *(uint8_t*)0x7fff001fed2d = 0x79;
    *(uint8_t*)0x7fff001fed2c = 0x5;
    *(uint8_t*)0x7fff001fed2b = 0x2b;
    *(uint8_t*)0x7fff001fed2a = 0xfc;
    *(uint8_t*)0x7fff001fed29 = 0xf9;
    *(uint64_t*)0x7fff001fed28 = v4340;

    // 0x18128115b: mov eax, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x18128115d: and eax, edx
    *(bytes<0>*)<sym> = t524;

    // 0x18128115f: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = t525;
    *(uint8_t*)0x7fff001fede6 = t526;
    *(uint8_t*)0x7fff001fede5 = t527;
    *(uint8_t*)0x7fff001fede4 = t528;
    *(uint32_t*)0x7fff001fede4 = v4366;

    // 0x181281162: lea eax, [rcx + 0x1c]
    *(bytes<0>*)<sym> = t529;

    // 0x181281165: and eax, edx
    *(bytes<0>*)<sym> = t530;

    // 0x18128116d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t531;
    *(uint8_t*)0x7fff001fedbe = t532;
    *(uint8_t*)0x7fff001fedbd = t533;
    *(uint8_t*)0x7fff001fedbc = t534;
    *(uint8_t*)0x7fff001fedbb = t535;
    *(uint8_t*)0x7fff001fedba = t536;
    *(uint8_t*)0x7fff001fedb9 = t537;
    *(uint64_t*)0x7fff001fedb8 = v4286;

    // 0x181281175: mov ecx, r9d
    *(bytes<0>*)<sym> = t538;

    // 0x181281178: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t539;
    *(uint8_t*)0x7fff001fee26 = t540;
    *(uint8_t*)0x7fff001fee25 = t541;
    *(uint8_t*)0x7fff001fee24 = t542;
    *(uint8_t*)0x7fff001fee23 = t543;
    *(uint8_t*)0x7fff001fee22 = t544;
    *(uint8_t*)0x7fff001fee21 = t545;
    *(uint64_t*)0x7fff001fee20 = v4407;

    // 0x18128117c: and ecx, edx
    *(bytes<0>*)<sym> = t546;

    // 0x18128117e: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t547;
    *(uint8_t*)0x7fff001fede2 = t548;
    *(uint8_t*)0x7fff001fede1 = t549;
    *(uint8_t*)0x7fff001fede0 = t550;
    *(uint32_t*)0x7fff001fede0 = v4428;

    // 0x181281183: cmp eax, 0x1c
    *(bytes<0>*)<sym> = t551;

    // 0x181281189: lea edx, [rcx + r9]
    *(bytes<0>*)<sym> = t552;

    // 0x18128119b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t553;
    *(uint8_t*)0x7fff001fedae = t554;
    *(uint8_t*)0x7fff001fedad = t555;
    *(uint8_t*)0x7fff001fedac = t556;
    *(uint8_t*)0x7fff001fedab = t557;
    *(uint8_t*)0x7fff001fedaa = t558;
    *(uint8_t*)0x7fff001feda9 = t559;
    *(uint64_t*)0x7fff001feda8 = v4479;

    // 0x1812811a2: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t560;

    // 0x1812811b0: movzx eax, cl
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x1812811d1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x42aba508a5289fb9;

    // 0x1812811d4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1812811e0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4571;

    // 0x1812811ef: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t563;
    *(uint8_t*)0x7fff001fee06 = t564;
    *(uint8_t*)0x7fff001fee05 = t565;
    *(uint8_t*)0x7fff001fee04 = t566;
    *(uint8_t*)0x7fff001fee03 = t567;
    *(uint8_t*)0x7fff001fee02 = t568;
    *(uint8_t*)0x7fff001fee01 = t569;
    *(uint64_t*)0x7fff001fee00 = v4594;

    // 0x181281244: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0xffcd;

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
    *(uint64_t*)0x7fff001fedb0 = v4799;

    // 0x181281280: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18128128c: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18128129d: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812812ac: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812812dc: add eax, 0x20
    *(bytes<0>*)<sym> = t570;

    // 0x1812812e4: and eax, esi
    *(bytes<0>*)<sym> = t571;

    // 0x1812812e6: cmp eax, dword ptr [rbp - 0x4c]
    *(bytes<0>*)<sym> = t572;

    // 0x1812812ed: adc edx, 0
    *(bytes<0>*)<sym> = t573;

    // 0x1812812f2: and ecx, esi
    *(bytes<0>*)<sym> = t574;

    // 0x1812812fb: cmp ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t575;

    // 0x181281314: movzx eax, al
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x18128131e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t578;
    *(uint8_t*)0x7fff001fee26 = t579;
    *(uint8_t*)0x7fff001fee25 = t580;
    *(uint8_t*)0x7fff001fee24 = t581;
    *(uint8_t*)0x7fff001fee23 = t582;
    *(uint8_t*)0x7fff001fee22 = t583;
    *(uint8_t*)0x7fff001fee21 = t584;
    *(uint64_t*)0x7fff001fee20 = v5115;

    // 0x181281339: and ecx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x18128133b: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t586;

    // 0x181281342: sub r8d, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x181281345: sub r8d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x18128134d: and r14d, r12d
    *(bytes<0>*)<sym> = t589;

    // 0x181281350: and r8d, r12d
    *(bytes<0>*)<sym> = t590;

    // 0x181281353: mov r9d, edx
    *(bytes<0>*)<sym> = t591;

    // 0x181281356: shr r9d, 0xb
    *(bytes<0>*)<sym> = t592;

    // 0x18128136a: shr esi, 0xa
    *(bytes<0>*)<sym> = t593;

    // 0x181281370: cmp di, r14w
    *(bytes<0>*)<sym> = t594;

    // 0x18128137a: cmp r8w, r14w
    *(bytes<0>*)<sym> = t595;

    // 0x181281382: add ebx, r10d
    *(bytes<0>*)<sym> = t596;

    // 0x181281388: and r15d, r12d
    *(bytes<0>*)<sym> = t597;

    // 0x18128138b: sub ebx, esi
    *(bytes<0>*)<sym> = t598;

    // 0x18128138d: sub ebx, edi
    *(bytes<0>*)<sym> = t599;

    // 0x18128138f: and r12d, ebx
    *(bytes<0>*)<sym> = t600;

    // 0x181281392: shl ebx, 0xb
    *(bytes<0>*)<sym> = t601;

    // 0x181281395: or ebx, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x18128139b: mov r8d, edx
    *(bytes<0>*)<sym> = t591;

    // 0x18128139e: shr r8d, 0x16
    *(bytes<0>*)<sym> = t603;

    // 0x1812813a2: shr ecx, 0x15
    *(bytes<0>*)<sym> = t604;

    // 0x1812813a8: cmp r11w, r15w
    *(bytes<0>*)<sym> = t605;

    // 0x1812813b0: add r9d, r10d
    *(bytes<0>*)<sym> = t596;

    // 0x1812813b6: test r9d, 0x7ff
    *(bytes<0>*)<sym> = t606;

    // 0x1812813c1: and r11d, r10d
    *(bytes<0>*)<sym> = t607;

    // 0x1812813c4: or r11d, r14d
    *(bytes<0>*)<sym> = t608;

    // 0x1812813ca: cmp r12w, r15w
    *(bytes<0>*)<sym> = t609;

    // 0x1812813d2: add esi, edi
    *(bytes<0>*)<sym> = t610;

    // 0x1812813d4: neg esi
    *(bytes<0>*)<sym> = t611;

    // 0x1812813d9: test esi, 0x7ff
    *(bytes<0>*)<sym> = t612;

    // 0x1812813e3: and r10d, edi
    *(bytes<0>*)<sym> = t613;

    // 0x1812813e6: or r10d, r9d
    *(bytes<0>*)<sym> = t614;

    // 0x1812813e9: add r10d, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x1812813ef: add r8d, r11d
    *(bytes<0>*)<sym> = t616;

    // 0x1812813f2: sub r8d, r10d
    *(bytes<0>*)<sym> = t617;

    // 0x1812813fa: and ebx, eax
    *(bytes<0>*)<sym> = t618;

    // 0x1812813fc: shl r8d, 0x16
    *(bytes<0>*)<sym> = t619;

    // 0x181281400: or ebx, r8d
    *(bytes<0>*)<sym> = t620;

    // 0x181281532: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x40;
    *(uint8_t*)0x7fff001fee1e = 0x49;
    *(uint8_t*)0x7fff001fee1d = 0xb9;
    *(uint8_t*)0x7fff001fee1c = 0xe4;
    *(uint8_t*)0x7fff001fee1b = 0x94;
    *(uint8_t*)0x7fff001fee1a = 0x93;
    *(uint8_t*)0x7fff001fee19 = 0x69;
    *(uint64_t*)0x7fff001fee18 = v5890;

    // 0x181281576: mov dword ptr [r13 + rcx], ebx
    *(uint8_t*)0x7fff001fedeb = t621;
    *(uint8_t*)0x7fff001fedea = t622;
    *(uint8_t*)0x7fff001fede9 = t623;
    *(uint32_t*)0x7fff001fede8 = v5555;

    // 0x181281591: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x613bce0c803a57d6;

    // 0x1812815a2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = v5977;
    *(uint8_t*)0x7fff001fee22 = v5978;
    *(uint8_t*)0x7fff001fee21 = v5979;
    *(uint64_t*)0x7fff001fee20 = v6020;

    // 0x1812815df: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = v5977;
    *(uint8_t*)0x7fff001fedea = v5978;
    *(uint8_t*)0x7fff001fede9 = v5979;
    *(uint64_t*)0x7fff001fede8 = v6020;

    // 0x1812815ff: and edx, eax
    *(bytes<0>*)<sym> = t624;

    // 0x181281725: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t625;
    *(uint8_t*)0x7fff001fedfe = t626;
    *(uint8_t*)0x7fff001fedfd = t627;
    *(uint8_t*)0x7fff001fedfc = t628;
    *(uint8_t*)0x7fff001fedfb = t629;
    *(uint8_t*)0x7fff001fedfa = t630;
    *(uint8_t*)0x7fff001fedf9 = t631;
    *(uint64_t*)0x7fff001fedf8 = v6452;

    // 0x1812817cf: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = t625;
    *(uint8_t*)0x7fff001fee46 = t626;
    *(uint8_t*)0x7fff001fee45 = t627;
    *(uint8_t*)0x7fff001fee44 = t628;
    *(uint8_t*)0x7fff001fee43 = t629;
    *(uint8_t*)0x7fff001fee42 = t630;
    *(uint8_t*)0x7fff001fee41 = t631;
    *(uint64_t*)0x7fff001fee40 = v6452;

    // 0x1812817d2: mov qword ptr [rdx + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t632;
    *(uint8_t*)0x7fff001feebe = t633;
    *(uint8_t*)0x7fff001feebd = t634;
    *(uint8_t*)0x7fff001feebc = t635;
    *(uint8_t*)0x7fff001feebb = t636;
    *(uint8_t*)0x7fff001feeba = t637;
    *(uint8_t*)0x7fff001feeb9 = t638;
    *(uint64_t*)0x7fff001feeb8 = v6662;

    // 0x181281848: mov qword ptr [rdx + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t639;
    *(uint8_t*)0x7fff001feec6 = t640;
    *(uint8_t*)0x7fff001feec5 = t641;
    *(uint8_t*)0x7fff001feec4 = t642;
    *(uint8_t*)0x7fff001feec3 = t643;
    *(uint8_t*)0x7fff001feec2 = t644;
    *(uint8_t*)0x7fff001feec1 = t645;
    *(uint64_t*)0x7fff001feec0 = v6835;

    // 0x181281856: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6854;

    // 0x181281872: movzx r9d, bl
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x1812818b0: mov qword ptr [rax + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t648;
    *(uint8_t*)0x7fff001feee6 = t649;
    *(uint8_t*)0x7fff001feee5 = t650;
    *(uint8_t*)0x7fff001feee4 = t651;
    *(uint8_t*)0x7fff001feee3 = t652;
    *(uint8_t*)0x7fff001feee2 = t653;
    *(uint8_t*)0x7fff001feee1 = t654;
    *(uint64_t*)0x7fff001feee0 = v6951;

    // 0x1812818b7: mov qword ptr [rax + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t655;
    *(uint8_t*)0x7fff001fef0e = t656;
    *(uint8_t*)0x7fff001fef0d = t657;
    *(uint8_t*)0x7fff001fef0c = t658;
    *(uint8_t*)0x7fff001fef0b = t659;
    *(uint8_t*)0x7fff001fef0a = t660;
    *(uint8_t*)0x7fff001fef09 = t661;
    *(uint64_t*)0x7fff001fef08 = v6933;

    // 0x1812818d0: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t662;
    *(uint8_t*)0x7fff001fefb6 = t663;
    *(uint8_t*)0x7fff001fefb5 = t664;
    *(uint8_t*)0x7fff001fefb4 = t665;
    *(uint8_t*)0x7fff001fefb3 = t666;
    *(uint8_t*)0x7fff001fefb2 = t667;
    *(uint8_t*)0x7fff001fefb1 = t668;
    *(uint64_t*)0x7fff001fefb0 = v6999;

    // 0x1812818df: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v7018;

    // 0x1812818f9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7041;

    // 0x1803e0b18: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x1803e0b1d;

    // 0x1803e0b25: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x1803e0b2a;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t669;
    *(uint8_t*)0x7fff001feff6 = t670;
    *(uint8_t*)0x7fff001feff5 = t671;
    *(uint8_t*)0x7fff001feff4 = t672;
    *(uint8_t*)0x7fff001feff3 = t673;
    *(uint8_t*)0x7fff001feff2 = t674;
    *(uint8_t*)0x7fff001feff1 = t675;
    *(uint64_t*)0x7fff001feff0 = v7240;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t676;
    *(uint8_t*)0x7fff001fefee = t677;
    *(uint8_t*)0x7fff001fefed = t678;
    *(uint8_t*)0x7fff001fefec = t679;
    *(uint8_t*)0x7fff001fefeb = t680;
    *(uint8_t*)0x7fff001fefea = t681;
    *(uint8_t*)0x7fff001fefe9 = t682;
    *(uint64_t*)0x7fff001fefe8 = v7244;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t683;
    *(uint8_t*)0x7fff001fefe6 = t684;
    *(uint8_t*)0x7fff001fefe5 = t685;
    *(uint8_t*)0x7fff001fefe4 = t686;
    *(uint8_t*)0x7fff001fefe3 = t687;
    *(uint8_t*)0x7fff001fefe2 = t688;
    *(uint8_t*)0x7fff001fefe1 = t689;
    *(uint64_t*)0x7fff001fefe0 = v7260;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t690;
    *(uint8_t*)0x7fff001fefde = t691;
    *(uint8_t*)0x7fff001fefdd = t692;
    *(uint8_t*)0x7fff001fefdc = t693;
    *(uint8_t*)0x7fff001fefdb = t694;
    *(uint8_t*)0x7fff001fefda = t695;
    *(uint8_t*)0x7fff001fefd9 = t696;
    *(uint64_t*)0x7fff001fefd8 = v7218;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t697;
    *(uint8_t*)0x7fff001fefd6 = t698;
    *(uint8_t*)0x7fff001fefd5 = t699;
    *(uint8_t*)0x7fff001fefd4 = t700;
    *(uint8_t*)0x7fff001fefd3 = t701;
    *(uint8_t*)0x7fff001fefd2 = t702;
    *(uint8_t*)0x7fff001fefd1 = t703;
    *(uint64_t*)0x7fff001fefd0 = v7252;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x8d302f593a2b24d1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x8d302f593a2b24d3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x8d302f593a2b24d5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x8d302f593a2b24d7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x8d302f593a2b24d9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x8d302f593a2b24db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x8d302f593a2b24dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x8d302f593a2b24df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x8d302f593a2b24e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x8d302f593a2b24e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x8d302f593a2b24e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x8d302f593a2b24e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x8d302f593a2b24e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x8d302f593a2b24eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x8d302f593a2b24ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x8d302f593a2b24ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x8d302f593a2b24f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x8d302f593a2b24f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x8d302f593a2b24f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x8d302f593a2b24f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x8d302f593a2b24f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x8d302f593a2b24fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x8d302f593a2b24fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x8d302f593a2b24ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x8d302f593a2b2501: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x8d302f593a2b2503: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x8d302f593a2b2505: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x8d302f593a2b2507: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x8d302f593a2b2509: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x8d302f593a2b250b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x8d302f593a2b250d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x8d302f593a2b250f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x8d302f593a2b2511: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x8d302f593a2b2513: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x8d302f593a2b2515: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x8d302f593a2b2517: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x8d302f593a2b2519: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x8d302f593a2b251b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x8d302f593a2b251d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x8d302f593a2b251f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x8d302f593a2b2521: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x8d302f593a2b2523: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x8d302f593a2b2525: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;
```
