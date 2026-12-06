# Devirtualized pseudocode — chain bdll_1803a33c9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a33c9` |
| seed | `0x8c2a906e395cda0f` |
| insns_emulated | `3351` |
| expected_insns | `924` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x127a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 858 |
| raw mem_writes | 5958 |
| stmts after lifting | 2170 |
| constant-only writes before fold | 1110 |
| constant-only writes after fold  | 1110 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 609 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x127c
```

## CSE common sub-expressions

```
    t1 = (v3120 * v3118)
    t2 = (v3139 ^ v3137)
    t3 = (v3143 * v3137)
    t4 = (v3154 >> 0x3c)
    t5 = (v3163 >> 0x20)
    t6 = (v3165 >> (zext<64>(extract<7:0>(v3156)) & 0x3f))
    t7 = (v3181 ^ v3179)
    t8 = (v3185 * v3179)
    t9 = (v3196 >> 0x3c)
   t10 = (v3205 >> 0x20)
   t11 = (v3207 >> (zext<64>(extract<7:0>(v3198)) & 0x3f))
   t12 = (v3172 ^ v3150)
   t13 = (v3221 * v3137)
   t14 = (v3214 ^ v3192)
   t15 = (v3232 * v3179)
   t16 = (v3228 ^ v3239)
   t17 = (v3250 ^ v3243)
   t18 = (v3274 ^ v3259)
   t19 = (v3276 * v3259)
   t20 = (v3287 >> 0x3c)
   t21 = (v3296 >> 0x20)
   t22 = (v3298 >> (zext<64>(extract<7:0>(v3289)) & 0x3f))
   t23 = (v3305 ^ v3283)
   t24 = (v3312 * v3259)
   t25 = (v3319 ^ v3239)
   t26 = (v3343 ^ v3323)
   t27 = (v3345 | v3252)
   t28 = concat(0x0, ((v3399 == 1) ? 0x1 : 0x0))
   t29 = (v3405 ^ v3403)
   t30 = (v3407 * v3403)
   t31 = (v3418 >> 0x3c)
   t32 = (v3427 >> 0x20)
   t33 = (v3429 >> (zext<64>(extract<7:0>(v3420)) & 0x3f))
   t34 = (v3436 ^ v3414)
   t35 = (v3443 * v3403)
   t36 = (v3450 ^ v3330)
   t37 = concat(0x0, ((v3469 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3475)
   t39 = (v3494 * v3476)
   t40 = (v3496 + v2234)
   t41 = (v3640 * v3118)
   t42 = (v3646 & v3642)
   t43 = (v3655 & v3657)
   t44 = (v3688 >> 0x29)
   t45 = zext<?>(v3705)
   t46 = (v3706 << 0x29)
   t47 = (v3714 | v3659)
   t48 = (v3730 - v3721)
   t49 = (v3811 - v3790)
   t50 = (v3813 - v3807)
   t51 = (v3863 & v3657)
   t52 = zext<?>(v3893)
   t53 = (v3894 << 0x29)
   t54 = (v3902 | v3871)
   t55 = (v3916 * v3560)
   t56 = zext<?>(v3931)
   t57 = (v3954 - v3909)
   t58 = zext<?>(v3979)
   t59 = zext<?>(v3987)
   t60 = zext<?>(v4013)
   t61 = zext<?>(v4029)
   t62 = concat(0x0, (((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4099)
   t64 = zext<?>(v4110)
   t65 = zext<?>(v4134)
   t66 = zext<?>(v4142)
   t67 = zext<?>(v4150)
   t68 = zext<?>(v4165)
   t69 = zext<?>(v4168)
   t70 = concat(0x0, (((~(v4185) & ~(v4189)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4193)
   t72 = concat(extract<63:8>(v4194), ((v4207 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, ((((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0) & ((v4207 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x0, (((((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0) & ((v4207 == 1) ? 0x1 : 0x0)) | (((~(v4185) & ~(v4189)) == 1) ? 0x1 : 0x0)))
   t75 = concat(extract<63:8>(v4169), extract<7:0>(v4168))
   t76 = concat(extract<63:8>(v4169), (extract<7:0>(v4168) + (((((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0) & ((v4207 == 1) ? 0x1 : 0x0)) | (((~(v4185) & ~(v4189)) == 1) ? 0x1 : 0x0))))
   t77 = zext<?>(v4307)
   t78 = zext<?>(v4310)
   t79 = zext<?>(v4318)
   t80 = zext<?>(v4326)
   t81 = (v4391 * v4399)
   t82 = (v4415 - v4401)
   t83 = (v4401 + v4381)
   t84 = (v4506 * v4399)
   t85 = (v4381 + v4514)
   t86 = (v4407 - v4514)
   t87 = (v4536 ^ v4534)
   t88 = (v4538 * v4534)
   t89 = (v4549 >> 0x3c)
   t90 = (v4558 >> 0x20)
   t91 = (v4560 >> (zext<64>(extract<7:0>(v4551)) & 0x3f))
   t92 = (v4567 ^ v4545)
   t93 = (v4581 * v4534)
   t94 = (v4625 ^ v3239)
   t95 = (v4800 + v4629)
   t96 = (v4802 * v4399)
   t97 = (v4827 - v4810)
   t98 = (v4850 + v4810)
   t99 = (v5041 - v5033)
  t100 = (v5051 + v5043)
  t101 = (v5284 - v5107)
  t102 = (v5524 - v5107)
  t103 = (v5526 - v5307)
  t104 = (v5542 + v5534)
  t105 = (v5743 + v5107)
  t106 = (v5766 - v5745)
  t107 = (v5745 + v3521)
  t108 = (v5776 + v5786)
  t109 = (v5951 - v5107)
  t110 = (v5958 - v5307)
  t111 = (v5974 - v5786)
  t112 = (v5990 + v5982)
  t113 = (v6220 - v6237)
  t114 = (v6247 + v6237)
  t115 = (v6274 - v6281)
  t116 = (v6291 + v6283)
  t117 = zext<?>(v6329)
  t118 = zext<?>(v6334)
  t119 = zext<?>(v6337)
  t120 = (v6361 * v6369)
  t121 = -(v6371)
  t122 = (v6371 + v6397)
  t123 = (v6385 - v6397)
  t124 = (v6428 + v4629)
  t125 = (v6430 * v6369)
  t126 = (v6444 - v6440)
  t127 = (v6454 + v6446)
  t128 = (v6440 + v3521)
  t129 = (v6497 * v6438)
  t130 = (v6503 * v6338)
  t131 = (v6509 + v6505)
  t132 = (v6511 * v6495)
  t133 = (v6534 * v6495)
  t134 = (v6281 + v6499)
  t135 = -(v6540)
  t136 = (v6568 + v6576)
  t137 = (v6584 * v3573)
  t138 = (v6505 - v6519)
  t139 = (v6601 + v6586)
  t140 = (v6615 + v6536)
  t141 = (v6576 - v6580)
  t142 = (v6637 - v6553)
  t143 = (v6601 + v6651)
  t144 = (v6653 - v6611)
  t145 = -(v6401)
  t146 = (v6751 - v6736)
  t147 = (v6773 - v6476)
  t148 = (v6536 - v6625)
  t149 = (v6818 + v6810)
  t150 = (v6810 - v6828)
  t151 = (v6851 + v6843)
  t152 = (v6568 + v6629)
  t153 = (v6629 - v3118)
  t154 = (v6893 + v3599)
  t155 = (v6901 - v6499)
  t156 = (v6580 + v6540)
  t157 = (v6933 - v6949)
  t158 = (v6941 + v6949)
  t159 = (v6969 + v6961)
  t160 = (v6971 + v6981)
  t161 = (v7006 * v6338)
  t162 = (v7008 + v6519)
  t163 = (v7020 * v3560)
  t164 = (v7022 + v6601)
  t165 = (v7026 - v6611)
  t166 = zext<?>(v7056)
  t167 = (v7057 + v6601)
  t168 = (v7012 + v6611)
  t169 = (v7059 - v6611)
  t170 = (v7083 + v7050)
  t171 = (v7091 - v7050)
  t172 = (v7115 + v7099)
  t173 = (v7138 * v3573)
  t174 = (v7146 + v6586)
  t175 = (v7246 + v7254)
  t176 = (v7264 - v7254)
  t177 = (v7290 + v7274)
  t178 = (v7313 + v6476)
  t179 = (v7394 + v7386)
  t180 = (v6625 + v3500)
  t181 = (v7416 + v6828)
  t182 = (v7432 + v7404)
  t183 = (v7448 + v7440)
  t184 = (v7450 + v6004)
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2247)
  t242 = extract<55:48>(v2247)
  t243 = extract<47:40>(v2247)
  t244 = extract<39:32>(v2247)
  t245 = extract<31:24>(v2247)
  t246 = extract<23:16>(v2247)
  t247 = extract<15:8>(v2247)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v3118)
  t270 = extract<55:48>(v3118)
  t271 = extract<47:40>(v3118)
  t272 = extract<39:32>(v3118)
  t273 = extract<31:24>(v3118)
  t274 = extract<23:16>(v3118)
  t275 = extract<15:8>(v3118)
  t276 = extract<63:56>(v3183)
  t277 = extract<55:48>(v3183)
  t278 = extract<47:40>(v3183)
  t279 = extract<39:32>(v3183)
  t280 = extract<31:24>(v3183)
  t281 = extract<23:16>(v3183)
  t282 = extract<15:8>(v3183)
  t283 = extract<63:56>(v3239)
  t284 = extract<55:48>(v3239)
  t285 = extract<47:40>(v3239)
  t286 = extract<39:32>(v3239)
  t287 = extract<31:24>(v3239)
  t288 = extract<23:16>(v3239)
  t289 = extract<15:8>(v3239)
  t290 = (v3454 - v3461)
  t291 = (extract<31:0>(v3473) & extract<31:0>(v3401))
  t292 = extract<63:56>(v3476)
  t293 = extract<55:48>(v3476)
  t294 = extract<47:40>(v3476)
  t295 = extract<39:32>(v3476)
  t296 = extract<31:24>(v3475)
  t297 = extract<23:16>(v3475)
  t298 = extract<15:8>(v3475)
  t299 = extract<63:56>(v3500)
  t300 = extract<55:48>(v3500)
  t301 = extract<47:40>(v3500)
  t302 = extract<39:32>(v3500)
  t303 = extract<31:24>(v3500)
  t304 = extract<23:16>(v3500)
  t305 = extract<15:8>(v3500)
  t306 = extract<63:56>(v3534)
  t307 = extract<55:48>(v3534)
  t308 = extract<47:40>(v3534)
  t309 = extract<39:32>(v3534)
  t310 = extract<31:24>(v3534)
  t311 = extract<23:16>(v3534)
  t312 = extract<15:8>(v3534)
  t313 = extract<63:56>(v3547)
  t314 = extract<55:48>(v3547)
  t315 = extract<47:40>(v3547)
  t316 = extract<39:32>(v3547)
  t317 = extract<31:24>(v3547)
  t318 = extract<23:16>(v3547)
  t319 = extract<15:8>(v3547)
  t320 = extract<63:56>(v3560)
  t321 = extract<55:48>(v3560)
  t322 = extract<47:40>(v3560)
  t323 = extract<39:32>(v3560)
  t324 = extract<31:24>(v3560)
  t325 = extract<23:16>(v3560)
  t326 = extract<15:8>(v3560)
  t327 = extract<63:56>(v3573)
  t328 = extract<55:48>(v3573)
  t329 = extract<47:40>(v3573)
  t330 = extract<39:32>(v3573)
  t331 = extract<31:24>(v3573)
  t332 = extract<23:16>(v3573)
  t333 = extract<15:8>(v3573)
  t334 = extract<63:56>(v3586)
  t335 = extract<55:48>(v3586)
  t336 = extract<47:40>(v3586)
  t337 = extract<39:32>(v3586)
  t338 = extract<31:24>(v3586)
  t339 = extract<23:16>(v3586)
  t340 = extract<15:8>(v3586)
  t341 = extract<63:56>(v3599)
  t342 = extract<55:48>(v3599)
  t343 = extract<47:40>(v3599)
  t344 = extract<39:32>(v3599)
  t345 = extract<31:24>(v3599)
  t346 = extract<23:16>(v3599)
  t347 = extract<15:8>(v3599)
  t348 = (v3659 - v3648)
  t349 = (extract<31:0>(v3690) + zext<?>(v3699))
  t350 = (extract<31:0>(v3690) + zext<?>(v3887))
  t351 = extract<31:0>(v3918)
  t352 = (v3931 & 0x1fff)
  t353 = extract<31:0>(v3934)
  t354 = extract<63:56>(v3934)
  t355 = extract<55:48>(v3934)
  t356 = extract<47:40>(v3934)
  t357 = extract<39:32>(v3934)
  t358 = extract<31:24>(v3934)
  t359 = extract<23:16>(v3934)
  t360 = extract<15:8>(v3934)
  t361 = (v4013 >> 0xd)
  t362 = -(extract<15:0>(v3979))
  t363 = (v4029 + extract<31:0>(v4080))
  t364 = (v4099 & 0x1fff)
  t365 = (0x1fff & v4099)
  t366 = (v4099 << 0xd)
  t367 = (v4142 | v3987)
  t368 = extract<31:0>(v4016)
  t369 = (v4165 >> 0x1a)
  t370 = -(extract<15:0>(v4110))
  t371 = (v4193 & 0x1fff)
  t372 = (extract<7:0>(v4168) + (((((~(v4074) & ~(v4078)) == 1) ? 0x1 : 0x0) & ((v4207 == 1) ? 0x1 : 0x0)) | (((~(v4185) & ~(v4189)) == 1) ? 0x1 : 0x0)))
  t373 = zext<?>(v4306)
  t374 = (v4307 << 0x1a)
  t375 = (v4150 & 0x3ffffff)
  t376 = (v4318 | v4310)
  t377 = extract<31:24>(v4326)
  t378 = extract<23:16>(v4326)
  t379 = extract<15:8>(v4326)
  t380 = extract<63:56>(v4629)
  t381 = extract<55:48>(v4629)
  t382 = extract<47:40>(v4629)
  t383 = extract<39:32>(v4629)
  t384 = extract<31:24>(v4629)
  t385 = extract<23:16>(v4629)
  t386 = extract<15:8>(v4629)
  t387 = extract<63:56>(v5371)
  t388 = extract<55:48>(v5371)
  t389 = extract<47:40>(v5371)
  t390 = extract<39:32>(v5371)
  t391 = extract<31:24>(v5371)
  t392 = extract<23:16>(v5371)
  t393 = extract<15:8>(v5371)
  t394 = extract<63:56>(v6004)
  t395 = extract<55:48>(v6004)
  t396 = extract<47:40>(v6004)
  t397 = extract<39:32>(v6004)
  t398 = extract<31:24>(v6004)
  t399 = extract<23:16>(v6004)
  t400 = extract<15:8>(v6004)
  t401 = extract<63:56>(v6012)
  t402 = extract<55:48>(v6012)
  t403 = extract<47:40>(v6012)
  t404 = extract<39:32>(v6012)
  t405 = extract<31:24>(v6012)
  t406 = extract<23:16>(v6012)
  t407 = extract<15:8>(v6012)
  t408 = extract<63:56>(v6113)
  t409 = extract<55:48>(v6113)
  t410 = extract<47:40>(v6113)
  t411 = extract<39:32>(v6113)
  t412 = extract<31:24>(v6113)
  t413 = extract<23:16>(v6113)
  t414 = extract<15:8>(v6113)
  t415 = extract<63:56>(v6251)
  t416 = extract<55:48>(v6251)
  t417 = extract<47:40>(v6251)
  t418 = extract<39:32>(v6251)
  t419 = extract<31:24>(v6251)
  t420 = extract<23:16>(v6251)
  t421 = extract<15:8>(v6251)
  t422 = (0x21e9d4c7 * extract<31:0>(v6327))
  t423 = extract<31:0>((v6305 + v6330))
  t424 = (v6334 + 0xc93f4e41)
  t425 = extract<63:56>(v6338)
  t426 = extract<55:48>(v6338)
  t427 = extract<47:40>(v6338)
  t428 = extract<39:32>(v6338)
  t429 = extract<31:24>(v6337)
  t430 = extract<23:16>(v6337)
  t431 = extract<15:8>(v6337)
  t432 = extract<63:56>(v6409)
  t433 = extract<55:48>(v6409)
  t434 = extract<47:40>(v6409)
  t435 = extract<39:32>(v6409)
  t436 = extract<31:24>(v6409)
  t437 = extract<23:16>(v6409)
  t438 = extract<15:8>(v6409)
  t439 = extract<63:56>(v6476)
  t440 = extract<55:48>(v6476)
  t441 = extract<47:40>(v6476)
  t442 = extract<39:32>(v6476)
  t443 = extract<31:24>(v6476)
  t444 = extract<23:16>(v6476)
  t445 = extract<15:8>(v6476)
  t446 = extract<63:56>(v6519)
  t447 = extract<55:48>(v6519)
  t448 = extract<47:40>(v6519)
  t449 = extract<39:32>(v6519)
  t450 = extract<31:24>(v6519)
  t451 = extract<23:16>(v6519)
  t452 = extract<15:8>(v6519)
  t453 = extract<63:56>(v6540)
  t454 = extract<55:48>(v6540)
  t455 = extract<47:40>(v6540)
  t456 = extract<39:32>(v6540)
  t457 = extract<31:24>(v6540)
  t458 = extract<23:16>(v6540)
  t459 = extract<15:8>(v6540)
  t460 = extract<63:56>(v6499)
  t461 = extract<55:48>(v6499)
  t462 = extract<47:40>(v6499)
  t463 = extract<39:32>(v6499)
  t464 = extract<31:24>(v6499)
  t465 = extract<23:16>(v6499)
  t466 = extract<15:8>(v6499)
  t467 = extract<63:56>(v6586)
  t468 = extract<55:48>(v6586)
  t469 = extract<47:40>(v6586)
  t470 = extract<39:32>(v6586)
  t471 = extract<31:24>(v6586)
  t472 = extract<23:16>(v6586)
  t473 = extract<15:8>(v6586)
  t474 = extract<63:56>(v6667)
  t475 = extract<55:48>(v6667)
  t476 = extract<47:40>(v6667)
  t477 = extract<39:32>(v6667)
  t478 = extract<31:24>(v6667)
  t479 = extract<23:16>(v6667)
  t480 = extract<15:8>(v6667)
  t481 = extract<63:56>(v6713)
  t482 = extract<55:48>(v6713)
  t483 = extract<47:40>(v6713)
  t484 = extract<39:32>(v6713)
  t485 = extract<31:24>(v6713)
  t486 = extract<23:16>(v6713)
  t487 = extract<15:8>(v6713)
  t488 = extract<63:56>(v6736)
  t489 = extract<55:48>(v6736)
  t490 = extract<47:40>(v6736)
  t491 = extract<39:32>(v6736)
  t492 = extract<31:24>(v6736)
  t493 = extract<23:16>(v6736)
  t494 = extract<15:8>(v6736)
  t495 = extract<63:56>(v6828)
  t496 = extract<55:48>(v6828)
  t497 = extract<47:40>(v6828)
  t498 = extract<39:32>(v6828)
  t499 = extract<31:24>(v6828)
  t500 = extract<23:16>(v6828)
  t501 = extract<15:8>(v6828)
  t502 = extract<63:56>(v6985)
  t503 = extract<55:48>(v6985)
  t504 = extract<47:40>(v6985)
  t505 = extract<39:32>(v6985)
  t506 = extract<31:24>(v6985)
  t507 = extract<23:16>(v6985)
  t508 = extract<15:8>(v6985)
  t509 = extract<31:0>(v7054)
  t510 = extract<63:56>(v7119)
  t511 = extract<55:48>(v7119)
  t512 = extract<47:40>(v7119)
  t513 = extract<39:32>(v7119)
  t514 = extract<31:24>(v7119)
  t515 = extract<23:16>(v7119)
  t516 = extract<15:8>(v7119)
  t517 = extract<63:56>(v7150)
  t518 = extract<55:48>(v7150)
  t519 = extract<47:40>(v7150)
  t520 = extract<39:32>(v7150)
  t521 = extract<31:24>(v7150)
  t522 = extract<23:16>(v7150)
  t523 = extract<15:8>(v7150)
  t524 = extract<63:56>(v7185)
  t525 = extract<55:48>(v7185)
  t526 = extract<47:40>(v7185)
  t527 = extract<39:32>(v7185)
  t528 = extract<31:24>(v7185)
  t529 = extract<23:16>(v7185)
  t530 = extract<15:8>(v7185)
  t531 = extract<63:56>(v7216)
  t532 = extract<55:48>(v7216)
  t533 = extract<47:40>(v7216)
  t534 = extract<39:32>(v7216)
  t535 = extract<31:24>(v7216)
  t536 = extract<23:16>(v7216)
  t537 = extract<15:8>(v7216)
  t538 = extract<63:56>(v7294)
  t539 = extract<55:48>(v7294)
  t540 = extract<47:40>(v7294)
  t541 = extract<39:32>(v7294)
  t542 = extract<31:24>(v7294)
  t543 = extract<23:16>(v7294)
  t544 = extract<15:8>(v7294)
  t545 = extract<63:56>(v7323)
  t546 = extract<55:48>(v7323)
  t547 = extract<47:40>(v7323)
  t548 = extract<39:32>(v7323)
  t549 = extract<31:24>(v7323)
  t550 = extract<23:16>(v7323)
  t551 = extract<15:8>(v7323)
  t552 = extract<7:0>(v7546)
  t553 = (0x2 * extract<7:0>(v7546))
  t554 = (0x3 * extract<7:0>(v7546))
  t555 = (0x4 * extract<7:0>(v7546))
  t556 = (0x5 * extract<7:0>(v7546))
  t557 = (0x6 * extract<7:0>(v7546))
  t558 = (0x7 * extract<7:0>(v7546))
  t559 = (0x8 * extract<7:0>(v7546))
  t560 = (0x9 * extract<7:0>(v7546))
  t561 = (0xa * extract<7:0>(v7546))
  t562 = (0xb * extract<7:0>(v7546))
  t563 = (0xc * extract<7:0>(v7546))
  t564 = (0xd * extract<7:0>(v7546))
  t565 = (0xe * extract<7:0>(v7546))
  t566 = (0xf * extract<7:0>(v7546))
  t567 = (0x10 * extract<7:0>(v7546))
  t568 = (0x11 * extract<7:0>(v7546))
  t569 = (0x12 * extract<7:0>(v7546))
  t570 = (0x13 * extract<7:0>(v7546))
  t571 = (0x14 * extract<7:0>(v7546))
  t572 = (0x15 * extract<7:0>(v7546))
  t573 = (0x16 * extract<7:0>(v7546))
  t574 = (0x17 * extract<7:0>(v7546))
  t575 = (0x18 * extract<7:0>(v7546))
  t576 = (0x19 * extract<7:0>(v7546))
  t577 = (0x1a * extract<7:0>(v7546))
  t578 = (0x1b * extract<7:0>(v7546))
  t579 = (0x1c * extract<7:0>(v7546))
  t580 = (0x1d * extract<7:0>(v7546))
  t581 = (0x1e * extract<7:0>(v7546))
  t582 = (0x1f * extract<7:0>(v7546))
  t583 = (0x20 * extract<7:0>(v7546))
  t584 = (0x21 * extract<7:0>(v7546))
  t585 = (0x22 * extract<7:0>(v7546))
  t586 = (0x23 * extract<7:0>(v7546))
  t587 = (0x24 * extract<7:0>(v7546))
  t588 = (0x25 * extract<7:0>(v7546))
  t589 = (0x26 * extract<7:0>(v7546))
  t590 = (0x27 * extract<7:0>(v7546))
  t591 = (0x28 * extract<7:0>(v7546))
  t592 = (0x29 * extract<7:0>(v7546))
  t593 = (0x2a * extract<7:0>(v7546))
  t594 = (0x2b * extract<7:0>(v7546))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810771db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809d8d96: mov rbp, rsp
    rbp = v2770;

    // 0x1809d8da0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1809d8da8: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1809d8dba: mov rax, rcx
    rax = v2792;

    // 0x1809d8dc8: mov r15, rcx
    r15 = v2792;

    // 0x1809d8dcb: mov rsi, rcx
    rsi = v2792;

    // 0x1809d8e17: mov r8, rcx
    r8 = v2937;

    // 0x1809d8e2b: mov rdi, rdx
    rdi = v2794;

    // 0x1809d8e2e: mov rcx, rsi
    rcx = v2822;

    // 0x1809d8e44: imul rdx, r8
    rdx = v2983;

    // 0x1809d8e9a: imul r14, rsi
    r14 = v3085;

    // 0x1809d8eb0: mov r10, rcx
    r10 = v3114;

    // 0x1809d8eb3: mov r13, qword ptr [r12 + 0x78]
    r13 = v2048;

    // 0x1809d8ec2: imul rcx, r13
    rcx = t1;

    // 0x1809d8ed7: mov rsi, rcx
    rsi = v3122;

    // 0x1809d8eda: mov r8, rcx
    r8 = v3122;

    // 0x1809d8edd: xor rsi, rdx
    rsi = t2;

    // 0x1809d8ee0: imul rsi, rdx
    rsi = t3;

    // 0x1809d8ee4: mov rcx, rsi
    rcx = v3150;

    // 0x1809d8ee7: shr rcx, 0x3c
    rcx = t4;

    // 0x1809d8eeb: mov rax, rsi
    rax = v3150;

    // 0x1809d8eee: shr rax, 0x20
    rax = t5;

    // 0x1809d8ef2: shr rax, cl
    rax = t6;

    // 0x1809d8eff: mov r9, r8
    r9 = v3141;

    // 0x1809d8f02: mov r11, r8
    r11 = v3141;

    // 0x1809d8f05: xor r9, rdi
    r9 = t7;

    // 0x1809d8f08: imul r9, rdi
    r9 = t8;

    // 0x1809d8f0c: mov rcx, r9
    rcx = v3192;

    // 0x1809d8f0f: shr rcx, 0x3c
    rcx = t9;

    // 0x1809d8f13: mov r8, r9
    r8 = v3192;

    // 0x1809d8f16: shr r8, 0x20
    r8 = t10;

    // 0x1809d8f1a: shr r8, cl
    r8 = t11;

    // 0x1809d8f1d: xor rax, rsi
    rax = t12;

    // 0x1809d8f20: imul rax, rdx
    rax = t13;

    // 0x1809d8f24: xor r8, r9
    r8 = t14;

    // 0x1809d8f27: imul r8, rdi
    r8 = t15;

    // 0x1809d8f2b: xor rax, r8
    rax = t16;

    // 0x1809d8f38: xor rdx, rax
    rdx = t17;

    // 0x1809d8f45: mov r9, r11
    r9 = v3183;

    // 0x1809d8f4c: mov rsi, r11
    rsi = v3183;

    // 0x1809d8f4f: xor rsi, rax
    rsi = t18;

    // 0x1809d8f52: imul rsi, rax
    rsi = t19;

    // 0x1809d8f56: mov rcx, rsi
    rcx = v3283;

    // 0x1809d8f59: shr rcx, 0x3c
    rcx = t20;

    // 0x1809d8f5d: mov rdi, rsi
    rdi = v3283;

    // 0x1809d8f60: shr rdi, 0x20
    rdi = t21;

    // 0x1809d8f64: shr rdi, cl
    rdi = t22;

    // 0x1809d8f67: xor rdi, rsi
    rdi = t23;

    // 0x1809d8f6a: imul rdi, rax
    rdi = t24;

    // 0x1809d8f6e: xor rdi, r8
    rdi = t25;

    // 0x1809d8f71: mov r11, r8
    r11 = v3239;

    // 0x1809d8f82: xor rcx, rdi
    rcx = t26;

    // 0x1809d8f92: imul rax, r10
    rax = v3362;

    // 0x1809d8f96: mov r8, r10
    r8 = v3116;

    // 0x1809d8f9f: or rcx, rdx
    rcx = t27;

    // 0x1809d8fa2: sete sil
    rsi = t28;

    // 0x1809d8fb0: mov rdi, r9
    rdi = v3261;

    // 0x1809d8fb3: xor rdi, rdx
    rdi = t29;

    // 0x1809d8fb6: imul rdi, rdx
    rdi = t30;

    // 0x1809d8fba: mov rcx, rdi
    rcx = v3414;

    // 0x1809d8fbd: shr rcx, 0x3c
    rcx = t31;

    // 0x1809d8fc1: mov r9, rdi
    r9 = v3414;

    // 0x1809d8fc4: shr r9, 0x20
    r9 = t32;

    // 0x1809d8fc8: shr r9, cl
    r9 = t33;

    // 0x1809d8fcb: xor r9, rdi
    r9 = t34;

    // 0x1809d8fce: imul r9, rdx
    r9 = t35;

    // 0x1809d8fd2: xor r9, r11
    r9 = t36;

    // 0x1809d8fe7: sete dl
    rdx = t37;

    // 0x1809d8fea: and edx, esi
    rdx = t38;

    // 0x1809d8ffa: imul rcx, rdx
    rcx = t39;

    // 0x1809d8ffe: add rcx, qword ptr [r12 + 0x50]
    rcx = t40;

    // 0x1809d900e: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1809d9019: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1809d9022: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1809d902e: mov rbx, qword ptr [r12 + 0x80]
    rbx = v2049;

    // 0x1809d903d: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1809d904c: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1809d905b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x1809d9079: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1809d9093: imul r11, r13
    r11 = t41;

    // 0x1809d90a1: and rcx, r11
    rcx = t42;

    // 0x1809d90a4: lea rdx, [rax + r11]
    rdx = v3642;

    // 0x1809d90b2: and rdx, r13
    rdx = t43;

    // 0x1809d90b5: mov rsi, rax
    rsi = v3638;

    // 0x1809d90b8: mov r14, rax
    r14 = v3638;

    // 0x1809d90c3: mov rax, r11
    rax = v3642;

    // 0x1809d90c6: shr rax, 0x29
    rax = t44;

    // 0x1809d90cd: adc esi, eax
    rsi = t45;

    // 0x1809d90cf: shl rsi, 0x29
    rsi = t46;

    // 0x1809d90d3: or rsi, rdx
    rsi = t47;

    // 0x1809d90dd: mov rcx, r15
    rcx = v3728;

    // 0x1809d90e0: sub rcx, rsi
    rcx = t48;

    // 0x1809d90e3: mov r9, qword ptr [rbp - 0x40]
    r9 = v2937;

    // 0x1809d90e7: imul rcx, r9
    rcx = v3732;

    // 0x1809d90ef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x1809d90fe: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2835;

    // 0x1809d910c: mov rcx, r14
    rcx = v3668;

    // 0x1809d9112: imul rcx, r9
    rcx = v3799;

    // 0x1809d9116: mov rsi, rdi
    rsi = v3599;

    // 0x1809d9119: sub rsi, rdx
    rsi = t49;

    // 0x1809d911f: sub rsi, rcx
    rsi = t50;

    // 0x1809d9122: imul rsi, r8
    rsi = v3829;

    // 0x1809d912e: mov rcx, r8
    rcx = v3841;

    // 0x1809d9134: add r11, r8
    r11 = v3642;

    // 0x1809d9137: and r11, r13
    r11 = t51;

    // 0x1809d9141: adc r8d, eax
    r8 = t52;

    // 0x1809d9144: shl r8, 0x29
    r8 = t53;

    // 0x1809d9148: or r8, r11
    r8 = t54;

    // 0x1809d9155: imul rax, rbx
    rax = t55;

    // 0x1809d915f: lea edx, [r10 + rax]
    rdx = t56;

    // 0x1809d9163: mov rcx, rax
    rcx = v3918;

    // 0x1809d9166: mov edi, edx
    rdi = t56;

    // 0x1809d9168: sub edx, r14d
    rdx = t56;

    // 0x1809d916b: sub edx, r14d
    rdx = t56;

    // 0x1809d916e: mov r11, r15
    r11 = v3728;

    // 0x1809d9171: sub r11, r8
    r11 = t57;

    // 0x1809d9174: imul r11, r9
    r11 = v3956;

    // 0x1809d9184: and edi, r13d
    rdi = t58;

    // 0x1809d9187: and edx, r13d
    rdx = t59;

    // 0x1809d9197: mov esi, ecx
    rsi = t60;

    // 0x1809d9199: mov r9, rcx
    r9 = v3934;

    // 0x1809d91a3: shr esi, 0xd
    rsi = t61;

    // 0x1809d91a6: add r15d, esi
    r15 = t61;

    // 0x1809d91bc: seta r12b
    r12 = t62;

    // 0x1809d91c8: add r15d, r12d
    r15 = t63;

    // 0x1809d91cb: mov edi, r15d
    rdi = t63;

    // 0x1809d91ce: and edi, r13d
    rdi = t64;

    // 0x1809d91d1: sub r15d, ecx
    r15 = t63;

    // 0x1809d91d4: sub r15d, eax
    r15 = t63;

    // 0x1809d91d7: and r13d, r15d
    r13 = t65;

    // 0x1809d91da: shl r15d, 0xd
    r15 = t66;

    // 0x1809d91de: or r15d, edx
    r15 = t67;

    // 0x1809d91e5: mov edx, r9d
    rdx = t68;

    // 0x1809d91e8: shr edx, 0x1a
    rdx = t69;

    // 0x1809d91f2: seta bl
    rbx = t70;

    // 0x1809d91f5: add esi, r12d
    rsi = t71;

    // 0x1809d91fe: sete sil
    rsi = t72;

    // 0x1809d9202: and r12b, sil
    r12 = t73;

    // 0x1809d9205: or r12b, bl
    r12 = t74;

    // 0x1809d9223: add dl, r10b
    rdx = t75;

    // 0x1809d9226: add dl, r12b
    rdx = t76;

    // 0x1809d9229: sub dl, al
    rdx = t76;

    // 0x1809d922b: movzx eax, dl
    rax = t77;

    // 0x1809d922e: shl eax, 0x1a
    rax = t78;

    // 0x1809d9231: and r15d, 0x3ffffff
    r15 = t79;

    // 0x1809d9238: or r15d, eax
    r15 = t80;

    // 0x1809d923f: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x1809d9258: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2835;

    // 0x1809d9272: mov r10, qword ptr [rbp - 0x50]
    r10 = v3476;

    // 0x1809d9276: imul rax, r10
    rax = t81;

    // 0x1809d9284: mov rcx, r12
    rcx = v4407;

    // 0x1809d9287: sub rcx, rax
    rcx = t82;

    // 0x1809d928a: add rax, r15
    rax = t83;

    // 0x1809d928d: mov r11, qword ptr [rbp - 0x40]
    r11 = v2937;

    // 0x1809d9291: imul rcx, r11
    rcx = v4417;

    // 0x1809d92a8: mov rax, r8
    rax = v4341;

    // 0x1809d92b6: mov rcx, rdi
    rcx = v4362;

    // 0x1809d92c6: imul rax, r10
    rax = t84;

    // 0x1809d92ca: add r15, rax
    r15 = t85;

    // 0x1809d92cd: sub r12, rax
    r12 = t86;

    // 0x1809d92da: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3183;

    // 0x1809d92de: xor rsi, rax
    rsi = t87;

    // 0x1809d92e1: imul rsi, rax
    rsi = t88;

    // 0x1809d92e5: mov rcx, rsi
    rcx = v4545;

    // 0x1809d92e8: shr rcx, 0x3c
    rcx = t89;

    // 0x1809d92ec: mov rdx, rsi
    rdx = v4545;

    // 0x1809d92ef: shr rdx, 0x20
    rdx = t90;

    // 0x1809d92f3: shr rdx, cl
    rdx = t91;

    // 0x1809d92f6: xor rdx, rsi
    rdx = t92;

    // 0x1809d92f9: mov r8, rdx
    r8 = v4574;

    // 0x1809d9306: mov r9, qword ptr [rbp - 0x10]
    r9 = v3841;

    // 0x1809d930a: mov rdi, r9
    rdi = v4585;

    // 0x1809d930d: xor rdi, rdx
    rdi = v4583;

    // 0x1809d9314: mov rcx, rdi
    rcx = v4596;

    // 0x1809d931b: mov rsi, rdi
    rsi = v4596;

    // 0x1809d9325: imul r8, rax
    r8 = t93;

    // 0x1809d9329: xor r8, qword ptr [rbp - 0x38]
    r8 = t94;

    // 0x1809d9342: mov rdi, r9
    rdi = v4585;

    // 0x1809d9345: mov r14, r9
    r14 = v4585;

    // 0x1809d9348: xor rdi, rdx
    rdi = v4658;

    // 0x1809d934f: mov rcx, rdi
    rcx = v4671;

    // 0x1809d9356: mov rax, rdi
    rax = v4671;

    // 0x1809d9374: mov rdi, r9
    rdi = v4585;

    // 0x1809d9377: xor rdi, rdx
    rdi = v4718;

    // 0x1809d937e: mov rcx, rdi
    rcx = v4729;

    // 0x1809d9385: mov r9, rdi
    r9 = v4729;

    // 0x1809d93b3: mov rdi, r11
    rdi = v4433;

    // 0x1809d93b6: imul r12, r11
    r12 = v4526;

    // 0x1809d93c4: add rax, r8
    rax = t95;

    // 0x1809d93c7: imul rax, r10
    rax = t96;

    // 0x1809d93cd: mov r8, r11
    r8 = v4433;

    // 0x1809d93d0: mov r13, qword ptr [rbp - 0x28]
    r13 = v2961;

    // 0x1809d93e1: sub r11, rax
    r11 = t97;

    // 0x1809d93eb: imul r11, rdi
    r11 = v4829;

    // 0x1809d9402: mov r9, r14
    r9 = v4662;

    // 0x1809d9405: xor r9, rdi
    r9 = v4870;

    // 0x1809d940c: mov rcx, r9
    rcx = v4881;

    // 0x1809d9413: mov r10, r9
    r10 = v4881;

    // 0x1809d9442: mov r8, rdi
    r8 = v4944;

    // 0x1809d9453: mov r9, r14
    r9 = v4662;

    // 0x1809d9456: xor r9, rdx
    r9 = v4964;

    // 0x1809d945d: mov rcx, r9
    rcx = v4975;

    // 0x1809d9464: mov rdi, r9
    rdi = v4975;

    // 0x1809d947c: add r11, rax
    r11 = t98;

    // 0x1809d947f: mov rax, rdi
    rax = v5015;

    // 0x1809d9482: sub rax, r11
    rax = t99;

    // 0x1809d948f: add r10, rax
    r10 = t100;

    // 0x1809d949c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3638;

    // 0x1809d94a0: mov rsi, rdi
    rsi = v5063;

    // 0x1809d94a3: xor rsi, rdx
    rsi = v5061;

    // 0x1809d94aa: mov rcx, rsi
    rcx = v5074;

    // 0x1809d94b1: mov rax, rsi
    rax = v5074;

    // 0x1809d94bf: add r10, r11
    r10 = v5033;

    // 0x1809d94d3: mov r9, rdi
    r9 = v5063;

    // 0x1809d94d6: xor r9, rsi
    r9 = v5126;

    // 0x1809d94dd: mov rcx, r9
    rcx = v5137;

    // 0x1809d94e4: mov rdx, r9
    rdx = v5137;

    // 0x1809d9502: mov r9, rdi
    r9 = v5063;

    // 0x1809d9505: xor r9, rsi
    r9 = v5184;

    // 0x1809d950c: mov rcx, r9
    rcx = v5195;

    // 0x1809d9513: mov rbx, r9
    rbx = v5195;

    // 0x1809d954d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3034;

    // 0x1809d955e: sub r8, r10
    r8 = t101;

    // 0x1809d9568: imul r8, rdx
    r8 = v5286;

    // 0x1809d9580: mov rbx, rdi
    rbx = v5063;

    // 0x1809d9583: xor rbx, r9
    rbx = v5331;

    // 0x1809d958a: mov rcx, rbx
    rcx = v5342;

    // 0x1809d9591: mov r14, rbx
    r14 = v5342;

    // 0x1809d959b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3573;

    // 0x1809d95d5: mov r13, rsi
    r13 = v5435;

    // 0x1809d95e6: mov r9, rdi
    r9 = v5063;

    // 0x1809d95e9: xor r9, rdx
    r9 = v5455;

    // 0x1809d95f0: mov rcx, r9
    rcx = v5466;

    // 0x1809d95f7: mov rsi, r9
    rsi = v5466;

    // 0x1809d960f: mov rax, rsi
    rax = v5506;

    // 0x1809d9612: sub rax, r10
    rax = t102;

    // 0x1809d9615: sub rax, r8
    rax = t103;

    // 0x1809d9622: add rdi, rax
    rdi = t104;

    // 0x1809d962f: mov r11, qword ptr [rbp - 0x58]
    r11 = v3625;

    // 0x1809d9633: mov rbx, r11
    rbx = v5554;

    // 0x1809d9636: xor rbx, r9
    rbx = v5552;

    // 0x1809d963d: mov rcx, rbx
    rcx = v5565;

    // 0x1809d9644: mov rdx, rbx
    rdx = v5565;

    // 0x1809d965b: mov r15, r11
    r15 = v5554;

    // 0x1809d965e: xor r15, r14
    r15 = v5601;

    // 0x1809d9665: mov rcx, r15
    rcx = v5612;

    // 0x1809d966c: mov rbx, r15
    rbx = v5612;

    // 0x1809d968e: mov r14, r11
    r14 = v5554;

    // 0x1809d9691: xor r14, r9
    r14 = v5663;

    // 0x1809d9698: mov rcx, r14
    rcx = v5674;

    // 0x1809d969f: mov r15, r14
    r15 = v5674;

    // 0x1809d96d1: lea r9, [r8 + rdi]
    r9 = v5307;

    // 0x1809d96d5: add r9, r10
    r9 = t105;

    // 0x1809d96d8: mov rax, qword ptr [rbp - 0x28]
    rax = v2961;

    // 0x1809d96de: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3116;

    // 0x1809d96ef: sub r14, r9
    r14 = t106;

    // 0x1809d96f2: add r9, qword ptr [rbp - 0xb8]
    r9 = t107;

    // 0x1809d96fc: imul r14, rbx
    r14 = v5768;

    // 0x1809d9700: add r9, r14
    r9 = t108;

    // 0x1809d9714: mov rax, r11
    rax = v5554;

    // 0x1809d9717: xor rax, r12
    rax = v5807;

    // 0x1809d971e: mov rcx, rax
    rcx = v5818;

    // 0x1809d9725: mov r13, rax
    r13 = v5818;

    // 0x1809d9759: mov r12, r11
    r12 = v5554;

    // 0x1809d975c: xor r12, rax
    r12 = v5891;

    // 0x1809d9763: mov rcx, r12
    rcx = v5902;

    // 0x1809d976a: mov r13, r12
    r13 = v5902;

    // 0x1809d9784: sub r13, r10
    r13 = t109;

    // 0x1809d9787: sub r13, r8
    r13 = t110;

    // 0x1809d978a: sub r13, rdi
    r13 = v5966;

    // 0x1809d978d: sub r13, r14
    r13 = t111;

    // 0x1809d979a: add rax, r13
    rax = t112;

    // 0x1809d97a1: add rax, r9
    rax = v5790;

    // 0x1809d97a4: mov rdi, rax
    rdi = v6004;

    // 0x1809d97ab: or rsi, rbx
    rsi = v5784;

    // 0x1809d97bf: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5411;

    // 0x1809d97d4: or rdx, rsi
    rdx = v6025;

    // 0x1809d97e8: imul rcx, rdx
    rcx = v6097;

    // 0x1809d97f9: imul rdx, qword ptr [rbp - 0x80]
    rdx = v3534;

    // 0x1809d97fe: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x1809d980c: mov rdx, rcx
    rdx = v6117;

    // 0x1809d980f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2907;

    // 0x1809d9816: or rcx, rax
    rcx = v6036;

    // 0x1809d9819: or rcx, qword ptr [rbp - 0x18]
    rcx = v5294;

    // 0x1809d9824: or rcx, rsi
    rcx = v6152;

    // 0x1809d9827: or rcx, qword ptr [rbp - 0x40]
    rcx = v6170;

    // 0x1809d982b: mov r12, qword ptr [rbp - 0x20]
    r12 = v4944;

    // 0x1809d982f: or rcx, r12
    rcx = v6177;

    // 0x1809d9843: imul rax, rcx
    rax = v6204;

    // 0x1809d9854: mov rax, qword ptr [rbp - 0x90]
    rax = v3612;

    // 0x1809d985b: imul rcx, rax
    rcx = v6220;

    // 0x1809d9863: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3547;

    // 0x1809d986a: sub rax, rcx
    rax = t113;

    // 0x1809d986d: imul rax, rsi
    rax = v6239;

    // 0x1809d9871: add rax, rcx
    rax = t114;

    // 0x1809d9882: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2961;

    // 0x1809d9889: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3118;

    // 0x1809d9890: sub rax, rcx
    rax = t115;

    // 0x1809d989d: add rsi, rax
    rsi = t116;

    // 0x1809d98a0: mov rbx, rsi
    rbx = v6293;

    // 0x1809d98b6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3934;

    // 0x1809d98bd: imul edx, esi
    rdx = t117;

    // 0x1809d98c0: lea r8d, [rax + rdx]
    r8 = t118;

    // 0x1809d98c4: add r8d, 0xc93f4e41
    r8 = t119;

    // 0x1809d98dc: mov r15, r11
    r15 = v5554;

    // 0x1809d98df: sub r10, r11
    r10 = v6357;

    // 0x1809d98e2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3476;

    // 0x1809d98e6: imul r10, rdi
    r10 = t120;

    // 0x1809d98ea: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3841;

    // 0x1809d98ee: sub rdx, r11
    rdx = v6375;

    // 0x1809d98f1: sub rdx, r10
    rdx = t121;

    // 0x1809d98f4: mov rax, rdx
    rax = v6385;

    // 0x1809d98f7: mov r9, qword ptr [rbp - 0x30]
    r9 = v4837;

    // 0x1809d98fb: imul rax, r9
    rax = v6393;

    // 0x1809d98ff: add r10, rax
    r10 = t122;

    // 0x1809d9902: sub rdx, rax
    rdx = t123;

    // 0x1809d9913: add r11, qword ptr [rbp - 0x38]
    r11 = t124;

    // 0x1809d9917: mov rdx, rdi
    rdx = v6369;

    // 0x1809d991a: imul r11, rdi
    r11 = t125;

    // 0x1809d991e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5015;

    // 0x1809d9922: sub rdi, r11
    rdi = t126;

    // 0x1809d992f: add rax, rdi
    rax = t127;

    // 0x1809d9936: add r11, qword ptr [rbp - 0xb8]
    r11 = t128;

    // 0x1809d993d: add r11, rax
    r11 = v6468;

    // 0x1809d9944: mov rax, rdx
    rax = v6438;

    // 0x1809d9947: mov rdi, rbx
    rdi = v6301;

    // 0x1809d994a: imul rdi, rdx
    rdi = t129;

    // 0x1809d9958: imul rbx, r8
    rbx = t130;

    // 0x1809d995c: mov rdx, rsi
    rdx = v6327;

    // 0x1809d995f: add rdx, rbx
    rdx = t131;

    // 0x1809d9962: imul rdx, rax
    rdx = t132;

    // 0x1809d9977: imul r8, rax
    r8 = t133;

    // 0x1809d997b: lea rax, [rcx + rdi]
    rax = t134;

    // 0x1809d9983: mov r13, rdi
    r13 = v6499;

    // 0x1809d998a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3638;

    // 0x1809d998e: sub rsi, rax
    rsi = t135;

    // 0x1809d999b: lea rcx, [rsi + rax]
    rcx = t136;

    // 0x1809d999f: imul rcx, r9
    rcx = v6578;

    // 0x1809d99ad: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t137;

    // 0x1809d99b9: sub rbx, rdx
    rbx = t138;

    // 0x1809d99bc: lea r14, [rbx + rdi]
    r14 = t139;

    // 0x1809d99c0: imul r14, r9
    r14 = v6609;

    // 0x1809d99ce: add rdi, r8
    rdi = t140;

    // 0x1809d99d1: imul rdi, r9
    rdi = v6617;

    // 0x1809d99d5: sub rax, rcx
    rax = t141;

    // 0x1809d99d8: mov rdx, rax
    rdx = v6629;

    // 0x1809d99db: sub rdx, r13
    rdx = t142;

    // 0x1809d99e2: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3560;

    // 0x1809d99e9: lea r11, [rbx + r9]
    r11 = t143;

    // 0x1809d99ed: sub r11, r14
    r11 = t144;

    // 0x1809d99f4: add r15, r10
    r15 = v6401;

    // 0x1809d99fb: neg r10
    r10 = t145;

    // 0x1809d99fe: mov r15, r12
    r15 = v6184;

    // 0x1809d9a0c: mov r9, qword ptr [rbp - 0x10]
    r9 = v6409;

    // 0x1809d9a10: sub r9, r15
    r9 = v6711;

    // 0x1809d9a17: mov r13, r9
    r13 = v6713;

    // 0x1809d9a1a: mov r9, qword ptr [rbp - 0x18]
    r9 = v5294;

    // 0x1809d9a1e: imul r13, r9
    r13 = v6732;

    // 0x1809d9a26: sub r10, r15
    r10 = v6686;

    // 0x1809d9a29: sub r10, r13
    r10 = t146;

    // 0x1809d9a2c: mov r15, qword ptr [rbp - 0x40]
    r15 = v5435;

    // 0x1809d9a3e: sub r13, qword ptr [rbp - 0x28]
    r13 = t147;

    // 0x1809d9a46: sub r8, rdi
    r8 = t148;

    // 0x1809d9a51: sub r8, r12
    r8 = v6787;

    // 0x1809d9a5e: add r12, r8
    r12 = t149;

    // 0x1809d9a61: imul r12, r9
    r12 = v6820;

    // 0x1809d9a69: sub r8, r12
    r8 = t150;

    // 0x1809d9a76: add r9, r8
    r9 = t151;

    // 0x1809d9a81: mov r9, r15
    r9 = v6767;

    // 0x1809d9a84: or r9, qword ptr [rbp - 0x18]
    r9 = v5294;

    // 0x1809d9a88: add rsi, rax
    rsi = t152;

    // 0x1809d9a8b: sub rax, qword ptr [rbp - 0xc8]
    rax = t153;

    // 0x1809d9a92: add rax, qword ptr [rbp - 0xd8]
    rax = t154;

    // 0x1809d9a99: sub rax, qword ptr [rbp - 0x60]
    rax = t155;

    // 0x1809d9a9d: add rcx, qword ptr [rbp - 0x70]
    rcx = t156;

    // 0x1809d9aa1: sub rsi, rdx
    rsi = v6885;

    // 0x1809d9aa4: sub rax, rdx
    rax = v6909;

    // 0x1809d9aa7: add rcx, rdx
    rcx = v6917;

    // 0x1809d9aaa: imul rsi, r9
    rsi = v6925;

    // 0x1809d9aae: sub rax, rsi
    rax = t157;

    // 0x1809d9ab1: add rcx, rsi
    rcx = t158;

    // 0x1809d9abe: add rdx, rcx
    rdx = t159;

    // 0x1809d9ac1: mov r15, qword ptr [rbp - 0xe8]
    r15 = v6025;

    // 0x1809d9ac8: imul rax, r15
    rax = v6953;

    // 0x1809d9acc: add rdx, rax
    rdx = t160;

    // 0x1809d9acf: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x1809d9ae5: imul rax, qword ptr [rbp - 0x98]
    rax = t161;

    // 0x1809d9aed: add rax, qword ptr [rbp - 0xa0]
    rax = t162;

    // 0x1809d9afe: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t163;

    // 0x1809d9b06: add rcx, rbx
    rcx = t164;

    // 0x1809d9b09: sub rcx, r14
    rcx = t165;

    // 0x1809d9b0c: sub rcx, r11
    rcx = v7034;

    // 0x1809d9b0f: imul rcx, r9
    rcx = v7042;

    // 0x1809d9b13: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3586;

    // 0x1809d9b1a: mov edx, esi
    rdx = t166;

    // 0x1809d9b1c: add rdx, rbx
    rdx = t167;

    // 0x1809d9b1f: add rax, r14
    rax = t168;

    // 0x1809d9b22: sub rdx, r14
    rdx = t169;

    // 0x1809d9b25: add rax, r11
    rax = v7067;

    // 0x1809d9b28: sub rdx, r11
    rdx = v7075;

    // 0x1809d9b2b: add rax, rcx
    rax = t170;

    // 0x1809d9b2e: sub rdx, rcx
    rdx = t171;

    // 0x1809d9b31: imul rdx, r15
    rdx = v7107;

    // 0x1809d9b35: add rdx, rax
    rdx = t172;

    // 0x1809d9b4a: imul rax, qword ptr [rbp - 0xb0]
    rax = t173;

    // 0x1809d9b52: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6186;

    // 0x1809d9b59: imul rax, rcx
    rax = v7140;

    // 0x1809d9b5d: add rax, qword ptr [rbp - 0x48]
    rax = t174;

    // 0x1809d9b73: imul rax, rcx
    rax = v7169;

    // 0x1809d9b84: imul rcx, rsi
    rcx = v7054;

    // 0x1809d9b9a: imul rax, qword ptr [rbp - 0x88]
    rax = v7200;

    // 0x1809d9baf: imul rcx, qword ptr [rbp - 0xd8]
    rcx = v3599;

    // 0x1809d9bbf: mov rax, qword ptr [rbp - 0x80]
    rax = v6222;

    // 0x1809d9bcb: mov rax, qword ptr [rbp - 0x58]
    rax = v6667;

    // 0x1809d9bcf: add rax, qword ptr [rbp - 0x90]
    rax = v7244;

    // 0x1809d9bd6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6736;

    // 0x1809d9bda: add rax, rdx
    rax = t175;

    // 0x1809d9bdd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6713;

    // 0x1809d9be1: sub rcx, rdx
    rcx = t176;

    // 0x1809d9be4: add rax, r10
    rax = v7256;

    // 0x1809d9be7: sub rcx, r10
    rcx = v7266;

    // 0x1809d9bea: imul rcx, r15
    rcx = v7282;

    // 0x1809d9bee: add rcx, rax
    rcx = t177;

    // 0x1809d9c03: add rax, qword ptr [rbp - 0x28]
    rax = t178;

    // 0x1809d9c07: add rax, r13
    rax = v7315;

    // 0x1809d9c41: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6861;

    // 0x1809d9c45: sub r8, rdx
    r8 = v6843;

    // 0x1809d9c52: add rax, r8
    rax = t179;

    // 0x1809d9c55: imul rax, r15
    rax = v7396;

    // 0x1809d9c59: add rdi, qword ptr [rbp - 0x100]
    rdi = t180;

    // 0x1809d9c60: add rdi, qword ptr [rbp - 0x20]
    rdi = v7408;

    // 0x1809d9c64: add rdi, qword ptr [rbp - 0x50]
    rdi = t181;

    // 0x1809d9c68: add rdi, rdx
    rdi = v7424;

    // 0x1809d9c6b: add rdi, rax
    rdi = t182;

    // 0x1809d9c78: add rax, rdi
    rax = t183;

    // 0x1809d9c7b: add rax, qword ptr [rbp - 0x68]
    rax = t184;

    // 0x1809d9c86: pop rbp
    rbp = v2057;

    // 0x1803e6432: mov rsp, r12
    rsp = v6993;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6113;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6251;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6985;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7119;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7150;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7185;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7216;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7231;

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
    rax = v7294;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803e6442: call qword ptr [rax + 0x38]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee7f = t192;
    *(uint8_t*)0x7fff001fee7e = t193;
    *(uint8_t*)0x7fff001fee7d = t194;
    *(uint8_t*)0x7fff001fee7c = t195;
    *(uint8_t*)0x7fff001fee7b = t196;
    *(uint8_t*)0x7fff001fee7a = t197;
    *(uint8_t*)0x7fff001fee79 = t198;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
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
    *(uint8_t*)0x7fff001feebf = t206;
    *(uint8_t*)0x7fff001feebe = t207;
    *(uint8_t*)0x7fff001feebd = t208;
    *(uint8_t*)0x7fff001feebc = t209;
    *(uint8_t*)0x7fff001feebb = t210;
    *(uint8_t*)0x7fff001feeba = t211;
    *(uint8_t*)0x7fff001feeb9 = t212;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t213;
    *(uint8_t*)0x7fff001feec6 = t214;
    *(uint8_t*)0x7fff001feec5 = t215;
    *(uint8_t*)0x7fff001feec4 = t216;
    *(uint8_t*)0x7fff001feec3 = t217;
    *(uint8_t*)0x7fff001feec2 = t218;
    *(uint8_t*)0x7fff001feec1 = t219;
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
    *(uint8_t*)0x7fff001feee7 = t220;
    *(uint8_t*)0x7fff001feee6 = t221;
    *(uint8_t*)0x7fff001feee5 = t222;
    *(uint8_t*)0x7fff001feee4 = t223;
    *(uint8_t*)0x7fff001feee3 = t224;
    *(uint8_t*)0x7fff001feee2 = t225;
    *(uint8_t*)0x7fff001feee1 = t226;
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
    *(uint8_t*)0x7fff001feeff = t227;
    *(uint8_t*)0x7fff001feefe = t228;
    *(uint8_t*)0x7fff001feefd = t229;
    *(uint8_t*)0x7fff001feefc = t230;
    *(uint8_t*)0x7fff001feefb = t231;
    *(uint8_t*)0x7fff001feefa = t232;
    *(uint8_t*)0x7fff001feef9 = t233;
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
    *(uint8_t*)0x7fff001fef0f = t234;
    *(uint8_t*)0x7fff001fef0e = t235;
    *(uint8_t*)0x7fff001fef0d = t236;
    *(uint8_t*)0x7fff001fef0c = t237;
    *(uint8_t*)0x7fff001fef0b = t238;
    *(uint8_t*)0x7fff001fef0a = t239;
    *(uint8_t*)0x7fff001fef09 = t240;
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
    *(uint8_t*)0x7fff001fef37 = t241;
    *(uint8_t*)0x7fff001fef36 = t242;
    *(uint8_t*)0x7fff001fef35 = t243;
    *(uint8_t*)0x7fff001fef34 = t244;
    *(uint8_t*)0x7fff001fef33 = t245;
    *(uint8_t*)0x7fff001fef32 = t246;
    *(uint8_t*)0x7fff001fef31 = t247;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef7f = t255;
    *(uint8_t*)0x7fff001fef7e = t256;
    *(uint8_t*)0x7fff001fef7d = t257;
    *(uint8_t*)0x7fff001fef7c = t258;
    *(uint8_t*)0x7fff001fef7b = t259;
    *(uint8_t*)0x7fff001fef7a = t260;
    *(uint8_t*)0x7fff001fef79 = t261;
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
    *(uint8_t*)0x7fff001fefbf = t262;
    *(uint8_t*)0x7fff001fefbe = t263;
    *(uint8_t*)0x7fff001fefbd = t264;
    *(uint8_t*)0x7fff001fefbc = t265;
    *(uint8_t*)0x7fff001fefbb = t266;
    *(uint8_t*)0x7fff001fefba = t267;
    *(uint8_t*)0x7fff001fefb9 = t268;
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

    // 0x1803a33e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810771ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810771fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809d8d95: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809d8dc0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2800;

    // 0x1809d8dce: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1809d8dd6: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2835;

    // 0x1809d8ddd: cmp rax, 0x78
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x1809d8df8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x356a83936352082b;

    // 0x1809d8dfe: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2907;

    // 0x1809d8e11: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x356a83936352082c;

    // 0x1809d8e1a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2937;

    // 0x1809d8e55: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x277720b0af808663;

    // 0x1809d8e6b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x277720b0af808664;

    // 0x1809d8e72: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3034;

    // 0x1809d8e83: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2961;

    // 0x1809d8eaa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x235189b06719ecf0;

    // 0x1809d8ec6: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t269;
    *(uint8_t*)0x7fff001fed6e = t270;
    *(uint8_t*)0x7fff001fed6d = t271;
    *(uint8_t*)0x7fff001fed6c = t272;
    *(uint8_t*)0x7fff001fed6b = t273;
    *(uint8_t*)0x7fff001fed6a = t274;
    *(uint8_t*)0x7fff001fed69 = t275;
    *(uint64_t*)0x7fff001fed68 = v3118;

    // 0x1809d8f48: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t276;
    *(uint8_t*)0x7fff001fee06 = t277;
    *(uint8_t*)0x7fff001fee05 = t278;
    *(uint8_t*)0x7fff001fee04 = t279;
    *(uint8_t*)0x7fff001fee03 = t280;
    *(uint8_t*)0x7fff001fee02 = t281;
    *(uint8_t*)0x7fff001fee01 = t282;
    *(uint64_t*)0x7fff001fee00 = v3183;

    // 0x1809d8f74: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t283;
    *(uint8_t*)0x7fff001fedfe = t284;
    *(uint8_t*)0x7fff001fedfd = t285;
    *(uint8_t*)0x7fff001fedfc = t286;
    *(uint8_t*)0x7fff001fedfb = t287;
    *(uint8_t*)0x7fff001fedfa = t288;
    *(uint8_t*)0x7fff001fedf9 = t289;
    *(uint64_t*)0x7fff001fedf8 = v3239;

    // 0x1809d8f99: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3116;

    // 0x1809d8fdf: cmp r9, rcx
    *(bytes<0>*)<sym> = t290;

    // 0x1809d8fea: and edx, esi
    *(bytes<0>*)<sym> = t291;

    // 0x1809d8fec: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t292;
    *(uint8_t*)0x7fff001fede6 = t293;
    *(uint8_t*)0x7fff001fede5 = t294;
    *(uint8_t*)0x7fff001fede4 = t295;
    *(uint8_t*)0x7fff001fede3 = t296;
    *(uint8_t*)0x7fff001fede2 = t297;
    *(uint8_t*)0x7fff001fede1 = t298;
    *(uint64_t*)0x7fff001fede0 = v3476;

    // 0x1809d9003: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t299;
    *(uint8_t*)0x7fff001fed36 = t300;
    *(uint8_t*)0x7fff001fed35 = t301;
    *(uint8_t*)0x7fff001fed34 = t302;
    *(uint8_t*)0x7fff001fed33 = t303;
    *(uint8_t*)0x7fff001fed32 = t304;
    *(uint8_t*)0x7fff001fed31 = t305;
    *(uint64_t*)0x7fff001fed30 = v3500;

    // 0x1809d9012: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x86;
    *(uint8_t*)0x7fff001fed7e = 0xb9;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0x46;
    *(uint64_t*)0x7fff001fed78 = v3521;

    // 0x1809d901e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t306;
    *(uint8_t*)0x7fff001fedb6 = t307;
    *(uint8_t*)0x7fff001fedb5 = t308;
    *(uint8_t*)0x7fff001fedb4 = t309;
    *(uint8_t*)0x7fff001fedb3 = t310;
    *(uint8_t*)0x7fff001fedb2 = t311;
    *(uint8_t*)0x7fff001fedb1 = t312;
    *(uint64_t*)0x7fff001fedb0 = v3534;

    // 0x1809d9027: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t313;
    *(uint8_t*)0x7fff001fed9e = t314;
    *(uint8_t*)0x7fff001fed9d = t315;
    *(uint8_t*)0x7fff001fed9c = t316;
    *(uint8_t*)0x7fff001fed9b = t317;
    *(uint8_t*)0x7fff001fed9a = t318;
    *(uint8_t*)0x7fff001fed99 = t319;
    *(uint64_t*)0x7fff001fed98 = v3547;

    // 0x1809d9036: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t320;
    *(uint8_t*)0x7fff001fed66 = t321;
    *(uint8_t*)0x7fff001fed65 = t322;
    *(uint8_t*)0x7fff001fed64 = t323;
    *(uint8_t*)0x7fff001fed63 = t324;
    *(uint8_t*)0x7fff001fed62 = t325;
    *(uint8_t*)0x7fff001fed61 = t326;
    *(uint64_t*)0x7fff001fed60 = v3560;

    // 0x1809d9045: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t327;
    *(uint8_t*)0x7fff001fed86 = t328;
    *(uint8_t*)0x7fff001fed85 = t329;
    *(uint8_t*)0x7fff001fed84 = t330;
    *(uint8_t*)0x7fff001fed83 = t331;
    *(uint8_t*)0x7fff001fed82 = t332;
    *(uint8_t*)0x7fff001fed81 = t333;
    *(uint64_t*)0x7fff001fed80 = v3573;

    // 0x1809d9054: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t334;
    *(uint8_t*)0x7fff001fed3e = t335;
    *(uint8_t*)0x7fff001fed3d = t336;
    *(uint8_t*)0x7fff001fed3c = t337;
    *(uint8_t*)0x7fff001fed3b = t338;
    *(uint8_t*)0x7fff001fed3a = t339;
    *(uint8_t*)0x7fff001fed39 = t340;
    *(uint64_t*)0x7fff001fed38 = v3586;

    // 0x1809d9063: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t341;
    *(uint8_t*)0x7fff001fed5e = t342;
    *(uint8_t*)0x7fff001fed5d = t343;
    *(uint8_t*)0x7fff001fed5c = t344;
    *(uint8_t*)0x7fff001fed5b = t345;
    *(uint8_t*)0x7fff001fed5a = t346;
    *(uint8_t*)0x7fff001fed59 = t347;
    *(uint64_t*)0x7fff001fed58 = v3599;

    // 0x1809d9072: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3612;

    // 0x1809d9081: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3625;

    // 0x1809d90bb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3638;

    // 0x1809d90ca: cmp rdx, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x1809d90cd: adc esi, eax
    *(bytes<0>*)<sym> = t349;

    // 0x1809d90fa: cmp rcx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x58;

    // 0x1809d912a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3841;

    // 0x1809d913e: cmp r11, rcx
    *(bytes<0>*)<sym> = v3871;

    // 0x1809d9141: adc r8d, eax
    *(bytes<0>*)<sym> = t350;

    // 0x1809d915f: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t351;

    // 0x1809d9184: and edi, r13d
    *(bytes<0>*)<sym> = t352;

    // 0x1809d9187: and edx, r13d
    *(bytes<0>*)<sym> = t352;

    // 0x1809d9197: mov esi, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x1809d919c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t354;
    *(uint8_t*)0x7fff001fed96 = t355;
    *(uint8_t*)0x7fff001fed95 = t356;
    *(uint8_t*)0x7fff001fed94 = t357;
    *(uint8_t*)0x7fff001fed93 = t358;
    *(uint8_t*)0x7fff001fed92 = t359;
    *(uint8_t*)0x7fff001fed91 = t360;
    *(uint64_t*)0x7fff001fed90 = v3934;

    // 0x1809d91a3: shr esi, 0xd
    *(bytes<0>*)<sym> = t361;

    // 0x1809d91af: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1809d91b9: cmp ax, di
    *(bytes<0>*)<sym> = t362;

    // 0x1809d91c2: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d91c8: add r15d, r12d
    *(bytes<0>*)<sym> = t363;

    // 0x1809d91ce: and edi, r13d
    *(bytes<0>*)<sym> = t364;

    // 0x1809d91d7: and r13d, r15d
    *(bytes<0>*)<sym> = t365;

    // 0x1809d91da: shl r15d, 0xd
    *(bytes<0>*)<sym> = t366;

    // 0x1809d91de: or r15d, edx
    *(bytes<0>*)<sym> = t367;

    // 0x1809d91e5: mov edx, r9d
    *(bytes<0>*)<sym> = t368;

    // 0x1809d91e8: shr edx, 0x1a
    *(bytes<0>*)<sym> = t369;

    // 0x1809d91ef: cmp bx, di
    *(bytes<0>*)<sym> = t370;

    // 0x1809d91f5: add esi, r12d
    *(bytes<0>*)<sym> = t363;

    // 0x1809d91f8: test esi, 0x1fff
    *(bytes<0>*)<sym> = t371;

    // 0x1809d9208: cmp r13w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d9213: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809d922b: movzx eax, dl
    *(bytes<0>*)<sym> = t372;
    *(bytes<0>*)<sym> = t373;

    // 0x1809d922e: shl eax, 0x1a
    *(bytes<0>*)<sym> = t374;

    // 0x1809d9231: and r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t375;

    // 0x1809d9238: or r15d, eax
    *(bytes<0>*)<sym> = t376;

    // 0x1809d923b: mov dword ptr [r11 + r8], r15d
    *(uint8_t*)0x7fff001fed53 = t377;
    *(uint8_t*)0x7fff001fed52 = t378;
    *(uint8_t*)0x7fff001fed51 = t379;
    *(uint32_t*)0x7fff001fed50 = v4326;

    // 0x1809d9254: cmp rax, 0x60
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x1809d92a4: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed50 = v4441;

    // 0x1809d92b2: cmp rax, 0x68
    *(bytes<0>*)<sym> = 0x1ff001ff000;

    // 0x1809d932d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t380;
    *(uint8_t*)0x7fff001fedfe = t381;
    *(uint8_t*)0x7fff001fedfd = t382;
    *(uint8_t*)0x7fff001fedfc = t383;
    *(uint8_t*)0x7fff001fedfb = t384;
    *(uint8_t*)0x7fff001fedfa = t385;
    *(uint8_t*)0x7fff001fedf9 = t386;
    *(uint64_t*)0x7fff001fedf8 = v4629;

    // 0x1809d93e7: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4837;

    // 0x1809d9431: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7f5751c698740cfd;

    // 0x1809d9445: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4944;

    // 0x1809d9478: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5015;

    // 0x1809d9547: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1c;

    // 0x1809d9564: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5294;

    // 0x1809d956f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v5311;

    // 0x1809d95a2: mov qword ptr [r12 + r15], rcx
    *(uint8_t*)0x7fff001fed57 = t387;
    *(uint8_t*)0x7fff001fed56 = t388;
    *(uint8_t*)0x7fff001fed55 = t389;
    *(uint8_t*)0x7fff001fed54 = t390;
    *(uint8_t*)0x7fff001fed53 = t391;
    *(uint8_t*)0x7fff001fed52 = t392;
    *(uint8_t*)0x7fff001fed51 = t393;
    *(uint64_t*)0x7fff001fed50 = v5371;

    // 0x1809d95c0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x98;
    *(uint8_t*)0x7fff001fed46 = 0x80;
    *(uint8_t*)0x7fff001fed45 = 0xd6;
    *(uint8_t*)0x7fff001fed44 = 0xd0;
    *(uint8_t*)0x7fff001fed43 = 0x59;
    *(uint8_t*)0x7fff001fed42 = 0xcf;
    *(uint8_t*)0x7fff001fed41 = 0x7b;
    *(uint64_t*)0x7fff001fed40 = v5411;

    // 0x1809d95d8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5435;

    // 0x1809d960b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xfe;
    *(uint8_t*)0x7fff001fedbe = 0xad;
    *(uint8_t*)0x7fff001fedbd = 0xb0;
    *(uint8_t*)0x7fff001fedbc = 0xf3;
    *(uint8_t*)0x7fff001fedbb = 0x3;
    *(uint8_t*)0x7fff001fedba = 0x7;
    *(uint8_t*)0x7fff001fedb9 = 0xdb;
    *(uint64_t*)0x7fff001fedb8 = v5506;

    // 0x1809d9748: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb9f9f1e5d0c0532a;

    // 0x1809d97a7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t394;
    *(uint8_t*)0x7fff001fedce = t395;
    *(uint8_t*)0x7fff001fedcd = t396;
    *(uint8_t*)0x7fff001fedcc = t397;
    *(uint8_t*)0x7fff001fedcb = t398;
    *(uint8_t*)0x7fff001fedca = t399;
    *(uint8_t*)0x7fff001fedc9 = t400;
    *(uint64_t*)0x7fff001fedc8 = v6004;

    // 0x1809d97d7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6079;

    // 0x1809d9805: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t401;
    *(uint8_t*)0x7fff001fee46 = t402;
    *(uint8_t*)0x7fff001fee45 = t403;
    *(uint8_t*)0x7fff001fee44 = t404;
    *(uint8_t*)0x7fff001fee43 = t405;
    *(uint8_t*)0x7fff001fee42 = t406;
    *(uint8_t*)0x7fff001fee41 = t407;
    *(uint64_t*)0x7fff001fee40 = v6012;

    // 0x1809d9808: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v6113;

    // 0x1809d981d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6025;

    // 0x1809d9832: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6186;

    // 0x1809d985f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v6222;

    // 0x1809d9874: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t415;
    *(uint8_t*)0x7fff001fee7e = t416;
    *(uint8_t*)0x7fff001fee7d = t417;
    *(uint8_t*)0x7fff001fee7c = t418;
    *(uint8_t*)0x7fff001fee7b = t419;
    *(uint8_t*)0x7fff001fee7a = t420;
    *(uint8_t*)0x7fff001fee79 = t421;
    *(uint64_t*)0x7fff001fee78 = v6251;

    // 0x1809d98bd: imul edx, esi
    *(bytes<0>*)<sym> = t422;

    // 0x1809d98c0: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t423;

    // 0x1809d98c4: add r8d, 0xc93f4e41
    *(bytes<0>*)<sym> = t424;

    // 0x1809d98cb: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t425;
    *(uint8_t*)0x7fff001fed9e = t426;
    *(uint8_t*)0x7fff001fed9d = t427;
    *(uint8_t*)0x7fff001fed9c = t428;
    *(uint8_t*)0x7fff001fed9b = t429;
    *(uint8_t*)0x7fff001fed9a = t430;
    *(uint8_t*)0x7fff001fed99 = t431;
    *(uint64_t*)0x7fff001fed98 = v6338;

    // 0x1809d9905: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
    *(uint64_t*)0x7fff001fee20 = v6409;

    // 0x1809d9940: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t439;
    *(uint8_t*)0x7fff001fee0e = t440;
    *(uint8_t*)0x7fff001fee0d = t441;
    *(uint8_t*)0x7fff001fee0c = t442;
    *(uint8_t*)0x7fff001fee0b = t443;
    *(uint8_t*)0x7fff001fee0a = t444;
    *(uint8_t*)0x7fff001fee09 = t445;
    *(uint64_t*)0x7fff001fee08 = v6476;

    // 0x1809d9966: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t446;
    *(uint8_t*)0x7fff001fed96 = t447;
    *(uint8_t*)0x7fff001fed95 = t448;
    *(uint8_t*)0x7fff001fed94 = t449;
    *(uint8_t*)0x7fff001fed93 = t450;
    *(uint8_t*)0x7fff001fed92 = t451;
    *(uint8_t*)0x7fff001fed91 = t452;
    *(uint64_t*)0x7fff001fed90 = v6519;

    // 0x1809d997f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t453;
    *(uint8_t*)0x7fff001fedc6 = t454;
    *(uint8_t*)0x7fff001fedc5 = t455;
    *(uint8_t*)0x7fff001fedc4 = t456;
    *(uint8_t*)0x7fff001fedc3 = t457;
    *(uint8_t*)0x7fff001fedc2 = t458;
    *(uint8_t*)0x7fff001fedc1 = t459;
    *(uint64_t*)0x7fff001fedc0 = v6540;

    // 0x1809d9986: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t460;
    *(uint8_t*)0x7fff001fedd6 = t461;
    *(uint8_t*)0x7fff001fedd5 = t462;
    *(uint8_t*)0x7fff001fedd4 = t463;
    *(uint8_t*)0x7fff001fedd3 = t464;
    *(uint8_t*)0x7fff001fedd2 = t465;
    *(uint8_t*)0x7fff001fedd1 = t466;
    *(uint64_t*)0x7fff001fedd0 = v6499;

    // 0x1809d99b5: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t467;
    *(uint8_t*)0x7fff001fedee = t468;
    *(uint8_t*)0x7fff001feded = t469;
    *(uint8_t*)0x7fff001fedec = t470;
    *(uint8_t*)0x7fff001fedeb = t471;
    *(uint8_t*)0x7fff001fedea = t472;
    *(uint8_t*)0x7fff001fede9 = t473;
    *(uint64_t*)0x7fff001fede8 = v6586;

    // 0x1809d99f7: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t474;
    *(uint8_t*)0x7fff001fedde = t475;
    *(uint8_t*)0x7fff001feddd = t476;
    *(uint8_t*)0x7fff001feddc = t477;
    *(uint8_t*)0x7fff001feddb = t478;
    *(uint8_t*)0x7fff001fedda = t479;
    *(uint8_t*)0x7fff001fedd9 = t480;
    *(uint64_t*)0x7fff001fedd8 = v6667;

    // 0x1809d9a05: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6696;

    // 0x1809d9a13: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t481;
    *(uint8_t*)0x7fff001fee26 = t482;
    *(uint8_t*)0x7fff001fee25 = t483;
    *(uint8_t*)0x7fff001fee24 = t484;
    *(uint8_t*)0x7fff001fee23 = t485;
    *(uint8_t*)0x7fff001fee22 = t486;
    *(uint8_t*)0x7fff001fee21 = t487;
    *(uint64_t*)0x7fff001fee20 = v6713;

    // 0x1809d9a22: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t488;
    *(uint8_t*)0x7fff001fedfe = t489;
    *(uint8_t*)0x7fff001fedfd = t490;
    *(uint8_t*)0x7fff001fedfc = t491;
    *(uint8_t*)0x7fff001fedfb = t492;
    *(uint8_t*)0x7fff001fedfa = t493;
    *(uint8_t*)0x7fff001fedf9 = t494;
    *(uint64_t*)0x7fff001fedf8 = v6736;

    // 0x1809d9a4d: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6795;

    // 0x1809d9a65: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t495;
    *(uint8_t*)0x7fff001fede6 = t496;
    *(uint8_t*)0x7fff001fede5 = t497;
    *(uint8_t*)0x7fff001fede4 = t498;
    *(uint8_t*)0x7fff001fede3 = t499;
    *(uint8_t*)0x7fff001fede2 = t500;
    *(uint8_t*)0x7fff001fede1 = t501;
    *(uint64_t*)0x7fff001fede0 = v6828;

    // 0x1809d9a7d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6861;

    // 0x1809d9ad6: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t502;
    *(uint8_t*)0x7fff001feebe = t503;
    *(uint8_t*)0x7fff001feebd = t504;
    *(uint8_t*)0x7fff001feebc = t505;
    *(uint8_t*)0x7fff001feebb = t506;
    *(uint8_t*)0x7fff001feeba = t507;
    *(uint8_t*)0x7fff001feeb9 = t508;
    *(uint64_t*)0x7fff001feeb8 = v6985;

    // 0x1809d9b1a: mov edx, esi
    *(bytes<0>*)<sym> = t509;

    // 0x1809d9b38: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t510;
    *(uint8_t*)0x7fff001feec6 = t511;
    *(uint8_t*)0x7fff001feec5 = t512;
    *(uint8_t*)0x7fff001feec4 = t513;
    *(uint8_t*)0x7fff001feec3 = t514;
    *(uint8_t*)0x7fff001feec2 = t515;
    *(uint8_t*)0x7fff001feec1 = t516;
    *(uint64_t*)0x7fff001feec0 = v7119;

    // 0x1809d9b61: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t517;
    *(uint8_t*)0x7fff001feee6 = t518;
    *(uint8_t*)0x7fff001feee5 = t519;
    *(uint8_t*)0x7fff001feee4 = t520;
    *(uint8_t*)0x7fff001feee3 = t521;
    *(uint8_t*)0x7fff001feee2 = t522;
    *(uint8_t*)0x7fff001feee1 = t523;
    *(uint64_t*)0x7fff001feee0 = v7150;

    // 0x1809d9b88: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t524;
    *(uint8_t*)0x7fff001feefe = t525;
    *(uint8_t*)0x7fff001feefd = t526;
    *(uint8_t*)0x7fff001feefc = t527;
    *(uint8_t*)0x7fff001feefb = t528;
    *(uint8_t*)0x7fff001feefa = t529;
    *(uint8_t*)0x7fff001feef9 = t530;
    *(uint64_t*)0x7fff001feef8 = v7185;

    // 0x1809d9bb7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t531;
    *(uint8_t*)0x7fff001fef36 = t532;
    *(uint8_t*)0x7fff001fef35 = t533;
    *(uint8_t*)0x7fff001fef34 = t534;
    *(uint8_t*)0x7fff001fef33 = t535;
    *(uint8_t*)0x7fff001fef32 = t536;
    *(uint8_t*)0x7fff001fef31 = t537;
    *(uint64_t*)0x7fff001fef30 = v7216;

    // 0x1809d9bc3: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7231;

    // 0x1809d9bf1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t538;
    *(uint8_t*)0x7fff001fefb6 = t539;
    *(uint8_t*)0x7fff001fefb5 = t540;
    *(uint8_t*)0x7fff001fefb4 = t541;
    *(uint8_t*)0x7fff001fefb3 = t542;
    *(uint8_t*)0x7fff001fefb2 = t543;
    *(uint8_t*)0x7fff001fefb1 = t544;
    *(uint64_t*)0x7fff001fefb0 = v7294;

    // 0x1809d9c0a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t545;
    *(uint8_t*)0x7fff001fefde = t546;
    *(uint8_t*)0x7fff001fefdd = t547;
    *(uint8_t*)0x7fff001fefdc = t548;
    *(uint8_t*)0x7fff001fefdb = t549;
    *(uint8_t*)0x7fff001fefda = t550;
    *(uint8_t*)0x7fff001fefd9 = t551;
    *(uint64_t*)0x7fff001fefd8 = v7323;

    // 0x1809d9c1c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8d;
    *(uint8_t*)0x7fff001fefe6 = 0xdc;
    *(uint8_t*)0x7fff001fefe5 = 0x22;
    *(uint8_t*)0x7fff001fefe4 = 0x62;
    *(uint8_t*)0x7fff001fefe3 = 0x37;
    *(uint8_t*)0x7fff001fefe2 = 0xed;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v7342;

    // 0x1809d9c39: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xe5;
    *(uint8_t*)0x7fff001fefee = 0x56;
    *(uint8_t*)0x7fff001fefed = 0x85;
    *(uint8_t*)0x7fff001fefec = 0xa2;
    *(uint8_t*)0x7fff001fefeb = 0xe9;
    *(uint8_t*)0x7fff001fefea = 0x4c;
    *(uint8_t*)0x7fff001fefe9 = 0x5d;
    *(uint64_t*)0x7fff001fefe8 = v7365;

    // 0x1803e6435: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1803e643a;

    // 0x1803e6442: call qword ptr [rax + 0x38]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1803e6445;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;
```
