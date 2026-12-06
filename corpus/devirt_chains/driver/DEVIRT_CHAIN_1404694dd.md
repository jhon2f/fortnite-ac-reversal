# Devirtualized pseudocode — chain driver_1404694dd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404694dd` |
| seed | `0x67e61864eb78e8f3` |
| insns_emulated | `3750` |
| expected_insns | `1070` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb75025aa16b4333d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1016 |
| raw mem_writes | 6390 |
| stmts after lifting | 2254 |
| constant-only writes before fold | 1121 |
| constant-only writes after fold  | 1121 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 596 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0xb75025aa16b41ec9
   rcx = 0x0
   rdx = 0x7fff001ff330
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb75025aa16b4333f
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3007)
    t2 = zext<?>(v3010)
    t3 = (v3018 >> 0x1a)
    t4 = concat(0x0, (((~(v3067) & ~(v3071)) == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3075)
    t6 = zext<?>(v3084)
    t7 = zext<?>(v3093)
    t8 = (v3085 << 0x1a)
    t9 = (v3011 | v3101)
   t10 = (v3115 >> 0x34)
   t11 = zext<?>(v3131)
   t12 = concat(0x0, (((~(v3149) & ~(v3153)) == 1) ? 0x1 : 0x0))
   t13 = concat(0x0, ((v3169 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3173)
   t15 = zext<?>(v3181)
   t16 = zext<?>(v3189)
   t17 = (v3190 << 0x34)
   t18 = (v3108 & v3205)
   t19 = (v3207 | v3198)
   t20 = (v3223 ^ v3221)
   t21 = (v3227 * v3221)
   t22 = (v3238 >> 0x3c)
   t23 = (v3247 >> 0x20)
   t24 = (v3249 >> (zext<64>(extract<7:0>(v3240)) & 0x3f))
   t25 = (v3256 ^ v3234)
   t26 = (v3263 * v3221)
   t27 = (v3276 ^ v3274)
   t28 = (v3278 * v3274)
   t29 = (v3289 >> 0x3c)
   t30 = (v3298 >> 0x20)
   t31 = (v3300 >> (zext<64>(extract<7:0>(v3291)) & 0x3f))
   t32 = (v3307 ^ v3285)
   t33 = (v3314 * v3274)
   t34 = (v3321 ^ v3270)
   t35 = (v3332 ^ v3325)
   t36 = (v3354 ^ v3341)
   t37 = (v3356 * v3341)
   t38 = (v3367 >> 0x3c)
   t39 = (v3376 >> 0x20)
   t40 = (v3378 >> (zext<64>(extract<7:0>(v3369)) & 0x3f))
   t41 = (v3385 ^ v3363)
   t42 = (v3392 * v3341)
   t43 = (v3399 ^ v3270)
   t44 = (v3421 ^ v3403)
   t45 = (v3423 | v3334)
   t46 = concat(0x0, ((v3435 == 1) ? 0x1 : 0x0))
   t47 = (v3441 ^ v3439)
   t48 = (v3443 * v3439)
   t49 = (v3454 >> 0x3c)
   t50 = (v3463 >> 0x20)
   t51 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
   t52 = (v3472 ^ v3450)
   t53 = (v3479 * v3439)
   t54 = concat(0x0, (((v3435 == 1) ? 0x1 : 0x0) & 0x1))
   t55 = (v3486 ^ v3270)
   t56 = concat(0x0, ((v3530 == 1) ? 0x1 : 0x0))
   t57 = (v3540 ^ v3538)
   t58 = (v3542 * v3538)
   t59 = (v3553 >> 0x3c)
   t60 = (v3562 >> 0x20)
   t61 = (v3564 >> (zext<64>(extract<7:0>(v3555)) & 0x3f))
   t62 = zext<?>(v3579)
   t63 = zext<?>(v3582)
   t64 = (v3571 ^ v3549)
   t65 = (v3603 * v3538)
   t66 = (v3616 ^ v3614)
   t67 = (v3618 * v3614)
   t68 = (v3629 >> 0x3c)
   t69 = (v3638 >> 0x20)
   t70 = (v3640 >> (zext<64>(extract<7:0>(v3631)) & 0x3f))
   t71 = (v3647 ^ v3625)
   t72 = (v3654 * v3614)
   t73 = (v3610 ^ v3661)
   t74 = (v3672 ^ v3665)
   t75 = concat(0x0, ((v3686 == 0) ? 0x1 : 0x0))
   t76 = (v3703 ^ v3701)
   t77 = (v3716 * v3701)
   t78 = (v3727 >> 0x3c)
   t79 = (v3736 >> 0x20)
   t80 = (v3738 >> (zext<64>(extract<7:0>(v3729)) & 0x3f))
   t81 = (v3745 ^ v3723)
   t82 = (v3752 * v3701)
   t83 = (v3759 ^ v3661)
   t84 = (v3781 ^ v3763)
   t85 = concat(0x0, ((v3795 == 0) ? 0x1 : 0x0))
   t86 = (v3790 | v3681)
   t87 = concat(0x0, ((v3804 == 1) ? 0x1 : 0x0))
   t88 = (v3810 ^ v3808)
   t89 = (v3812 * v3808)
   t90 = (v3823 >> 0x3c)
   t91 = (v3832 >> 0x20)
   t92 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t93 = (v3841 ^ v3819)
   t94 = (v3848 * v3808)
   t95 = concat(0x0, (((v3804 == 1) ? 0x1 : 0x0) & 0x1))
   t96 = (v3855 ^ v3661)
   t97 = concat(0x0, ((v3888 == 0) ? 0x1 : 0x0))
   t98 = concat(0x0, ((v3888 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v3897)
  t100 = zext<?>(v3900)
  t101 = (v3923 ^ v3921)
  t102 = (v3925 * v3921)
  t103 = (v3936 >> 0x3c)
  t104 = (v3945 >> 0x20)
  t105 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
  t106 = (v3954 ^ v3932)
  t107 = (v3970 ^ v3968)
  t108 = (v3972 * v3968)
  t109 = (v3983 >> 0x3c)
  t110 = (v3992 >> 0x20)
  t111 = (v3994 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
  t112 = (v3961 * v3921)
  t113 = (v4001 ^ v3979)
  t114 = (v4012 * v3968)
  t115 = (v4008 ^ v4019)
  t116 = (v4032 ^ v4030)
  t117 = (v4045 * v4030)
  t118 = (v4056 >> 0x3c)
  t119 = (v4065 >> 0x20)
  t120 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
  t121 = (v4081 ^ v4023)
  t122 = (v4074 ^ v4052)
  t123 = (v4090 * v4030)
  t124 = (v4097 ^ v4019)
  t125 = (v4119 ^ v4112)
  t126 = (v4121 | v4083)
  t127 = (v3919 ^ v4135)
  t128 = (v4137 * v4135)
  t129 = (v4148 >> 0x3c)
  t130 = (v4157 >> 0x20)
  t131 = (v4159 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
  t132 = (v4166 ^ v4144)
  t133 = (v4173 * v4135)
  t134 = (v4180 ^ v4019)
  t135 = (v4191 ^ v4184)
  t136 = (v4193 | v4128)
  t137 = concat(0x0, ((v4216 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v4222)
  t139 = (v3590 | v3901)
  t140 = (v4292 | v4223)
  t141 = (v4294 | v4241)
  t142 = (v4332 * v4314)
  t143 = (v4338 + v4334)
  t144 = (v3797 | v4357)
  t145 = (v4370 | v3890)
  t146 = (v4377 | v3688)
  t147 = (v4384 | v4301)
  t148 = (v4398 * v4391)
  t149 = (v4404 + v4400)
  t150 = (v4340 * v2054)
  t151 = (v6161 ^ v6159)
  t152 = (v6163 * v6159)
  t153 = (v6174 >> 0x3c)
  t154 = (v6183 >> 0x20)
  t155 = (v6185 >> (zext<64>(extract<7:0>(v6176)) & 0x3f))
  t156 = (v6192 ^ v6170)
  t157 = (v6207 * v6159)
  t158 = (v6214 ^ v3270)
  t159 = (v6254 - v6252)
  t160 = (v6264 + v6256)
  t161 = (v6276 ^ v6274)
  t162 = (v6278 * v6274)
  t163 = (v6289 >> 0x3c)
  t164 = (v6298 >> 0x20)
  t165 = (v6300 >> (zext<64>(extract<7:0>(v6291)) & 0x3f))
  t166 = (v6307 ^ v6285)
  t167 = (v6314 * v6274)
  t168 = (v6321 ^ v3661)
  t169 = (v6266 * v3583)
  t170 = (v6347 - v6199)
  t171 = (v6349 - v6248)
  t172 = (v6357 - v6343)
  t173 = (v6373 + v6365)
  t174 = (v6375 * v3901)
  t175 = (v6343 + v6383)
  t176 = (v6389 - v6387)
  t177 = (v6391 - v6252)
  t178 = (v6411 ^ v6407)
  t179 = (v6413 * v6407)
  t180 = (v6424 >> 0x3c)
  t181 = (v6433 >> 0x20)
  t182 = (v6435 >> (zext<64>(extract<7:0>(v6426)) & 0x3f))
  t183 = (v6442 ^ v6420)
  t184 = (v6449 * v6407)
  t185 = (v6456 ^ v4019)
  t186 = (v6478 - v6199)
  t187 = (v6480 - v6248)
  t188 = (v6488 - v6343)
  t189 = (v6496 - v6383)
  t190 = (v6504 - v6514)
  t191 = (v6526 + v6518)
  t192 = (v6536 + v6387)
  t193 = (v6544 + v6514)
  t194 = (v6560 + v6552)
  t195 = (v6528 * v6602)
  t196 = (v6570 + v6604)
  t197 = (v6627 * v6629)
  t198 = (v6673 - v6656)
  t199 = (v6675 + v6683)
  t200 = (v6629 - v6656)
  t201 = (v6697 - v6693)
  t202 = (v6409 - v6656)
  t203 = (v6713 - v6693)
  t204 = (v6693 + v6656)
  t205 = (v6737 * v6705)
  t206 = (v6721 - v6739)
  t207 = (v6705 - v6739)
  t208 = (v6729 + v6739)
  t209 = (v6751 - v6767)
  t210 = (v6759 + v6767)
  t211 = (v6771 * v6602)
  t212 = (v6779 + v6787)
  t213 = (v6969 * v6971)
  t214 = (v6973 - v6962)
  t215 = (v6971 - v6962)
  t216 = (v6989 - v6985)
  t217 = (v6997 * v4314)
  t218 = (v6985 + v6962)
  t219 = (v7005 + v7009)
  t220 = (v7046 | v7053)
  t221 = (v7062 * v7064)
  t222 = (v7072 * v7055)
  t223 = (v7055 | v7084)
  t224 = (v7036 * v7086)
  t225 = (v7093 + v6962)
  t226 = (v7129 - v7080)
  t227 = (v7137 * v7084)
  t228 = (v7145 + v7080)
  t229 = (v7235 * v7086)
  t230 = (v7357 * v7341)
  t231 = (v7363 - v7359)
  t232 = (v7371 + v7287)
  t233 = (v7341 - v7359)
  t234 = (v7349 + v7359)
  t235 = (v7387 - v7405)
  t236 = (v7395 + v7405)
  t237 = (v7425 + v7417)
  t238 = (v7409 * v7084)
  t239 = (v7427 + v7435)
  t240 = (v7511 - v7509)
  t241 = (v7502 | v7084)
  t242 = (v7521 | v7053)
  t243 = (v7532 * v7513)
  t244 = (v7539 + v7509)
  t245 = (v7562 * v7564)
  t246 = (v7618 - v7614)
  t247 = (v7626 + v7634)
  t248 = (v7572 - v7644)
  t249 = (v7652 - v7680)
  t250 = (v7530 * v7684)
  t251 = (v7670 - v7614)
  t252 = (v7696 - v7680)
  t253 = (v7704 - v7692)
  t254 = (v7720 + v7712)
  t255 = (v7730 + v7680)
  t256 = (v7684 - v7692)
  t257 = (v7738 + v7692)
  t258 = (v7746 - v7762)
  t259 = (v7754 + v7762)
  t260 = (v7766 * v7528)
  t261 = (v7774 + v7784)
  t262 = (v7857 - v7849)
  t263 = (v7867 + v7859)
  t264 = (v7869 * v7877)
  t265 = (v7883 + v7879)
  t266 = (v7895 - v7887)
  t267 = (v7905 - v7885)
  t268 = (v7897 * v7915)
  t269 = (v7907 - v7879)
  t270 = (v7921 - v7917)
  t271 = (v7937 + v7929)
  t272 = (v7947 + v7879)
  t273 = (v7955 + v7917)
  t274 = (v7971 + v7963)
  t275 = (v7939 * v7782)
  t276 = (v7973 + v7981)
  t277 = (v8016 * v7915)
  t278 = (v8042 + v8050)
  t279 = (v8088 + v6325)
  t280 = (v8161 * v7877)
  t281 = (v8151 - v8169)
  t282 = (v8181 + v8173)
  t283 = (v8183 * v7915)
  t284 = (v8173 - v8191)
  t285 = (v8203 + v8195)
  t286 = (v8195 - v8213)
  t287 = (v8225 + v8217)
  t288 = (v8227 * v7782)
  t289 = (v8247 + v8169)
  t290 = (v8255 + v8191)
  t291 = (v8263 + v8213)
  t292 = (v8271 + v8235)
  t293 = (v8287 + v8279)
  t294 = (v8289 + v6608)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<31:0>((v3005 + v2990))
  t380 = (v3007 & 0x3ffffff)
  t381 = extract<63:56>(v3005)
  t382 = extract<55:48>(v3005)
  t383 = extract<47:40>(v3005)
  t384 = extract<39:32>(v3005)
  t385 = extract<31:24>(v3005)
  t386 = extract<23:16>(v3005)
  t387 = extract<15:8>(v3005)
  t388 = (0x503000 - v3010)
  t389 = (extract<31:0>(v3033) + extract<31:0>(v3073))
  t390 = (0x140dc9de + v3075)
  t391 = (0x3ffffff & v3084)
  t392 = (0xb05 + extract<31:0>(v3117))
  t393 = (0xdc9de - v3093)
  t394 = (v3075 & 0x3ffffff)
  t395 = (extract<31:0>(v3171) & extract<31:0>(v3073))
  t396 = (v3173 | extract<31:0>(v3155))
  t397 = (v3181 + v3131)
  t398 = extract<63:56>(v3225)
  t399 = extract<55:48>(v3225)
  t400 = extract<47:40>(v3225)
  t401 = extract<39:32>(v3225)
  t402 = extract<31:24>(v3225)
  t403 = extract<23:16>(v3225)
  t404 = extract<15:8>(v3225)
  t405 = extract<63:56>(v3270)
  t406 = extract<55:48>(v3270)
  t407 = extract<47:40>(v3270)
  t408 = extract<39:32>(v3270)
  t409 = extract<31:24>(v3270)
  t410 = extract<23:16>(v3270)
  t411 = extract<15:8>(v3270)
  t412 = (v3508 - v3515)
  t413 = (((v3435 == 1) ? 0x1 : 0x0) & 0x1)
  t414 = zext<?>(v3578)
  t415 = (extract<31:0>(v3534) & v3579)
  t416 = extract<63:56>(v3583)
  t417 = extract<55:48>(v3583)
  t418 = extract<47:40>(v3583)
  t419 = extract<39:32>(v3583)
  t420 = extract<31:24>(v3582)
  t421 = extract<23:16>(v3582)
  t422 = extract<15:8>(v3582)
  t423 = extract<63:56>(v3536)
  t424 = extract<55:48>(v3536)
  t425 = extract<47:40>(v3536)
  t426 = extract<39:32>(v3536)
  t427 = extract<31:24>(v3536)
  t428 = extract<23:16>(v3536)
  t429 = extract<15:8>(v3536)
  t430 = extract<63:56>(v3661)
  t431 = extract<55:48>(v3661)
  t432 = extract<47:40>(v3661)
  t433 = extract<39:32>(v3661)
  t434 = extract<31:24>(v3661)
  t435 = extract<23:16>(v3661)
  t436 = extract<15:8>(v3661)
  t437 = (v3866 - v3873)
  t438 = (((v3804 == 1) ? 0x1 : 0x0) & 0x1)
  t439 = zext<?>(v3896)
  t440 = (extract<31:0>(v3894) & v3897)
  t441 = extract<63:56>(v3901)
  t442 = extract<55:48>(v3901)
  t443 = extract<47:40>(v3901)
  t444 = extract<39:32>(v3901)
  t445 = extract<31:24>(v3900)
  t446 = extract<23:16>(v3900)
  t447 = extract<15:8>(v3900)
  t448 = extract<63:56>(v3919)
  t449 = extract<55:48>(v3919)
  t450 = extract<47:40>(v3919)
  t451 = extract<39:32>(v3919)
  t452 = extract<31:24>(v3919)
  t453 = extract<23:16>(v3919)
  t454 = extract<15:8>(v3919)
  t455 = extract<63:56>(v4019)
  t456 = extract<55:48>(v4019)
  t457 = extract<47:40>(v4019)
  t458 = extract<39:32>(v4019)
  t459 = extract<31:24>(v4019)
  t460 = extract<23:16>(v4019)
  t461 = extract<15:8>(v4019)
  t462 = (extract<31:0>(v4220) & 0x1)
  t463 = extract<63:56>(v4241)
  t464 = extract<55:48>(v4241)
  t465 = extract<47:40>(v4241)
  t466 = extract<39:32>(v4241)
  t467 = extract<31:24>(v4241)
  t468 = extract<23:16>(v4241)
  t469 = extract<15:8>(v4241)
  t470 = extract<63:56>(v4223)
  t471 = extract<55:48>(v4223)
  t472 = extract<47:40>(v4223)
  t473 = extract<39:32>(v4223)
  t474 = extract<31:24>(v4222)
  t475 = extract<23:16>(v4222)
  t476 = extract<15:8>(v4222)
  t477 = extract<63:56>(v4314)
  t478 = extract<55:48>(v4314)
  t479 = extract<47:40>(v4314)
  t480 = extract<39:32>(v4314)
  t481 = extract<31:24>(v4314)
  t482 = extract<23:16>(v4314)
  t483 = extract<15:8>(v4314)
  t484 = extract<63:56>(v4425)
  t485 = extract<55:48>(v4425)
  t486 = extract<47:40>(v4425)
  t487 = extract<39:32>(v4425)
  t488 = extract<31:24>(v4425)
  t489 = extract<23:16>(v4425)
  t490 = extract<15:8>(v4425)
  t491 = extract<63:56>(v4468)
  t492 = extract<55:48>(v4468)
  t493 = extract<47:40>(v4468)
  t494 = extract<39:32>(v4468)
  t495 = extract<31:24>(v4468)
  t496 = extract<23:16>(v4468)
  t497 = extract<15:8>(v4468)
  t498 = extract<63:56>(v4481)
  t499 = extract<55:48>(v4481)
  t500 = extract<47:40>(v4481)
  t501 = extract<39:32>(v4481)
  t502 = extract<31:24>(v4481)
  t503 = extract<23:16>(v4481)
  t504 = extract<15:8>(v4481)
  t505 = extract<63:56>(v4509)
  t506 = extract<55:48>(v4509)
  t507 = extract<47:40>(v4509)
  t508 = extract<39:32>(v4509)
  t509 = extract<31:24>(v4509)
  t510 = extract<23:16>(v4509)
  t511 = extract<15:8>(v4509)
  t512 = extract<63:56>(v4524)
  t513 = extract<55:48>(v4524)
  t514 = extract<47:40>(v4524)
  t515 = extract<39:32>(v4524)
  t516 = extract<31:24>(v4524)
  t517 = extract<23:16>(v4524)
  t518 = extract<15:8>(v4524)
  t519 = extract<63:56>(v6218)
  t520 = extract<55:48>(v6218)
  t521 = extract<47:40>(v6218)
  t522 = extract<39:32>(v6218)
  t523 = extract<31:24>(v6218)
  t524 = extract<23:16>(v6218)
  t525 = extract<15:8>(v6218)
  t526 = extract<63:56>(v6325)
  t527 = extract<55:48>(v6325)
  t528 = extract<47:40>(v6325)
  t529 = extract<39:32>(v6325)
  t530 = extract<31:24>(v6325)
  t531 = extract<23:16>(v6325)
  t532 = extract<15:8>(v6325)
  t533 = extract<63:56>(v6460)
  t534 = extract<55:48>(v6460)
  t535 = extract<47:40>(v6460)
  t536 = extract<39:32>(v6460)
  t537 = extract<31:24>(v6460)
  t538 = extract<23:16>(v6460)
  t539 = extract<15:8>(v6460)
  t540 = extract<63:56>(v6608)
  t541 = extract<55:48>(v6608)
  t542 = extract<47:40>(v6608)
  t543 = extract<39:32>(v6608)
  t544 = extract<31:24>(v6608)
  t545 = extract<23:16>(v6608)
  t546 = extract<15:8>(v6608)
  t547 = extract<63:56>(v6907)
  t548 = extract<55:48>(v6907)
  t549 = extract<47:40>(v6907)
  t550 = extract<39:32>(v6907)
  t551 = extract<31:24>(v6907)
  t552 = extract<23:16>(v6907)
  t553 = extract<15:8>(v6907)
  t554 = extract<63:56>(v6791)
  t555 = extract<55:48>(v6791)
  t556 = extract<47:40>(v6791)
  t557 = extract<39:32>(v6791)
  t558 = extract<31:24>(v6791)
  t559 = extract<23:16>(v6791)
  t560 = extract<15:8>(v6791)
  t561 = extract<63:56>(v7017)
  t562 = extract<55:48>(v7017)
  t563 = extract<47:40>(v7017)
  t564 = extract<39:32>(v7017)
  t565 = extract<31:24>(v7017)
  t566 = extract<23:16>(v7017)
  t567 = extract<15:8>(v7017)
  t568 = extract<63:56>(v7097)
  t569 = extract<55:48>(v7097)
  t570 = extract<47:40>(v7097)
  t571 = extract<39:32>(v7097)
  t572 = extract<31:24>(v7097)
  t573 = extract<23:16>(v7097)
  t574 = extract<15:8>(v7097)
  t575 = extract<63:56>(v7116)
  t576 = extract<55:48>(v7116)
  t577 = extract<47:40>(v7116)
  t578 = extract<39:32>(v7116)
  t579 = extract<31:24>(v7116)
  t580 = extract<23:16>(v7116)
  t581 = extract<15:8>(v7116)
  t582 = extract<63:56>(v7157)
  t583 = extract<55:48>(v7157)
  t584 = extract<47:40>(v7157)
  t585 = extract<39:32>(v7157)
  t586 = extract<31:24>(v7157)
  t587 = extract<23:16>(v7157)
  t588 = extract<15:8>(v7157)
  t589 = extract<63:56>(v7247)
  t590 = extract<55:48>(v7247)
  t591 = extract<47:40>(v7247)
  t592 = extract<39:32>(v7247)
  t593 = extract<31:24>(v7247)
  t594 = extract<23:16>(v7247)
  t595 = extract<15:8>(v7247)
  t596 = extract<63:56>(v7439)
  t597 = extract<55:48>(v7439)
  t598 = extract<47:40>(v7439)
  t599 = extract<39:32>(v7439)
  t600 = extract<31:24>(v7439)
  t601 = extract<23:16>(v7439)
  t602 = extract<15:8>(v7439)
  t603 = extract<63:56>(v7543)
  t604 = extract<55:48>(v7543)
  t605 = extract<47:40>(v7543)
  t606 = extract<39:32>(v7543)
  t607 = extract<31:24>(v7543)
  t608 = extract<23:16>(v7543)
  t609 = extract<15:8>(v7543)
  t610 = extract<63:56>(v7788)
  t611 = extract<55:48>(v7788)
  t612 = extract<47:40>(v7788)
  t613 = extract<39:32>(v7788)
  t614 = extract<31:24>(v7788)
  t615 = extract<23:16>(v7788)
  t616 = extract<15:8>(v7788)
  t617 = extract<63:56>(v7985)
  t618 = extract<55:48>(v7985)
  t619 = extract<47:40>(v7985)
  t620 = extract<39:32>(v7985)
  t621 = extract<31:24>(v7985)
  t622 = extract<23:16>(v7985)
  t623 = extract<15:8>(v7985)
  t624 = extract<63:56>(v8054)
  t625 = extract<55:48>(v8054)
  t626 = extract<47:40>(v8054)
  t627 = extract<39:32>(v8054)
  t628 = extract<31:24>(v8054)
  t629 = extract<23:16>(v8054)
  t630 = extract<15:8>(v8054)
  t631 = extract<63:56>(v8096)
  t632 = extract<55:48>(v8096)
  t633 = extract<47:40>(v8096)
  t634 = extract<39:32>(v8096)
  t635 = extract<31:24>(v8096)
  t636 = extract<23:16>(v8096)
  t637 = extract<15:8>(v8096)
  t638 = extract<7:0>(v8365)
  t639 = (0x2 * extract<7:0>(v8365))
  t640 = (0x3 * extract<7:0>(v8365))
  t641 = (0x4 * extract<7:0>(v8365))
  t642 = (0x5 * extract<7:0>(v8365))
  t643 = (0x6 * extract<7:0>(v8365))
  t644 = (0x7 * extract<7:0>(v8365))
  t645 = (0x8 * extract<7:0>(v8365))
  t646 = (0x9 * extract<7:0>(v8365))
  t647 = (0xa * extract<7:0>(v8365))
  t648 = (0xb * extract<7:0>(v8365))
  t649 = (0xc * extract<7:0>(v8365))
  t650 = (0xd * extract<7:0>(v8365))
  t651 = (0xe * extract<7:0>(v8365))
  t652 = (0xf * extract<7:0>(v8365))
  t653 = (0x10 * extract<7:0>(v8365))
  t654 = (0x11 * extract<7:0>(v8365))
  t655 = (0x12 * extract<7:0>(v8365))
  t656 = (0x13 * extract<7:0>(v8365))
  t657 = (0x14 * extract<7:0>(v8365))
  t658 = (0x15 * extract<7:0>(v8365))
  t659 = (0x16 * extract<7:0>(v8365))
  t660 = (0x17 * extract<7:0>(v8365))
  t661 = (0x18 * extract<7:0>(v8365))
  t662 = (0x19 * extract<7:0>(v8365))
  t663 = (0x1a * extract<7:0>(v8365))
  t664 = (0x1b * extract<7:0>(v8365))
  t665 = (0x1c * extract<7:0>(v8365))
  t666 = (0x1d * extract<7:0>(v8365))
  t667 = (0x1e * extract<7:0>(v8365))
  t668 = (0x1f * extract<7:0>(v8365))
  t669 = (0x20 * extract<7:0>(v8365))
  t670 = (0x21 * extract<7:0>(v8365))
  t671 = (0x22 * extract<7:0>(v8365))
  t672 = (0x23 * extract<7:0>(v8365))
  t673 = (0x24 * extract<7:0>(v8365))
  t674 = (0x25 * extract<7:0>(v8365))
  t675 = (0x26 * extract<7:0>(v8365))
  t676 = (0x27 * extract<7:0>(v8365))
  t677 = (0x28 * extract<7:0>(v8365))
  t678 = (0x29 * extract<7:0>(v8365))
  t679 = (0x2a * extract<7:0>(v8365))
  t680 = (0x2b * extract<7:0>(v8365))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140222b9f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14230d9ba: mov rbp, rsp
    rbp = v2770;

    // 0x14230d9c4: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14230d9fc: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14230da22: imul rsi, rax
    rsi = v2869;

    // 0x14230da58: mov rdi, rax
    rdi = v2834;

    // 0x14230da84: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14230da8c: lea eax, [r10 + rcx]
    rax = t1;

    // 0x14230da90: and eax, esi
    rax = t2;

    // 0x14230da92: mov r8, r10
    r8 = v3005;

    // 0x14230da95: mov r14, r10
    r14 = v3005;

    // 0x14230da9f: shr r8, 0x1a
    r8 = t3;

    // 0x14230daa3: mov r10, rcx
    r10 = v2990;

    // 0x14230dab5: seta bl
    rbx = t4;

    // 0x14230dab8: add r8d, ebx
    r8 = t5;

    // 0x14230dabb: add r10d, r8d
    r10 = t6;

    // 0x14230dabe: and esi, r10d
    rsi = t7;

    // 0x14230dac1: shl r10, 0x1a
    r10 = t8;

    // 0x14230dac5: or rax, r10
    rax = t9;

    // 0x14230dac8: mov r9, r14
    r9 = v3020;

    // 0x14230dacb: shr r9, 0x34
    r9 = t10;

    // 0x14230dad3: add ecx, r9d
    rcx = t11;

    // 0x14230dadc: seta r9b
    r9 = t12;

    // 0x14230dae9: sete sil
    rsi = t13;

    // 0x14230daed: and esi, ebx
    rsi = t14;

    // 0x14230daef: or esi, r9d
    rsi = t15;

    // 0x14230daf2: add esi, ecx
    rsi = t16;

    // 0x14230daf4: shl rsi, 0x34
    rsi = t17;

    // 0x14230db02: and rax, rcx
    rax = t18;

    // 0x14230db05: or rax, rsi
    rax = t19;

    // 0x14230db12: mov r8, rax
    r8 = v3214;

    // 0x14230db15: mov rdx, rax
    rdx = v3214;

    // 0x14230db18: xor r8, rsi
    r8 = t20;

    // 0x14230db1b: imul r8, rsi
    r8 = t21;

    // 0x14230db1f: mov rcx, r8
    rcx = v3234;

    // 0x14230db22: shr rcx, 0x3c
    rcx = t22;

    // 0x14230db26: mov rax, r8
    rax = v3234;

    // 0x14230db29: shr rax, 0x20
    rax = t23;

    // 0x14230db2d: shr rax, cl
    rax = t24;

    // 0x14230db30: xor rax, r8
    rax = t25;

    // 0x14230db33: imul rax, rsi
    rax = t26;

    // 0x14230db41: mov r8, rdx
    r8 = v3225;

    // 0x14230db44: xor r8, rsi
    r8 = t27;

    // 0x14230db47: imul r8, rsi
    r8 = t28;

    // 0x14230db4b: mov rcx, r8
    rcx = v3285;

    // 0x14230db4e: shr rcx, 0x3c
    rcx = t29;

    // 0x14230db52: mov r9, r8
    r9 = v3285;

    // 0x14230db55: shr r9, 0x20
    r9 = t30;

    // 0x14230db59: shr r9, cl
    r9 = t31;

    // 0x14230db5c: xor r9, r8
    r9 = t32;

    // 0x14230db5f: imul r9, rsi
    r9 = t33;

    // 0x14230db63: xor r9, rax
    r9 = t34;

    // 0x14230db70: xor rsi, r9
    rsi = t35;

    // 0x14230db81: mov r9, rdx
    r9 = v3225;

    // 0x14230db84: xor r9, r8
    r9 = t36;

    // 0x14230db87: imul r9, r8
    r9 = t37;

    // 0x14230db8b: mov rcx, r9
    rcx = v3363;

    // 0x14230db8e: shr rcx, 0x3c
    rcx = t38;

    // 0x14230db92: mov r10, r9
    r10 = v3363;

    // 0x14230db95: shr r10, 0x20
    r10 = t39;

    // 0x14230db99: shr r10, cl
    r10 = t40;

    // 0x14230db9c: xor r10, r9
    r10 = t41;

    // 0x14230db9f: imul r10, r8
    r10 = t42;

    // 0x14230dba3: xor r10, rax
    r10 = t43;

    // 0x14230dbb4: xor rcx, r10
    rcx = t44;

    // 0x14230dbb7: or rcx, rsi
    rcx = t45;

    // 0x14230dbba: sete bl
    rbx = t46;

    // 0x14230dbc7: mov r8, rdx
    r8 = v3225;

    // 0x14230dbca: xor r8, rsi
    r8 = t47;

    // 0x14230dbcd: imul r8, rsi
    r8 = t48;

    // 0x14230dbd1: mov rcx, r8
    rcx = v3450;

    // 0x14230dbd4: shr rcx, 0x3c
    rcx = t49;

    // 0x14230dbd8: mov r9, r8
    r9 = v3450;

    // 0x14230dbdb: shr r9, 0x20
    r9 = t50;

    // 0x14230dbdf: shr r9, cl
    r9 = t51;

    // 0x14230dbe2: xor r9, r8
    r9 = t52;

    // 0x14230dbe5: imul r9, rsi
    r9 = t53;

    // 0x14230dbed: and bl, dil
    rbx = t54;

    // 0x14230dbf0: xor r9, rax
    r9 = t55;

    // 0x14230dc02: sete sil
    rsi = t56;

    // 0x14230dc06: mov r10, rsi
    r10 = v3532;

    // 0x14230dc09: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14230dc1b: mov r9, rax
    r9 = v3536;

    // 0x14230dc1e: xor r9, rsi
    r9 = t57;

    // 0x14230dc21: imul r9, rsi
    r9 = t58;

    // 0x14230dc25: mov rcx, r9
    rcx = v3549;

    // 0x14230dc28: shr rcx, 0x3c
    rcx = t59;

    // 0x14230dc2c: mov r8, r9
    r8 = v3549;

    // 0x14230dc2f: shr r8, 0x20
    r8 = t60;

    // 0x14230dc33: shr r8, cl
    r8 = t61;

    // 0x14230dc36: movzx ecx, bl
    rcx = t62;

    // 0x14230dc39: and r10d, ecx
    r10 = t63;

    // 0x14230dc3c: mov r15, r10
    r15 = v3583;

    // 0x14230dc46: xor r8, r9
    r8 = t64;

    // 0x14230dc49: imul r8, rsi
    r8 = t65;

    // 0x14230dc57: mov r9, rax
    r9 = v3536;

    // 0x14230dc5a: xor r9, rsi
    r9 = t66;

    // 0x14230dc5d: imul r9, rsi
    r9 = t67;

    // 0x14230dc61: mov rcx, r9
    rcx = v3625;

    // 0x14230dc64: shr rcx, 0x3c
    rcx = t68;

    // 0x14230dc68: mov rdx, r9
    rdx = v3625;

    // 0x14230dc6b: shr rdx, 0x20
    rdx = t69;

    // 0x14230dc6f: shr rdx, cl
    rdx = t70;

    // 0x14230dc72: xor rdx, r9
    rdx = t71;

    // 0x14230dc75: imul rdx, rsi
    rdx = t72;

    // 0x14230dc79: xor r8, rdx
    r8 = t73;

    // 0x14230dc88: xor r9, r8
    r9 = t74;

    // 0x14230dc8b: setne cl
    rcx = t75;

    // 0x14230dc9c: mov r10, rax
    r10 = v3536;

    // 0x14230dca6: xor r10, r8
    r10 = t76;

    // 0x14230dca9: imul r10, r8
    r10 = t77;

    // 0x14230dcad: mov rcx, r10
    rcx = v3723;

    // 0x14230dcb0: shr rcx, 0x3c
    rcx = t78;

    // 0x14230dcb4: mov r11, r10
    r11 = v3723;

    // 0x14230dcb7: shr r11, 0x20
    r11 = t79;

    // 0x14230dcbb: shr r11, cl
    r11 = t80;

    // 0x14230dcbe: xor r11, r10
    r11 = t81;

    // 0x14230dcc1: imul r11, r8
    r11 = t82;

    // 0x14230dcc5: xor r11, rdx
    r11 = t83;

    // 0x14230dcd9: xor rcx, r11
    rcx = t84;

    // 0x14230dcdc: setne r8b
    r8 = t85;

    // 0x14230dce0: or rcx, r9
    rcx = t86;

    // 0x14230dce3: sete bl
    rbx = t87;

    // 0x14230dcf0: mov r10, rax
    r10 = v3536;

    // 0x14230dcf3: xor r10, r9
    r10 = t88;

    // 0x14230dcf6: imul r10, r9
    r10 = t89;

    // 0x14230dcfa: mov rcx, r10
    rcx = v3819;

    // 0x14230dcfd: shr rcx, 0x3c
    rcx = t90;

    // 0x14230dd01: mov r11, r10
    r11 = v3819;

    // 0x14230dd04: shr r11, 0x20
    r11 = t91;

    // 0x14230dd08: shr r11, cl
    r11 = t92;

    // 0x14230dd0b: xor r11, r10
    r11 = t93;

    // 0x14230dd0e: imul r11, r9
    r11 = t94;

    // 0x14230dd12: and bl, dil
    rbx = t95;

    // 0x14230dd15: xor r11, rdx
    r11 = t96;

    // 0x14230dd28: setne r9b
    r9 = t97;

    // 0x14230dd31: sete dil
    rdi = t98;

    // 0x14230dd35: movzx ecx, bl
    rcx = t99;

    // 0x14230dd38: and edi, ecx
    rdi = t100;

    // 0x14230dd41: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14230dd53: mov rbx, rdx
    rbx = v3919;

    // 0x14230dd56: xor rbx, r11
    rbx = t101;

    // 0x14230dd59: imul rbx, r11
    rbx = t102;

    // 0x14230dd5d: mov rcx, rbx
    rcx = v3932;

    // 0x14230dd60: shr rcx, 0x3c
    rcx = t103;

    // 0x14230dd64: mov r10, rbx
    r10 = v3932;

    // 0x14230dd67: shr r10, 0x20
    r10 = t104;

    // 0x14230dd6b: shr r10, cl
    r10 = t105;

    // 0x14230dd6e: xor r10, rbx
    r10 = t106;

    // 0x14230dd7b: mov rax, rdx
    rax = v3919;

    // 0x14230dd7e: xor rax, rbx
    rax = t107;

    // 0x14230dd81: imul rax, rbx
    rax = t108;

    // 0x14230dd85: mov rcx, rax
    rcx = v3979;

    // 0x14230dd88: shr rcx, 0x3c
    rcx = t109;

    // 0x14230dd8c: mov rsi, rax
    rsi = v3979;

    // 0x14230dd8f: shr rsi, 0x20
    rsi = t110;

    // 0x14230dd93: shr rsi, cl
    rsi = t111;

    // 0x14230dd96: imul r10, r11
    r10 = t112;

    // 0x14230dd9a: xor rsi, rax
    rsi = t113;

    // 0x14230dd9d: imul rsi, rbx
    rsi = t114;

    // 0x14230dda1: xor r10, rsi
    r10 = t115;

    // 0x14230ddae: mov rbx, rdx
    rbx = v3919;

    // 0x14230ddb5: xor rbx, r11
    rbx = t116;

    // 0x14230ddb8: imul rbx, r11
    rbx = t117;

    // 0x14230ddbc: mov rcx, rbx
    rcx = v4052;

    // 0x14230ddbf: shr rcx, 0x3c
    rcx = t118;

    // 0x14230ddc3: mov r14, rbx
    r14 = v4052;

    // 0x14230ddc6: shr r14, 0x20
    r14 = t119;

    // 0x14230ddca: shr r14, cl
    r14 = t120;

    // 0x14230ddd7: xor rcx, r10
    rcx = t121;

    // 0x14230ddda: xor r14, rbx
    r14 = t122;

    // 0x14230dddd: imul r14, r11
    r14 = t123;

    // 0x14230dde8: xor r14, rsi
    r14 = t124;

    // 0x14230ddf5: xor r10, r14
    r10 = t125;

    // 0x14230ddf8: or r10, rcx
    r10 = t126;

    // 0x14230de05: xor rdx, r11
    rdx = t127;

    // 0x14230de08: imul rdx, r11
    rdx = t128;

    // 0x14230de0c: mov rcx, rdx
    rcx = v4144;

    // 0x14230de0f: shr rcx, 0x3c
    rcx = t129;

    // 0x14230de13: mov r14, rdx
    r14 = v4144;

    // 0x14230de16: shr r14, 0x20
    r14 = t130;

    // 0x14230de1a: shr r14, cl
    r14 = t131;

    // 0x14230de1d: xor r14, rdx
    r14 = t132;

    // 0x14230de20: imul r14, r11
    r14 = t133;

    // 0x14230de24: xor r14, rsi
    r14 = t134;

    // 0x14230de31: xor rcx, r14
    rcx = t135;

    // 0x14230de37: mov r11, qword ptr [rbp - 0x38]
    r11 = v2792;

    // 0x14230de3e: or rcx, r10
    rcx = t136;

    // 0x14230de46: sete cl
    rcx = t137;

    // 0x14230de49: and ecx, r13d
    rcx = t138;

    // 0x14230de50: or r15, rdi
    r15 = t139;

    // 0x14230de5d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2951;

    // 0x14230de6f: mov r10, rdx
    r10 = v4263;

    // 0x14230de72: or r10, rcx
    r10 = t140;

    // 0x14230de75: mov rdx, rcx
    rdx = v4223;

    // 0x14230de7c: or r10, r15
    r10 = t141;

    // 0x14230de90: imul rcx, r10
    rcx = t142;

    // 0x14230de9e: add r10, rcx
    r10 = t143;

    // 0x14230deb0: or r8, rax
    r8 = t144;

    // 0x14230deb3: or r8, r9
    r8 = t145;

    // 0x14230deb6: or r8, qword ptr [rbp - 0x28]
    r8 = t146;

    // 0x14230deba: or r8, rdx
    r8 = t147;

    // 0x14230dec7: imul rcx, r8
    rcx = t148;

    // 0x14230ded5: add rax, rcx
    rax = t149;

    // 0x14230dedf: imul r10, qword ptr [r12 + 0x50]
    r10 = t150;

    // 0x14230defc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14230df04: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14230df10: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14230df28: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14230df30: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14230df3f: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14230df47: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14230df60: mov rax, qword ptr [rbp - 8]
    rax = v2900;

    // 0x14230df72: mov rdx, rcx
    rdx = v4541;

    // 0x14230df75: mov rdi, rcx
    rdi = v4541;

    // 0x14230df78: xor rdx, rax
    rdx = v4543;

    // 0x14230df7f: mov rcx, rdx
    rcx = v4556;

    // 0x14230df86: mov rbx, rdx
    rbx = v4556;

    // 0x14230df9a: mov r8, rdi
    r8 = v4547;

    // 0x14230df9d: xor r8, rsi
    r8 = v4585;

    // 0x14230dfa4: mov rcx, r8
    rcx = v4596;

    // 0x14230dfab: mov r9, r8
    r9 = v4596;

    // 0x14230dfdd: mov rdx, rdi
    rdx = v4547;

    // 0x14230dfe0: mov r9, rdi
    r9 = v4547;

    // 0x14230dfea: xor rdx, rax
    rdx = v4663;

    // 0x14230dff1: mov rcx, rdx
    rcx = v4687;

    // 0x14230dff8: mov rsi, rdx
    rsi = v4687;

    // 0x14230e009: mov rdi, rbx
    rdi = v4632;

    // 0x14230e02a: mov r12, r11
    r12 = v4202;

    // 0x14230e030: mov rax, r10
    rax = v4507;

    // 0x14230e041: mov rdx, rsi
    rdx = v4788;

    // 0x14230e047: mov r11, r10
    r11 = v4507;

    // 0x14230e059: or rcx, r8
    rcx = v4656;

    // 0x14230e069: xor r9, r8
    r9 = v4828;

    // 0x14230e070: mov rcx, r9
    rcx = v4837;

    // 0x14230e077: mov r10, r9
    r10 = v4837;

    // 0x14230e0a9: imul rcx, r8
    rcx = v4905;

    // 0x14230e0ca: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2969;

    // 0x14230e0ce: imul rax, rcx
    rax = v4929;

    // 0x14230e0f9: imul rdx, r8
    rdx = v4997;

    // 0x14230e106: imul rax, rcx
    rax = v5028;

    // 0x14230e10a: mov rdx, rcx
    rdx = v4964;

    // 0x14230e131: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2836;

    // 0x14230e13b: imul rsi, r8
    rsi = v5103;

    // 0x14230e142: imul rax, rdx
    rax = v5115;

    // 0x14230e16f: imul rdx, r13
    rdx = v5162;

    // 0x14230e17b: mov rax, r14
    rax = v4522;

    // 0x14230e182: mov r11, r14
    r11 = v4522;

    // 0x14230e196: mov r8, rdi
    r8 = v5236;

    // 0x14230e1a8: add r8, rcx
    r8 = v5249;

    // 0x14230e1b2: mov r13, rcx
    r13 = v5272;

    // 0x14230e1b9: add r13, r8
    r13 = v5264;

    // 0x14230e1d6: mov rbx, r13
    rbx = v5285;

    // 0x14230e1dc: mov r14, r13
    r14 = v5285;

    // 0x14230e1df: add r13, rdx
    r13 = v5309;

    // 0x14230e1e2: add rbx, rbx
    rbx = v5313;

    // 0x14230e1e5: mov r9, r13
    r9 = v5322;

    // 0x14230e1e8: sub r13, rbx
    r13 = v5322;

    // 0x14230e228: mov r11, qword ptr [rbp - 0x70]
    r11 = v4522;

    // 0x14230e244: mov r11, r12
    r11 = v5302;

    // 0x14230e2a9: mov rax, qword ptr [rbp - 0x28]
    rax = v4769;

    // 0x14230e2c0: imul rcx, qword ptr [rbp - 0x40]
    rcx = v5635;

    // 0x14230e2f4: mov rsi, r9
    rsi = v5560;

    // 0x14230e2f7: xor rsi, rax
    rsi = v5686;

    // 0x14230e2fe: mov rcx, rsi
    rcx = v5697;

    // 0x14230e305: mov rdx, rsi
    rdx = v5697;

    // 0x14230e319: mov r8, r9
    r8 = v5560;

    // 0x14230e31c: mov r10, r9
    r10 = v5560;

    // 0x14230e31f: xor r8, rdi
    r8 = v5726;

    // 0x14230e326: mov rcx, r8
    rcx = v5739;

    // 0x14230e32d: mov r9, r8
    r9 = v5739;

    // 0x14230e35f: mov rdi, r10
    rdi = v5730;

    // 0x14230e362: xor rdi, rsi
    rdi = v5807;

    // 0x14230e369: mov rcx, rdi
    rcx = v5818;

    // 0x14230e370: mov r8, rdi
    r8 = v5818;

    // 0x14230e39b: mov r8, r10
    r8 = v5730;

    // 0x14230e3a5: xor r8, rsi
    r8 = v5874;

    // 0x14230e3ac: mov rcx, r8
    rcx = v5896;

    // 0x14230e3b3: mov r9, r8
    r9 = v5896;

    // 0x14230e3e7: mov r8, r10
    r8 = v5730;

    // 0x14230e3ea: xor r8, rdi
    r8 = v5968;

    // 0x14230e3f1: mov rcx, r8
    rcx = v5979;

    // 0x14230e3f8: mov r9, r8
    r9 = v5979;

    // 0x14230e423: mov r8, rcx
    r8 = v6040;

    // 0x14230e430: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4547;

    // 0x14230e437: xor rsi, rdx
    rsi = v6049;

    // 0x14230e43e: mov rcx, rsi
    rcx = v6060;

    // 0x14230e445: mov rdi, rsi
    rdi = v6060;

    // 0x14230e462: mov r14, r8
    r14 = v6047;

    // 0x14230e469: mov rcx, rdi
    rcx = v6100;

    // 0x14230e46c: sub rcx, rax
    rcx = v6135;

    // 0x14230e47c: imul rsi, qword ptr [rbp - 8]
    rsi = v6147;

    // 0x14230e48b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3225;

    // 0x14230e48f: xor rdi, rdx
    rdi = t151;

    // 0x14230e492: imul rdi, rdx
    rdi = t152;

    // 0x14230e496: mov rcx, rdi
    rcx = v6170;

    // 0x14230e499: shr rcx, 0x3c
    rcx = t153;

    // 0x14230e49d: mov r8, rdi
    r8 = v6170;

    // 0x14230e4a0: shr r8, 0x20
    r8 = t154;

    // 0x14230e4a4: shr r8, cl
    r8 = t155;

    // 0x14230e4a7: add rsi, rax
    rsi = v6155;

    // 0x14230e4aa: xor r8, rdi
    r8 = t156;

    // 0x14230e4ad: imul r8, rdx
    r8 = t157;

    // 0x14230e4b1: xor r8, qword ptr [rbp - 0x60]
    r8 = t158;

    // 0x14230e4c6: mov rax, qword ptr [rbp - 0x10]
    rax = v2951;

    // 0x14230e4ca: imul rdi, rax
    rdi = v6238;

    // 0x14230e4d2: mov rax, r8
    rax = v6218;

    // 0x14230e4d5: sub rax, rdx
    rax = t159;

    // 0x14230e4e2: add r8, rax
    r8 = t160;

    // 0x14230e4ef: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3536;

    // 0x14230e4f6: xor r9, rax
    r9 = t161;

    // 0x14230e4f9: imul r9, rax
    r9 = t162;

    // 0x14230e4fd: mov rcx, r9
    rcx = v6285;

    // 0x14230e500: shr rcx, 0x3c
    rcx = t163;

    // 0x14230e504: mov r10, r9
    r10 = v6285;

    // 0x14230e507: shr r10, 0x20
    r10 = t164;

    // 0x14230e50b: shr r10, cl
    r10 = t165;

    // 0x14230e50e: xor r10, r9
    r10 = t166;

    // 0x14230e511: imul r10, rax
    r10 = t167;

    // 0x14230e515: xor r10, qword ptr [rbp - 0x58]
    r10 = t168;

    // 0x14230e51d: imul r8, qword ptr [rbp - 0xa8]
    r8 = t169;

    // 0x14230e525: mov rcx, r10
    rcx = v6325;

    // 0x14230e528: sub rcx, rsi
    rcx = t170;

    // 0x14230e52b: sub rcx, rdi
    rcx = t171;

    // 0x14230e52e: sub rcx, r8
    rcx = t172;

    // 0x14230e53b: add rax, rcx
    rax = t173;

    // 0x14230e53e: imul rax, qword ptr [rbp - 0xb0]
    rax = t174;

    // 0x14230e546: lea r11, [r8 + rax]
    r11 = t175;

    // 0x14230e554: sub r10, r11
    r10 = t176;

    // 0x14230e557: sub r10, rdx
    r10 = t177;

    // 0x14230e564: mov r13, qword ptr [rbp - 0x80]
    r13 = v3919;

    // 0x14230e568: mov rbx, r13
    rbx = v6409;

    // 0x14230e56b: xor rbx, r9
    rbx = t178;

    // 0x14230e56e: imul rbx, r9
    rbx = t179;

    // 0x14230e572: mov rcx, rbx
    rcx = v6420;

    // 0x14230e575: shr rcx, 0x3c
    rcx = t180;

    // 0x14230e579: mov r15, rbx
    r15 = v6420;

    // 0x14230e57c: shr r15, 0x20
    r15 = t181;

    // 0x14230e580: shr r15, cl
    r15 = t182;

    // 0x14230e583: xor r15, rbx
    r15 = t183;

    // 0x14230e586: imul r15, r9
    r15 = t184;

    // 0x14230e58a: xor r15, qword ptr [rbp - 0xd8]
    r15 = t185;

    // 0x14230e595: mov rcx, r15
    rcx = v6460;

    // 0x14230e598: sub rcx, rsi
    rcx = t186;

    // 0x14230e59b: sub rcx, rdi
    rcx = t187;

    // 0x14230e59e: sub rcx, r8
    rcx = t188;

    // 0x14230e5a1: sub rcx, rax
    rcx = t189;

    // 0x14230e5a4: mov r8, qword ptr [rbp - 0x68]
    r8 = v4259;

    // 0x14230e5a8: imul r10, r8
    r10 = v6399;

    // 0x14230e5ac: sub rcx, r10
    rcx = t190;

    // 0x14230e5b9: add rax, rcx
    rax = t191;

    // 0x14230e5c0: add rdx, r11
    rdx = t192;

    // 0x14230e5c3: add rdx, r10
    rdx = t193;

    // 0x14230e5d0: add rcx, rdx
    rcx = t194;

    // 0x14230e5d3: mov rsi, rcx
    rsi = v6562;

    // 0x14230e5d6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2792;

    // 0x14230e5e2: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5730;

    // 0x14230e5e9: mov rdx, r15
    rdx = v6591;

    // 0x14230e5ef: mov r9, qword ptr [rbp - 0x78]
    r9 = v4223;

    // 0x14230e5f3: imul rax, r9
    rax = t195;

    // 0x14230e5f7: add rsi, rax
    rsi = t196;

    // 0x14230e608: mov rax, qword ptr [rbp - 0xd0]
    rax = v4468;

    // 0x14230e60f: imul rcx, rax
    rcx = t197;

    // 0x14230e613: sub rcx, rdx
    rcx = v6631;

    // 0x14230e616: mov rsi, r14
    rsi = v6122;

    // 0x14230e619: or rsi, qword ptr [rbp - 8]
    rsi = v4898;

    // 0x14230e61d: imul rcx, rsi
    rcx = v6635;

    // 0x14230e621: add rcx, rdx
    rcx = v6652;

    // 0x14230e631: mov rdx, r14
    rdx = v6666;

    // 0x14230e634: sub rdx, rcx
    rdx = t198;

    // 0x14230e641: add rdx, rdi
    rdx = t199;

    // 0x14230e644: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6685;

    // 0x14230e649: sub rax, rcx
    rax = t200;

    // 0x14230e64c: sub rax, rdx
    rax = t201;

    // 0x14230e64f: sub r13, rcx
    r13 = t202;

    // 0x14230e652: sub r13, rdx
    r13 = t203;

    // 0x14230e655: add rdx, rcx
    rdx = t204;

    // 0x14230e658: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4241;

    // 0x14230e65f: imul rcx, rax
    rcx = t205;

    // 0x14230e663: sub r13, rcx
    r13 = t206;

    // 0x14230e666: sub rax, rcx
    rax = t207;

    // 0x14230e669: add rdx, rcx
    rdx = t208;

    // 0x14230e66c: imul r13, r8
    r13 = v6743;

    // 0x14230e670: sub rax, r13
    rax = t209;

    // 0x14230e673: add rdx, r13
    rdx = t210;

    // 0x14230e676: imul rax, r9
    rax = t211;

    // 0x14230e67a: add rdx, rax
    rdx = t212;

    // 0x14230e67d: mov rax, qword ptr [rbp - 0xe0]
    rax = v4494;

    // 0x14230e68c: add rcx, rcx
    rcx = v6803;

    // 0x14230e699: mov r10, rdi
    r10 = v6820;

    // 0x14230e69c: sub rdi, rcx
    rdi = v6820;

    // 0x14230e6ac: mov r9, rax
    r9 = v6799;

    // 0x14230e6b3: mov r11, rax
    r11 = v6799;

    // 0x14230e6d2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2673;

    // 0x14230e6d9: mov r8, qword ptr [rbp - 0x20]
    r8 = v6608;

    // 0x14230e704: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4481;

    // 0x14230e70b: imul rdx, rdi
    rdx = t213;

    // 0x14230e70f: sub rdx, r9
    rdx = t214;

    // 0x14230e712: imul rdx, rsi
    rdx = v6977;

    // 0x14230e716: sub rdi, r9
    rdi = t215;

    // 0x14230e719: sub rdi, rdx
    rdi = t216;

    // 0x14230e71c: imul rdi, qword ptr [rbp - 0xf0]
    rdi = t217;

    // 0x14230e724: add rdx, r9
    rdx = t218;

    // 0x14230e727: add rdi, rdx
    rdi = t219;

    // 0x14230e731: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4263;

    // 0x14230e738: or rdx, rsi
    rdx = v7044;

    // 0x14230e73b: mov r11, qword ptr [rbp - 0x90]
    r11 = v4241;

    // 0x14230e742: or rdx, r11
    rdx = t220;

    // 0x14230e74f: mov r8, qword ptr [rbp - 0x80]
    r8 = v3919;

    // 0x14230e753: imul rdi, r8
    rdi = t221;

    // 0x14230e757: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4547;

    // 0x14230e75e: sub r8, rbx
    r8 = v7064;

    // 0x14230e761: imul r8, rdx
    r8 = t222;

    // 0x14230e765: mov r10, qword ptr [rbp - 0x78]
    r10 = v4223;

    // 0x14230e769: or rdx, r10
    rdx = t223;

    // 0x14230e76c: imul rax, rdx
    rax = t224;

    // 0x14230e770: add rax, r9
    rax = t225;

    // 0x14230e777: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4425;

    // 0x14230e782: sub rdi, rbx
    rdi = v7066;

    // 0x14230e785: sub rdi, r8
    rdi = t226;

    // 0x14230e788: imul rdi, r10
    rdi = t227;

    // 0x14230e78c: add rdi, r8
    rdi = t228;

    // 0x14230e78f: add rdi, rbx
    rdi = v7149;

    // 0x14230e799: mov rdi, r15
    rdi = v6591;

    // 0x14230e7b7: or r15, rdi
    r15 = v7219;

    // 0x14230e7ba: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4509;

    // 0x14230e7c1: sub rcx, r15
    rcx = v7233;

    // 0x14230e7c4: imul rcx, rdx
    rcx = t229;

    // 0x14230e7c8: add rcx, r15
    rcx = v7243;

    // 0x14230e7dc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2792;

    // 0x14230e7e3: mov r9, qword ptr [rbp - 0x70]
    r9 = v4522;

    // 0x14230e7f7: imul rsi, r9
    rsi = v7289;

    // 0x14230e7fe: mov r8, r14
    r8 = v6666;

    // 0x14230e811: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7321;

    // 0x14230e81f: mov rax, r11
    rax = v7053;

    // 0x14230e822: imul rax, r9
    rax = t230;

    // 0x14230e829: sub r12, rax
    r12 = t231;

    // 0x14230e82c: add r12, rdx
    r12 = t232;

    // 0x14230e82f: sub r9, rax
    r9 = t233;

    // 0x14230e832: add rcx, rax
    rcx = t234;

    // 0x14230e835: mov r15, qword ptr [rbp - 0x68]
    r15 = v4259;

    // 0x14230e839: imul r12, r15
    r12 = v7379;

    // 0x14230e83d: sub r9, r12
    r9 = t235;

    // 0x14230e840: add rcx, r12
    rcx = t236;

    // 0x14230e84d: add rax, rcx
    rax = t237;

    // 0x14230e850: imul r9, r10
    r9 = t238;

    // 0x14230e854: add rax, r9
    rax = t239;

    // 0x14230e85e: mov rax, qword ptr [rbp - 0x110]
    rax = v4440;

    // 0x14230e890: or rax, qword ptr [rbp - 0x120]
    rax = v4357;

    // 0x14230e897: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3005;

    // 0x14230e89e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3536;

    // 0x14230e8a5: sub rdi, rcx
    rdi = t240;

    // 0x14230e8a8: or rax, r10
    rax = t241;

    // 0x14230e8ab: mov r12, r10
    r12 = v7084;

    // 0x14230e8ae: mov rbx, r11
    rbx = v7053;

    // 0x14230e8b1: or rax, r11
    rax = t242;

    // 0x14230e8b4: imul rax, rdi
    rax = t243;

    // 0x14230e8b8: add rax, rcx
    rax = t244;

    // 0x14230e8cc: mov rax, qword ptr [rbp - 0x118]
    rax = v4524;

    // 0x14230e8d3: imul r10, rax
    r10 = t245;

    // 0x14230e8d7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5564;

    // 0x14230e8db: sub rax, rsi
    rax = v7564;

    // 0x14230e8e8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6047;

    // 0x14230e902: add rsi, rdi
    rsi = v7594;

    // 0x14230e905: sub r10, rsi
    r10 = v7566;

    // 0x14230e908: imul r10, qword ptr [rbp - 8]
    r10 = v7606;

    // 0x14230e90d: sub r14, rsi
    r14 = v6666;

    // 0x14230e910: sub r14, r10
    r14 = t246;

    // 0x14230e91d: add r14, r11
    r14 = t247;

    // 0x14230e920: add rdi, r10
    rdi = v7614;

    // 0x14230e923: sub rax, rdi
    rax = t248;

    // 0x14230e926: mov r11, qword ptr [rbp - 0x98]
    r11 = v2836;

    // 0x14230e92d: sub r11, rsi
    r11 = v7660;

    // 0x14230e933: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2951;

    // 0x14230e937: imul r14, rdi
    r14 = v7636;

    // 0x14230e93b: sub rax, r14
    rax = t249;

    // 0x14230e93e: imul rbx, rax
    rbx = t250;

    // 0x14230e942: sub r11, r10
    r11 = t251;

    // 0x14230e945: sub r11, r14
    r11 = t252;

    // 0x14230e948: sub r11, rbx
    r11 = t253;

    // 0x14230e955: add rdx, r11
    rdx = t254;

    // 0x14230e958: add r10, rsi
    r10 = v7614;

    // 0x14230e95b: add r10, r14
    r10 = t255;

    // 0x14230e95e: sub rax, rbx
    rax = t256;

    // 0x14230e961: add r10, rbx
    r10 = t257;

    // 0x14230e964: imul rdx, r15
    rdx = v7722;

    // 0x14230e968: sub rax, rdx
    rax = t258;

    // 0x14230e96b: add r10, rdx
    r10 = t259;

    // 0x14230e96e: mov r15, r12
    r15 = v7528;

    // 0x14230e971: imul rax, r12
    rax = t260;

    // 0x14230e975: add r10, rax
    r10 = t261;

    // 0x14230e978: mov r11, r13
    r11 = v6905;

    // 0x14230e98f: mov r12, qword ptr [rbp - 0x30]
    r12 = v4455;

    // 0x14230e993: mov r9, qword ptr [rbp - 0x50]
    r9 = v6100;

    // 0x14230e99b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4800;

    // 0x14230e9a2: mov rsi, r14
    rsi = v7825;

    // 0x14230e9ab: imul rax, rdi
    rax = v7837;

    // 0x14230e9b2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6218;

    // 0x14230e9b6: sub rdi, r9
    rdi = t262;

    // 0x14230e9c3: add rsi, rdi
    rsi = t263;

    // 0x14230e9c6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3583;

    // 0x14230e9cd: imul rsi, r13
    rsi = t264;

    // 0x14230e9d5: mov rbx, r9
    rbx = v7849;

    // 0x14230e9d8: add rdi, rsi
    rdi = t265;

    // 0x14230e9e5: sub r9, rdi
    r9 = t266;

    // 0x14230e9e8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6460;

    // 0x14230e9ec: sub rdx, rbx
    rdx = t267;

    // 0x14230e9ef: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3901;

    // 0x14230e9f6: imul r9, rbx
    r9 = t268;

    // 0x14230e9fa: sub rdx, rsi
    rdx = t269;

    // 0x14230e9fd: sub rdx, r9
    rdx = t270;

    // 0x14230ea0a: add rdi, rdx
    rdi = t271;

    // 0x14230ea10: add rax, rsi
    rax = t272;

    // 0x14230ea13: add rax, r9
    rax = t273;

    // 0x14230ea20: add rdx, rax
    rdx = t274;

    // 0x14230ea23: imul rdi, r15
    rdi = t275;

    // 0x14230ea27: add rdx, rdi
    rdx = t276;

    // 0x14230ea31: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4769;

    // 0x14230ea45: add rcx, r14
    rcx = v7825;

    // 0x14230ea58: imul rax, rbx
    rax = t277;

    // 0x14230ea5c: add rsi, rax
    rsi = t278;

    // 0x14230ea84: add rax, qword ptr [rbp - 0x60]
    rax = t279;

    // 0x14230ea99: add rax, r8
    rax = v8115;

    // 0x14230ea9c: imul rax, qword ptr [rbp - 8]
    rax = v8117;

    // 0x14230eab1: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8139;

    // 0x14230eac6: imul rsi, r13
    rsi = t280;

    // 0x14230eaca: sub r8, rsi
    r8 = t281;

    // 0x14230ead7: add rdi, r8
    rdi = t282;

    // 0x14230eada: imul rdi, rbx
    rdi = t283;

    // 0x14230eade: sub r8, rdi
    r8 = t284;

    // 0x14230eaeb: add r9, r8
    r9 = t285;

    // 0x14230eaee: imul r9, qword ptr [rbp - 0x68]
    r9 = v8205;

    // 0x14230eaf3: sub r8, r9
    r8 = t286;

    // 0x14230eb00: add r10, r8
    r10 = t287;

    // 0x14230eb03: imul r10, r15
    r10 = t288;

    // 0x14230eb0d: add rcx, rsi
    rcx = t289;

    // 0x14230eb10: add rcx, rdi
    rcx = t290;

    // 0x14230eb13: add rcx, r9
    rcx = t291;

    // 0x14230eb16: add rcx, r10
    rcx = t292;

    // 0x14230eb23: add rax, rcx
    rax = t293;

    // 0x14230eb26: add rax, qword ptr [rbp - 0x20]
    rax = t294;

    // 0x14230eb2a: mov r12, r11
    r12 = v7796;

    // 0x14230eb34: pop rbp
    rbp = v2057;

    // 0x14046468d: mov rsp, r12
    rsp = v8305;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6791;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7017;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7097;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7116;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7157;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7247;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7439;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7458;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7543;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7788;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046469d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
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
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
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
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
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
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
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

    // 0x1404694f4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140222bb0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140222bc1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14230d9b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14230d9e3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x685088ce69837495;

    // 0x14230d9f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x685088ce69837496;

    // 0x14230da0e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2840;

    // 0x14230da29: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2836;

    // 0x14230da33: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2900;

    // 0x14230da44: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xd1;
    *(uint8_t*)0x7fff001fedfe = 0x82;
    *(uint8_t*)0x7fff001fedfd = 0x48;
    *(uint8_t*)0x7fff001fedfc = 0xba;
    *(uint8_t*)0x7fff001fedfb = 0x2a;
    *(uint8_t*)0x7fff001fedfa = 0xf5;
    *(uint8_t*)0x7fff001fedf9 = 0x59;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x14230da48: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x26dfd0e965ab3f7e;

    // 0x14230da54: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2951;

    // 0x14230da8c: lea eax, [r10 + rcx]
    *(bytes<0>*)<sym> = t379;

    // 0x14230da90: and eax, esi
    *(bytes<0>*)<sym> = t380;

    // 0x14230da98: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t381;
    *(uint8_t*)0x7fff001fed0e = t382;
    *(uint8_t*)0x7fff001fed0d = t383;
    *(uint8_t*)0x7fff001fed0c = t384;
    *(uint8_t*)0x7fff001fed0b = t385;
    *(uint8_t*)0x7fff001fed0a = t386;
    *(uint8_t*)0x7fff001fed09 = t387;
    *(uint64_t*)0x7fff001fed08 = v3005;

    // 0x14230dab2: cmp r9d, eax
    *(bytes<0>*)<sym> = t388;

    // 0x14230dab8: add r8d, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x14230dabb: add r10d, r8d
    *(bytes<0>*)<sym> = t390;

    // 0x14230dabe: and esi, r10d
    *(bytes<0>*)<sym> = t391;

    // 0x14230dad3: add ecx, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x14230dad9: cmp r11d, esi
    *(bytes<0>*)<sym> = t393;

    // 0x14230dae2: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t394;

    // 0x14230daed: and esi, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x14230daef: or esi, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x14230daf2: add esi, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x14230db7d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t398;
    *(uint8_t*)0x7fff001fee16 = t399;
    *(uint8_t*)0x7fff001fee15 = t400;
    *(uint8_t*)0x7fff001fee14 = t401;
    *(uint8_t*)0x7fff001fee13 = t402;
    *(uint8_t*)0x7fff001fee12 = t403;
    *(uint8_t*)0x7fff001fee11 = t404;
    *(uint64_t*)0x7fff001fee10 = v3225;

    // 0x14230dba6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t405;
    *(uint8_t*)0x7fff001fedd6 = t406;
    *(uint8_t*)0x7fff001fedd5 = t407;
    *(uint8_t*)0x7fff001fedd4 = t408;
    *(uint8_t*)0x7fff001fedd3 = t409;
    *(uint8_t*)0x7fff001fedd2 = t410;
    *(uint8_t*)0x7fff001fedd1 = t411;
    *(uint64_t*)0x7fff001fedd0 = v3270;

    // 0x14230dbe9: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2969;

    // 0x14230dbff: cmp r9, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x14230dc36: movzx ecx, bl
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x14230dc39: and r10d, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x14230dc3f: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t416;
    *(uint8_t*)0x7fff001fed8e = t417;
    *(uint8_t*)0x7fff001fed8d = t418;
    *(uint8_t*)0x7fff001fed8c = t419;
    *(uint8_t*)0x7fff001fed8b = t420;
    *(uint8_t*)0x7fff001fed8a = t421;
    *(uint8_t*)0x7fff001fed89 = t422;
    *(uint64_t*)0x7fff001fed88 = v3583;

    // 0x14230dc8e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3688;

    // 0x14230dc9f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t423;
    *(uint8_t*)0x7fff001fed7e = t424;
    *(uint8_t*)0x7fff001fed7d = t425;
    *(uint8_t*)0x7fff001fed7c = t426;
    *(uint8_t*)0x7fff001fed7b = t427;
    *(uint8_t*)0x7fff001fed7a = t428;
    *(uint8_t*)0x7fff001fed79 = t429;
    *(uint64_t*)0x7fff001fed78 = v3536;

    // 0x14230dcc8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t430;
    *(uint8_t*)0x7fff001fedde = t431;
    *(uint8_t*)0x7fff001feddd = t432;
    *(uint8_t*)0x7fff001feddc = t433;
    *(uint8_t*)0x7fff001feddb = t434;
    *(uint8_t*)0x7fff001fedda = t435;
    *(uint8_t*)0x7fff001fedd9 = t436;
    *(uint64_t*)0x7fff001fedd8 = v3661;

    // 0x14230dd25: cmp r11, rcx
    *(bytes<0>*)<sym> = t437;

    // 0x14230dd35: movzx ecx, bl
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x14230dd38: and edi, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x14230dd3a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t441;
    *(uint8_t*)0x7fff001fed86 = t442;
    *(uint8_t*)0x7fff001fed85 = t443;
    *(uint8_t*)0x7fff001fed84 = t444;
    *(uint8_t*)0x7fff001fed83 = t445;
    *(uint8_t*)0x7fff001fed82 = t446;
    *(uint8_t*)0x7fff001fed81 = t447;
    *(uint64_t*)0x7fff001fed80 = v3901;

    // 0x14230ddb1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t448;
    *(uint8_t*)0x7fff001fedb6 = t449;
    *(uint8_t*)0x7fff001fedb5 = t450;
    *(uint8_t*)0x7fff001fedb4 = t451;
    *(uint8_t*)0x7fff001fedb3 = t452;
    *(uint8_t*)0x7fff001fedb2 = t453;
    *(uint8_t*)0x7fff001fedb1 = t454;
    *(uint64_t*)0x7fff001fedb0 = v3919;

    // 0x14230dde1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t455;
    *(uint8_t*)0x7fff001fed5e = t456;
    *(uint8_t*)0x7fff001fed5d = t457;
    *(uint8_t*)0x7fff001fed5c = t458;
    *(uint8_t*)0x7fff001fed5b = t459;
    *(uint8_t*)0x7fff001fed5a = t460;
    *(uint8_t*)0x7fff001fed59 = t461;
    *(uint64_t*)0x7fff001fed58 = v4019;

    // 0x14230de49: and ecx, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x14230de4c: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2947;

    // 0x14230de53: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t463;
    *(uint8_t*)0x7fff001feda6 = t464;
    *(uint8_t*)0x7fff001feda5 = t465;
    *(uint8_t*)0x7fff001feda4 = t466;
    *(uint8_t*)0x7fff001feda3 = t467;
    *(uint8_t*)0x7fff001feda2 = t468;
    *(uint8_t*)0x7fff001feda1 = t469;
    *(uint64_t*)0x7fff001feda0 = v4241;

    // 0x14230de64: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4263;

    // 0x14230de6b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4259;

    // 0x14230de78: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t470;
    *(uint8_t*)0x7fff001fedbe = t471;
    *(uint8_t*)0x7fff001fedbd = t472;
    *(uint8_t*)0x7fff001fedbc = t473;
    *(uint8_t*)0x7fff001fedbb = t474;
    *(uint8_t*)0x7fff001fedba = t475;
    *(uint8_t*)0x7fff001fedb9 = t476;
    *(uint64_t*)0x7fff001fedb8 = v4223;

    // 0x14230de7f: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t477;
    *(uint8_t*)0x7fff001fed46 = t478;
    *(uint8_t*)0x7fff001fed45 = t479;
    *(uint8_t*)0x7fff001fed44 = t480;
    *(uint8_t*)0x7fff001fed43 = t481;
    *(uint8_t*)0x7fff001fed42 = t482;
    *(uint8_t*)0x7fff001fed41 = t483;
    *(uint64_t*)0x7fff001fed40 = v4314;

    // 0x14230dea9: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4357;

    // 0x14230ded8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x14230dee5: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t484;
    *(uint8_t*)0x7fff001fed3e = t485;
    *(uint8_t*)0x7fff001fed3d = t486;
    *(uint8_t*)0x7fff001fed3c = t487;
    *(uint8_t*)0x7fff001fed3b = t488;
    *(uint8_t*)0x7fff001fed3a = t489;
    *(uint8_t*)0x7fff001fed39 = t490;
    *(uint64_t*)0x7fff001fed38 = v4425;

    // 0x14230def5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4440;

    // 0x14230df00: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x7d;
    *(uint8_t*)0x7fff001fee06 = 0x20;
    *(uint8_t*)0x7fff001fee05 = 0x2b;
    *(uint8_t*)0x7fff001fee04 = 0x63;
    *(uint8_t*)0x7fff001fee03 = 0x58;
    *(uint8_t*)0x7fff001fee02 = 0xa4;
    *(uint8_t*)0x7fff001fee01 = 0xea;
    *(uint64_t*)0x7fff001fee00 = v4455;

    // 0x14230df09: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t491;
    *(uint8_t*)0x7fff001fed66 = t492;
    *(uint8_t*)0x7fff001fed65 = t493;
    *(uint8_t*)0x7fff001fed64 = t494;
    *(uint8_t*)0x7fff001fed63 = t495;
    *(uint8_t*)0x7fff001fed62 = t496;
    *(uint8_t*)0x7fff001fed61 = t497;
    *(uint64_t*)0x7fff001fed60 = v4468;

    // 0x14230df15: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t498;
    *(uint8_t*)0x7fff001fed4e = t499;
    *(uint8_t*)0x7fff001fed4d = t500;
    *(uint8_t*)0x7fff001fed4c = t501;
    *(uint8_t*)0x7fff001fed4b = t502;
    *(uint8_t*)0x7fff001fed4a = t503;
    *(uint8_t*)0x7fff001fed49 = t504;
    *(uint64_t*)0x7fff001fed48 = v4481;

    // 0x14230df21: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v4494;

    // 0x14230df38: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t505;
    *(uint8_t*)0x7fff001fed2e = t506;
    *(uint8_t*)0x7fff001fed2d = t507;
    *(uint8_t*)0x7fff001fed2c = t508;
    *(uint8_t*)0x7fff001fed2b = t509;
    *(uint8_t*)0x7fff001fed2a = t510;
    *(uint8_t*)0x7fff001fed29 = t511;
    *(uint64_t*)0x7fff001fed28 = v4509;

    // 0x14230df4f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t512;
    *(uint8_t*)0x7fff001fed1e = t513;
    *(uint8_t*)0x7fff001fed1d = t514;
    *(uint8_t*)0x7fff001fed1c = t515;
    *(uint8_t*)0x7fff001fed1b = t516;
    *(uint8_t*)0x7fff001fed1a = t517;
    *(uint8_t*)0x7fff001fed19 = t518;
    *(uint64_t*)0x7fff001fed18 = v4524;

    // 0x14230dfe3: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4547;

    // 0x14230e00c: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4632;

    // 0x14230e036: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xfe;
    *(uint8_t*)0x7fff001fee0b = 0xbf;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xc2;
    *(uint64_t*)0x7fff001fee08 = v4769;

    // 0x14230e095: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14230e0c0: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v4800;

    // 0x14230e0f5: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4898;

    // 0x14230e17e: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4522;

    // 0x14230e1a4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5249;

    // 0x14230e20e: cmp r13, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14230e24d: cmp qword ptr [rbp - 0x18], r8
    *(bytes<0>*)<sym> = v5249;

    // 0x14230e254: cmp r11, r8
    *(bytes<0>*)<sym> = v5464;

    // 0x14230e272: cmp r9, r14
    *(bytes<0>*)<sym> = v5357;

    // 0x14230e291: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5564;

    // 0x14230e2e6: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x25;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0xb4;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v5665;

    // 0x14230e39e: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5730;

    // 0x14230e416: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfb309aad198a176d;

    // 0x14230e45a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x74;
    *(uint8_t*)0x7fff001fede6 = 0x8f;
    *(uint8_t*)0x7fff001fede5 = 0x1c;
    *(uint8_t*)0x7fff001fede4 = 0x11;
    *(uint8_t*)0x7fff001fede3 = 0xd8;
    *(uint8_t*)0x7fff001fede2 = 0x6d;
    *(uint8_t*)0x7fff001fede1 = 0xbd;
    *(uint64_t*)0x7fff001fede0 = v6100;

    // 0x14230e465: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6047;

    // 0x14230e4b5: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t519;
    *(uint8_t*)0x7fff001fedee = t520;
    *(uint8_t*)0x7fff001feded = t521;
    *(uint8_t*)0x7fff001fedec = t522;
    *(uint8_t*)0x7fff001fedeb = t523;
    *(uint8_t*)0x7fff001fedea = t524;
    *(uint8_t*)0x7fff001fede9 = t525;
    *(uint64_t*)0x7fff001fede8 = v6218;

    // 0x14230e519: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t526;
    *(uint8_t*)0x7fff001fedd6 = t527;
    *(uint8_t*)0x7fff001fedd5 = t528;
    *(uint8_t*)0x7fff001fedd4 = t529;
    *(uint8_t*)0x7fff001fedd3 = t530;
    *(uint8_t*)0x7fff001fedd2 = t531;
    *(uint8_t*)0x7fff001fedd1 = t532;
    *(uint64_t*)0x7fff001fedd0 = v6325;

    // 0x14230e591: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t533;
    *(uint8_t*)0x7fff001fedde = t534;
    *(uint8_t*)0x7fff001feddd = t535;
    *(uint8_t*)0x7fff001feddc = t536;
    *(uint8_t*)0x7fff001feddb = t537;
    *(uint8_t*)0x7fff001fedda = t538;
    *(uint8_t*)0x7fff001fedd9 = t539;
    *(uint64_t*)0x7fff001fedd8 = v6460;

    // 0x14230e5fa: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t540;
    *(uint8_t*)0x7fff001fee16 = t541;
    *(uint8_t*)0x7fff001fee15 = t542;
    *(uint8_t*)0x7fff001fee14 = t543;
    *(uint8_t*)0x7fff001fee13 = t544;
    *(uint8_t*)0x7fff001fee12 = t545;
    *(uint8_t*)0x7fff001fee11 = t546;
    *(uint64_t*)0x7fff001fee10 = v6608;

    // 0x14230e6c6: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14230e6cf: cmp r10, r8
    *(bytes<0>*)<sym> = 0x400;

    // 0x14230e6dd: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001fee47 = t547;
    *(uint8_t*)0x7fff001fee46 = t548;
    *(uint8_t*)0x7fff001fee45 = t549;
    *(uint8_t*)0x7fff001fee44 = t550;
    *(uint8_t*)0x7fff001fee43 = t551;
    *(uint8_t*)0x7fff001fee42 = t552;
    *(uint8_t*)0x7fff001fee41 = t553;
    *(uint64_t*)0x7fff001fee40 = v6907;

    // 0x14230e6e5: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t554;
    *(uint8_t*)0x7fff001fee4e = t555;
    *(uint8_t*)0x7fff001fee4d = t556;
    *(uint8_t*)0x7fff001fee4c = t557;
    *(uint8_t*)0x7fff001fee4b = t558;
    *(uint8_t*)0x7fff001fee4a = t559;
    *(uint8_t*)0x7fff001fee49 = t560;
    *(uint64_t*)0x7fff001fee48 = v6791;

    // 0x14230e72a: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t561;
    *(uint8_t*)0x7fff001fee76 = t562;
    *(uint8_t*)0x7fff001fee75 = t563;
    *(uint8_t*)0x7fff001fee74 = t564;
    *(uint8_t*)0x7fff001fee73 = t565;
    *(uint8_t*)0x7fff001fee72 = t566;
    *(uint8_t*)0x7fff001fee71 = t567;
    *(uint64_t*)0x7fff001fee70 = v7017;

    // 0x14230e773: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t568;
    *(uint8_t*)0x7fff001fee8e = t569;
    *(uint8_t*)0x7fff001fee8d = t570;
    *(uint8_t*)0x7fff001fee8c = t571;
    *(uint8_t*)0x7fff001fee8b = t572;
    *(uint8_t*)0x7fff001fee8a = t573;
    *(uint8_t*)0x7fff001fee89 = t574;
    *(uint64_t*)0x7fff001fee88 = v7097;

    // 0x14230e77e: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t575;
    *(uint8_t*)0x7fff001fee96 = t576;
    *(uint8_t*)0x7fff001fee95 = t577;
    *(uint8_t*)0x7fff001fee94 = t578;
    *(uint8_t*)0x7fff001fee93 = t579;
    *(uint8_t*)0x7fff001fee92 = t580;
    *(uint8_t*)0x7fff001fee91 = t581;
    *(uint64_t*)0x7fff001fee90 = v7116;

    // 0x14230e792: mov qword ptr [r13 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t582;
    *(uint8_t*)0x7fff001feece = t583;
    *(uint8_t*)0x7fff001feecd = t584;
    *(uint8_t*)0x7fff001feecc = t585;
    *(uint8_t*)0x7fff001feecb = t586;
    *(uint8_t*)0x7fff001feeca = t587;
    *(uint8_t*)0x7fff001feec9 = t588;
    *(uint64_t*)0x7fff001feec8 = v7157;

    // 0x14230e7cb: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t589;
    *(uint8_t*)0x7fff001fef2e = t590;
    *(uint8_t*)0x7fff001fef2d = t591;
    *(uint8_t*)0x7fff001fef2c = t592;
    *(uint8_t*)0x7fff001fef2b = t593;
    *(uint8_t*)0x7fff001fef2a = t594;
    *(uint8_t*)0x7fff001fef29 = t595;
    *(uint64_t*)0x7fff001fef28 = v7247;

    // 0x14230e857: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t596;
    *(uint8_t*)0x7fff001fef36 = t597;
    *(uint8_t*)0x7fff001fef35 = t598;
    *(uint8_t*)0x7fff001fef34 = t599;
    *(uint8_t*)0x7fff001fef33 = t600;
    *(uint8_t*)0x7fff001fef32 = t601;
    *(uint8_t*)0x7fff001fef31 = t602;
    *(uint64_t*)0x7fff001fef30 = v7439;

    // 0x14230e865: mov qword ptr [r13 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7458;

    // 0x14230e8bb: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t603;
    *(uint8_t*)0x7fff001fef96 = t604;
    *(uint8_t*)0x7fff001fef95 = t605;
    *(uint8_t*)0x7fff001fef94 = t606;
    *(uint8_t*)0x7fff001fef93 = t607;
    *(uint8_t*)0x7fff001fef92 = t608;
    *(uint8_t*)0x7fff001fef91 = t609;
    *(uint64_t*)0x7fff001fef90 = v7543;

    // 0x14230e97b: mov qword ptr [r13 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t610;
    *(uint8_t*)0x7fff001fefb6 = t611;
    *(uint8_t*)0x7fff001fefb5 = t612;
    *(uint8_t*)0x7fff001fefb4 = t613;
    *(uint8_t*)0x7fff001fefb3 = t614;
    *(uint8_t*)0x7fff001fefb2 = t615;
    *(uint8_t*)0x7fff001fefb1 = t616;
    *(uint64_t*)0x7fff001fefb0 = v7788;

    // 0x14230ea2a: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t617;
    *(uint8_t*)0x7fff001fefde = t618;
    *(uint8_t*)0x7fff001fefdd = t619;
    *(uint8_t*)0x7fff001fefdc = t620;
    *(uint8_t*)0x7fff001fefdb = t621;
    *(uint8_t*)0x7fff001fefda = t622;
    *(uint8_t*)0x7fff001fefd9 = t623;
    *(uint64_t*)0x7fff001fefd8 = v7985;

    // 0x14230ea5f: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t624;
    *(uint8_t*)0x7fff001fefe6 = t625;
    *(uint8_t*)0x7fff001fefe5 = t626;
    *(uint8_t*)0x7fff001fefe4 = t627;
    *(uint8_t*)0x7fff001fefe3 = t628;
    *(uint8_t*)0x7fff001fefe2 = t629;
    *(uint8_t*)0x7fff001fefe1 = t630;
    *(uint64_t*)0x7fff001fefe0 = v8054;

    // 0x14230ea70: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x3e;
    *(uint8_t*)0x7fff001fefee = 0x19;
    *(uint8_t*)0x7fff001fefed = 0x4c;
    *(uint8_t*)0x7fff001fefec = 0x1c;
    *(uint8_t*)0x7fff001fefeb = 0x19;
    *(uint8_t*)0x7fff001fefea = 0xe9;
    *(uint8_t*)0x7fff001fefe9 = 0xfa;
    *(uint64_t*)0x7fff001fefe8 = v8073;

    // 0x14230ea88: mov qword ptr [r11 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t631;
    *(uint8_t*)0x7fff001feff6 = t632;
    *(uint8_t*)0x7fff001feff5 = t633;
    *(uint8_t*)0x7fff001feff4 = t634;
    *(uint8_t*)0x7fff001feff3 = t635;
    *(uint8_t*)0x7fff001feff2 = t636;
    *(uint8_t*)0x7fff001feff1 = t637;
    *(uint64_t*)0x7fff001feff0 = v8096;

    // 0x140464690: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x140464695;

    // 0x14046469d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1404646a1;

    // 0xb75025aa16b41ec9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t638;
    *(uint8_t*)0xb75025aa16b41ec9 = t638;

    // 0xb75025aa16b41ecb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t639;
    *(uint8_t*)0xb75025aa16b41ec9 = t639;

    // 0xb75025aa16b41ecd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t640;
    *(uint8_t*)0xb75025aa16b41ec9 = t640;

    // 0xb75025aa16b41ecf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t641;
    *(uint8_t*)0xb75025aa16b41ec9 = t641;

    // 0xb75025aa16b41ed1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t642;
    *(uint8_t*)0xb75025aa16b41ec9 = t642;

    // 0xb75025aa16b41ed3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t643;
    *(uint8_t*)0xb75025aa16b41ec9 = t643;

    // 0xb75025aa16b41ed5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t644;
    *(uint8_t*)0xb75025aa16b41ec9 = t644;

    // 0xb75025aa16b41ed7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t645;
    *(uint8_t*)0xb75025aa16b41ec9 = t645;

    // 0xb75025aa16b41ed9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t646;
    *(uint8_t*)0xb75025aa16b41ec9 = t646;

    // 0xb75025aa16b41edb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t647;
    *(uint8_t*)0xb75025aa16b41ec9 = t647;

    // 0xb75025aa16b41edd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t648;
    *(uint8_t*)0xb75025aa16b41ec9 = t648;

    // 0xb75025aa16b41edf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t649;
    *(uint8_t*)0xb75025aa16b41ec9 = t649;

    // 0xb75025aa16b41ee1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t650;
    *(uint8_t*)0xb75025aa16b41ec9 = t650;

    // 0xb75025aa16b41ee3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t651;
    *(uint8_t*)0xb75025aa16b41ec9 = t651;

    // 0xb75025aa16b41ee5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t652;
    *(uint8_t*)0xb75025aa16b41ec9 = t652;

    // 0xb75025aa16b41ee7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t653;
    *(uint8_t*)0xb75025aa16b41ec9 = t653;

    // 0xb75025aa16b41ee9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t654;
    *(uint8_t*)0xb75025aa16b41ec9 = t654;

    // 0xb75025aa16b41eeb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t655;
    *(uint8_t*)0xb75025aa16b41ec9 = t655;

    // 0xb75025aa16b41eed: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t656;
    *(uint8_t*)0xb75025aa16b41ec9 = t656;

    // 0xb75025aa16b41eef: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t657;
    *(uint8_t*)0xb75025aa16b41ec9 = t657;

    // 0xb75025aa16b41ef1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t658;
    *(uint8_t*)0xb75025aa16b41ec9 = t658;

    // 0xb75025aa16b41ef3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t659;
    *(uint8_t*)0xb75025aa16b41ec9 = t659;

    // 0xb75025aa16b41ef5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t660;
    *(uint8_t*)0xb75025aa16b41ec9 = t660;

    // 0xb75025aa16b41ef7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t661;
    *(uint8_t*)0xb75025aa16b41ec9 = t661;

    // 0xb75025aa16b41ef9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t662;
    *(uint8_t*)0xb75025aa16b41ec9 = t662;

    // 0xb75025aa16b41efb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t663;
    *(uint8_t*)0xb75025aa16b41ec9 = t663;

    // 0xb75025aa16b41efd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t664;
    *(uint8_t*)0xb75025aa16b41ec9 = t664;

    // 0xb75025aa16b41eff: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t665;
    *(uint8_t*)0xb75025aa16b41ec9 = t665;

    // 0xb75025aa16b41f01: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t666;
    *(uint8_t*)0xb75025aa16b41ec9 = t666;

    // 0xb75025aa16b41f03: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t667;
    *(uint8_t*)0xb75025aa16b41ec9 = t667;

    // 0xb75025aa16b41f05: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t668;
    *(uint8_t*)0xb75025aa16b41ec9 = t668;

    // 0xb75025aa16b41f07: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t669;
    *(uint8_t*)0xb75025aa16b41ec9 = t669;

    // 0xb75025aa16b41f09: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t670;
    *(uint8_t*)0xb75025aa16b41ec9 = t670;

    // 0xb75025aa16b41f0b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t671;
    *(uint8_t*)0xb75025aa16b41ec9 = t671;

    // 0xb75025aa16b41f0d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t672;
    *(uint8_t*)0xb75025aa16b41ec9 = t672;

    // 0xb75025aa16b41f0f: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t673;
    *(uint8_t*)0xb75025aa16b41ec9 = t673;

    // 0xb75025aa16b41f11: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t674;
    *(uint8_t*)0xb75025aa16b41ec9 = t674;

    // 0xb75025aa16b41f13: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t675;
    *(uint8_t*)0xb75025aa16b41ec9 = t675;

    // 0xb75025aa16b41f15: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t676;
    *(uint8_t*)0xb75025aa16b41ec9 = t676;

    // 0xb75025aa16b41f17: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t677;
    *(uint8_t*)0xb75025aa16b41ec9 = t677;

    // 0xb75025aa16b41f19: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t678;
    *(uint8_t*)0xb75025aa16b41ec9 = t678;

    // 0xb75025aa16b41f1b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t679;
    *(uint8_t*)0xb75025aa16b41ec9 = t679;

    // 0xb75025aa16b41f1d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t680;
    *(uint8_t*)0xb75025aa16b41ec9 = t680;
```
