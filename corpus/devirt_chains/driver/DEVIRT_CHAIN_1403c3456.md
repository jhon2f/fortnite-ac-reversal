# Devirtualized pseudocode — chain driver_1403c3456

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c3456` |
| seed | `0x13928ffda9c443af` |
| insns_emulated | `3253` |
| expected_insns | `841` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x60000000165c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 798 |
| raw mem_writes | 5730 |
| stmts after lifting | 1910 |
| constant-only writes before fold | 939 |
| constant-only writes after fold  | 939 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 472 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x14032d4e0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x60000000165e
```

## CSE common sub-expressions

```
    t1 = (v2971 ^ v2969)
    t2 = (v2973 * v2969)
    t3 = (v2984 >> 0x3c)
    t4 = (v2993 >> 0x20)
    t5 = (v2995 >> (zext<64>(extract<7:0>(v2986)) & 0x3f))
    t6 = (v3002 ^ v2980)
    t7 = (v3021 * v2969)
    t8 = (v3034 ^ v3032)
    t9 = (v3036 * v3032)
   t10 = (v3047 >> 0x3c)
   t11 = (v3056 >> 0x20)
   t12 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
   t13 = (v3065 ^ v3043)
   t14 = (v3072 * v3032)
   t15 = (v3019 * v2053)
   t16 = (v3028 ^ v3079)
   t17 = (v3105 ^ v3098)
   t18 = concat(0x0, ((v3119 == 0) ? 0x1 : 0x0))
   t19 = (v3136 ^ v3134)
   t20 = (v3149 * v3134)
   t21 = (v3160 >> 0x3c)
   t22 = (v3169 >> 0x20)
   t23 = (v3171 >> (zext<64>(extract<7:0>(v3162)) & 0x3f))
   t24 = (v3178 ^ v3156)
   t25 = (v3185 * v3134)
   t26 = (v3192 ^ v3079)
   t27 = (v3214 ^ v3196)
   t28 = concat(0x0, ((v3228 == 0) ? 0x1 : 0x0))
   t29 = (v3245 ^ v3243)
   t30 = (v3247 * v3243)
   t31 = (v3258 >> 0x3c)
   t32 = (v3267 >> 0x20)
   t33 = (v3269 >> (zext<64>(extract<7:0>(v3260)) & 0x3f))
   t34 = (v3276 ^ v3254)
   t35 = (v3283 * v3243)
   t36 = (v3290 ^ v3079)
   t37 = (v3301 ^ v3294)
   t38 = concat(0x0, ((v3315 == 0) ? 0x1 : 0x0))
   t39 = (v3334 ^ v3332)
   t40 = (v3336 * v3332)
   t41 = (v3347 >> 0x3c)
   t42 = (v3356 >> 0x20)
   t43 = (v3358 >> (zext<64>(extract<7:0>(v3349)) & 0x3f))
   t44 = (v3385 ^ v3372)
   t45 = (v3387 * v3372)
   t46 = (v3398 >> 0x3c)
   t47 = (v3407 >> 0x20)
   t48 = (v3409 >> (zext<64>(extract<7:0>(v3400)) & 0x3f))
   t49 = (v3365 ^ v3343)
   t50 = (v3423 * v3332)
   t51 = (v3416 ^ v3394)
   t52 = (v3434 * v3372)
   t53 = (v3430 ^ v3441)
   t54 = (v3454 ^ v3445)
   t55 = (v3478 ^ v3463)
   t56 = (v3480 * v3463)
   t57 = (v3491 >> 0x3c)
   t58 = (v3500 >> 0x20)
   t59 = (v3502 >> (zext<64>(extract<7:0>(v3493)) & 0x3f))
   t60 = (v3509 ^ v3487)
   t61 = (v3516 * v3463)
   t62 = (v3523 ^ v3452)
   t63 = (v3547 ^ v3527)
   t64 = (v3549 | v3456)
   t65 = concat(0xc91a59944e5744, ((v3572 == 1) ? 0x1 : 0x0))
   t66 = (v3578 ^ v3576)
   t67 = (v3580 * v3576)
   t68 = (v3591 >> 0x3c)
   t69 = (v3600 >> 0x20)
   t70 = (v3602 >> (zext<64>(extract<7:0>(v3593)) & 0x3f))
   t71 = (v3609 ^ v3587)
   t72 = (v3616 * v3576)
   t73 = (v3623 ^ v3534)
   t74 = concat(0x0, ((v3649 == 1) ? 0x1 : 0x0))
   t75 = (v3241 | v3328)
   t76 = (v3132 | v3675)
   t77 = (v3734 * v3727)
   t78 = (v3740 + v3736)
   t79 = (v3750 * v2059)
   t80 = (v4972 & v4946)
   t81 = (v4970 >> 0x22)
   t82 = zext<?>(v5003)
   t83 = (v5004 << 0x22)
   t84 = (v5012 | v4974)
   t85 = (v5028 ^ v5026)
   t86 = (v5030 * v5026)
   t87 = (v5041 >> 0x3c)
   t88 = (v5050 >> 0x20)
   t89 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
   t90 = (v5059 ^ v5037)
   t91 = (v5081 * v5026)
   t92 = (v5096 ^ v5094)
   t93 = (v5098 * v5094)
   t94 = (v5109 >> 0x3c)
   t95 = (v5118 >> 0x20)
   t96 = (v5120 >> (zext<64>(extract<7:0>(v5111)) & 0x3f))
   t97 = (v5127 ^ v5105)
   t98 = (v5134 * v5094)
   t99 = (v5145 ^ v5141)
  t100 = (v5173 + v5165)
  t101 = (v5185 ^ v5183)
  t102 = (v5187 * v5183)
  t103 = (v5198 >> 0x3c)
  t104 = (v5207 >> 0x20)
  t105 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
  t106 = (v5216 ^ v5194)
  t107 = (v5223 * v5183)
  t108 = (v5230 ^ v5141)
  t109 = (v5241 ^ v5234)
  t110 = (v5252 ^ v5250)
  t111 = (v5254 * v5250)
  t112 = (v5265 >> 0x3c)
  t113 = (v5274 >> 0x20)
  t114 = (v5276 >> (zext<64>(extract<7:0>(v5267)) & 0x3f))
  t115 = (v5283 ^ v5261)
  t116 = (v5290 * v5250)
  t117 = (v5297 ^ v5141)
  t118 = (v5308 ^ v5301)
  t119 = (v5310 | v5243)
  t120 = concat(0x0, ((v5329 == 1) ? 0x1 : 0x0))
  t121 = (v5335 ^ v5333)
  t122 = (v5337 * v5333)
  t123 = (v5348 >> 0x3c)
  t124 = (v5357 >> 0x20)
  t125 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
  t126 = (v5366 ^ v5344)
  t127 = (v5373 * v5333)
  t128 = (v5380 ^ v5141)
  t129 = concat(0x0, ((v5399 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5405)
  t131 = (v5175 * v5406)
  t132 = (v5436 | v3114)
  t133 = (v5458 - v5428)
  t134 = (v5438 | v3310)
  t135 = concat(0x0, ((v5497 == 1) ? 0x1 : 0x0))
  t136 = (v5505 ^ v5501)
  t137 = (v5507 * v5501)
  t138 = (v5518 >> 0x3c)
  t139 = (v5527 >> 0x20)
  t140 = (v5529 >> (zext<64>(extract<7:0>(v5520)) & 0x3f))
  t141 = zext<?>(v5543)
  t142 = (v5536 ^ v5514)
  t143 = (v5551 * v5501)
  t144 = (v5558 ^ v3079)
  t145 = (v5580 - v5428)
  t146 = (v5582 - v5481)
  t147 = (v5598 + v5590)
  t148 = (v5610 ^ v5608)
  t149 = (v5612 * v5608)
  t150 = (v5623 >> 0x3c)
  t151 = (v5632 >> 0x20)
  t152 = (v5636 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
  t153 = (v5600 * v5544)
  t154 = (v5481 + v5650)
  t155 = (v5667 - v5665)
  t156 = (v5669 - v5428)
  t157 = (v5643 ^ v5634)
  t158 = (v5685 * v5608)
  t159 = (v5692 ^ v3452)
  t160 = (v5696 - v5428)
  t161 = (v5714 - v5481)
  t162 = (v5722 - v5650)
  t163 = (v5750 + v5742)
  t164 = (v5428 + v4406)
  t165 = (v5760 + v5665)
  t166 = (v5784 + v5776)
  t167 = (v5406 * v5819)
  t168 = (v5825 * v5821)
  t169 = (v5831 * v5821)
  t170 = (v5866 - v5819)
  t171 = (v5858 + v5868)
  t172 = (v5886 + v5868)
  t173 = (v5890 - v5898)
  t174 = (v5910 + v5902)
  t175 = (v5827 + v5819)
  t176 = (v5833 - v5898)
  t177 = (v5920 + v5898)
  t178 = (v5912 * v5544)
  t179 = (v5928 - v5944)
  t180 = (v5936 + v5944)
  t181 = (v5976 * v4432)
  t182 = (v5993 & v5503)
  t183 = (v5995 + v5995)
  t184 = (v5978 + v5503)
  t185 = (v6010 - v6002)
  t186 = (v6022 >> 0x21)
  t187 = (v6031 >> 0x21)
  t188 = zext<?>(v6040)
  t189 = (v6048 & v6050)
  t190 = (v6012 & v6050)
  t191 = (v6066 >> 0x22)
  t192 = (v6075 >> 0x22)
  t193 = zext<?>(v6092)
  t194 = (v6014 & v6050)
  t195 = zext<?>(v6116)
  t196 = (v6117 << 0x22)
  t197 = (v6149 | v6101)
  t198 = (v6165 * v6156)
  t199 = (v6156 * v6189)
  t200 = (v6205 + v5503)
  t201 = (v6231 ^ v6229)
  t202 = (v6233 * v6229)
  t203 = (v6244 >> 0x3c)
  t204 = (v6253 >> 0x20)
  t205 = (v6255 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
  t206 = (v6262 ^ v6240)
  t207 = (v5019 ^ v6276)
  t208 = (v6278 * v6276)
  t209 = (v6289 >> 0x3c)
  t210 = (v6298 >> 0x20)
  t211 = (v6300 >> (zext<64>(extract<7:0>(v6291)) & 0x3f))
  t212 = (v6269 * v6229)
  t213 = (v6307 ^ v6285)
  t214 = (v6318 * v6276)
  t215 = (v6325 ^ v6314)
  t216 = (v6336 ^ v6329)
  t217 = (v6345 * v6338)
  t218 = (v6361 + v6353)
  t219 = (v6363 * v6371)
  t220 = (v6398 - v6377)
  t221 = (v6420 * v6371)
  t222 = -(v6428)
  t223 = (v6451 + v6443)
  t224 = (v6412 | v6465)
  t225 = (v6487 * v6371)
  t226 = (v6371 | v6476)
  t227 = (v6499 * v6221)
  t228 = (v6506 + v6197)
  t229 = (v6400 - v6531)
  t230 = (v6531 + v6414)
  t231 = (v6533 - v6414)
  t232 = (v6414 + v6373)
  t233 = (v6549 * v6465)
  t234 = (v6541 + v6565)
  t235 = (v6557 + v6565)
  t236 = -(v6577)
  t237 = (v6616 * v4432)
  t238 = (v6618 * v6476)
  t239 = (v6622 + v5978)
  t240 = (v6662 * v6476)
  t241 = (v6693 - v6495)
  t242 = (v6703 + v6695)
  t243 = (v6705 * v6465)
  t244 = (v6726 - v6495)
  t245 = (v6734 - v6722)
  t246 = (v6750 + v6742)
  t247 = (v6495 + v6485)
  t248 = (v6760 + v6722)
  t249 = (v6776 + v6768)
  t250 = (v6809 - v6819)
  t251 = (v6829 + v6821)
  t252 = (v6821 + v5696)
  t253 = (v6859 + v6851)
  t254 = (v6873 + v6485)
  t255 = (v6893 + v6891)
  t256 = (v6443 - v6461)
  t257 = (v6930 + v6922)
  t258 = (v6932 * v6465)
  t259 = (v6922 - v6940)
  t260 = (v6952 + v6944)
  t261 = (v6811 + v6428)
  t262 = (v6966 + v6461)
  t263 = (v6974 + v6940)
  t264 = (v6998 + v6990)
  t265 = (v7000 + v5798)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2403)
  t330 = extract<55:48>(v2403)
  t331 = extract<47:40>(v2403)
  t332 = extract<39:32>(v2403)
  t333 = extract<31:24>(v2403)
  t334 = extract<23:16>(v2403)
  t335 = extract<15:8>(v2403)
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<63:56>(v3083)
  t351 = extract<55:48>(v3083)
  t352 = extract<47:40>(v3083)
  t353 = extract<39:32>(v3083)
  t354 = extract<31:24>(v3083)
  t355 = extract<23:16>(v3083)
  t356 = extract<15:8>(v3083)
  t357 = extract<63:56>(v3114)
  t358 = extract<55:48>(v3114)
  t359 = extract<47:40>(v3114)
  t360 = extract<39:32>(v3114)
  t361 = extract<31:24>(v3114)
  t362 = extract<23:16>(v3114)
  t363 = extract<15:8>(v3114)
  t364 = extract<63:56>(v2947)
  t365 = extract<55:48>(v2947)
  t366 = extract<47:40>(v2947)
  t367 = extract<39:32>(v2947)
  t368 = extract<31:24>(v2947)
  t369 = extract<23:16>(v2947)
  t370 = extract<15:8>(v2947)
  t371 = extract<63:56>(v3079)
  t372 = extract<55:48>(v3079)
  t373 = extract<47:40>(v3079)
  t374 = extract<39:32>(v3079)
  t375 = extract<31:24>(v3079)
  t376 = extract<23:16>(v3079)
  t377 = extract<15:8>(v3079)
  t378 = extract<63:56>(v3223)
  t379 = extract<55:48>(v3223)
  t380 = extract<47:40>(v3223)
  t381 = extract<39:32>(v3223)
  t382 = extract<31:24>(v3223)
  t383 = extract<23:16>(v3223)
  t384 = extract<15:8>(v3223)
  t385 = extract<63:56>(v3310)
  t386 = extract<55:48>(v3310)
  t387 = extract<47:40>(v3310)
  t388 = extract<39:32>(v3310)
  t389 = extract<31:24>(v3310)
  t390 = extract<23:16>(v3310)
  t391 = extract<15:8>(v3310)
  t392 = extract<63:56>(v3330)
  t393 = extract<55:48>(v3330)
  t394 = extract<47:40>(v3330)
  t395 = extract<39:32>(v3330)
  t396 = extract<31:24>(v3330)
  t397 = extract<23:16>(v3330)
  t398 = extract<15:8>(v3330)
  t399 = extract<63:56>(v3452)
  t400 = extract<55:48>(v3452)
  t401 = extract<47:40>(v3452)
  t402 = extract<39:32>(v3452)
  t403 = extract<31:24>(v3452)
  t404 = extract<23:16>(v3452)
  t405 = extract<15:8>(v3452)
  t406 = (v3634 - v3641)
  t407 = extract<63:56>(v3991)
  t408 = extract<55:48>(v3991)
  t409 = extract<47:40>(v3991)
  t410 = extract<39:32>(v3991)
  t411 = extract<31:24>(v3991)
  t412 = extract<23:16>(v3991)
  t413 = extract<15:8>(v3991)
  t414 = extract<63:56>(v4419)
  t415 = extract<55:48>(v4419)
  t416 = extract<47:40>(v4419)
  t417 = extract<39:32>(v4419)
  t418 = extract<31:24>(v4419)
  t419 = extract<23:16>(v4419)
  t420 = extract<15:8>(v4419)
  t421 = extract<63:56>(v4432)
  t422 = extract<55:48>(v4432)
  t423 = extract<47:40>(v4432)
  t424 = extract<39:32>(v4432)
  t425 = extract<31:24>(v4432)
  t426 = extract<23:16>(v4432)
  t427 = extract<15:8>(v4432)
  t428 = extract<63:56>(v4445)
  t429 = extract<55:48>(v4445)
  t430 = extract<47:40>(v4445)
  t431 = extract<39:32>(v4445)
  t432 = extract<31:24>(v4445)
  t433 = extract<23:16>(v4445)
  t434 = extract<15:8>(v4445)
  t435 = (extract<31:0>(v4988) + zext<?>(v4997))
  t436 = extract<63:56>(v5147)
  t437 = extract<55:48>(v5147)
  t438 = extract<47:40>(v5147)
  t439 = extract<39:32>(v5147)
  t440 = extract<31:24>(v5147)
  t441 = extract<23:16>(v5147)
  t442 = extract<15:8>(v5147)
  t443 = (v5384 - v5391)
  t444 = (extract<31:0>(v5403) & extract<31:0>(v5331))
  t445 = extract<63:56>(v5406)
  t446 = extract<55:48>(v5406)
  t447 = extract<47:40>(v5406)
  t448 = extract<39:32>(v5406)
  t449 = extract<31:24>(v5405)
  t450 = extract<23:16>(v5405)
  t451 = extract<15:8>(v5405)
  t452 = (extract<31:0>(v5499) & 0x1)
  t453 = extract<63:56>(v5562)
  t454 = extract<55:48>(v5562)
  t455 = extract<47:40>(v5562)
  t456 = extract<39:32>(v5562)
  t457 = extract<31:24>(v5562)
  t458 = extract<23:16>(v5562)
  t459 = extract<15:8>(v5562)
  t460 = extract<63:56>(v5544)
  t461 = extract<55:48>(v5544)
  t462 = extract<47:40>(v5544)
  t463 = extract<39:32>(v5544)
  t464 = extract<31:24>(v5543)
  t465 = extract<23:16>(v5543)
  t466 = extract<15:8>(v5543)
  t467 = extract<63:56>(v5696)
  t468 = extract<55:48>(v5696)
  t469 = extract<47:40>(v5696)
  t470 = extract<39:32>(v5696)
  t471 = extract<31:24>(v5696)
  t472 = extract<23:16>(v5696)
  t473 = extract<15:8>(v5696)
  t474 = extract<63:56>(v5798)
  t475 = extract<55:48>(v5798)
  t476 = extract<47:40>(v5798)
  t477 = extract<39:32>(v5798)
  t478 = extract<31:24>(v5798)
  t479 = extract<23:16>(v5798)
  t480 = extract<15:8>(v5798)
  t481 = extract<63:56>(v5978)
  t482 = extract<55:48>(v5978)
  t483 = extract<47:40>(v5978)
  t484 = extract<39:32>(v5978)
  t485 = extract<31:24>(v5978)
  t486 = extract<23:16>(v5978)
  t487 = extract<15:8>(v5978)
  t488 = (extract<31:0>(v6024) & extract<31:0>(v6033))
  t489 = (v6059 - v6052)
  t490 = ((extract<31:0>(v6077) + extract<31:0>(v6068)) + zext<?>(v6086))
  t491 = (v6059 - v6101)
  t492 = (v6092 - (v6040 + zext<?>(v6110)))
  t493 = extract<63:56>(v5806)
  t494 = extract<55:48>(v5806)
  t495 = extract<47:40>(v5806)
  t496 = extract<39:32>(v5806)
  t497 = extract<31:24>(v5806)
  t498 = extract<23:16>(v5806)
  t499 = extract<15:8>(v5806)
  t500 = extract<63:56>(v5968)
  t501 = extract<55:48>(v5968)
  t502 = extract<47:40>(v5968)
  t503 = extract<39:32>(v5968)
  t504 = extract<31:24>(v5968)
  t505 = extract<23:16>(v5968)
  t506 = extract<15:8>(v5968)
  t507 = extract<63:56>(v6377)
  t508 = extract<55:48>(v6377)
  t509 = extract<47:40>(v6377)
  t510 = extract<39:32>(v6377)
  t511 = extract<31:24>(v6377)
  t512 = extract<23:16>(v6377)
  t513 = extract<15:8>(v6377)
  t514 = extract<63:56>(v6428)
  t515 = extract<55:48>(v6428)
  t516 = extract<47:40>(v6428)
  t517 = extract<39:32>(v6428)
  t518 = extract<31:24>(v6428)
  t519 = extract<23:16>(v6428)
  t520 = extract<15:8>(v6428)
  t521 = extract<63:56>(v6510)
  t522 = extract<55:48>(v6510)
  t523 = extract<47:40>(v6510)
  t524 = extract<39:32>(v6510)
  t525 = extract<31:24>(v6510)
  t526 = extract<23:16>(v6510)
  t527 = extract<15:8>(v6510)
  t528 = extract<63:56>(v6597)
  t529 = extract<55:48>(v6597)
  t530 = extract<47:40>(v6597)
  t531 = extract<39:32>(v6597)
  t532 = extract<31:24>(v6597)
  t533 = extract<23:16>(v6597)
  t534 = extract<15:8>(v6597)
  t535 = extract<63:56>(v6626)
  t536 = extract<55:48>(v6626)
  t537 = extract<47:40>(v6626)
  t538 = extract<39:32>(v6626)
  t539 = extract<31:24>(v6626)
  t540 = extract<23:16>(v6626)
  t541 = extract<15:8>(v6626)
  t542 = extract<63:56>(v6645)
  t543 = extract<55:48>(v6645)
  t544 = extract<47:40>(v6645)
  t545 = extract<39:32>(v6645)
  t546 = extract<31:24>(v6645)
  t547 = extract<23:16>(v6645)
  t548 = extract<15:8>(v6645)
  t549 = extract<63:56>(v6674)
  t550 = extract<55:48>(v6674)
  t551 = extract<47:40>(v6674)
  t552 = extract<39:32>(v6674)
  t553 = extract<31:24>(v6674)
  t554 = extract<23:16>(v6674)
  t555 = extract<15:8>(v6674)
  t556 = extract<63:56>(v6790)
  t557 = extract<55:48>(v6790)
  t558 = extract<47:40>(v6790)
  t559 = extract<39:32>(v6790)
  t560 = extract<31:24>(v6790)
  t561 = extract<23:16>(v6790)
  t562 = extract<15:8>(v6790)
  t563 = extract<63:56>(v6903)
  t564 = extract<55:48>(v6903)
  t565 = extract<47:40>(v6903)
  t566 = extract<39:32>(v6903)
  t567 = extract<31:24>(v6903)
  t568 = extract<23:16>(v6903)
  t569 = extract<15:8>(v6903)
  t570 = (vip_ctx_200 + extract<7:0>(v7074))
  t571 = ((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t572 = (((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t573 = ((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t574 = (((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t575 = ((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t576 = (((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t577 = ((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t578 = (((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t579 = ((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t580 = (((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t581 = ((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t582 = (((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t583 = ((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t584 = (((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t585 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t586 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t587 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t588 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t589 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t590 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t591 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t592 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t593 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t594 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t595 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t596 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t597 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t598 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t599 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t600 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t601 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t602 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t603 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t604 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t605 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t606 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t607 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t608 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t609 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t610 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
  t611 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074)) + extract<7:0>(v7074))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14222c0fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141734d68: mov rbp, rsp
    rbp = v2770;

    // 0x141734d72: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141734d81: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141734ddc: imul rdx, r9
    rdx = v2885;

    // 0x141734e0d: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141734e33: mov r10, rbx
    r10 = v2947;

    // 0x141734e36: xor r10, r9
    r10 = t1;

    // 0x141734e39: imul r10, r9
    r10 = t2;

    // 0x141734e3d: mov rcx, r10
    rcx = v2980;

    // 0x141734e40: shr rcx, 0x3c
    rcx = t3;

    // 0x141734e44: mov rax, r10
    rax = v2980;

    // 0x141734e47: shr rax, 0x20
    rax = t4;

    // 0x141734e4b: shr rax, cl
    rax = t5;

    // 0x141734e5b: mov rdx, rcx
    rdx = v3011;

    // 0x141734e5e: xor rax, r10
    rax = t6;

    // 0x141734e61: imul rax, r9
    rax = t7;

    // 0x141734e6f: mov r9, rbx
    r9 = v2947;

    // 0x141734e72: xor r9, r8
    r9 = t8;

    // 0x141734e75: imul r9, r8
    r9 = t9;

    // 0x141734e79: mov rcx, r9
    rcx = v3043;

    // 0x141734e7c: shr rcx, 0x3c
    rcx = t10;

    // 0x141734e80: mov r10, r9
    r10 = v3043;

    // 0x141734e83: shr r10, 0x20
    r10 = t11;

    // 0x141734e87: shr r10, cl
    r10 = t12;

    // 0x141734e8a: xor r10, r9
    r10 = t13;

    // 0x141734e8d: imul r10, r8
    r10 = t14;

    // 0x141734e91: imul rdx, qword ptr [r12 + 0xf8]
    rdx = t15;

    // 0x141734e9e: xor rax, r10
    rax = t16;

    // 0x141734eae: xor rcx, rax
    rcx = t17;

    // 0x141734eb5: setne r14b
    r14 = t18;

    // 0x141734ec3: mov r8, rbx
    r8 = v2947;

    // 0x141734eca: xor r8, rax
    r8 = t19;

    // 0x141734ecd: imul r8, rax
    r8 = t20;

    // 0x141734ed1: mov rcx, r8
    rcx = v3156;

    // 0x141734ed4: shr rcx, 0x3c
    rcx = t21;

    // 0x141734ed8: mov r9, r8
    r9 = v3156;

    // 0x141734edb: shr r9, 0x20
    r9 = t22;

    // 0x141734edf: shr r9, cl
    r9 = t23;

    // 0x141734ee2: xor r9, r8
    r9 = t24;

    // 0x141734ee5: imul r9, rax
    r9 = t25;

    // 0x141734ee9: xor r9, r10
    r9 = t26;

    // 0x141734efd: xor rax, r9
    rax = t27;

    // 0x141734f04: setne r15b
    r15 = t28;

    // 0x141734f12: mov r8, rbx
    r8 = v2947;

    // 0x141734f15: xor r8, rax
    r8 = t29;

    // 0x141734f18: imul r8, rax
    r8 = t30;

    // 0x141734f1c: mov rcx, r8
    rcx = v3254;

    // 0x141734f1f: shr rcx, 0x3c
    rcx = t31;

    // 0x141734f23: mov r9, r8
    r9 = v3254;

    // 0x141734f26: shr r9, 0x20
    r9 = t32;

    // 0x141734f2a: shr r9, cl
    r9 = t33;

    // 0x141734f2d: xor r9, r8
    r9 = t34;

    // 0x141734f30: imul r9, rax
    r9 = t35;

    // 0x141734f34: xor r9, r10
    r9 = t36;

    // 0x141734f43: xor rax, r9
    rax = t37;

    // 0x141734f4a: setne sil
    rsi = t38;

    // 0x141734f4e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141734f60: mov r10, rdx
    r10 = v3330;

    // 0x141734f63: xor r10, r9
    r10 = t39;

    // 0x141734f66: imul r10, r9
    r10 = t40;

    // 0x141734f6a: mov rcx, r10
    rcx = v3343;

    // 0x141734f6d: shr rcx, 0x3c
    rcx = t41;

    // 0x141734f71: mov r8, r10
    r8 = v3343;

    // 0x141734f74: shr r8, 0x20
    r8 = t42;

    // 0x141734f78: shr r8, cl
    r8 = t43;

    // 0x141734f89: mov r12, rdx
    r12 = v3330;

    // 0x141734f8c: xor r12, rbx
    r12 = t44;

    // 0x141734f8f: imul r12, rbx
    r12 = t45;

    // 0x141734f93: mov rcx, r12
    rcx = v3394;

    // 0x141734f96: shr rcx, 0x3c
    rcx = t46;

    // 0x141734f9a: mov rax, r12
    rax = v3394;

    // 0x141734f9d: shr rax, 0x20
    rax = t47;

    // 0x141734fa1: shr rax, cl
    rax = t48;

    // 0x141734fa4: xor r8, r10
    r8 = t49;

    // 0x141734fa7: imul r8, r9
    r8 = t50;

    // 0x141734fab: xor rax, r12
    rax = t51;

    // 0x141734fae: imul rax, rbx
    rax = t52;

    // 0x141734fb2: xor r8, rax
    r8 = t53;

    // 0x141734fb5: mov r12, rax
    r12 = v3441;

    // 0x141734fc2: xor r9, r8
    r9 = t54;

    // 0x141734fcf: mov rax, rdx
    rax = v3330;

    // 0x141734fd9: mov r10, rdx
    r10 = v3330;

    // 0x141734fdc: xor r10, r8
    r10 = t55;

    // 0x141734fdf: imul r10, r8
    r10 = t56;

    // 0x141734fe3: mov rcx, r10
    rcx = v3487;

    // 0x141734fe6: shr rcx, 0x3c
    rcx = t57;

    // 0x141734fea: mov rbx, r10
    rbx = v3487;

    // 0x141734fed: shr rbx, 0x20
    rbx = t58;

    // 0x141734ff1: shr rbx, cl
    rbx = t59;

    // 0x141734ff4: xor rbx, r10
    rbx = t60;

    // 0x141734ff7: imul rbx, r8
    rbx = t61;

    // 0x141734ffb: xor rbx, r12
    rbx = t62;

    // 0x141734ffe: mov rdx, r12
    rdx = v3452;

    // 0x14173500f: xor rcx, rbx
    rcx = t63;

    // 0x14173501b: or rcx, r9
    rcx = t64;

    // 0x14173501e: sete r8b
    r8 = t65;

    // 0x14173502c: mov r10, rax
    r10 = v3465;

    // 0x14173502f: xor r10, r9
    r10 = t66;

    // 0x141735032: imul r10, r9
    r10 = t67;

    // 0x141735036: mov rcx, r10
    rcx = v3587;

    // 0x141735039: shr rcx, 0x3c
    rcx = t68;

    // 0x14173503d: mov r12, r10
    r12 = v3587;

    // 0x141735040: shr r12, 0x20
    r12 = t69;

    // 0x141735044: shr r12, cl
    r12 = t70;

    // 0x141735047: xor r12, r10
    r12 = t71;

    // 0x14173504a: imul r12, r9
    r12 = t72;

    // 0x141735051: xor r12, rdx
    r12 = t73;

    // 0x141735067: sete r9b
    r9 = t74;

    // 0x141735079: or r15, rsi
    r15 = t75;

    // 0x14173507c: or r14, r15
    r14 = t76;

    // 0x141735089: or r9, rcx
    r9 = v3689;

    // 0x141735093: or r14, r13
    r14 = v3682;

    // 0x141735096: or r14, r9
    r14 = v3720;

    // 0x1417350a3: imul rax, r14
    rax = t77;

    // 0x1417350b1: add rcx, rax
    rcx = t78;

    // 0x1417350b4: mov rbx, rcx
    rbx = v3742;

    // 0x1417350d9: add rcx, r11
    rcx = v2925;

    // 0x1417350e0: mov r11, qword ptr [rbp - 0x28]
    r11 = v2673;

    // 0x1417350e4: mov r10, qword ptr [r11 + 0xf0]
    r10 = v2406;

    // 0x1417350f4: mov rdi, r10
    rdi = v3806;

    // 0x14173511e: add r13, rax
    r13 = v3866;

    // 0x141735130: add rdx, r13
    rdx = v3881;

    // 0x141735158: mov rsi, r9
    rsi = v3919;

    // 0x14173515f: mov rcx, rdx
    rcx = v3911;

    // 0x141735168: imul rbx, qword ptr [r11 + 0x158]
    rbx = t79;

    // 0x141735187: mov r11, r9
    r11 = v3919;

    // 0x1417351c2: mov rax, r9
    rax = v3919;

    // 0x1417351f1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3844;

    // 0x1417351fe: mov r10, rdi
    r10 = v4231;

    // 0x141735201: mov r11, qword ptr [rbp - 0x18]
    r11 = v3889;

    // 0x141735209: mov rcx, qword ptr [rbp - 8]
    rcx = v3806;

    // 0x141735224: mov rcx, r8
    rcx = v3959;

    // 0x14173525b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2673;

    // 0x14173525f: mov r9, qword ptr [rdi]
    r9 = v2710;

    // 0x141735266: mov r9, qword ptr [rdi + 8]
    r9 = v2048;

    // 0x141735271: mov r9, qword ptr [rdi + 0x150]
    r9 = v2403;

    // 0x14173527c: mov r9, qword ptr [rdi + 0x170]
    r9 = v2049;

    // 0x141735294: mov r9, qword ptr [rbp - 0x58]
    r9 = v2897;

    // 0x1417352d4: or rdx, rax
    rdx = v4547;

    // 0x1417352d7: mov r11, rdx
    r11 = v4563;

    // 0x1417352e8: mov rsi, r10
    rsi = v4462;

    // 0x1417352eb: xor rsi, rdx
    rsi = v4583;

    // 0x1417352f2: mov rcx, rsi
    rcx = v4594;

    // 0x1417352f9: mov rax, rsi
    rax = v4594;

    // 0x14173530d: mov r8, r10
    r8 = v4462;

    // 0x141735310: xor r8, rdi
    r8 = v4623;

    // 0x141735317: mov rcx, r8
    rcx = v4634;

    // 0x14173531e: mov r9, r8
    r9 = v4634;

    // 0x141735350: mov rdi, r10
    rdi = v4462;

    // 0x141735353: xor rdi, rdx
    rdi = v4702;

    // 0x14173535a: mov rcx, rdi
    rcx = v4713;

    // 0x141735361: mov r8, rdi
    r8 = v4713;

    // 0x14173538c: mov r8, r10
    r8 = v4462;

    // 0x14173538f: xor r8, rdx
    r8 = v4769;

    // 0x141735396: mov rcx, r8
    rcx = v4780;

    // 0x14173539d: mov r9, r8
    r9 = v4780;

    // 0x1417353d0: mov r8, r10
    r8 = v4462;

    // 0x1417353d3: xor r8, rdi
    r8 = v4852;

    // 0x1417353da: mov rcx, r8
    rcx = v4863;

    // 0x1417353e1: mov r9, r8
    r9 = v4863;

    // 0x14173541e: mov rdx, r10
    rdx = v4462;

    // 0x141735425: mov rax, r10
    rax = v4462;

    // 0x14173542b: mov r15, qword ptr [rbp - 0x48]
    r15 = v3083;

    // 0x14173542f: lea rcx, [r15 + r10]
    rcx = v4970;

    // 0x141735433: and rcx, rdi
    rcx = t80;

    // 0x14173543a: shr r15, 0x22
    r15 = t81;

    // 0x141735441: adc r15d, edx
    r15 = t82;

    // 0x141735444: shl r15, 0x22
    r15 = t83;

    // 0x141735448: or r15, rcx
    r15 = t84;

    // 0x141735455: mov rdx, r15
    rdx = v5019;

    // 0x141735458: xor rdx, rax
    rdx = t85;

    // 0x14173545b: imul rdx, rax
    rdx = t86;

    // 0x14173545f: mov rcx, rdx
    rcx = v5037;

    // 0x141735462: shr rcx, 0x3c
    rcx = t87;

    // 0x141735466: mov rdi, rdx
    rdi = v5037;

    // 0x141735469: shr rdi, 0x20
    rdi = t88;

    // 0x14173546d: shr rdi, cl
    rdi = t89;

    // 0x14173547a: mov r8, qword ptr [rbp - 0x30]
    r8 = v3785;

    // 0x141735482: xor rdi, rdx
    rdi = t90;

    // 0x141735485: imul rdi, rax
    rdi = t91;

    // 0x141735489: mov r8, rdi
    r8 = v5088;

    // 0x141735496: mov rdi, r15
    rdi = v5019;

    // 0x141735499: xor rdi, rax
    rdi = t92;

    // 0x14173549c: imul rdi, rax
    rdi = t93;

    // 0x1417354a0: mov rcx, rdi
    rcx = v5105;

    // 0x1417354a3: shr rcx, 0x3c
    rcx = t94;

    // 0x1417354a7: mov rdx, rdi
    rdx = v5105;

    // 0x1417354aa: shr rdx, 0x20
    rdx = t95;

    // 0x1417354ae: shr rdx, cl
    rdx = t96;

    // 0x1417354b1: xor rdx, rdi
    rdx = t97;

    // 0x1417354b4: imul rdx, rax
    rdx = t98;

    // 0x1417354b8: mov rcx, r8
    rcx = v5092;

    // 0x1417354bb: xor rcx, rdx
    rcx = t99;

    // 0x1417354c2: sub rcx, rsi
    rcx = v5147;

    // 0x1417354cf: add rax, rcx
    rax = t100;

    // 0x1417354dc: mov r8, r15
    r8 = v5019;

    // 0x1417354df: xor r8, rdi
    r8 = t101;

    // 0x1417354e2: imul r8, rdi
    r8 = t102;

    // 0x1417354e6: mov rcx, r8
    rcx = v5194;

    // 0x1417354e9: shr rcx, 0x3c
    rcx = t103;

    // 0x1417354ed: mov r9, r8
    r9 = v5194;

    // 0x1417354f0: shr r9, 0x20
    r9 = t104;

    // 0x1417354f4: shr r9, cl
    r9 = t105;

    // 0x1417354f7: xor r9, r8
    r9 = t106;

    // 0x1417354fa: imul r9, rdi
    r9 = t107;

    // 0x1417354fe: xor r9, rdx
    r9 = t108;

    // 0x14173550b: xor r8, r9
    r8 = t109;

    // 0x141735518: mov r9, r15
    r9 = v5019;

    // 0x14173551b: xor r9, rdi
    r9 = t110;

    // 0x14173551e: imul r9, rdi
    r9 = t111;

    // 0x141735522: mov rcx, r9
    rcx = v5261;

    // 0x141735525: shr rcx, 0x3c
    rcx = t112;

    // 0x141735529: mov r10, r9
    r10 = v5261;

    // 0x14173552c: shr r10, 0x20
    r10 = t113;

    // 0x141735530: shr r10, cl
    r10 = t114;

    // 0x141735533: xor r10, r9
    r10 = t115;

    // 0x141735536: imul r10, rdi
    r10 = t116;

    // 0x14173553a: xor r10, rdx
    r10 = t117;

    // 0x141735547: xor rcx, r10
    rcx = t118;

    // 0x14173554c: or rcx, r8
    rcx = t119;

    // 0x14173554f: sete dil
    rdi = t120;

    // 0x14173555d: mov r9, r15
    r9 = v5019;

    // 0x141735560: xor r9, r8
    r9 = t121;

    // 0x141735563: imul r9, r8
    r9 = t122;

    // 0x141735567: mov rcx, r9
    rcx = v5344;

    // 0x14173556a: shr rcx, 0x3c
    rcx = t123;

    // 0x14173556e: mov r10, r9
    r10 = v5344;

    // 0x141735571: shr r10, 0x20
    r10 = t124;

    // 0x141735575: shr r10, cl
    r10 = t125;

    // 0x141735578: xor r10, r9
    r10 = t126;

    // 0x14173557b: imul r10, r8
    r10 = t127;

    // 0x14173557f: xor r10, rdx
    r10 = t128;

    // 0x141735595: sete r14b
    r14 = t129;

    // 0x141735599: and r14d, edi
    r14 = t130;

    // 0x14173559c: imul rax, r14
    rax = t131;

    // 0x1417355a4: add rax, rsi
    rax = v5413;

    // 0x1417355a7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3223;

    // 0x1417355ab: or rsi, qword ptr [rbp - 0x10]
    rsi = t132;

    // 0x1417355af: mov r8, qword ptr [rbp - 0x80]
    r8 = v2852;

    // 0x1417355b6: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2805;

    // 0x1417355c9: sub rdx, rax
    rdx = t133;

    // 0x1417355d3: imul rdx, rcx
    rdx = v5460;

    // 0x1417355da: or rsi, qword ptr [rbp - 0x60]
    rsi = t134;

    // 0x1417355de: sete r10b
    r10 = t135;

    // 0x1417355ec: mov r13, qword ptr [rbp - 0x70]
    r13 = v2947;

    // 0x1417355f0: mov rdi, r13
    rdi = v5503;

    // 0x1417355f3: xor rdi, rsi
    rdi = t136;

    // 0x1417355f6: imul rdi, rsi
    rdi = t137;

    // 0x1417355fa: mov rcx, rdi
    rcx = v5514;

    // 0x1417355fd: shr rcx, 0x3c
    rcx = t138;

    // 0x141735601: mov r9, rdi
    r9 = v5514;

    // 0x141735604: shr r9, 0x20
    r9 = t139;

    // 0x141735608: shr r9, cl
    r9 = t140;

    // 0x14173560b: and r10d, r8d
    r10 = t141;

    // 0x14173560e: xor r9, rdi
    r9 = t142;

    // 0x141735611: imul r9, rsi
    r9 = t143;

    // 0x141735615: xor r9, qword ptr [rbp - 0x78]
    r9 = t144;

    // 0x14173561d: mov rcx, r9
    rcx = v5562;

    // 0x141735620: sub rcx, rax
    rcx = t145;

    // 0x141735623: sub rcx, rdx
    rcx = t146;

    // 0x141735630: add r8, rcx
    r8 = t147;

    // 0x14173563d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3330;

    // 0x141735644: xor rdi, r11
    rdi = t148;

    // 0x141735647: imul rdi, r11
    rdi = t149;

    // 0x14173564b: mov rcx, rdi
    rcx = v5619;

    // 0x14173564e: shr rcx, 0x3c
    rcx = t150;

    // 0x141735652: mov rsi, rdi
    rsi = v5619;

    // 0x141735655: mov r12, rdi
    r12 = v5619;

    // 0x141735658: shr rsi, 0x20
    rsi = t151;

    // 0x14173565c: shr rsi, cl
    rsi = t152;

    // 0x14173565f: imul r8, r10
    r8 = t153;

    // 0x141735667: lea rcx, [rdx + r8]
    rcx = t154;

    // 0x141735675: sub r9, rcx
    r9 = t155;

    // 0x141735678: sub r9, rax
    r9 = t156;

    // 0x14173567b: xor rsi, r12
    rsi = t157;

    // 0x14173567e: imul rsi, r11
    rsi = t158;

    // 0x141735682: xor rsi, qword ptr [rbp - 0x50]
    rsi = t159;

    // 0x14173568a: sub rsi, rax
    rsi = t160;

    // 0x14173568d: sub rsi, rdx
    rsi = t161;

    // 0x141735690: sub rsi, r8
    rsi = t162;

    // 0x14173569b: sub rsi, r9
    rsi = v5730;

    // 0x1417356a8: add rdx, rsi
    rdx = t163;

    // 0x1417356ab: add rax, qword ptr [rbp - 0x18]
    rax = t164;

    // 0x1417356af: add rax, rcx
    rax = t165;

    // 0x1417356b2: add rax, r9
    rax = v5768;

    // 0x1417356bf: add rcx, rax
    rcx = t166;

    // 0x1417356ca: add rcx, rdx
    rcx = v5786;

    // 0x1417356cd: mov r12, rcx
    r12 = v5798;

    // 0x1417356d4: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4419;

    // 0x1417356db: imul r14, r9
    r14 = t167;

    // 0x1417356e9: imul rax, r14
    rax = t168;

    // 0x1417356f7: imul rcx, r14
    rcx = t169;

    // 0x141735708: mov r8, qword ptr [rbp - 0x98]
    r8 = v2792;

    // 0x14173571f: mov rsi, rcx
    rsi = v5833;

    // 0x141735722: sub rsi, r9
    rsi = t170;

    // 0x141735725: add rdx, rsi
    rdx = t171;

    // 0x141735736: add rdi, rsi
    rdi = t172;

    // 0x141735739: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5876;

    // 0x14173573e: sub rdi, rdx
    rdi = t173;

    // 0x14173574b: add rsi, rdi
    rsi = t174;

    // 0x14173574e: add rax, r9
    rax = t175;

    // 0x141735751: sub rcx, rdx
    rcx = t176;

    // 0x141735754: add rax, rdx
    rax = t177;

    // 0x141735757: imul rsi, r10
    rsi = t178;

    // 0x14173575b: sub rcx, rsi
    rcx = t179;

    // 0x14173575e: add rax, rsi
    rax = t180;

    // 0x141735769: add rax, rcx
    rax = v5956;

    // 0x141735776: imul r14, qword ptr [rbp - 0x20]
    r14 = t181;

    // 0x14173577f: mov rcx, r14
    rcx = v5978;

    // 0x141735782: and rcx, r13
    rcx = t182;

    // 0x141735785: add rcx, rcx
    rcx = t183;

    // 0x141735788: lea rdx, [r14 + r13]
    rdx = t184;

    // 0x14173578c: mov rsi, rdx
    rsi = v6010;

    // 0x14173578f: sub rdx, rcx
    rdx = t185;

    // 0x141735792: mov rdi, r13
    rdi = v5503;

    // 0x141735795: shr rdi, 0x21
    rdi = t186;

    // 0x141735799: mov rcx, r14
    rcx = v5978;

    // 0x14173579c: shr rcx, 0x21
    rcx = t187;

    // 0x1417357a0: and edi, ecx
    rdi = t188;

    // 0x1417357a2: mov r8, r14
    r8 = v5978;

    // 0x1417357af: and r8, r10
    r8 = t189;

    // 0x1417357b2: and rsi, r10
    rsi = t190;

    // 0x1417357b5: mov r9, r13
    r9 = v5503;

    // 0x1417357b8: shr r9, 0x22
    r9 = t191;

    // 0x1417357bc: mov rcx, r14
    rcx = v5978;

    // 0x1417357bf: shr rcx, 0x22
    rcx = t192;

    // 0x1417357c6: adc ecx, r9d
    rcx = t193;

    // 0x1417357c9: and rdx, r10
    rdx = t194;

    // 0x1417357cf: sbb ecx, edi
    rcx = t195;

    // 0x1417357d1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2673;

    // 0x1417357dc: shl rcx, 0x22
    rcx = t196;

    // 0x1417357e0: or rcx, rdx
    rcx = t197;

    // 0x1417357f1: imul rdx, rcx
    rdx = t198;

    // 0x1417357ff: mov r14, qword ptr [rbp - 0x38]
    r14 = v4924;

    // 0x14173582b: add r12, rdx
    r12 = v6167;

    // 0x14173582e: imul rcx, rax
    rcx = t199;

    // 0x141735832: add rcx, r13
    rcx = t200;

    // 0x141735839: add r14, rcx
    r14 = v6209;

    // 0x141735846: mov rdx, r15
    rdx = v5019;

    // 0x141735849: xor rdx, rax
    rdx = t201;

    // 0x14173584c: imul rdx, rax
    rdx = t202;

    // 0x141735850: mov rcx, rdx
    rcx = v6240;

    // 0x141735853: shr rcx, 0x3c
    rcx = t203;

    // 0x141735857: mov rsi, rdx
    rsi = v6240;

    // 0x14173585a: shr rsi, 0x20
    rsi = t204;

    // 0x14173585e: shr rsi, cl
    rsi = t205;

    // 0x141735861: xor rsi, rdx
    rsi = t206;

    // 0x14173586e: xor r15, rdx
    r15 = t207;

    // 0x141735871: imul r15, rdx
    r15 = t208;

    // 0x141735875: mov rcx, r15
    rcx = v6285;

    // 0x141735878: shr rcx, 0x3c
    rcx = t209;

    // 0x14173587c: mov r9, r15
    r9 = v6285;

    // 0x14173587f: shr r9, 0x20
    r9 = t210;

    // 0x141735883: shr r9, cl
    r9 = t211;

    // 0x141735886: imul rsi, rax
    rsi = t212;

    // 0x14173588a: xor r9, r15
    r9 = t213;

    // 0x14173588d: imul r9, rdx
    r9 = t214;

    // 0x141735891: xor r9, rsi
    r9 = t215;

    // 0x14173589e: xor rax, r9
    rax = t216;

    // 0x1417358ab: imul rcx, rax
    rcx = t217;

    // 0x1417358af: mov rdx, qword ptr [rbp - 8]
    rdx = v3806;

    // 0x1417358b3: sub rcx, rdx
    rcx = v6347;

    // 0x1417358c0: add rsi, rcx
    rsi = t218;

    // 0x1417358c3: mov r11, qword ptr [rbp - 0x30]
    r11 = v5406;

    // 0x1417358c7: imul rsi, r11
    rsi = t219;

    // 0x1417358cb: add rdx, rsi
    rdx = v6373;

    // 0x1417358dc: mov rax, qword ptr [rbp - 0x40]
    rax = v4563;

    // 0x1417358e4: sub rax, rdx
    rax = t220;

    // 0x1417358e7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5468;

    // 0x1417358eb: imul rax, rdx
    rax = v6404;

    // 0x1417358f9: add rdi, r10
    rdi = v6418;

    // 0x1417358fc: imul rdi, r11
    rdi = t221;

    // 0x141735904: sub r10, rdi
    r10 = t222;

    // 0x141735911: add r13, r10
    r13 = t223;

    // 0x141735914: imul r13, rdx
    r13 = v6453;

    // 0x141735918: mov r8, qword ptr [rbp - 0x60]
    r8 = v5544;

    // 0x14173591c: or rdx, r8
    rdx = t224;

    // 0x14173591f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3702;

    // 0x141735926: or rdx, r9
    rdx = v6467;

    // 0x141735933: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4406;

    // 0x14173593a: imul r15, r11
    r15 = t225;

    // 0x14173593e: or r11, rdx
    r11 = t226;

    // 0x141735941: imul r11, r14
    r11 = t227;

    // 0x141735945: add r11, r12
    r11 = t228;

    // 0x141735948: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x141735954: mov r11, qword ptr [rbp - 8]
    r11 = v6377;

    // 0x141735958: sub rcx, r11
    rcx = t229;

    // 0x14173595b: add r11, rax
    r11 = t230;

    // 0x14173595e: sub rcx, rax
    rcx = t231;

    // 0x141735961: add rax, rsi
    rax = t232;

    // 0x141735964: imul rcx, r8
    rcx = t233;

    // 0x141735968: add r11, rcx
    r11 = t234;

    // 0x14173596b: add rax, rcx
    rax = t235;

    // 0x14173596e: neg rax
    rax = t236;

    // 0x141735975: add rax, r11
    rax = v6569;

    // 0x14173598a: imul rax, qword ptr [rbp - 0x20]
    rax = t237;

    // 0x14173598f: imul rax, rdx
    rax = t238;

    // 0x141735993: add rax, qword ptr [rbp - 0x50]
    rax = t239;

    // 0x14173599f: mov rax, qword ptr [rbp - 0xc8]
    rax = v3991;

    // 0x1417359ae: mov rax, qword ptr [rbp - 0x88]
    rax = v4445;

    // 0x1417359b5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4462;

    // 0x1417359b9: sub rax, rcx
    rax = v6658;

    // 0x1417359bc: imul rax, rdx
    rax = t240;

    // 0x1417359c0: add rax, rcx
    rax = v6670;

    // 0x1417359cb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5562;

    // 0x1417359cf: sub rcx, r15
    rcx = t241;

    // 0x1417359dc: add rax, rcx
    rax = t242;

    // 0x1417359f0: imul rax, r8
    rax = t243;

    // 0x1417359f7: sub rcx, r15
    rcx = t244;

    // 0x1417359fa: sub rcx, rax
    rcx = t245;

    // 0x141735a07: add rdx, rcx
    rdx = t246;

    // 0x141735a0a: add r15, rdi
    r15 = t247;

    // 0x141735a0d: add r15, rax
    r15 = t248;

    // 0x141735a1a: add rax, r15
    rax = t249;

    // 0x141735a21: add rax, rdx
    rax = v6778;

    // 0x141735a2c: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141735a33: add rbx, rax
    rbx = v6809;

    // 0x141735a36: mov r11, qword ptr [rbp - 0x48]
    r11 = v5147;

    // 0x141735a3a: sub rax, r11
    rax = t250;

    // 0x141735a47: add rcx, rax
    rcx = t251;

    // 0x141735a52: add rax, qword ptr [rbp - 0x78]
    rax = t252;

    // 0x141735a56: sub rax, rcx
    rax = v6843;

    // 0x141735a63: add rdx, rax
    rdx = t253;

    // 0x141735a6e: mov rax, r11
    rax = v6819;

    // 0x141735a71: add rax, rdi
    rax = t254;

    // 0x141735a74: add rax, rcx
    rax = v6875;

    // 0x141735a77: mov rcx, rax
    rcx = v6883;

    // 0x141735a84: add rax, rcx
    rax = t255;

    // 0x141735a87: add rax, rdx
    rax = v6895;

    // 0x141735a92: sub r10, r13
    r10 = t256;

    // 0x141735a9f: add rax, r10
    rax = t257;

    // 0x141735aa2: imul rax, r8
    rax = t258;

    // 0x141735aa6: sub r10, rax
    r10 = t259;

    // 0x141735ab3: add rcx, r10
    rcx = t260;

    // 0x141735aba: add rbx, qword ptr [rbp - 0x70]
    rbx = t261;

    // 0x141735abe: add rbx, r13
    rbx = t262;

    // 0x141735ac1: add rbx, rax
    rbx = t263;

    // 0x141735ac4: add rbx, rcx
    rbx = v6982;

    // 0x141735ad1: add rax, rbx
    rax = t264;

    // 0x141735ad4: add rax, qword ptr [rbp - 0x68]
    rax = t265;

    // 0x141735adf: pop rbp
    rbp = v2057;

    // 0x1403da0de: mov rsp, r12
    rsp = v6518;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5968;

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
    rsi = v6510;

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
    rax = v6597;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6626;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6645;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6674;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403da0ee: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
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
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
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
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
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
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t315;
    *(uint8_t*)0x7fff001fef46 = t316;
    *(uint8_t*)0x7fff001fef45 = t317;
    *(uint8_t*)0x7fff001fef44 = t318;
    *(uint8_t*)0x7fff001fef43 = t319;
    *(uint8_t*)0x7fff001fef42 = t320;
    *(uint8_t*)0x7fff001fef41 = t321;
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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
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
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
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

    // 0x1403c346d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14222c10c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14222c11d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141734d67: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141734d7a: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141734da3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x13be93fd0964675;

    // 0x141734db7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x13be93fd0964676;

    // 0x141734dbe: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v2852;

    // 0x141734de3: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2897;

    // 0x141734e06: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe7648223e84a965c;

    // 0x141734e22: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x4b;
    *(uint8_t*)0x7fff001feda6 = 0x35;
    *(uint8_t*)0x7fff001feda5 = 0xeb;
    *(uint8_t*)0x7fff001feda4 = 0x22;
    *(uint8_t*)0x7fff001feda3 = 0xeb;
    *(uint8_t*)0x7fff001feda2 = 0xdc;
    *(uint8_t*)0x7fff001feda1 = 0x80;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x141734e9a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t350;
    *(uint8_t*)0x7fff001fedee = t351;
    *(uint8_t*)0x7fff001feded = t352;
    *(uint8_t*)0x7fff001fedec = t353;
    *(uint8_t*)0x7fff001fedeb = t354;
    *(uint8_t*)0x7fff001fedea = t355;
    *(uint8_t*)0x7fff001fede9 = t356;
    *(uint64_t*)0x7fff001fede8 = v3083;

    // 0x141734eb1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
    *(uint64_t*)0x7fff001fee20 = v3114;

    // 0x141734ec6: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t364;
    *(uint8_t*)0x7fff001fedc6 = t365;
    *(uint8_t*)0x7fff001fedc5 = t366;
    *(uint8_t*)0x7fff001fedc4 = t367;
    *(uint8_t*)0x7fff001fedc3 = t368;
    *(uint8_t*)0x7fff001fedc2 = t369;
    *(uint8_t*)0x7fff001fedc1 = t370;
    *(uint64_t*)0x7fff001fedc0 = v2947;

    // 0x141734eec: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t371;
    *(uint8_t*)0x7fff001fedbe = t372;
    *(uint8_t*)0x7fff001fedbd = t373;
    *(uint8_t*)0x7fff001fedbc = t374;
    *(uint8_t*)0x7fff001fedbb = t375;
    *(uint8_t*)0x7fff001fedba = t376;
    *(uint8_t*)0x7fff001fedb9 = t377;
    *(uint64_t*)0x7fff001fedb8 = v3079;

    // 0x141734f00: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t378;
    *(uint8_t*)0x7fff001fedce = t379;
    *(uint8_t*)0x7fff001fedcd = t380;
    *(uint8_t*)0x7fff001fedcc = t381;
    *(uint8_t*)0x7fff001fedcb = t382;
    *(uint8_t*)0x7fff001fedca = t383;
    *(uint8_t*)0x7fff001fedc9 = t384;
    *(uint64_t*)0x7fff001fedc8 = v3223;

    // 0x141734f46: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t385;
    *(uint8_t*)0x7fff001fedd6 = t386;
    *(uint8_t*)0x7fff001fedd5 = t387;
    *(uint8_t*)0x7fff001fedd4 = t388;
    *(uint8_t*)0x7fff001fedd3 = t389;
    *(uint8_t*)0x7fff001fedd2 = t390;
    *(uint8_t*)0x7fff001fedd1 = t391;
    *(uint64_t*)0x7fff001fedd0 = v3310;

    // 0x141734f85: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x141734fd2: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t392;
    *(uint8_t*)0x7fff001fed76 = t393;
    *(uint8_t*)0x7fff001fed75 = t394;
    *(uint8_t*)0x7fff001fed74 = t395;
    *(uint8_t*)0x7fff001fed73 = t396;
    *(uint8_t*)0x7fff001fed72 = t397;
    *(uint8_t*)0x7fff001fed71 = t398;
    *(uint64_t*)0x7fff001fed70 = v3330;

    // 0x141735001: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t399;
    *(uint8_t*)0x7fff001fede6 = t400;
    *(uint8_t*)0x7fff001fede5 = t401;
    *(uint8_t*)0x7fff001fede4 = t402;
    *(uint8_t*)0x7fff001fede3 = t403;
    *(uint8_t*)0x7fff001fede2 = t404;
    *(uint8_t*)0x7fff001fede1 = t405;
    *(uint64_t*)0x7fff001fede0 = v3452;

    // 0x14173505e: cmp r12, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x141735072: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3657;

    // 0x141735082: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3689;

    // 0x14173508c: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3702;

    // 0x1417350dc: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3785;

    // 0x1417350eb: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3806;

    // 0x141735108: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v3844;

    // 0x14173511a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3866;

    // 0x141735128: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3889;

    // 0x141735170: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t407;
    *(uint8_t*)0x7fff001fed6e = t408;
    *(uint8_t*)0x7fff001fed6d = t409;
    *(uint8_t*)0x7fff001fed6c = t410;
    *(uint8_t*)0x7fff001fed6b = t411;
    *(uint8_t*)0x7fff001fed6a = t412;
    *(uint8_t*)0x7fff001fed69 = t413;
    *(uint64_t*)0x7fff001fed68 = v3991;

    // 0x14173519c: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417351a5: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417351c9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4146;

    // 0x1417351cd: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417351d7: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173522d: cmp qword ptr [rbp - 0x20], r13
    *(bytes<0>*)<sym> = v3866;

    // 0x141735238: cmp r13, r8
    *(bytes<0>*)<sym> = v3952;

    // 0x141735258: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141735262: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x9b;
    *(uint8_t*)0x7fff001fee1e = 0x1e;
    *(uint8_t*)0x7fff001fee1d = 0x7c;
    *(uint8_t*)0x7fff001fee1c = 0x8;
    *(uint8_t*)0x7fff001fee1b = 0xbe;
    *(uint8_t*)0x7fff001fee1a = 0xd0;
    *(uint8_t*)0x7fff001fee19 = 0xc8;
    *(uint64_t*)0x7fff001fee18 = v4406;

    // 0x14173526a: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t414;
    *(uint8_t*)0x7fff001fed7e = t415;
    *(uint8_t*)0x7fff001fed7d = t416;
    *(uint8_t*)0x7fff001fed7c = t417;
    *(uint8_t*)0x7fff001fed7b = t418;
    *(uint8_t*)0x7fff001fed7a = t419;
    *(uint8_t*)0x7fff001fed79 = t420;
    *(uint64_t*)0x7fff001fed78 = v4419;

    // 0x141735278: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t421;
    *(uint8_t*)0x7fff001fee16 = t422;
    *(uint8_t*)0x7fff001fee15 = t423;
    *(uint8_t*)0x7fff001fee14 = t424;
    *(uint8_t*)0x7fff001fee13 = t425;
    *(uint8_t*)0x7fff001fee12 = t426;
    *(uint8_t*)0x7fff001fee11 = t427;
    *(uint64_t*)0x7fff001fee10 = v4432;

    // 0x141735283: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t428;
    *(uint8_t*)0x7fff001fedae = t429;
    *(uint8_t*)0x7fff001fedad = t430;
    *(uint8_t*)0x7fff001fedac = t431;
    *(uint8_t*)0x7fff001fedab = t432;
    *(uint8_t*)0x7fff001fedaa = t433;
    *(uint8_t*)0x7fff001feda9 = t434;
    *(uint64_t*)0x7fff001feda8 = v4445;

    // 0x1417352a3: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417352da: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v4563;

    // 0x1417353ff: cmp r9, rax
    *(bytes<0>*)<sym> = 0x40e118b683bea29;

    // 0x14173540c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4924;

    // 0x141735421: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4462;

    // 0x14173543e: cmp rcx, rax
    *(bytes<0>*)<sym> = v4974;

    // 0x141735441: adc r15d, edx
    *(bytes<0>*)<sym> = t435;

    // 0x14173547e: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v4570;

    // 0x1417354be: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t436;
    *(uint8_t*)0x7fff001fedee = t437;
    *(uint8_t*)0x7fff001feded = t438;
    *(uint8_t*)0x7fff001fedec = t439;
    *(uint8_t*)0x7fff001fedeb = t440;
    *(uint8_t*)0x7fff001fedea = t441;
    *(uint8_t*)0x7fff001fede9 = t442;
    *(uint64_t*)0x7fff001fede8 = v5147;

    // 0x14173558c: cmp r10, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x141735599: and r14d, edi
    *(bytes<0>*)<sym> = t444;

    // 0x1417355a0: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t445;
    *(uint8_t*)0x7fff001fee06 = t446;
    *(uint8_t*)0x7fff001fee05 = t447;
    *(uint8_t*)0x7fff001fee04 = t448;
    *(uint8_t*)0x7fff001fee03 = t449;
    *(uint8_t*)0x7fff001fee02 = t450;
    *(uint8_t*)0x7fff001fee01 = t451;
    *(uint64_t*)0x7fff001fee00 = v5406;

    // 0x1417355cf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5468;

    // 0x14173560b: and r10d, r8d
    *(bytes<0>*)<sym> = t452;

    // 0x141735619: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t453;
    *(uint8_t*)0x7fff001fedb6 = t454;
    *(uint8_t*)0x7fff001fedb5 = t455;
    *(uint8_t*)0x7fff001fedb4 = t456;
    *(uint8_t*)0x7fff001fedb3 = t457;
    *(uint8_t*)0x7fff001fedb2 = t458;
    *(uint8_t*)0x7fff001fedb1 = t459;
    *(uint64_t*)0x7fff001fedb0 = v5562;

    // 0x141735663: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t460;
    *(uint8_t*)0x7fff001fedd6 = t461;
    *(uint8_t*)0x7fff001fedd5 = t462;
    *(uint8_t*)0x7fff001fedd4 = t463;
    *(uint8_t*)0x7fff001fedd3 = t464;
    *(uint8_t*)0x7fff001fedd2 = t465;
    *(uint8_t*)0x7fff001fedd1 = t466;
    *(uint64_t*)0x7fff001fedd0 = v5544;

    // 0x141735686: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t467;
    *(uint8_t*)0x7fff001fedbe = t468;
    *(uint8_t*)0x7fff001fedbd = t469;
    *(uint8_t*)0x7fff001fedbc = t470;
    *(uint8_t*)0x7fff001fedbb = t471;
    *(uint8_t*)0x7fff001fedba = t472;
    *(uint8_t*)0x7fff001fedb9 = t473;
    *(uint64_t*)0x7fff001fedb8 = v5696;

    // 0x1417356d0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t474;
    *(uint8_t*)0x7fff001fedce = t475;
    *(uint8_t*)0x7fff001fedcd = t476;
    *(uint8_t*)0x7fff001fedcc = t477;
    *(uint8_t*)0x7fff001fedcb = t478;
    *(uint8_t*)0x7fff001fedca = t479;
    *(uint8_t*)0x7fff001fedc9 = t480;
    *(uint64_t*)0x7fff001fedc8 = v5798;

    // 0x14173577b: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t481;
    *(uint8_t*)0x7fff001fede6 = t482;
    *(uint8_t*)0x7fff001fede5 = t483;
    *(uint8_t*)0x7fff001fede4 = t484;
    *(uint8_t*)0x7fff001fede3 = t485;
    *(uint8_t*)0x7fff001fede2 = t486;
    *(uint8_t*)0x7fff001fede1 = t487;
    *(uint64_t*)0x7fff001fede0 = v5978;

    // 0x1417357a0: and edi, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x1417357c3: cmp rsi, r8
    *(bytes<0>*)<sym> = t489;

    // 0x1417357c6: adc ecx, r9d
    *(bytes<0>*)<sym> = t490;

    // 0x1417357cc: cmp rsi, rdx
    *(bytes<0>*)<sym> = t491;

    // 0x1417357cf: sbb ecx, edi
    *(bytes<0>*)<sym> = t492;

    // 0x1417357d5: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fee47 = t493;
    *(uint8_t*)0x7fff001fee46 = t494;
    *(uint8_t*)0x7fff001fee45 = t495;
    *(uint8_t*)0x7fff001fee44 = t496;
    *(uint8_t*)0x7fff001fee43 = t497;
    *(uint8_t*)0x7fff001fee42 = t498;
    *(uint8_t*)0x7fff001fee41 = t499;
    *(uint64_t*)0x7fff001fee40 = v5806;

    // 0x1417357d8: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v5968;

    // 0x1417358ce: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t507;
    *(uint8_t*)0x7fff001fee2e = t508;
    *(uint8_t*)0x7fff001fee2d = t509;
    *(uint8_t*)0x7fff001fee2c = t510;
    *(uint8_t*)0x7fff001fee2b = t511;
    *(uint8_t*)0x7fff001fee2a = t512;
    *(uint8_t*)0x7fff001fee29 = t513;
    *(uint64_t*)0x7fff001fee28 = v6377;

    // 0x141735900: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t514;
    *(uint8_t*)0x7fff001fedc6 = t515;
    *(uint8_t*)0x7fff001fedc5 = t516;
    *(uint8_t*)0x7fff001fedc4 = t517;
    *(uint8_t*)0x7fff001fedc3 = t518;
    *(uint8_t*)0x7fff001fedc2 = t519;
    *(uint8_t*)0x7fff001fedc1 = t520;
    *(uint64_t*)0x7fff001fedc0 = v6428;

    // 0x14173594c: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t521;
    *(uint8_t*)0x7fff001feece = t522;
    *(uint8_t*)0x7fff001feecd = t523;
    *(uint8_t*)0x7fff001feecc = t524;
    *(uint8_t*)0x7fff001feecb = t525;
    *(uint8_t*)0x7fff001feeca = t526;
    *(uint8_t*)0x7fff001feec9 = t527;
    *(uint64_t*)0x7fff001feec8 = v6510;

    // 0x141735978: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t528;
    *(uint8_t*)0x7fff001fef36 = t529;
    *(uint8_t*)0x7fff001fef35 = t530;
    *(uint8_t*)0x7fff001fef34 = t531;
    *(uint8_t*)0x7fff001fef33 = t532;
    *(uint8_t*)0x7fff001fef32 = t533;
    *(uint8_t*)0x7fff001fef31 = t534;
    *(uint64_t*)0x7fff001fef30 = v6597;

    // 0x141735997: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t535;
    *(uint8_t*)0x7fff001fef96 = t536;
    *(uint8_t*)0x7fff001fef95 = t537;
    *(uint8_t*)0x7fff001fef94 = t538;
    *(uint8_t*)0x7fff001fef93 = t539;
    *(uint8_t*)0x7fff001fef92 = t540;
    *(uint8_t*)0x7fff001fef91 = t541;
    *(uint64_t*)0x7fff001fef90 = v6626;

    // 0x1417359a6: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t542;
    *(uint8_t*)0x7fff001fef9e = t543;
    *(uint8_t*)0x7fff001fef9d = t544;
    *(uint8_t*)0x7fff001fef9c = t545;
    *(uint8_t*)0x7fff001fef9b = t546;
    *(uint8_t*)0x7fff001fef9a = t547;
    *(uint8_t*)0x7fff001fef99 = t548;
    *(uint64_t*)0x7fff001fef98 = v6645;

    // 0x1417359c3: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v6674;

    // 0x141735a24: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t556;
    *(uint8_t*)0x7fff001fefde = t557;
    *(uint8_t*)0x7fff001fefdd = t558;
    *(uint8_t*)0x7fff001fefdc = t559;
    *(uint8_t*)0x7fff001fefdb = t560;
    *(uint8_t*)0x7fff001fefda = t561;
    *(uint8_t*)0x7fff001fefd9 = t562;
    *(uint64_t*)0x7fff001fefd8 = v6790;

    // 0x141735a8a: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t563;
    *(uint8_t*)0x7fff001fefe6 = t564;
    *(uint8_t*)0x7fff001fefe5 = t565;
    *(uint8_t*)0x7fff001fefe4 = t566;
    *(uint8_t*)0x7fff001fefe3 = t567;
    *(uint8_t*)0x7fff001fefe2 = t568;
    *(uint8_t*)0x7fff001fefe1 = t569;
    *(uint64_t*)0x7fff001fefe0 = v6903;

    // 0x1403da0e1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x1403da0e6;

    // 0x1403da0ee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x1403da0f2;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t570;
    *(uint8_t*)0x600000000400 = t570;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t571;
    *(uint8_t*)0x600000000400 = t571;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t572;
    *(uint8_t*)0x600000000400 = t572;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t573;
    *(uint8_t*)0x600000000400 = t573;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t574;
    *(uint8_t*)0x600000000400 = t574;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t575;
    *(uint8_t*)0x600000000400 = t575;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t576;
    *(uint8_t*)0x600000000400 = t576;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t577;
    *(uint8_t*)0x600000000400 = t577;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t578;
    *(uint8_t*)0x600000000400 = t578;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t579;
    *(uint8_t*)0x600000000400 = t579;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t580;
    *(uint8_t*)0x600000000400 = t580;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t581;
    *(uint8_t*)0x600000000400 = t581;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t582;
    *(uint8_t*)0x600000000400 = t582;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t583;
    *(uint8_t*)0x600000000400 = t583;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t584;
    *(uint8_t*)0x600000000400 = t584;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t585;
    *(uint8_t*)0x600000000400 = t585;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t586;
    *(uint8_t*)0x600000000400 = t586;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t587;
    *(uint8_t*)0x600000000400 = t587;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t588;
    *(uint8_t*)0x600000000400 = t588;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t589;
    *(uint8_t*)0x600000000400 = t589;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t590;
    *(uint8_t*)0x600000000400 = t590;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t591;
    *(uint8_t*)0x600000000400 = t591;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t592;
    *(uint8_t*)0x600000000400 = t592;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t593;
    *(uint8_t*)0x600000000400 = t593;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t594;
    *(uint8_t*)0x600000000400 = t594;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t595;
    *(uint8_t*)0x600000000400 = t595;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t596;
    *(uint8_t*)0x600000000400 = t596;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t597;
    *(uint8_t*)0x600000000400 = t597;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t598;
    *(uint8_t*)0x600000000400 = t598;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t599;
    *(uint8_t*)0x600000000400 = t599;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t600;
    *(uint8_t*)0x600000000400 = t600;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t601;
    *(uint8_t*)0x600000000400 = t601;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t602;
    *(uint8_t*)0x600000000400 = t602;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t603;
    *(uint8_t*)0x600000000400 = t603;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t604;
    *(uint8_t*)0x600000000400 = t604;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t605;
    *(uint8_t*)0x600000000400 = t605;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t606;
    *(uint8_t*)0x600000000400 = t606;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t607;
    *(uint8_t*)0x600000000400 = t607;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t608;
    *(uint8_t*)0x600000000400 = t608;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t609;
    *(uint8_t*)0x600000000400 = t609;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t610;
    *(uint8_t*)0x600000000400 = t610;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t611;
    *(uint8_t*)0x600000000400 = t611;
```
