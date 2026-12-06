# Devirtualized pseudocode — chain driver_14047c8b1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047c8b1` |
| seed | `0x134b0ef2ff92c069` |
| insns_emulated | `3379` |
| expected_insns | `689` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x78feb993730de81e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 692 |
| raw mem_writes | 6180 |
| stmts after lifting | 1754 |
| constant-only writes before fold | 948 |
| constant-only writes after fold  | 948 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 412 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0x782f6d30a3dab66c
   rcx = 0x5e908e417821c874
   rdx = 0x78feb993730dd3cc
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x78feb993730de820
```

## CSE common sub-expressions

```
    t1 = (v3073 ^ v3071)
    t2 = (v3075 * v3071)
    t3 = (v3086 >> 0x3c)
    t4 = (v3095 >> 0x20)
    t5 = (v3097 >> (zext<64>(extract<7:0>(v3088)) & 0x3f))
    t6 = (v3113 ^ v3111)
    t7 = (v3115 * v3111)
    t8 = (v3126 >> 0x3c)
    t9 = (v3135 >> 0x20)
   t10 = (v3137 >> (zext<64>(extract<7:0>(v3128)) & 0x3f))
   t11 = (v3104 ^ v3082)
   t12 = (v3151 * v3071)
   t13 = (v3144 ^ v3122)
   t14 = (v3162 * v3111)
   t15 = (v3169 ^ v3158)
   t16 = (v3180 + v3173)
   t17 = (v3192 ^ v3190)
   t18 = (v3194 * v3190)
   t19 = (v3205 >> 0x3c)
   t20 = (v3214 >> 0x20)
   t21 = (v3216 >> (zext<64>(extract<7:0>(v3207)) & 0x3f))
   t22 = (v3223 ^ v3201)
   t23 = (v3230 * v3190)
   t24 = (v3237 ^ v3158)
   t25 = (v3248 ^ v3241)
   t26 = (v3259 ^ v3257)
   t27 = (v3261 * v3257)
   t28 = (v3272 >> 0x3c)
   t29 = (v3281 >> 0x20)
   t30 = (v3283 >> (zext<64>(extract<7:0>(v3274)) & 0x3f))
   t31 = (v3290 ^ v3268)
   t32 = (v3297 * v3257)
   t33 = (v3304 ^ v3158)
   t34 = (v3315 ^ v3308)
   t35 = (v3334 + v3326)
   t36 = (v3415 + v3396)
   t37 = (v3317 | v3250)
   t38 = concat(0x0, ((v3448 == 1) ? 0x1 : 0x0))
   t39 = (v3454 ^ v3452)
   t40 = (v3456 * v3452)
   t41 = (v3467 >> 0x3c)
   t42 = (v3476 >> 0x20)
   t43 = (v3478 >> (zext<64>(extract<7:0>(v3469)) & 0x3f))
   t44 = (v3485 ^ v3463)
   t45 = (v3492 * v3452)
   t46 = (v3499 ^ v3158)
   t47 = concat(0x0, ((v3525 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3529)
   t49 = (v3530 * v3182)
   t50 = (v3543 ^ v3541)
   t51 = (v3545 * v3541)
   t52 = (v3556 >> 0x3c)
   t53 = (v3565 >> 0x20)
   t54 = (v3567 >> (zext<64>(extract<7:0>(v3558)) & 0x3f))
   t55 = (v3574 ^ v3552)
   t56 = (v3590 ^ v3588)
   t57 = (v3592 * v3588)
   t58 = (v3603 >> 0x3c)
   t59 = (v3612 >> 0x20)
   t60 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t61 = (v3581 * v3541)
   t62 = (v3621 ^ v3599)
   t63 = (v3632 * v3588)
   t64 = (v3628 ^ v3639)
   t65 = (v3652 ^ v3650)
   t66 = (v3654 * v3650)
   t67 = (v3665 >> 0x3c)
   t68 = (v3674 >> 0x20)
   t69 = (v3676 >> (zext<64>(extract<7:0>(v3667)) & 0x3f))
   t70 = (v3690 ^ v3643)
   t71 = (v3683 ^ v3661)
   t72 = (v3699 * v3650)
   t73 = (v3706 ^ v3639)
   t74 = (v3717 ^ v3710)
   t75 = (v3719 | v3692)
   t76 = (v3735 ^ v3733)
   t77 = (v3737 * v3733)
   t78 = (v3748 >> 0x3c)
   t79 = (v3757 >> 0x20)
   t80 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t81 = (v3766 ^ v3744)
   t82 = (v3773 * v3733)
   t83 = (v3780 ^ v3639)
   t84 = (v3791 ^ v3784)
   t85 = (v3824 - v3537)
   t86 = (v3826 + v3834)
   t87 = (v3793 | v3726)
   t88 = concat(0x0, ((v3860 == 1) ? 0x1 : 0x0))
   t89 = (v2807 ^ v3864)
   t90 = (v3866 * v3864)
   t91 = (v3877 >> 0x3c)
   t92 = (v3886 >> 0x20)
   t93 = (v3888 >> (zext<64>(extract<7:0>(v3879)) & 0x3f))
   t94 = zext<?>(v4021)
   t95 = (v3895 ^ v3873)
   t96 = (v4040 * v3864)
   t97 = (v4047 ^ v3639)
   t98 = (v3844 + v3537)
   t99 = (v4077 - v4069)
  t100 = (v4087 + v4079)
  t101 = (v4089 * v4022)
  t102 = concat(extract<63:8>(v3537), 0x1)
  t103 = (v4097 + v4069)
  t104 = (v4342 - v4127)
  t105 = (v4569 - v4127)
  t106 = (v4576 - v4365)
  t107 = (v4592 + v4584)
  t108 = (v4806 + v4127)
  t109 = (v4816 - v4808)
  t110 = (v4998 - v4127)
  t111 = (v5005 - v4365)
  t112 = (v5021 - v4839)
  t113 = (v5037 + v5029)
  t114 = (v4808 + v3913)
  t115 = (v5047 + v4839)
  t116 = (v5055 + v5069)
  t117 = (v5109 - v5102)
  t118 = (v5141 | v5152)
  t119 = (v5111 * v5159)
  t120 = (v5121 - v5166)
  t121 = (v5129 + v5166)
  t122 = (v5186 + v5178)
  t123 = (v5188 + v5222)
  t124 = (v5256 - v5249)
  t125 = (v5266 + v5258)
  t126 = (v5276 | v5226)
  t127 = (v5278 * v5268)
  t128 = (v5291 + v5285)
  t129 = zext<?>(v5307)
  t130 = (v5310 * v5308)
  t131 = (v5320 * v5316)
  t132 = (v5312 + v5322)
  t133 = (v5334 * v5318)
  t134 = (v5340 * v5318)
  t135 = (v5346 * v5318)
  t136 = (v5336 + v5359)
  t137 = (v5342 - v5359)
  t138 = (v5353 - v5359)
  t139 = (v5371 * v5150)
  t140 = (v5363 + v5387)
  t141 = (v5379 - v5387)
  t142 = (v5432 + v5391)
  t143 = (v5416 | v5152)
  t144 = (v5515 - v5517)
  t145 = concat(extract<63:8>(v5436), 0x1)
  t146 = concat(extract<63:8>(v5436), 0x0)
  t147 = (v5631 + v5517)
  t148 = -(v5656)
  t149 = (v5666 + v5656)
  t150 = (v5691 * v5693)
  t151 = (v5707 * v5703)
  t152 = (v5709 + v5695)
  t153 = (v5721 * v5703)
  t154 = (v5727 * v5693)
  t155 = (v5723 + v5729)
  t156 = (v5733 * v5492)
  t157 = (v5741 + v5713)
  t158 = (v5159 * v3417)
  t159 = (v5779 ^ v5693)
  t160 = (v5787 + v3396)
  t161 = (v5794 - v5764)
  t162 = (v5764 + v3376)
  t163 = (v5822 + v5814)
  t164 = (v5824 + v5810)
  t165 = (v5855 + v4051)
  t166 = (v5863 * v5871)
  t167 = (v5877 + v5873)
  t168 = (v5943 * v5871)
  t169 = (v5937 - v5951)
  t170 = (v5972 + v5964)
  t171 = (v5964 - v5982)
  t172 = (v5994 + v5986)
  t173 = (v5986 - v6004)
  t174 = (v6020 + v5951)
  t175 = (v6028 + v5982)
  t176 = (v6036 + v6004)
  t177 = (v6060 + v6052)
  t178 = (v6062 + v5079)
  t179 = (v6220 * v6218)
  t180 = (v6226 >> 0x20)
  t181 = (v6235 >> 0x3c)
  t182 = (v6228 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
  t183 = (v6244 ^ v6222)
  t184 = (v6251 * v6218)
  t185 = (v6258 ^ v6162)
  t186 = concat(extract<63:8>(v6156), vip_ctx_208)
  t187 = (v6273 * v6262)
  t188 = (v6279 ^ v6162)
  t189 = (v6281 ^ v6275)
  t190 = (v6295 * v6262)
  t191 = (v6301 - v6297)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2050)
  t200 = extract<55:48>(v2050)
  t201 = extract<47:40>(v2050)
  t202 = extract<39:32>(v2050)
  t203 = extract<31:24>(v2050)
  t204 = extract<23:16>(v2050)
  t205 = extract<15:8>(v2050)
  t206 = extract<63:56>(v2054)
  t207 = extract<55:48>(v2054)
  t208 = extract<47:40>(v2054)
  t209 = extract<39:32>(v2054)
  t210 = extract<31:24>(v2054)
  t211 = extract<23:16>(v2054)
  t212 = extract<15:8>(v2054)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2051)
  t228 = extract<55:48>(v2051)
  t229 = extract<47:40>(v2051)
  t230 = extract<39:32>(v2051)
  t231 = extract<31:24>(v2051)
  t232 = extract<23:16>(v2051)
  t233 = extract<15:8>(v2051)
  t234 = extract<63:56>(v2053)
  t235 = extract<55:48>(v2053)
  t236 = extract<47:40>(v2053)
  t237 = extract<39:32>(v2053)
  t238 = extract<31:24>(v2053)
  t239 = extract<23:16>(v2053)
  t240 = extract<15:8>(v2053)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v2403)
  t256 = extract<55:48>(v2403)
  t257 = extract<47:40>(v2403)
  t258 = extract<39:32>(v2403)
  t259 = extract<31:24>(v2403)
  t260 = extract<23:16>(v2403)
  t261 = extract<15:8>(v2403)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v3336)
  t277 = extract<55:48>(v3336)
  t278 = extract<47:40>(v3336)
  t279 = extract<39:32>(v3336)
  t280 = extract<31:24>(v3336)
  t281 = extract<23:16>(v3336)
  t282 = extract<15:8>(v3336)
  t283 = extract<63:56>(v3417)
  t284 = extract<55:48>(v3417)
  t285 = extract<47:40>(v3417)
  t286 = extract<39:32>(v3417)
  t287 = extract<31:24>(v3417)
  t288 = extract<23:16>(v3417)
  t289 = extract<15:8>(v3417)
  t290 = (v3503 - v3510)
  t291 = (extract<31:0>(v3527) & extract<31:0>(v3450))
  t292 = extract<63:56>(v3926)
  t293 = extract<55:48>(v3926)
  t294 = extract<47:40>(v3926)
  t295 = extract<39:32>(v3926)
  t296 = extract<31:24>(v3926)
  t297 = extract<23:16>(v3926)
  t298 = extract<15:8>(v3926)
  t299 = extract<63:56>(v3939)
  t300 = extract<55:48>(v3939)
  t301 = extract<47:40>(v3939)
  t302 = extract<39:32>(v3939)
  t303 = extract<31:24>(v3939)
  t304 = extract<23:16>(v3939)
  t305 = extract<15:8>(v3939)
  t306 = extract<63:56>(v3965)
  t307 = extract<55:48>(v3965)
  t308 = extract<47:40>(v3965)
  t309 = extract<39:32>(v3965)
  t310 = extract<31:24>(v3965)
  t311 = extract<23:16>(v3965)
  t312 = extract<15:8>(v3965)
  t313 = extract<63:56>(v3978)
  t314 = extract<55:48>(v3978)
  t315 = extract<47:40>(v3978)
  t316 = extract<39:32>(v3978)
  t317 = extract<31:24>(v3978)
  t318 = extract<23:16>(v3978)
  t319 = extract<15:8>(v3978)
  t320 = extract<63:56>(v3991)
  t321 = extract<55:48>(v3991)
  t322 = extract<47:40>(v3991)
  t323 = extract<39:32>(v3991)
  t324 = extract<31:24>(v3991)
  t325 = extract<23:16>(v3991)
  t326 = extract<15:8>(v3991)
  t327 = (extract<31:0>(v4019) & 0x1)
  t328 = extract<63:56>(v4022)
  t329 = extract<55:48>(v4022)
  t330 = extract<47:40>(v4022)
  t331 = extract<39:32>(v4022)
  t332 = extract<31:24>(v4021)
  t333 = extract<23:16>(v4021)
  t334 = extract<15:8>(v4021)
  t335 = extract<63:56>(v4051)
  t336 = extract<55:48>(v4051)
  t337 = extract<47:40>(v4051)
  t338 = extract<39:32>(v4051)
  t339 = extract<31:24>(v4051)
  t340 = extract<23:16>(v4051)
  t341 = extract<15:8>(v4051)
  t342 = extract<63:56>(v5079)
  t343 = extract<55:48>(v5079)
  t344 = extract<47:40>(v5079)
  t345 = extract<39:32>(v5079)
  t346 = extract<31:24>(v5079)
  t347 = extract<23:16>(v5079)
  t348 = extract<15:8>(v5079)
  t349 = extract<31:0>(v3978)
  t350 = extract<63:56>(v5547)
  t351 = extract<55:48>(v5547)
  t352 = extract<47:40>(v5547)
  t353 = extract<39:32>(v5547)
  t354 = extract<31:24>(v5547)
  t355 = extract<23:16>(v5547)
  t356 = extract<15:8>(v5547)
  t357 = extract<63:56>(v5239)
  t358 = extract<55:48>(v5239)
  t359 = extract<47:40>(v5239)
  t360 = extract<39:32>(v5239)
  t361 = extract<31:24>(v5239)
  t362 = extract<23:16>(v5239)
  t363 = extract<15:8>(v5239)
  t364 = extract<63:56>(v5299)
  t365 = extract<55:48>(v5299)
  t366 = extract<47:40>(v5299)
  t367 = extract<39:32>(v5299)
  t368 = extract<31:24>(v5299)
  t369 = extract<23:16>(v5299)
  t370 = extract<15:8>(v5299)
  t371 = extract<63:56>(v5436)
  t372 = extract<55:48>(v5436)
  t373 = extract<47:40>(v5436)
  t374 = extract<39:32>(v5436)
  t375 = extract<31:24>(v5436)
  t376 = extract<23:16>(v5436)
  t377 = extract<15:8>(v5436)
  t378 = extract<63:56>(v5635)
  t379 = extract<55:48>(v5635)
  t380 = extract<47:40>(v5635)
  t381 = extract<39:32>(v5635)
  t382 = extract<31:24>(v5635)
  t383 = extract<23:16>(v5635)
  t384 = extract<15:8>(v5635)
  t385 = extract<63:56>(v5672)
  t386 = extract<55:48>(v5672)
  t387 = extract<47:40>(v5672)
  t388 = extract<39:32>(v5672)
  t389 = extract<31:24>(v5672)
  t390 = extract<23:16>(v5672)
  t391 = extract<15:8>(v5672)
  t392 = extract<63:56>(v5745)
  t393 = extract<55:48>(v5745)
  t394 = extract<47:40>(v5745)
  t395 = extract<39:32>(v5745)
  t396 = extract<31:24>(v5745)
  t397 = extract<23:16>(v5745)
  t398 = extract<15:8>(v5745)
  t399 = extract<63:56>(v5832)
  t400 = extract<55:48>(v5832)
  t401 = extract<47:40>(v5832)
  t402 = extract<39:32>(v5832)
  t403 = extract<31:24>(v5832)
  t404 = extract<23:16>(v5832)
  t405 = extract<15:8>(v5832)
  t406 = extract<63:56>(v5879)
  t407 = extract<55:48>(v5879)
  t408 = extract<47:40>(v5879)
  t409 = extract<39:32>(v5879)
  t410 = extract<31:24>(v5879)
  t411 = extract<23:16>(v5879)
  t412 = extract<15:8>(v5879)
  t413 = extract<63:56>(v6126)
  t414 = extract<55:48>(v6126)
  t415 = extract<47:40>(v6126)
  t416 = extract<39:32>(v6126)
  t417 = extract<31:24>(v6126)
  t418 = extract<23:16>(v6126)
  t419 = extract<15:8>(v6126)
  t420 = extract<63:56>(v6156)
  t421 = extract<55:48>(v6156)
  t422 = extract<47:40>(v6156)
  t423 = extract<39:32>(v6156)
  t424 = extract<31:24>(v6156)
  t425 = extract<23:16>(v6156)
  t426 = extract<15:8>(v6156)
  t427 = extract<7:0>(v6297)
  t428 = (0x2 * extract<7:0>(v6297))
  t429 = (0x3 * extract<7:0>(v6297))
  t430 = (0x4 * extract<7:0>(v6297))
  t431 = (0x5 * extract<7:0>(v6297))
  t432 = (0x6 * extract<7:0>(v6297))
  t433 = (0x7 * extract<7:0>(v6297))
  t434 = (0x8 * extract<7:0>(v6297))
  t435 = (0x9 * extract<7:0>(v6297))
  t436 = (0xa * extract<7:0>(v6297))
  t437 = (0xb * extract<7:0>(v6297))
  t438 = (0xc * extract<7:0>(v6297))
  t439 = (0xd * extract<7:0>(v6297))
  t440 = (0xe * extract<7:0>(v6297))
  t441 = (0xf * extract<7:0>(v6297))
  t442 = (0x10 * extract<7:0>(v6297))
  t443 = (0x11 * extract<7:0>(v6297))
  t444 = (0x12 * extract<7:0>(v6297))
  t445 = (0x13 * extract<7:0>(v6297))
  t446 = (0x14 * extract<7:0>(v6297))
  t447 = (0x15 * extract<7:0>(v6297))
  t448 = (0x16 * extract<7:0>(v6297))
  t449 = (0x17 * extract<7:0>(v6297))
  t450 = (0x18 * extract<7:0>(v6297))
  t451 = (0x19 * extract<7:0>(v6297))
  t452 = (0x1a * extract<7:0>(v6297))
  t453 = (0x1b * extract<7:0>(v6297))
  t454 = (0x1c * extract<7:0>(v6297))
  t455 = (0x1d * extract<7:0>(v6297))
  t456 = (0x1e * extract<7:0>(v6297))
  t457 = (0x1f * extract<7:0>(v6297))
  t458 = (0x20 * extract<7:0>(v6297))
  t459 = (0x21 * extract<7:0>(v6297))
  t460 = (0x22 * extract<7:0>(v6297))
  t461 = (0x23 * extract<7:0>(v6297))
  t462 = (0x24 * extract<7:0>(v6297))
  t463 = (0x25 * extract<7:0>(v6297))
  t464 = (0x26 * extract<7:0>(v6297))
  t465 = (0x27 * extract<7:0>(v6297))
  t466 = (0x28 * extract<7:0>(v6297))
  t467 = (0x29 * extract<7:0>(v6297))
  t468 = (0x2a * extract<7:0>(v6297))
  t469 = (0x2b * extract<7:0>(v6297))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400bf999: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414ee819: mov rbp, rsp
    rbp = v2783;

    // 0x1414ee823: mov rax, r12
    rax = v2673;

    // 0x1414ee826: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1414ee82e: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1414ee836: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1414ee845: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1414ee88a: imul rsi, rdx
    rsi = v2885;

    // 0x1414ee8a1: mov r11, rdi
    r11 = v2914;

    // 0x1414ee8c4: imul rdi, r11
    rdi = v2945;

    // 0x1414ee8cf: mov r15, r10
    r15 = v2809;

    // 0x1414ee906: imul rdi, r11
    rdi = v3033;

    // 0x1414ee927: mov r10, r8
    r10 = v2807;

    // 0x1414ee92a: xor r10, r9
    r10 = t1;

    // 0x1414ee92d: imul r10, r9
    r10 = t2;

    // 0x1414ee931: mov rcx, r10
    rcx = v3082;

    // 0x1414ee934: shr rcx, 0x3c
    rcx = t3;

    // 0x1414ee938: mov rdi, r10
    rdi = v3082;

    // 0x1414ee93b: shr rdi, 0x20
    rdi = t4;

    // 0x1414ee93f: shr rdi, cl
    rdi = t5;

    // 0x1414ee94c: mov rbx, r8
    rbx = v2807;

    // 0x1414ee94f: xor rbx, r11
    rbx = t6;

    // 0x1414ee952: imul rbx, r11
    rbx = t7;

    // 0x1414ee956: mov rcx, rbx
    rcx = v3122;

    // 0x1414ee959: shr rcx, 0x3c
    rcx = t8;

    // 0x1414ee95d: mov r14, rbx
    r14 = v3122;

    // 0x1414ee960: shr r14, 0x20
    r14 = t9;

    // 0x1414ee964: shr r14, cl
    r14 = t10;

    // 0x1414ee967: xor rdi, r10
    rdi = t11;

    // 0x1414ee96a: imul rdi, r9
    rdi = t12;

    // 0x1414ee96e: xor r14, rbx
    r14 = t13;

    // 0x1414ee971: imul r14, r11
    r14 = t14;

    // 0x1414ee975: xor r14, rdi
    r14 = t15;

    // 0x1414ee982: add r9, r14
    r9 = t16;

    // 0x1414ee98f: mov r11, r8
    r11 = v2807;

    // 0x1414ee992: xor r11, r10
    r11 = t17;

    // 0x1414ee995: imul r11, r10
    r11 = t18;

    // 0x1414ee999: mov rcx, r11
    rcx = v3201;

    // 0x1414ee99c: shr rcx, 0x3c
    rcx = t19;

    // 0x1414ee9a0: mov rbx, r11
    rbx = v3201;

    // 0x1414ee9a3: shr rbx, 0x20
    rbx = t20;

    // 0x1414ee9a7: shr rbx, cl
    rbx = t21;

    // 0x1414ee9aa: xor rbx, r11
    rbx = t22;

    // 0x1414ee9ad: imul rbx, r10
    rbx = t23;

    // 0x1414ee9b1: xor rbx, rdi
    rbx = t24;

    // 0x1414ee9be: xor r10, rbx
    r10 = t25;

    // 0x1414ee9cb: mov rbx, r8
    rbx = v2807;

    // 0x1414ee9ce: xor rbx, r11
    rbx = t26;

    // 0x1414ee9d1: imul rbx, r11
    rbx = t27;

    // 0x1414ee9d5: mov rcx, rbx
    rcx = v3268;

    // 0x1414ee9d8: shr rcx, 0x3c
    rcx = t28;

    // 0x1414ee9dc: mov r14, rbx
    r14 = v3268;

    // 0x1414ee9df: shr r14, 0x20
    r14 = t29;

    // 0x1414ee9e3: shr r14, cl
    r14 = t30;

    // 0x1414ee9e6: xor r14, rbx
    r14 = t31;

    // 0x1414ee9e9: imul r14, r11
    r14 = t32;

    // 0x1414ee9ed: xor r14, rdi
    r14 = t33;

    // 0x1414ee9fa: xor rcx, r14
    rcx = t34;

    // 0x1414eea0a: mov rbx, qword ptr [rax + 8]
    rbx = v2048;

    // 0x1414eea0e: add rbx, r11
    rbx = t35;

    // 0x1414eea4b: mov r11, qword ptr [rax + 0x170]
    r11 = v2049;

    // 0x1414eea52: add r11, rbx
    r11 = t36;

    // 0x1414eea5f: or rcx, r10
    rcx = t37;

    // 0x1414eea62: sete r11b
    r11 = t38;

    // 0x1414eea70: mov r14, r8
    r14 = v2807;

    // 0x1414eea73: xor r14, r10
    r14 = t39;

    // 0x1414eea76: imul r14, r10
    r14 = t40;

    // 0x1414eea7a: mov rcx, r14
    rcx = v3463;

    // 0x1414eea7d: shr rcx, 0x3c
    rcx = t41;

    // 0x1414eea81: mov r15, r14
    r15 = v3463;

    // 0x1414eea84: shr r15, 0x20
    r15 = t42;

    // 0x1414eea88: shr r15, cl
    r15 = t43;

    // 0x1414eea8b: xor r15, r14
    r15 = t44;

    // 0x1414eea8e: imul r15, r10
    r15 = t45;

    // 0x1414eea92: xor r15, rdi
    r15 = t46;

    // 0x1414eeaa4: sete dil
    rdi = t47;

    // 0x1414eeaa8: and edi, r11d
    rdi = t48;

    // 0x1414eeaab: imul rdi, r9
    rdi = t49;

    // 0x1414eeab9: mov r9, r8
    r9 = v2807;

    // 0x1414eeabc: xor r9, r11
    r9 = t50;

    // 0x1414eeabf: imul r9, r11
    r9 = t51;

    // 0x1414eeac3: mov rcx, r9
    rcx = v3552;

    // 0x1414eeac6: shr rcx, 0x3c
    rcx = t52;

    // 0x1414eeaca: mov r10, r9
    r10 = v3552;

    // 0x1414eeacd: shr r10, 0x20
    r10 = t53;

    // 0x1414eead1: shr r10, cl
    r10 = t54;

    // 0x1414eead4: xor r10, r9
    r10 = t55;

    // 0x1414eeae1: mov r15, r8
    r15 = v2807;

    // 0x1414eeae4: xor r15, r14
    r15 = t56;

    // 0x1414eeae7: imul r15, r14
    r15 = t57;

    // 0x1414eeaeb: mov rcx, r15
    rcx = v3599;

    // 0x1414eeaee: shr rcx, 0x3c
    rcx = t58;

    // 0x1414eeaf2: mov r9, r15
    r9 = v3599;

    // 0x1414eeaf5: shr r9, 0x20
    r9 = t59;

    // 0x1414eeaf9: shr r9, cl
    r9 = t60;

    // 0x1414eeafc: imul r10, r11
    r10 = t61;

    // 0x1414eeb00: xor r9, r15
    r9 = t62;

    // 0x1414eeb03: imul r9, r14
    r9 = t63;

    // 0x1414eeb07: xor r10, r9
    r10 = t64;

    // 0x1414eeb14: mov r14, r8
    r14 = v2807;

    // 0x1414eeb17: xor r14, r11
    r14 = t65;

    // 0x1414eeb1a: imul r14, r11
    r14 = t66;

    // 0x1414eeb1e: mov rcx, r14
    rcx = v3661;

    // 0x1414eeb21: shr rcx, 0x3c
    rcx = t67;

    // 0x1414eeb25: mov r15, r14
    r15 = v3661;

    // 0x1414eeb28: shr r15, 0x20
    r15 = t68;

    // 0x1414eeb2c: shr r15, cl
    r15 = t69;

    // 0x1414eeb39: xor rcx, r10
    rcx = t70;

    // 0x1414eeb3c: xor r15, r14
    r15 = t71;

    // 0x1414eeb3f: imul r15, r11
    r15 = t72;

    // 0x1414eeb43: xor r15, r9
    r15 = t73;

    // 0x1414eeb50: xor r11, r15
    r11 = t74;

    // 0x1414eeb53: or r11, rcx
    r11 = t75;

    // 0x1414eeb60: mov r14, r8
    r14 = v2807;

    // 0x1414eeb63: xor r14, r10
    r14 = t76;

    // 0x1414eeb66: imul r14, r10
    r14 = t77;

    // 0x1414eeb6a: mov rcx, r14
    rcx = v3744;

    // 0x1414eeb6d: shr rcx, 0x3c
    rcx = t78;

    // 0x1414eeb71: mov r15, r14
    r15 = v3744;

    // 0x1414eeb74: shr r15, 0x20
    r15 = t79;

    // 0x1414eeb78: shr r15, cl
    r15 = t80;

    // 0x1414eeb7b: xor r15, r14
    r15 = t81;

    // 0x1414eeb7e: imul r15, r10
    r15 = t82;

    // 0x1414eeb82: xor r15, r9
    r15 = t83;

    // 0x1414eeb8f: xor rcx, r15
    rcx = t84;

    // 0x1414eeb92: mov r14, rax
    r14 = v2805;

    // 0x1414eeb98: mov rax, qword ptr [rbp - 0x10]
    rax = v2852;

    // 0x1414eebac: sub r10, rdi
    r10 = t85;

    // 0x1414eebb4: add r10, rbx
    r10 = t86;

    // 0x1414eebb7: imul r10, rdx
    r10 = v3836;

    // 0x1414eebbd: or rcx, r11
    rcx = t87;

    // 0x1414eebc0: sete bl
    rbx = t88;

    // 0x1414eebcd: xor r8, r11
    r8 = t89;

    // 0x1414eebd0: imul r8, r11
    r8 = t90;

    // 0x1414eebd4: mov rcx, r8
    rcx = v3873;

    // 0x1414eebd7: shr rcx, 0x3c
    rcx = t91;

    // 0x1414eebdb: mov r15, r8
    r15 = v3873;

    // 0x1414eebde: shr r15, 0x20
    r15 = t92;

    // 0x1414eebe2: shr r15, cl
    r15 = t93;

    // 0x1414eebec: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x1414eebf3: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x1414eebfe: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2054;

    // 0x1414eec09: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v2406;

    // 0x1414eec14: mov rcx, qword ptr [r14 + 0x100]
    rcx = v2055;

    // 0x1414eec22: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2057;

    // 0x1414eec2d: mov rcx, qword ptr [r14 + 0x150]
    rcx = v2403;

    // 0x1414eec3b: mov rdx, qword ptr [r14 + 0x198]
    rdx = v2729;

    // 0x1414eec50: mov rcx, rbx
    rcx = v3862;

    // 0x1414eec53: and ecx, eax
    rcx = t94;

    // 0x1414eec59: xor r15, r8
    r15 = t95;

    // 0x1414eec5c: imul r15, r11
    r15 = t96;

    // 0x1414eec60: xor r15, r9
    r15 = t97;

    // 0x1414eec6a: add r10, rdi
    r10 = t98;

    // 0x1414eec6d: mov rax, r15
    rax = v4051;

    // 0x1414eec70: sub rax, r10
    rax = t99;

    // 0x1414eec7d: add rbx, rax
    rbx = t100;

    // 0x1414eec80: imul rbx, rcx
    rbx = t101;

    // 0x1414eeca2: seta dil
    rdi = t102;

    // 0x1414eeca6: add rbx, r10
    rbx = t103;

    // 0x1414eecb3: mov r8, rdx
    r8 = v4004;

    // 0x1414eecbd: mov rcx, r8
    rcx = v4146;

    // 0x1414eecc4: mov rax, r8
    rax = v4146;

    // 0x1414eecdb: mov r10, rdx
    r10 = v4004;

    // 0x1414eece5: mov rcx, r10
    rcx = v4193;

    // 0x1414eecec: mov r8, r10
    r8 = v4193;

    // 0x1414eed0e: mov r9, rdx
    r9 = v4004;

    // 0x1414eed11: mov r11, rdx
    r11 = v4004;

    // 0x1414eed1b: mov rcx, r9
    rcx = v4257;

    // 0x1414eed22: mov r10, r9
    r10 = v4257;

    // 0x1414eed64: sub r12, rbx
    r12 = t104;

    // 0x1414eed6f: imul r12, rdx
    r12 = v4344;

    // 0x1414eed88: mov r10, r11
    r10 = v4248;

    // 0x1414eed8b: mov r14, r11
    r14 = v4248;

    // 0x1414eed99: mov rcx, r10
    rcx = v4413;

    // 0x1414eeda0: mov r11, r10
    r11 = v4413;

    // 0x1414eedcd: mov rdx, rcx
    rdx = v4494;

    // 0x1414eedda: mov r9, r14
    r9 = v4393;

    // 0x1414eede4: mov rcx, r9
    rcx = v4509;

    // 0x1414eedeb: mov r10, r9
    r10 = v4509;

    // 0x1414eee09: sub r10, rbx
    r10 = t105;

    // 0x1414eee0c: sub r10, r12
    r10 = t106;

    // 0x1414eee19: add rsi, r10
    rsi = t107;

    // 0x1414eee26: mov rax, qword ptr [rbp - 0x40]
    rax = v3952;

    // 0x1414eee2a: mov r10, rax
    r10 = v4604;

    // 0x1414eee2d: xor r10, r8
    r10 = v4602;

    // 0x1414eee34: mov rcx, r10
    rcx = v4615;

    // 0x1414eee3b: mov rdi, r10
    rdi = v4615;

    // 0x1414eee4f: mov r15, rax
    r15 = v4604;

    // 0x1414eee52: xor r15, r11
    r15 = v4644;

    // 0x1414eee59: mov rcx, r15
    rcx = v4655;

    // 0x1414eee60: mov r9, r15
    r9 = v4655;

    // 0x1414eee92: mov r15, rax
    r15 = v4604;

    // 0x1414eee95: mov r10, rax
    r10 = v4604;

    // 0x1414eee98: xor r10, rdi
    r10 = v4722;

    // 0x1414eee9f: mov rcx, r10
    rcx = v4735;

    // 0x1414eeea6: mov r11, r10
    r11 = v4735;

    // 0x1414eeece: mov rax, qword ptr [rbp - 0x18]
    rax = v2916;

    // 0x1414eeed5: lea r10, [r12 + rsi]
    r10 = v4365;

    // 0x1414eeed9: add r10, rbx
    r10 = t108;

    // 0x1414eeee6: sub rdi, r10
    rdi = t109;

    // 0x1414eeef1: imul rdi, rdx
    rdi = v4818;

    // 0x1414eef09: mov r13, r15
    r13 = v4724;

    // 0x1414eef0c: mov rdx, r15
    rdx = v4724;

    // 0x1414eef0f: xor r13, r11
    r13 = v4859;

    // 0x1414eef16: mov rcx, r13
    rcx = v4872;

    // 0x1414eef1d: mov r15, r13
    r15 = v4872;

    // 0x1414eef43: mov r14, rax
    r14 = v4936;

    // 0x1414eef50: xor rdx, r11
    rdx = v4940;

    // 0x1414eef57: mov rcx, rdx
    rcx = v4949;

    // 0x1414eef5e: mov r15, rdx
    r15 = v4949;

    // 0x1414eef79: sub r15, rbx
    r15 = t110;

    // 0x1414eef7c: sub r15, r12
    r15 = t111;

    // 0x1414eef7f: sub r15, rsi
    r15 = v5013;

    // 0x1414eef82: sub r15, rdi
    r15 = t112;

    // 0x1414eef8f: add rax, r15
    rax = t113;

    // 0x1414eef92: add r10, qword ptr [rbp - 0x60]
    r10 = t114;

    // 0x1414eef96: add r10, rdi
    r10 = t115;

    // 0x1414eef9d: mov rdi, r14
    rdi = v4980;

    // 0x1414eefaa: add r10, r14
    r10 = t116;

    // 0x1414eefad: add r10, rax
    r10 = v5071;

    // 0x1414eefbe: mov r8, qword ptr [rbp - 0x28]
    r8 = v2824;

    // 0x1414eefc5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3336;

    // 0x1414eefcc: sub rdx, rax
    rdx = t117;

    // 0x1414eefcf: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3355;

    // 0x1414eefdd: mov r11, qword ptr [rbp - 0x30]
    r11 = v3806;

    // 0x1414eefe1: mov r9, qword ptr [rbp - 0x48]
    r9 = v4352;

    // 0x1414eefe5: or r11, r9
    r11 = v5137;

    // 0x1414eefe8: mov r10, qword ptr [rbp - 0x10]
    r10 = v4540;

    // 0x1414eefec: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4022;

    // 0x1414eeff0: or r10, rsi
    r10 = v5150;

    // 0x1414eeff3: or r11, r10
    r11 = t118;

    // 0x1414eeff6: imul rdx, r11
    rdx = t119;

    // 0x1414eeffa: sub rcx, rdx
    rcx = t120;

    // 0x1414eeffd: add rax, rdx
    rax = t121;

    // 0x1414ef00a: add r12, rax
    r12 = t122;

    // 0x1414ef00d: mov rdx, rdi
    rdx = v5067;

    // 0x1414ef010: mov r13, rdi
    r13 = v5067;

    // 0x1414ef017: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4826;

    // 0x1414ef01b: or rdx, rdi
    rdx = v5211;

    // 0x1414ef01e: mov rax, rcx
    rax = v5170;

    // 0x1414ef021: imul rax, rdx
    rax = v5220;

    // 0x1414ef025: mov rbx, rdx
    rbx = v5213;

    // 0x1414ef02c: add r12, rax
    r12 = t123;

    // 0x1414ef03c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3926;

    // 0x1414ef043: sub rdx, rax
    rdx = t124;

    // 0x1414ef050: add rcx, rdx
    rcx = t125;

    // 0x1414ef053: mov rdx, r11
    rdx = v5159;

    // 0x1414ef056: or rdx, rbx
    rdx = t126;

    // 0x1414ef059: imul rdx, rcx
    rdx = t127;

    // 0x1414ef06a: add r8, rdx
    r8 = t128;

    // 0x1414ef06d: mov eax, dword ptr [rbp - 0x58]
    rax = t129;

    // 0x1414ef07a: imul rdx, rax
    rdx = t130;

    // 0x1414ef088: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3939;

    // 0x1414ef08f: mov rcx, rbx
    rcx = v5318;

    // 0x1414ef092: imul rcx, rax
    rcx = t131;

    // 0x1414ef096: add rdx, rcx
    rdx = t132;

    // 0x1414ef0a3: imul rcx, rbx
    rcx = t133;

    // 0x1414ef0b1: imul r15, rbx
    r15 = t134;

    // 0x1414ef0b8: imul rax, rbx
    rax = t135;

    // 0x1414ef0bc: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3806;

    // 0x1414ef0c0: imul rdx, rbx
    rdx = v5326;

    // 0x1414ef0c4: add rcx, rdx
    rcx = t136;

    // 0x1414ef0c7: sub r15, rdx
    r15 = t137;

    // 0x1414ef0ca: sub rax, rdx
    rax = t138;

    // 0x1414ef0cd: imul r15, rsi
    r15 = t139;

    // 0x1414ef0d1: add rcx, r15
    rcx = t140;

    // 0x1414ef0d4: sub rax, r15
    rax = t141;

    // 0x1414ef0d7: mov rsi, rdi
    rsi = v5211;

    // 0x1414ef0dd: or rsi, r13
    rsi = v5409;

    // 0x1414ef0e0: mov r15, qword ptr [rbp - 0x10]
    r15 = v4540;

    // 0x1414ef0e4: or r15, rsi
    r15 = v5416;

    // 0x1414ef0e7: imul rax, r15
    rax = v5399;

    // 0x1414ef0eb: add rax, rcx
    rax = t142;

    // 0x1414ef0f8: mov r9, qword ptr [rbp - 0x40]
    r9 = v3952;

    // 0x1414ef100: mov r15, rbx
    r15 = v5357;

    // 0x1414ef115: add rcx, rdx
    rcx = v5448;

    // 0x1414ef134: add rdx, r15
    rdx = v5480;

    // 0x1414ef137: or rsi, r10
    rsi = t143;

    // 0x1414ef13e: add rdx, rcx
    rdx = v5464;

    // 0x1414ef141: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2824;

    // 0x1414ef147: mov r15, qword ptr [rbp - 0x98]
    r15 = v3965;

    // 0x1414ef14e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4248;

    // 0x1414ef152: sub r15, rdi
    r15 = t144;

    // 0x1414ef15a: mov r10, qword ptr [rbp - 0x78]
    r10 = v4476;

    // 0x1414ef162: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3800;

    // 0x1414ef169: mov r13, qword ptr [rbp - 0x18]
    r13 = v5079;

    // 0x1414ef183: setne al
    rax = t145;

    // 0x1414ef186: or al, bl
    rax = t145;

    // 0x1414ef188: and al, cl
    rax = t146;

    // 0x1414ef18d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5213;

    // 0x1414ef191: or rax, rdx
    rax = v5622;

    // 0x1414ef194: imul rax, r15
    rax = v5519;

    // 0x1414ef198: add rax, rdi
    rax = t147;

    // 0x1414ef1a5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3978;

    // 0x1414ef1a9: sub rax, rcx
    rax = t148;

    // 0x1414ef1ac: imul rax, rdx
    rax = v5658;

    // 0x1414ef1b0: mov rdi, rdx
    rdi = v5622;

    // 0x1414ef1b3: add rax, rcx
    rax = t149;

    // 0x1414ef1c7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3991;

    // 0x1414ef1ce: imul rax, r8
    rax = t150;

    // 0x1414ef1d2: mov r9, qword ptr [rbp - 0x30]
    r9 = v3806;

    // 0x1414ef1d6: mov rcx, r9
    rcx = v5699;

    // 0x1414ef1d9: imul rcx, r8
    rcx = v5693;

    // 0x1414ef1e7: imul rdx, rcx
    rdx = t151;

    // 0x1414ef1eb: add rdx, rax
    rdx = t152;

    // 0x1414ef1f8: imul rax, rcx
    rax = t153;

    // 0x1414ef206: imul rcx, r8
    rcx = t154;

    // 0x1414ef20a: add rax, rcx
    rax = t155;

    // 0x1414ef20d: imul rax, rsi
    rax = t156;

    // 0x1414ef211: add rax, rdx
    rax = t157;

    // 0x1414ef21b: imul r11, qword ptr [rbp - 0xc8]
    r11 = t158;

    // 0x1414ef23e: xor rcx, r8
    rcx = t159;

    // 0x1414ef241: add rcx, qword ptr [rbp - 0xd0]
    rcx = t160;

    // 0x1414ef248: sub rcx, r11
    rcx = t161;

    // 0x1414ef24b: imul rcx, rdi
    rcx = v5802;

    // 0x1414ef24f: add r11, qword ptr [rbp - 0xd8]
    r11 = t162;

    // 0x1414ef260: add rax, r11
    rax = t163;

    // 0x1414ef263: add rax, rcx
    rax = t164;

    // 0x1414ef277: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3913;

    // 0x1414ef27e: add rax, qword ptr [rbp - 0xc0]
    rax = t165;

    // 0x1414ef285: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4022;

    // 0x1414ef289: imul rax, rsi
    rax = t166;

    // 0x1414ef297: add rcx, rax
    rcx = t167;

    // 0x1414ef2bd: mov r8, r9
    r8 = v5699;

    // 0x1414ef2c0: imul r14, r9
    r14 = v5921;

    // 0x1414ef2ce: imul r8, rax
    r8 = v5935;

    // 0x1414ef2df: imul rax, rsi
    rax = t168;

    // 0x1414ef2e3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4540;

    // 0x1414ef2e7: or rdx, qword ptr [rbp - 0x48]
    rdx = v4352;

    // 0x1414ef2eb: sub r8, rax
    r8 = t169;

    // 0x1414ef2f8: add rcx, r8
    rcx = t170;

    // 0x1414ef2fb: imul rcx, rdx
    rcx = v5974;

    // 0x1414ef2ff: sub r8, rcx
    r8 = t171;

    // 0x1414ef30c: add rdx, r8
    rdx = t172;

    // 0x1414ef30f: imul rdx, qword ptr [rbp - 0x38]
    rdx = v5996;

    // 0x1414ef314: sub r8, rdx
    r8 = t173;

    // 0x1414ef323: add r14, rax
    r14 = t174;

    // 0x1414ef326: add r14, rcx
    r14 = t175;

    // 0x1414ef329: add r14, rdx
    r14 = t176;

    // 0x1414ef32c: add r14, r8
    r14 = v6044;

    // 0x1414ef339: add rax, r14
    rax = t177;

    // 0x1414ef33c: add rax, qword ptr [rbp - 0x18]
    rax = t178;

    // 0x1414ef340: mov r12, r10
    r12 = v5545;

    // 0x1414ef34a: pop rbp
    rbp = v2057;

    // 0x1403d115a: mov rsp, r12
    rsp = v6078;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5239;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5299;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5436;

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
    rax = v5503;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5635;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5672;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5745;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5832;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023664: mov rax, rcx
    rax = v6106;

    // 0x140023667: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023671: mov r9, rdx
    r9 = v6162;

    // 0x140023674: imul r9, r8
    r9 = t179;

    // 0x140023678: mov r10, r9
    r10 = v6222;

    // 0x14002367b: shr r10, 0x20
    r10 = t180;

    // 0x14002367f: mov rcx, r9
    rcx = v6222;

    // 0x140023682: shr rcx, 0x3c
    rcx = t181;

    // 0x140023686: shr r10, cl
    r10 = t182;

    // 0x140023689: xor r10, r9
    r10 = t183;

    // 0x14002368c: imul r10, r8
    r10 = t184;

    // 0x140023690: xor r10, rdx
    r10 = t185;

    // 0x140023693: mov bl, byte ptr [rax + 8]
    rbx = t186;

    // 0x140023696: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400236a9: imul rax, r10
    rax = t187;

    // 0x1400236b7: xor rcx, rdx
    rcx = t188;

    // 0x1400236ba: xor rcx, rax
    rcx = t189;

    // 0x1400236c7: imul rax, r10
    rax = t190;

    // 0x1400236d2: sub rdx, rax
    rdx = t191;

    // 0x1400236d5: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t192;
    *(uint8_t*)0x7fff001fee4e = t193;
    *(uint8_t*)0x7fff001fee4d = t194;
    *(uint8_t*)0x7fff001fee4c = t195;
    *(uint8_t*)0x7fff001fee4b = t196;
    *(uint8_t*)0x7fff001fee4a = t197;
    *(uint8_t*)0x7fff001fee49 = t198;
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
    *(uint8_t*)0x7fff001fee77 = t199;
    *(uint8_t*)0x7fff001fee76 = t200;
    *(uint8_t*)0x7fff001fee75 = t201;
    *(uint8_t*)0x7fff001fee74 = t202;
    *(uint8_t*)0x7fff001fee73 = t203;
    *(uint8_t*)0x7fff001fee72 = t204;
    *(uint8_t*)0x7fff001fee71 = t205;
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
    *(uint8_t*)0x7fff001fee97 = t206;
    *(uint8_t*)0x7fff001fee96 = t207;
    *(uint8_t*)0x7fff001fee95 = t208;
    *(uint8_t*)0x7fff001fee94 = t209;
    *(uint8_t*)0x7fff001fee93 = t210;
    *(uint8_t*)0x7fff001fee92 = t211;
    *(uint8_t*)0x7fff001fee91 = t212;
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
    *(uint8_t*)0x7fff001feecf = t213;
    *(uint8_t*)0x7fff001feece = t214;
    *(uint8_t*)0x7fff001feecd = t215;
    *(uint8_t*)0x7fff001feecc = t216;
    *(uint8_t*)0x7fff001feecb = t217;
    *(uint8_t*)0x7fff001feeca = t218;
    *(uint8_t*)0x7fff001feec9 = t219;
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
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001fef2f = t227;
    *(uint8_t*)0x7fff001fef2e = t228;
    *(uint8_t*)0x7fff001fef2d = t229;
    *(uint8_t*)0x7fff001fef2c = t230;
    *(uint8_t*)0x7fff001fef2b = t231;
    *(uint8_t*)0x7fff001fef2a = t232;
    *(uint8_t*)0x7fff001fef29 = t233;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t234;
    *(uint8_t*)0x7fff001fef3e = t235;
    *(uint8_t*)0x7fff001fef3d = t236;
    *(uint8_t*)0x7fff001fef3c = t237;
    *(uint8_t*)0x7fff001fef3b = t238;
    *(uint8_t*)0x7fff001fef3a = t239;
    *(uint8_t*)0x7fff001fef39 = t240;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t241;
    *(uint8_t*)0x7fff001fef46 = t242;
    *(uint8_t*)0x7fff001fef45 = t243;
    *(uint8_t*)0x7fff001fef44 = t244;
    *(uint8_t*)0x7fff001fef43 = t245;
    *(uint8_t*)0x7fff001fef42 = t246;
    *(uint8_t*)0x7fff001fef41 = t247;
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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef97 = t255;
    *(uint8_t*)0x7fff001fef96 = t256;
    *(uint8_t*)0x7fff001fef95 = t257;
    *(uint8_t*)0x7fff001fef94 = t258;
    *(uint8_t*)0x7fff001fef93 = t259;
    *(uint8_t*)0x7fff001fef92 = t260;
    *(uint8_t*)0x7fff001fef91 = t261;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t262;
    *(uint8_t*)0x7fff001fef9e = t263;
    *(uint8_t*)0x7fff001fef9d = t264;
    *(uint8_t*)0x7fff001fef9c = t265;
    *(uint8_t*)0x7fff001fef9b = t266;
    *(uint8_t*)0x7fff001fef9a = t267;
    *(uint8_t*)0x7fff001fef99 = t268;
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
    *(uint8_t*)0x7fff001fefb7 = t269;
    *(uint8_t*)0x7fff001fefb6 = t270;
    *(uint8_t*)0x7fff001fefb5 = t271;
    *(uint8_t*)0x7fff001fefb4 = t272;
    *(uint8_t*)0x7fff001fefb3 = t273;
    *(uint8_t*)0x7fff001fefb2 = t274;
    *(uint8_t*)0x7fff001fefb1 = t275;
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

    // 0x14047c8c8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400bf9aa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400bf9b8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400bf9cd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1414ee818: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414ee83e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2811;

    // 0x1414ee866: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x79f4878a67c78cc4;

    // 0x1414ee86c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x1414ee89a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x330c917ce9a4c18;

    // 0x1414ee8c8: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x1414ee8d2: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2809;

    // 0x1414eea11: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t276;
    *(uint8_t*)0x7fff001fed8e = t277;
    *(uint8_t*)0x7fff001fed8d = t278;
    *(uint8_t*)0x7fff001fed8c = t279;
    *(uint8_t*)0x7fff001fed8b = t280;
    *(uint8_t*)0x7fff001fed8a = t281;
    *(uint8_t*)0x7fff001fed89 = t282;
    *(uint64_t*)0x7fff001fed88 = v3336;

    // 0x1414eea1c: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x46;
    *(uint8_t*)0x7fff001fed7e = 0x26;
    *(uint8_t*)0x7fff001fed7d = 0xef;
    *(uint8_t*)0x7fff001fed7c = 0x8a;
    *(uint8_t*)0x7fff001fed7b = 0x90;
    *(uint8_t*)0x7fff001fed7a = 0xa0;
    *(uint8_t*)0x7fff001fed79 = 0xe;
    *(uint64_t*)0x7fff001fed78 = v3355;

    // 0x1414eea30: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xab;
    *(uint8_t*)0x7fff001fed5e = 0x21;
    *(uint8_t*)0x7fff001fed5d = 0x87;
    *(uint8_t*)0x7fff001fed5c = 0xbf;
    *(uint8_t*)0x7fff001fed5b = 0xe1;
    *(uint8_t*)0x7fff001fed5a = 0xe0;
    *(uint8_t*)0x7fff001fed59 = 0x62;
    *(uint64_t*)0x7fff001fed58 = v3376;

    // 0x1414eea44: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x6d;
    *(uint8_t*)0x7fff001fed66 = 0xdd;
    *(uint8_t*)0x7fff001fed65 = 0x99;
    *(uint8_t*)0x7fff001fed64 = 0x8e;
    *(uint8_t*)0x7fff001fed63 = 0xe1;
    *(uint8_t*)0x7fff001fed62 = 0xe;
    *(uint8_t*)0x7fff001fed61 = 0x2a;
    *(uint64_t*)0x7fff001fed60 = v3396;

    // 0x1414eea55: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t283;
    *(uint8_t*)0x7fff001fed6e = t284;
    *(uint8_t*)0x7fff001fed6d = t285;
    *(uint8_t*)0x7fff001fed6c = t286;
    *(uint8_t*)0x7fff001fed6b = t287;
    *(uint8_t*)0x7fff001fed6a = t288;
    *(uint8_t*)0x7fff001fed69 = t289;
    *(uint64_t*)0x7fff001fed68 = v3417;

    // 0x1414eeaa1: cmp r15, rcx
    *(bytes<0>*)<sym> = t290;

    // 0x1414eeaa8: and edi, r11d
    *(bytes<0>*)<sym> = t291;

    // 0x1414eeb9e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3806;

    // 0x1414eebe5: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v3800;

    // 0x1414eebef: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xd;
    *(uint8_t*)0x7fff001fedd6 = 0x18;
    *(uint8_t*)0x7fff001fedd5 = 0x5f;
    *(uint8_t*)0x7fff001fedd4 = 0xb3;
    *(uint8_t*)0x7fff001fedd3 = 0x1e;
    *(uint8_t*)0x7fff001fedd2 = 0x4c;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v3913;

    // 0x1414eebf7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t292;
    *(uint8_t*)0x7fff001fedae = t293;
    *(uint8_t*)0x7fff001fedad = t294;
    *(uint8_t*)0x7fff001fedac = t295;
    *(uint8_t*)0x7fff001fedab = t296;
    *(uint8_t*)0x7fff001fedaa = t297;
    *(uint8_t*)0x7fff001feda9 = t298;
    *(uint64_t*)0x7fff001feda8 = v3926;

    // 0x1414eec02: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t299;
    *(uint8_t*)0x7fff001feda6 = t300;
    *(uint8_t*)0x7fff001feda5 = t301;
    *(uint8_t*)0x7fff001feda4 = t302;
    *(uint8_t*)0x7fff001feda3 = t303;
    *(uint8_t*)0x7fff001feda2 = t304;
    *(uint8_t*)0x7fff001feda1 = t305;
    *(uint64_t*)0x7fff001feda0 = v3939;

    // 0x1414eec10: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3952;

    // 0x1414eec1b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t306;
    *(uint8_t*)0x7fff001fed9e = t307;
    *(uint8_t*)0x7fff001fed9d = t308;
    *(uint8_t*)0x7fff001fed9c = t309;
    *(uint8_t*)0x7fff001fed9b = t310;
    *(uint8_t*)0x7fff001fed9a = t311;
    *(uint8_t*)0x7fff001fed99 = t312;
    *(uint64_t*)0x7fff001fed98 = v3965;

    // 0x1414eec29: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t313;
    *(uint8_t*)0x7fff001fedde = t314;
    *(uint8_t*)0x7fff001feddd = t315;
    *(uint8_t*)0x7fff001feddc = t316;
    *(uint8_t*)0x7fff001feddb = t317;
    *(uint8_t*)0x7fff001fedda = t318;
    *(uint8_t*)0x7fff001fedd9 = t319;
    *(uint64_t*)0x7fff001fedd8 = v3978;

    // 0x1414eec34: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t320;
    *(uint8_t*)0x7fff001fed86 = t321;
    *(uint8_t*)0x7fff001fed85 = t322;
    *(uint8_t*)0x7fff001fed84 = t323;
    *(uint8_t*)0x7fff001fed83 = t324;
    *(uint8_t*)0x7fff001fed82 = t325;
    *(uint8_t*)0x7fff001fed81 = t326;
    *(uint64_t*)0x7fff001fed80 = v3991;

    // 0x1414eec4c: mov qword ptr [rcx + r12], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v3063;

    // 0x1414eec53: and ecx, eax
    *(bytes<0>*)<sym> = t327;

    // 0x1414eec55: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t328;
    *(uint8_t*)0x7fff001fede6 = t329;
    *(uint8_t*)0x7fff001fede5 = t330;
    *(uint8_t*)0x7fff001fede4 = t331;
    *(uint8_t*)0x7fff001fede3 = t332;
    *(uint8_t*)0x7fff001fede2 = t333;
    *(uint8_t*)0x7fff001fede1 = t334;
    *(uint64_t*)0x7fff001fede0 = v4022;

    // 0x1414eec63: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t335;
    *(uint8_t*)0x7fff001fed76 = t336;
    *(uint8_t*)0x7fff001fed75 = t337;
    *(uint8_t*)0x7fff001fed74 = t338;
    *(uint8_t*)0x7fff001fed73 = t339;
    *(uint8_t*)0x7fff001fed72 = t340;
    *(uint8_t*)0x7fff001fed71 = t341;
    *(uint64_t*)0x7fff001fed70 = v4051;

    // 0x1414eec8e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x15278de3b204ba49;

    // 0x1414eec91: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1414eec9f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x15278de3b204ba4a;

    // 0x1414eed53: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xe4;
    *(uint8_t*)0x7fff001fee0e = 0x8b;
    *(uint8_t*)0x7fff001fee0d = 0x21;
    *(uint8_t*)0x7fff001fee0c = 0x35;
    *(uint8_t*)0x7fff001fee0b = 0x4c;
    *(uint8_t*)0x7fff001fee0a = 0x1;
    *(uint8_t*)0x7fff001fee09 = 0x96;
    *(uint64_t*)0x7fff001fee08 = v2824;

    // 0x1414eed6b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4352;

    // 0x1414eed76: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xfd;
    *(uint8_t*)0x7fff001fedb6 = 0xcb;
    *(uint8_t*)0x7fff001fedb5 = 0x6c;
    *(uint8_t*)0x7fff001fedb4 = 0xfb;
    *(uint8_t*)0x7fff001fedb3 = 0x9e;
    *(uint8_t*)0x7fff001fedb2 = 0xef;
    *(uint8_t*)0x7fff001fedb1 = 0xfe;
    *(uint64_t*)0x7fff001fedb0 = v4369;

    // 0x1414eed8e: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xee;
    *(uint8_t*)0x7fff001fedc6 = 0x30;
    *(uint8_t*)0x7fff001fedc5 = 0x11;
    *(uint8_t*)0x7fff001fedc4 = 0x63;
    *(uint8_t*)0x7fff001fedc3 = 0x8d;
    *(uint8_t*)0x7fff001fedc2 = 0xe1;
    *(uint8_t*)0x7fff001fedc1 = 0x34;
    *(uint64_t*)0x7fff001fedc0 = v4248;

    // 0x1414eedc6: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xc1;
    *(uint8_t*)0x7fff001fedbe = 0x56;
    *(uint8_t*)0x7fff001fedbd = 0xcb;
    *(uint8_t*)0x7fff001fedbc = 0x7f;
    *(uint8_t*)0x7fff001fedbb = 0xd6;
    *(uint8_t*)0x7fff001fedba = 0x43;
    *(uint8_t*)0x7fff001fedb9 = 0xe2;
    *(uint64_t*)0x7fff001fedb8 = v4476;

    // 0x1414eedfb: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4540;

    // 0x1414eeeed: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4826;

    // 0x1414eef3d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcad9caa28e09c26a;

    // 0x1414eefb0: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t342;
    *(uint8_t*)0x7fff001fee1e = t343;
    *(uint8_t*)0x7fff001fee1d = t344;
    *(uint8_t*)0x7fff001fee1c = t345;
    *(uint8_t*)0x7fff001fee1b = t346;
    *(uint8_t*)0x7fff001fee1a = t347;
    *(uint8_t*)0x7fff001fee19 = t348;
    *(uint64_t*)0x7fff001fee18 = v5079;

    // 0x1414ef013: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5067;

    // 0x1414ef028: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5213;

    // 0x1414ef06d: mov eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t349;

    // 0x1414ef16d: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001fee47 = t350;
    *(uint8_t*)0x7fff001fee46 = t351;
    *(uint8_t*)0x7fff001fee45 = t352;
    *(uint8_t*)0x7fff001fee44 = t353;
    *(uint8_t*)0x7fff001fee43 = t354;
    *(uint8_t*)0x7fff001fee42 = t355;
    *(uint8_t*)0x7fff001fee41 = t356;
    *(uint64_t*)0x7fff001fee40 = v5547;

    // 0x1414ef170: mov qword ptr [r10 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t357;
    *(uint8_t*)0x7fff001fee4e = t358;
    *(uint8_t*)0x7fff001fee4d = t359;
    *(uint8_t*)0x7fff001fee4c = t360;
    *(uint8_t*)0x7fff001fee4b = t361;
    *(uint8_t*)0x7fff001fee4a = t362;
    *(uint8_t*)0x7fff001fee49 = t363;
    *(uint64_t*)0x7fff001fee48 = v5239;

    // 0x1414ef174: mov qword ptr [r10 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
    *(uint64_t*)0x7fff001fee70 = v5299;

    // 0x1414ef178: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t371;
    *(uint8_t*)0x7fff001fee96 = t372;
    *(uint8_t*)0x7fff001fee95 = t373;
    *(uint8_t*)0x7fff001fee94 = t374;
    *(uint8_t*)0x7fff001fee93 = t375;
    *(uint8_t*)0x7fff001fee92 = t376;
    *(uint8_t*)0x7fff001fee91 = t377;
    *(uint64_t*)0x7fff001fee90 = v5436;

    // 0x1414ef17c: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5503;

    // 0x1414ef19b: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t378;
    *(uint8_t*)0x7fff001fef46 = t379;
    *(uint8_t*)0x7fff001fef45 = t380;
    *(uint8_t*)0x7fff001fef44 = t381;
    *(uint8_t*)0x7fff001fef43 = t382;
    *(uint8_t*)0x7fff001fef42 = t383;
    *(uint8_t*)0x7fff001fef41 = t384;
    *(uint64_t*)0x7fff001fef40 = v5635;

    // 0x1414ef1b6: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
    *(uint64_t*)0x7fff001fef60 = v5672;

    // 0x1414ef214: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t392;
    *(uint8_t*)0x7fff001fef96 = t393;
    *(uint8_t*)0x7fff001fef95 = t394;
    *(uint8_t*)0x7fff001fef94 = t395;
    *(uint8_t*)0x7fff001fef93 = t396;
    *(uint8_t*)0x7fff001fef92 = t397;
    *(uint8_t*)0x7fff001fef91 = t398;
    *(uint64_t*)0x7fff001fef90 = v5745;

    // 0x1414ef266: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t399;
    *(uint8_t*)0x7fff001fefb6 = t400;
    *(uint8_t*)0x7fff001fefb5 = t401;
    *(uint8_t*)0x7fff001fefb4 = t402;
    *(uint8_t*)0x7fff001fefb3 = t403;
    *(uint8_t*)0x7fff001fefb2 = t404;
    *(uint8_t*)0x7fff001fefb1 = t405;
    *(uint64_t*)0x7fff001fefb0 = v5832;

    // 0x1414ef29a: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t406;
    *(uint8_t*)0x7fff001fefde = t407;
    *(uint8_t*)0x7fff001fefdd = t408;
    *(uint8_t*)0x7fff001fefdc = t409;
    *(uint8_t*)0x7fff001fefdb = t410;
    *(uint8_t*)0x7fff001fefda = t411;
    *(uint8_t*)0x7fff001fefd9 = t412;
    *(uint64_t*)0x7fff001fefd8 = v5879;

    // 0x1414ef2ae: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x57;
    *(uint8_t*)0x7fff001fefe6 = 0x55;
    *(uint8_t*)0x7fff001fefe5 = 0x87;
    *(uint8_t*)0x7fff001fefe4 = 0xc4;
    *(uint8_t*)0x7fff001fefe3 = 0x6f;
    *(uint8_t*)0x7fff001fefe2 = 0xf;
    *(uint8_t*)0x7fff001fefe1 = 0x79;
    *(uint64_t*)0x7fff001fefe0 = v5900;

    // 0x1403d115d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x1403d1162;

    // 0x1403d116a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x1403d116e;

    // 0x14002365e: push rsi
    *(uint8_t*)0x7fff001feff7 = t413;
    *(uint8_t*)0x7fff001feff6 = t414;
    *(uint8_t*)0x7fff001feff5 = t415;
    *(uint8_t*)0x7fff001feff4 = t416;
    *(uint8_t*)0x7fff001feff3 = t417;
    *(uint8_t*)0x7fff001feff2 = t418;
    *(uint8_t*)0x7fff001feff1 = t419;
    *(uint64_t*)0x7fff001feff0 = v6126;

    // 0x14002365f: push rbx
    *(uint8_t*)0x7fff001fefef = t420;
    *(uint8_t*)0x7fff001fefee = t421;
    *(uint8_t*)0x7fff001fefed = t422;
    *(uint8_t*)0x7fff001fefec = t423;
    *(uint8_t*)0x7fff001fefeb = t424;
    *(uint8_t*)0x7fff001fefea = t425;
    *(uint8_t*)0x7fff001fefe9 = t426;
    *(uint64_t*)0x7fff001fefe8 = v6156;

    // 0x1400236d5: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x36;
    *(uint64_t*)0x7fff001fefb8 = 0x1400236d7;

    // 0x78feb993730dd3cc: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t427;
    *(uint8_t*)0x782f6d30a3dab66c = t427;

    // 0x78feb993730dd3ce: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t428;
    *(uint8_t*)0x782f6d30a3dab66c = t428;

    // 0x78feb993730dd3d0: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t429;
    *(uint8_t*)0x782f6d30a3dab66c = t429;

    // 0x78feb993730dd3d2: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t430;
    *(uint8_t*)0x782f6d30a3dab66c = t430;

    // 0x78feb993730dd3d4: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t431;
    *(uint8_t*)0x782f6d30a3dab66c = t431;

    // 0x78feb993730dd3d6: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t432;
    *(uint8_t*)0x782f6d30a3dab66c = t432;

    // 0x78feb993730dd3d8: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t433;
    *(uint8_t*)0x782f6d30a3dab66c = t433;

    // 0x78feb993730dd3da: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t434;
    *(uint8_t*)0x782f6d30a3dab66c = t434;

    // 0x78feb993730dd3dc: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t435;
    *(uint8_t*)0x782f6d30a3dab66c = t435;

    // 0x78feb993730dd3de: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t436;
    *(uint8_t*)0x782f6d30a3dab66c = t436;

    // 0x78feb993730dd3e0: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t437;
    *(uint8_t*)0x782f6d30a3dab66c = t437;

    // 0x78feb993730dd3e2: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t438;
    *(uint8_t*)0x782f6d30a3dab66c = t438;

    // 0x78feb993730dd3e4: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t439;
    *(uint8_t*)0x782f6d30a3dab66c = t439;

    // 0x78feb993730dd3e6: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t440;
    *(uint8_t*)0x782f6d30a3dab66c = t440;

    // 0x78feb993730dd3e8: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t441;
    *(uint8_t*)0x782f6d30a3dab66c = t441;

    // 0x78feb993730dd3ea: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t442;
    *(uint8_t*)0x782f6d30a3dab66c = t442;

    // 0x78feb993730dd3ec: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t443;
    *(uint8_t*)0x782f6d30a3dab66c = t443;

    // 0x78feb993730dd3ee: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t444;
    *(uint8_t*)0x782f6d30a3dab66c = t444;

    // 0x78feb993730dd3f0: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t445;
    *(uint8_t*)0x782f6d30a3dab66c = t445;

    // 0x78feb993730dd3f2: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t446;
    *(uint8_t*)0x782f6d30a3dab66c = t446;

    // 0x78feb993730dd3f4: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t447;
    *(uint8_t*)0x782f6d30a3dab66c = t447;

    // 0x78feb993730dd3f6: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t448;
    *(uint8_t*)0x782f6d30a3dab66c = t448;

    // 0x78feb993730dd3f8: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t449;
    *(uint8_t*)0x782f6d30a3dab66c = t449;

    // 0x78feb993730dd3fa: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t450;
    *(uint8_t*)0x782f6d30a3dab66c = t450;

    // 0x78feb993730dd3fc: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t451;
    *(uint8_t*)0x782f6d30a3dab66c = t451;

    // 0x78feb993730dd3fe: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t452;
    *(uint8_t*)0x782f6d30a3dab66c = t452;

    // 0x78feb993730dd400: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t453;
    *(uint8_t*)0x782f6d30a3dab66c = t453;

    // 0x78feb993730dd402: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t454;
    *(uint8_t*)0x782f6d30a3dab66c = t454;

    // 0x78feb993730dd404: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t455;
    *(uint8_t*)0x782f6d30a3dab66c = t455;

    // 0x78feb993730dd406: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t456;
    *(uint8_t*)0x782f6d30a3dab66c = t456;

    // 0x78feb993730dd408: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t457;
    *(uint8_t*)0x782f6d30a3dab66c = t457;

    // 0x78feb993730dd40a: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t458;
    *(uint8_t*)0x782f6d30a3dab66c = t458;

    // 0x78feb993730dd40c: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t459;
    *(uint8_t*)0x782f6d30a3dab66c = t459;

    // 0x78feb993730dd40e: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t460;
    *(uint8_t*)0x782f6d30a3dab66c = t460;

    // 0x78feb993730dd410: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t461;
    *(uint8_t*)0x782f6d30a3dab66c = t461;

    // 0x78feb993730dd412: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t462;
    *(uint8_t*)0x782f6d30a3dab66c = t462;

    // 0x78feb993730dd414: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t463;
    *(uint8_t*)0x782f6d30a3dab66c = t463;

    // 0x78feb993730dd416: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t464;
    *(uint8_t*)0x782f6d30a3dab66c = t464;

    // 0x78feb993730dd418: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t465;
    *(uint8_t*)0x782f6d30a3dab66c = t465;

    // 0x78feb993730dd41a: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t466;
    *(uint8_t*)0x782f6d30a3dab66c = t466;

    // 0x78feb993730dd41c: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t467;
    *(uint8_t*)0x782f6d30a3dab66c = t467;

    // 0x78feb993730dd41e: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t468;
    *(uint8_t*)0x782f6d30a3dab66c = t468;

    // 0x78feb993730dd420: add byte ptr [rax], al
    *(uint8_t*)0x782f6d30a3dab66c = t469;
    *(uint8_t*)0x782f6d30a3dab66c = t469;
```
