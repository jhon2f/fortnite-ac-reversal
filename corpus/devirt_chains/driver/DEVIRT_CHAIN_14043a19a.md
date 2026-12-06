# Devirtualized pseudocode — chain driver_14043a19a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043a19a` |
| seed | `0x264cb6a7524cbb2c` |
| insns_emulated | `3711` |
| expected_insns | `1035` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4ae5ef0221ce6fc7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1010 |
| raw mem_writes | 6331 |
| stmts after lifting | 2259 |
| constant-only writes before fold | 1166 |
| constant-only writes after fold  | 1166 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 598 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x4ae5ef0221ce5b99
   rcx = 0x1d3d19b75093453f
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x7fff001ff060
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x4ae5ef0221ce6fc9
```

## CSE common sub-expressions

```
    t1 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3165)
    t2 = (v3267 ^ v3254)
    t3 = (v3269 * v3254)
    t4 = (v3280 >> 0x3c)
    t5 = (v3289 >> 0x20)
    t6 = (v3291 >> (zext<64>(extract<7:0>(v3282)) & 0x3f))
    t7 = (v3298 ^ v3276)
    t8 = (v3321 * v3254)
    t9 = (v3334 ^ v3332)
   t10 = (v3336 * v3332)
   t11 = (v3347 >> 0x3c)
   t12 = (v3356 >> 0x20)
   t13 = (v3358 >> (zext<64>(extract<7:0>(v3349)) & 0x3f))
   t14 = (v3365 ^ v3343)
   t15 = (v3372 * v3332)
   t16 = (v3328 ^ v3379)
   t17 = (v3392 ^ v3390)
   t18 = (v3394 * v3390)
   t19 = (v3405 >> 0x3c)
   t20 = (v3414 >> 0x20)
   t21 = (v3416 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
   t22 = (v3430 ^ v3383)
   t23 = (v3423 ^ v3401)
   t24 = (v3439 * v3390)
   t25 = (v3446 ^ v3379)
   t26 = (v3219 ^ v3457)
   t27 = (v3459 * v3457)
   t28 = (v3470 >> 0x3c)
   t29 = (v3479 >> 0x20)
   t30 = (v3481 >> (zext<64>(extract<7:0>(v3472)) & 0x3f))
   t31 = (v3495 ^ v3450)
   t32 = (v3497 | v3432)
   t33 = (v3488 ^ v3466)
   t34 = (v3511 * v3457)
   t35 = (v3518 ^ v3379)
   t36 = (v3529 ^ v3522)
   t37 = (v3531 | v3504)
   t38 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3548)
   t39 = (v4095 - v3959)
   t40 = (v4068 + v4097)
   t41 = (v4097 - v4113)
   t42 = (v4087 + v4117)
   t43 = (v4135 + v4117)
   t44 = (v4113 + v3959)
   t45 = (v4150 + v4158)
   t46 = (v4142 - v4158)
   t47 = (v4178 + v4170)
   t48 = (v5030 ^ v5026)
   t49 = (v5032 * v5026)
   t50 = (v5043 >> 0x3c)
   t51 = (v5052 >> 0x20)
   t52 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
   t53 = (v5061 ^ v5039)
   t54 = (v5076 * v5026)
   t55 = (v5089 ^ v5087)
   t56 = (v5091 * v5087)
   t57 = (v5102 >> 0x3c)
   t58 = (v5111 >> 0x20)
   t59 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
   t60 = (v5120 ^ v5098)
   t61 = (v5127 * v5087)
   t62 = (v5134 ^ v5083)
   t63 = (v5145 ^ v5138)
   t64 = (v5169 ^ v5167)
   t65 = (v5171 * v5167)
   t66 = (v5182 >> 0x3c)
   t67 = (v5191 >> 0x20)
   t68 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
   t69 = (v5200 ^ v5178)
   t70 = (v5207 * v5167)
   t71 = (v5214 ^ v5083)
   t72 = (v5225 ^ v5218)
   t73 = (v5283 | v5227)
   t74 = concat(0xc53b80bede410a, ((v5290 == 1) ? 0x1 : 0x0))
   t75 = concat(0xc53b80bede410a, (((v5290 == 1) ? 0x1 : 0x0) & 0x1))
   t76 = (v5303 ^ v5301)
   t77 = (v5305 * v5301)
   t78 = (v5316 >> 0x3c)
   t79 = (v5325 >> 0x20)
   t80 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
   t81 = (v5334 ^ v5312)
   t82 = (v5341 * v5301)
   t83 = (v5348 ^ v5083)
   t84 = (v5359 ^ v5352)
   t85 = concat(0x0, ((v5366 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5384)
   t87 = zext<?>(v5387)
   t88 = (v5397 ^ v5395)
   t89 = (v5399 * v5395)
   t90 = (v5410 >> 0x3c)
   t91 = (v5419 >> 0x20)
   t92 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
   t93 = (v5428 ^ v5406)
   t94 = (v5435 * v5395)
   t95 = (v5442 ^ v5083)
   t96 = (v5446 - v5068)
   t97 = (v5453 - v5279)
   t98 = (v5469 + v5461)
   t99 = (v5483 ^ v5479)
  t100 = (v5485 * v5479)
  t101 = (v5496 >> 0x3c)
  t102 = (v5505 >> 0x20)
  t103 = (v5507 >> (zext<64>(extract<7:0>(v5498)) & 0x3f))
  t104 = (v5514 ^ v5492)
  t105 = (v5530 ^ v5528)
  t106 = (v5532 * v5528)
  t107 = (v5543 >> 0x3c)
  t108 = (v5552 >> 0x20)
  t109 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
  t110 = (v5521 * v5479)
  t111 = (v5561 ^ v5539)
  t112 = (v5572 * v5528)
  t113 = (v5568 ^ v5579)
  t114 = (v5592 ^ v5590)
  t115 = (v5594 * v5590)
  t116 = (v5605 >> 0x3c)
  t117 = (v5614 >> 0x20)
  t118 = (v5616 >> (zext<64>(extract<7:0>(v5607)) & 0x3f))
  t119 = (v5630 ^ v5583)
  t120 = (v5623 ^ v5601)
  t121 = (v5639 * v5590)
  t122 = (v5646 ^ v5579)
  t123 = (v5657 ^ v5650)
  t124 = (v5659 | v5632)
  t125 = (v5675 ^ v5673)
  t126 = (v5677 * v5673)
  t127 = (v5688 >> 0x3c)
  t128 = (v5697 >> 0x20)
  t129 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
  t130 = (v5706 ^ v5684)
  t131 = (v5713 * v5673)
  t132 = (v5720 ^ v5579)
  t133 = (v5731 ^ v5724)
  t134 = (v5471 * v5388)
  t135 = (v5279 + v5753)
  t136 = (v5768 + v5068)
  t137 = (v5778 - v5770)
  t138 = (v5733 | v5666)
  t139 = concat(0x0, ((v5817 == 1) ? 0x1 : 0x0))
  t140 = (v5823 ^ v5821)
  t141 = (v5825 * v5821)
  t142 = (v5836 >> 0x3c)
  t143 = (v5832 >> 0x20)
  t144 = (v5847 >> (zext<64>(extract<7:0>(v5840)) & 0x3f))
  t145 = (v5854 ^ v5838)
  t146 = (v5868 * v5821)
  t147 = (v5875 ^ v5579)
  t148 = (v5879 - v5068)
  t149 = (v5886 - v5279)
  t150 = (v5894 - v5753)
  t151 = (v5918 + v5910)
  t152 = (v5770 + v2792)
  t153 = (v5944 + v5936)
  t154 = (v5988 >> 0x1a)
  t155 = (v5990 - v6016)
  t156 = (v6026 + v6016)
  t157 = (v6060 ^ v6087)
  t158 = (v6079 ^ v6087)
  t159 = (v6103 - v6030)
  t160 = (v5740 | v5266)
  t161 = (v6089 - v6030)
  t162 = (v6147 * v6121)
  t163 = (v6096 - v6030)
  t164 = (v6167 - v6155)
  t165 = (v6105 - v6183)
  t166 = (v6183 + v6030)
  t167 = (v6422 - v6424)
  t168 = (v6683 - v6539)
  t169 = (v6721 + v6714)
  t170 = (v6729 * v6121)
  t171 = (v6883 - v7120)
  t172 = (v7122 + v7113)
  t173 = (v7120 + v6890)
  t174 = (v7130 - v6890)
  t175 = (v7140 - v6890)
  t176 = (v7253 | v5227)
  t177 = (v7255 | v5147)
  t178 = concat(0x0, ((v7287 == 0) ? 0x1 : 0x0))
  t179 = concat(0x0, (((v7287 == 0) ? 0x1 : 0x0) & 0x74))
  t180 = zext<?>(v7343)
  t181 = (v7346 * v7245)
  t182 = (v7353 + v7359)
  t183 = (v7367 + v7223)
  t184 = (v7396 | v7398)
  t185 = (v7394 + v7398)
  t186 = (v7407 - v7400)
  t187 = (v7421 & v7419)
  t188 = (v7409 & v7419)
  t189 = (v7398 >> 0x27)
  t190 = (v7394 >> 0x27)
  t191 = zext<?>(v7451)
  t192 = zext<?>(v7454)
  t193 = zext<?>(v7470)
  t194 = (v7411 & v7419)
  t195 = zext<?>(v7494)
  t196 = (v7495 << 0x27)
  t197 = (v7503 | v7479)
  t198 = (v7544 | v7535)
  t199 = (v7558 - v7510)
  t200 = (v7560 * v7551)
  t201 = (v7568 + v7510)
  t202 = -(v7595)
  t203 = (v7597 * v7572)
  t204 = (v7605 + v7595)
  t205 = (v7637 - v7223)
  t206 = (v7639 - v7630)
  t207 = (v7657 + v7655)
  t208 = (v7683 + v7689)
  t209 = (v7697 + v7223)
  t210 = (v7724 - v7726)
  t211 = (v7359 + v7728)
  t212 = (v7728 + v7689)
  t213 = (v7752 - v7726)
  t214 = (v7768 * v7776)
  t215 = (v7790 - v7778)
  t216 = (v7726 + v7792)
  t217 = (v7754 - v7792)
  t218 = (v7950 * v7776)
  t219 = (v7940 - v7958)
  t220 = (v7970 + v7962)
  t221 = (v7992 + v7984)
  t222 = (v8022 + v7958)
  t223 = (v8054 + v8046)
  t224 = (v8056 + v5997)
  t225 = (v8240 * v8238)
  t226 = (v8246 >> 0x20)
  t227 = (v8255 >> 0x3c)
  t228 = (v8248 >> (zext<64>(extract<7:0>(v8257)) & 0x3f))
  t229 = (v8264 ^ v8242)
  t230 = (v8271 * v8238)
  t231 = (v8278 ^ v8234)
  t232 = (v8302 * v8282)
  t233 = (v8308 ^ v8234)
  t234 = (v8310 ^ v8304)
  t235 = (v8282 * v8236)
  t236 = (v8328 - v8324)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2403)
  t301 = extract<55:48>(v2403)
  t302 = extract<47:40>(v2403)
  t303 = extract<39:32>(v2403)
  t304 = extract<31:24>(v2403)
  t305 = extract<23:16>(v2403)
  t306 = extract<15:8>(v2403)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v2985)
  t322 = extract<55:48>(v2985)
  t323 = extract<47:40>(v2985)
  t324 = extract<39:32>(v2985)
  t325 = extract<31:24>(v2985)
  t326 = extract<23:16>(v2985)
  t327 = extract<15:8>(v2985)
  t328 = extract<31:0>(v2053)
  t329 = extract<63:56>(v3006)
  t330 = extract<55:48>(v3006)
  t331 = extract<47:40>(v3006)
  t332 = extract<39:32>(v3006)
  t333 = extract<31:24>(v3006)
  t334 = extract<23:16>(v3006)
  t335 = extract<15:8>(v3006)
  t336 = extract<63:56>(v3032)
  t337 = extract<55:48>(v3032)
  t338 = extract<47:40>(v3032)
  t339 = extract<39:32>(v3032)
  t340 = extract<31:24>(v3032)
  t341 = extract<23:16>(v3032)
  t342 = extract<15:8>(v3032)
  t343 = extract<63:56>(v3045)
  t344 = extract<55:48>(v3045)
  t345 = extract<47:40>(v3045)
  t346 = extract<39:32>(v3045)
  t347 = extract<31:24>(v3045)
  t348 = extract<23:16>(v3045)
  t349 = extract<15:8>(v3045)
  t350 = extract<63:56>(v3071)
  t351 = extract<55:48>(v3071)
  t352 = extract<47:40>(v3071)
  t353 = extract<39:32>(v3071)
  t354 = extract<31:24>(v3071)
  t355 = extract<23:16>(v3071)
  t356 = extract<15:8>(v3071)
  t357 = extract<63:56>(v3097)
  t358 = extract<55:48>(v3097)
  t359 = extract<47:40>(v3097)
  t360 = extract<39:32>(v3097)
  t361 = extract<31:24>(v3097)
  t362 = extract<23:16>(v3097)
  t363 = extract<15:8>(v3097)
  t364 = extract<63:56>(v3110)
  t365 = extract<55:48>(v3110)
  t366 = extract<47:40>(v3110)
  t367 = extract<39:32>(v3110)
  t368 = extract<31:24>(v3110)
  t369 = extract<23:16>(v3110)
  t370 = extract<15:8>(v3110)
  t371 = extract<63:56>(v3123)
  t372 = extract<55:48>(v3123)
  t373 = extract<47:40>(v3123)
  t374 = extract<39:32>(v3123)
  t375 = extract<31:24>(v3123)
  t376 = extract<23:16>(v3123)
  t377 = extract<15:8>(v3123)
  t378 = extract<63:56>(v3136)
  t379 = extract<55:48>(v3136)
  t380 = extract<47:40>(v3136)
  t381 = extract<39:32>(v3136)
  t382 = extract<31:24>(v3136)
  t383 = extract<23:16>(v3136)
  t384 = extract<15:8>(v3136)
  t385 = extract<63:56>(v3149)
  t386 = extract<55:48>(v3149)
  t387 = extract<47:40>(v3149)
  t388 = extract<39:32>(v3149)
  t389 = extract<31:24>(v3149)
  t390 = extract<23:16>(v3149)
  t391 = extract<15:8>(v3149)
  t392 = extract<63:56>(v4192)
  t393 = extract<55:48>(v4192)
  t394 = extract<47:40>(v4192)
  t395 = extract<39:32>(v4192)
  t396 = extract<31:24>(v4192)
  t397 = extract<23:16>(v4192)
  t398 = extract<15:8>(v4192)
  t399 = extract<63:56>(v5147)
  t400 = extract<55:48>(v5147)
  t401 = extract<47:40>(v5147)
  t402 = extract<39:32>(v5147)
  t403 = extract<31:24>(v5147)
  t404 = extract<23:16>(v5147)
  t405 = extract<15:8>(v5147)
  t406 = extract<63:56>(v5227)
  t407 = extract<55:48>(v5227)
  t408 = extract<47:40>(v5227)
  t409 = extract<39:32>(v5227)
  t410 = extract<31:24>(v5227)
  t411 = extract<23:16>(v5227)
  t412 = extract<15:8>(v5227)
  t413 = extract<63:56>(v5361)
  t414 = extract<55:48>(v5361)
  t415 = extract<47:40>(v5361)
  t416 = extract<39:32>(v5361)
  t417 = extract<31:24>(v5361)
  t418 = extract<23:16>(v5361)
  t419 = extract<15:8>(v5361)
  t420 = (((v5290 == 1) ? 0x1 : 0x0) & 0x1)
  t421 = zext<?>(v5383)
  t422 = (extract<31:0>(v5381) & v5384)
  t423 = extract<63:56>(v5388)
  t424 = extract<55:48>(v5388)
  t425 = extract<47:40>(v5388)
  t426 = extract<39:32>(v5388)
  t427 = extract<31:24>(v5387)
  t428 = extract<23:16>(v5387)
  t429 = extract<15:8>(v5387)
  t430 = extract<63:56>(v5997)
  t431 = extract<55:48>(v5997)
  t432 = extract<47:40>(v5997)
  t433 = extract<39:32>(v5997)
  t434 = extract<31:24>(v5997)
  t435 = extract<23:16>(v5997)
  t436 = extract<15:8>(v5997)
  t437 = extract<63:56>(v6121)
  t438 = extract<55:48>(v6121)
  t439 = extract<47:40>(v6121)
  t440 = extract<39:32>(v6121)
  t441 = extract<31:24>(v6121)
  t442 = extract<23:16>(v6121)
  t443 = extract<15:8>(v6121)
  t444 = extract<63:56>(v6426)
  t445 = extract<55:48>(v6426)
  t446 = extract<47:40>(v6426)
  t447 = extract<39:32>(v6426)
  t448 = extract<31:24>(v6426)
  t449 = extract<23:16>(v6426)
  t450 = extract<15:8>(v6426)
  t451 = extract<63:56>(v6531)
  t452 = extract<55:48>(v6531)
  t453 = extract<47:40>(v6531)
  t454 = extract<39:32>(v6531)
  t455 = extract<31:24>(v6531)
  t456 = extract<23:16>(v6531)
  t457 = extract<15:8>(v6531)
  t458 = extract<63:56>(v7082)
  t459 = extract<55:48>(v7082)
  t460 = extract<47:40>(v7082)
  t461 = extract<39:32>(v7082)
  t462 = extract<31:24>(v7082)
  t463 = extract<23:16>(v7082)
  t464 = extract<15:8>(v7082)
  t465 = extract<63:56>(v7291)
  t466 = extract<55:48>(v7291)
  t467 = extract<47:40>(v7291)
  t468 = extract<39:32>(v7291)
  t469 = extract<31:24>(v7291)
  t470 = extract<23:16>(v7291)
  t471 = extract<15:8>(v7291)
  t472 = extract<63:56>(v6231)
  t473 = extract<55:48>(v6231)
  t474 = extract<47:40>(v6231)
  t475 = extract<39:32>(v6231)
  t476 = extract<31:24>(v6231)
  t477 = extract<23:16>(v6231)
  t478 = extract<15:8>(v6231)
  t479 = extract<63:56>(v7208)
  t480 = extract<55:48>(v7208)
  t481 = extract<47:40>(v7208)
  t482 = extract<39:32>(v7208)
  t483 = extract<31:24>(v7208)
  t484 = extract<23:16>(v7208)
  t485 = extract<15:8>(v7208)
  t486 = (((v7287 == 0) ? 0x1 : 0x0) & 0x74)
  t487 = zext<?>(v7342)
  t488 = extract<63:56>(v7375)
  t489 = extract<55:48>(v7375)
  t490 = extract<47:40>(v7375)
  t491 = extract<39:32>(v7375)
  t492 = extract<31:24>(v7375)
  t493 = extract<23:16>(v7375)
  t494 = extract<15:8>(v7375)
  t495 = extract<31:0>(v7444)
  t496 = (v7451 | extract<31:0>(v7437))
  t497 = (v7430 - v7423)
  t498 = ((extract<31:0>(v7444) + extract<31:0>(v7437)) + zext<?>(v7464))
  t499 = (v7430 - v7479)
  t500 = (v7470 - (v7454 + zext<?>(v7488)))
  t501 = extract<63:56>(v7574)
  t502 = extract<55:48>(v7574)
  t503 = extract<47:40>(v7574)
  t504 = extract<39:32>(v7574)
  t505 = extract<31:24>(v7574)
  t506 = extract<23:16>(v7574)
  t507 = extract<15:8>(v7574)
  t508 = extract<63:56>(v7609)
  t509 = extract<55:48>(v7609)
  t510 = extract<47:40>(v7609)
  t511 = extract<39:32>(v7609)
  t512 = extract<31:24>(v7609)
  t513 = extract<23:16>(v7609)
  t514 = extract<15:8>(v7609)
  t515 = extract<63:56>(v7705)
  t516 = extract<55:48>(v7705)
  t517 = extract<47:40>(v7705)
  t518 = extract<39:32>(v7705)
  t519 = extract<31:24>(v7705)
  t520 = extract<23:16>(v7705)
  t521 = extract<15:8>(v7705)
  t522 = extract<63:56>(v7842)
  t523 = extract<55:48>(v7842)
  t524 = extract<47:40>(v7842)
  t525 = extract<39:32>(v7842)
  t526 = extract<31:24>(v7842)
  t527 = extract<23:16>(v7842)
  t528 = extract<15:8>(v7842)
  t529 = extract<63:56>(v8110)
  t530 = extract<55:48>(v8110)
  t531 = extract<47:40>(v8110)
  t532 = extract<39:32>(v8110)
  t533 = extract<31:24>(v8110)
  t534 = extract<23:16>(v8110)
  t535 = extract<15:8>(v8110)
  t536 = extract<63:56>(v8118)
  t537 = extract<55:48>(v8118)
  t538 = extract<47:40>(v8118)
  t539 = extract<39:32>(v8118)
  t540 = extract<31:24>(v8118)
  t541 = extract<23:16>(v8118)
  t542 = extract<15:8>(v8118)
  t543 = extract<63:56>(v8150)
  t544 = extract<55:48>(v8150)
  t545 = extract<47:40>(v8150)
  t546 = extract<39:32>(v8150)
  t547 = extract<31:24>(v8150)
  t548 = extract<23:16>(v8150)
  t549 = extract<15:8>(v8150)
  t550 = extract<63:56>(v8148)
  t551 = extract<55:48>(v8148)
  t552 = extract<47:40>(v8148)
  t553 = extract<39:32>(v8148)
  t554 = extract<31:24>(v8148)
  t555 = extract<23:16>(v8148)
  t556 = extract<15:8>(v8148)
  t557 = extract<63:56>(v8104)
  t558 = extract<55:48>(v8104)
  t559 = extract<47:40>(v8104)
  t560 = extract<39:32>(v8104)
  t561 = extract<31:24>(v8104)
  t562 = extract<23:16>(v8104)
  t563 = extract<15:8>(v8104)
  t564 = extract<7:0>(v8330)
  t565 = (0x2 * extract<7:0>(v8330))
  t566 = (0x3 * extract<7:0>(v8330))
  t567 = (0x4 * extract<7:0>(v8330))
  t568 = (0x5 * extract<7:0>(v8330))
  t569 = (0x6 * extract<7:0>(v8330))
  t570 = (0x7 * extract<7:0>(v8330))
  t571 = (0x8 * extract<7:0>(v8330))
  t572 = (0x9 * extract<7:0>(v8330))
  t573 = (0xa * extract<7:0>(v8330))
  t574 = (0xb * extract<7:0>(v8330))
  t575 = (0xc * extract<7:0>(v8330))
  t576 = (0xd * extract<7:0>(v8330))
  t577 = (0xe * extract<7:0>(v8330))
  t578 = (0xf * extract<7:0>(v8330))
  t579 = (0x10 * extract<7:0>(v8330))
  t580 = (0x11 * extract<7:0>(v8330))
  t581 = (0x12 * extract<7:0>(v8330))
  t582 = (0x13 * extract<7:0>(v8330))
  t583 = (0x14 * extract<7:0>(v8330))
  t584 = (0x15 * extract<7:0>(v8330))
  t585 = (0x16 * extract<7:0>(v8330))
  t586 = (0x17 * extract<7:0>(v8330))
  t587 = (0x18 * extract<7:0>(v8330))
  t588 = (0x19 * extract<7:0>(v8330))
  t589 = (0x1a * extract<7:0>(v8330))
  t590 = (0x1b * extract<7:0>(v8330))
  t591 = (0x1c * extract<7:0>(v8330))
  t592 = (0x1d * extract<7:0>(v8330))
  t593 = (0x1e * extract<7:0>(v8330))
  t594 = (0x1f * extract<7:0>(v8330))
  t595 = (0x20 * extract<7:0>(v8330))
  t596 = (0x21 * extract<7:0>(v8330))
  t597 = (0x22 * extract<7:0>(v8330))
  t598 = (0x23 * extract<7:0>(v8330))
  t599 = (0x24 * extract<7:0>(v8330))
  t600 = (0x25 * extract<7:0>(v8330))
  t601 = (0x26 * extract<7:0>(v8330))
  t602 = (0x27 * extract<7:0>(v8330))
  t603 = (0x28 * extract<7:0>(v8330))
  t604 = (0x29 * extract<7:0>(v8330))
  t605 = (0x2a * extract<7:0>(v8330))
  t606 = (0x2b * extract<7:0>(v8330))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401f4893: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141550286: mov rbp, rsp
    rbp = v2770;

    // 0x141550290: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14155029b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1415502d3: mov r11, rdx
    r11 = v2847;

    // 0x1415502f0: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141550315: mov rdi, rdx
    rdi = v2924;

    // 0x14155031b: mov rsi, rdi
    rsi = v2928;

    // 0x14155032e: mov rsi, rax
    rsi = v2911;

    // 0x141550331: or rsi, r11
    rsi = v2849;

    // 0x141550334: imul r9, rsi
    r9 = v2948;

    // 0x14155033e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141550350: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141550365: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14155036e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14155037d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14155038c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14155039b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1415503a7: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1415503b6: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1415503c2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1415503ce: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1415503da: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141550405: mov r9, rdi
    r9 = v2928;

    // 0x141550418: imul r11, rsi
    r11 = v3189;

    // 0x14155042c: mov r15, qword ptr [r9 + rcx]
    r15 = t1;

    // 0x14155043d: mov rcx, rdi
    rcx = v2928;

    // 0x141550450: imul r11, rsi
    r11 = v3242;

    // 0x141550465: mov r12, r15
    r12 = v3219;

    // 0x141550468: xor r12, r14
    r12 = t2;

    // 0x14155046b: imul r12, r14
    r12 = t3;

    // 0x14155046f: mov rcx, r12
    rcx = v3276;

    // 0x141550472: shr rcx, 0x3c
    rcx = t4;

    // 0x141550476: mov rbx, r12
    rbx = v3276;

    // 0x141550479: shr rbx, 0x20
    rbx = t5;

    // 0x14155047d: shr rbx, cl
    rbx = t6;

    // 0x141550486: xor rbx, r12
    rbx = t7;

    // 0x141550489: imul rbx, r14
    rbx = t8;

    // 0x141550497: mov r12, r15
    r12 = v3219;

    // 0x14155049a: xor r12, r14
    r12 = t9;

    // 0x14155049d: imul r12, r14
    r12 = t10;

    // 0x1415504a1: mov rcx, r12
    rcx = v3343;

    // 0x1415504a4: shr rcx, 0x3c
    rcx = t11;

    // 0x1415504a8: mov r11, r12
    r11 = v3343;

    // 0x1415504ab: shr r11, 0x20
    r11 = t12;

    // 0x1415504af: shr r11, cl
    r11 = t13;

    // 0x1415504b2: xor r11, r12
    r11 = t14;

    // 0x1415504b5: imul r11, r14
    r11 = t15;

    // 0x1415504b9: xor rbx, r11
    rbx = t16;

    // 0x1415504c6: mov r13, r15
    r13 = v3219;

    // 0x1415504c9: xor r13, r12
    r13 = t17;

    // 0x1415504cc: imul r13, r12
    r13 = t18;

    // 0x1415504d0: mov rcx, r13
    rcx = v3401;

    // 0x1415504d3: shr rcx, 0x3c
    rcx = t19;

    // 0x1415504d7: mov r14, r13
    r14 = v3401;

    // 0x1415504da: shr r14, 0x20
    r14 = t20;

    // 0x1415504de: shr r14, cl
    r14 = t21;

    // 0x1415504eb: xor rax, rbx
    rax = t22;

    // 0x1415504ee: xor r14, r13
    r14 = t23;

    // 0x1415504f1: imul r14, r12
    r14 = t24;

    // 0x1415504f5: xor r14, r11
    r14 = t25;

    // 0x141550502: xor r15, rbx
    r15 = t26;

    // 0x141550505: imul r15, rbx
    r15 = t27;

    // 0x141550509: mov rcx, r15
    rcx = v3466;

    // 0x14155050c: shr rcx, 0x3c
    rcx = t28;

    // 0x141550510: mov r12, r15
    r12 = v3466;

    // 0x141550513: shr r12, 0x20
    r12 = t29;

    // 0x141550517: shr r12, cl
    r12 = t30;

    // 0x141550524: xor rcx, r14
    rcx = t31;

    // 0x141550527: or rcx, rax
    rcx = t32;

    // 0x14155052a: xor r12, r15
    r12 = t33;

    // 0x14155052d: imul r12, rbx
    r12 = t34;

    // 0x141550531: xor r12, r11
    r12 = t35;

    // 0x14155053e: xor rax, r12
    rax = t36;

    // 0x141550541: or rax, rcx
    rax = t37;

    // 0x141550560: mov rcx, rdi
    rcx = v2928;

    // 0x141550573: imul r9, rsi
    r9 = v3572;

    // 0x141550587: mov r9, qword ptr [rcx + rax]
    r9 = t38;

    // 0x1415505af: imul rcx, rsi
    rcx = v3634;

    // 0x1415505db: mov r9, qword ptr [rbp - 0x90]
    r9 = v3058;

    // 0x1415505e5: mov rcx, rdx
    rcx = v2924;

    // 0x1415505f8: imul rdi, rsi
    rdi = v3717;

    // 0x141550609: mov rax, qword ptr [rax + rdi]
    rax = v3602;

    // 0x14155061e: mov rsi, r9
    rsi = v3695;

    // 0x141550621: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3019;

    // 0x141550665: mov r14, qword ptr [rbp - 0x28]
    r14 = v2879;

    // 0x141550669: imul rdi, r14
    rdi = v3819;

    // 0x141550680: mov r11, rdi
    r11 = v3833;

    // 0x141550690: imul rcx, r14
    rcx = v3783;

    // 0x14155069d: mov r13, qword ptr [rbp - 0x10]
    r13 = v2847;

    // 0x1415506a1: imul rdx, r13
    rdx = v3882;

    // 0x1415506a5: imul rsi, r13
    rsi = v3862;

    // 0x1415506d6: mov rbx, rdi
    rbx = v3955;

    // 0x1415506d9: mov rdi, qword ptr [rdx + rcx]
    rdi = v3602;

    // 0x141550712: add r11, rcx
    r11 = v4015;

    // 0x141550750: mov rax, r9
    rax = v3695;

    // 0x141550753: sub rax, rdi
    rax = t39;

    // 0x141550756: add rcx, rax
    rcx = t40;

    // 0x141550759: imul rcx, r14
    rcx = v4105;

    // 0x14155075d: sub rax, rcx
    rax = t41;

    // 0x141550760: add rdx, rax
    rdx = t42;

    // 0x141550770: add rsi, rax
    rsi = t43;

    // 0x141550773: add rcx, rdi
    rcx = t44;

    // 0x141550776: imul rdx, r13
    rdx = v4125;

    // 0x14155077a: add rcx, rdx
    rcx = t45;

    // 0x14155077d: sub rsi, rdx
    rsi = t46;

    // 0x14155078a: add rax, rsi
    rax = t47;

    // 0x141550791: add rax, rcx
    rax = v4162;

    // 0x1415507a5: mov r15, qword ptr [rbp - 0x58]
    r15 = v3084;

    // 0x1415507a9: mov rdi, r15
    rdi = v4213;

    // 0x1415507ac: xor rdi, rdx
    rdi = v4211;

    // 0x1415507b3: mov rcx, rdi
    rcx = v4224;

    // 0x1415507ba: mov rsi, rdi
    rsi = v4224;

    // 0x1415507ce: mov r9, r15
    r9 = v4213;

    // 0x1415507d1: xor r9, rax
    r9 = v4253;

    // 0x1415507d8: mov rcx, r9
    rcx = v4264;

    // 0x1415507df: mov r11, r9
    r11 = v4264;

    // 0x141550811: mov rdi, r15
    rdi = v4213;

    // 0x141550814: xor rdi, rax
    rdi = v4332;

    // 0x14155081b: mov rcx, rdi
    rcx = v4343;

    // 0x141550822: mov r9, rdi
    r9 = v4343;

    // 0x14155084d: mov r9, r15
    r9 = v4213;

    // 0x141550850: xor r9, rdi
    r9 = v4399;

    // 0x141550857: mov rcx, r9
    rcx = v4410;

    // 0x14155085e: mov r11, r9
    r11 = v4410;

    // 0x141550892: mov r9, r15
    r9 = v4213;

    // 0x141550895: xor r9, rax
    r9 = v4482;

    // 0x14155089c: mov rcx, r9
    rcx = v4493;

    // 0x1415508a3: mov r11, r9
    r11 = v4493;

    // 0x1415508c9: mov r8, rcx
    r8 = v4557;

    // 0x1415508d6: mov rsi, r15
    rsi = v4213;

    // 0x1415508d9: xor rsi, rax
    rsi = v4561;

    // 0x1415508e0: mov rcx, rsi
    rcx = v4572;

    // 0x1415508e7: mov r9, rsi
    r9 = v4572;

    // 0x14155090c: mov rdi, r15
    rdi = v4213;

    // 0x14155090f: xor rdi, rax
    rdi = v4630;

    // 0x141550916: mov rcx, rdi
    rcx = v4641;

    // 0x14155091d: mov rsi, rdi
    rsi = v4641;

    // 0x14155093b: mov rdi, r15
    rdi = v4213;

    // 0x14155093e: xor rdi, rax
    rdi = v4688;

    // 0x141550945: mov rcx, rdi
    rcx = v4699;

    // 0x14155094c: mov r11, rdi
    r11 = v4699;

    // 0x14155099b: sub rdi, rdx
    rdi = v4801;

    // 0x14155099e: imul rdi, r8
    rdi = v4803;

    // 0x1415509b2: mov r8, r15
    r8 = v4213;

    // 0x1415509b5: mov r11, r15
    r11 = v4213;

    // 0x1415509b8: xor r11, r9
    r11 = v4824;

    // 0x1415509bf: mov rcx, r11
    rcx = v4837;

    // 0x1415509c6: mov rbx, r11
    rbx = v4837;

    // 0x1415509f8: mov r9, rcx
    r9 = v4907;

    // 0x141550a09: xor r8, rax
    r8 = v4927;

    // 0x141550a10: mov rcx, r8
    rcx = v4936;

    // 0x141550a17: mov r11, r8
    r11 = v4936;

    // 0x141550a32: add rdi, rdx
    rdi = v4811;

    // 0x141550a35: mov rcx, r11
    rcx = v4976;

    // 0x141550a56: mov r12, qword ptr [rbp - 0x30]
    r12 = v3136;

    // 0x141550a5a: mov r8, r12
    r8 = v5028;

    // 0x141550a5d: xor r8, rdx
    r8 = t48;

    // 0x141550a60: imul r8, rdx
    r8 = t49;

    // 0x141550a64: mov rcx, r8
    rcx = v5039;

    // 0x141550a67: shr rcx, 0x3c
    rcx = t50;

    // 0x141550a6b: mov rsi, r8
    rsi = v5039;

    // 0x141550a6e: shr rsi, 0x20
    rsi = t51;

    // 0x141550a72: shr rsi, cl
    rsi = t52;

    // 0x141550a75: add r15, rdi
    r15 = v4994;

    // 0x141550a78: xor rsi, r8
    rsi = t53;

    // 0x141550a7b: imul rsi, rdx
    rsi = t54;

    // 0x141550a89: mov rdi, r12
    rdi = v5028;

    // 0x141550a8c: xor rdi, rdx
    rdi = t55;

    // 0x141550a8f: imul rdi, rdx
    rdi = t56;

    // 0x141550a93: mov rcx, rdi
    rcx = v5098;

    // 0x141550a96: shr rcx, 0x3c
    rcx = t57;

    // 0x141550a9a: mov r8, rdi
    r8 = v5098;

    // 0x141550a9d: shr r8, 0x20
    r8 = t58;

    // 0x141550aa1: shr r8, cl
    r8 = t59;

    // 0x141550aa4: xor r8, rdi
    r8 = t60;

    // 0x141550aa7: imul r8, rdx
    r8 = t61;

    // 0x141550aab: xor r8, rsi
    r8 = t62;

    // 0x141550ab8: xor rcx, r8
    rcx = t63;

    // 0x141550abb: mov r9, rcx
    r9 = v5147;

    // 0x141550acf: mov rdi, r12
    rdi = v5028;

    // 0x141550ad2: xor rdi, rdx
    rdi = t64;

    // 0x141550ad5: imul rdi, rdx
    rdi = t65;

    // 0x141550ad9: mov rcx, rdi
    rcx = v5178;

    // 0x141550adc: shr rcx, 0x3c
    rcx = t66;

    // 0x141550ae0: mov r8, rdi
    r8 = v5178;

    // 0x141550ae3: shr r8, 0x20
    r8 = t67;

    // 0x141550ae7: shr r8, cl
    r8 = t68;

    // 0x141550aea: xor r8, rdi
    r8 = t69;

    // 0x141550aed: imul r8, rdx
    r8 = t70;

    // 0x141550af1: xor r8, rsi
    r8 = t71;

    // 0x141550afe: xor rdi, r8
    rdi = t72;

    // 0x141550b0b: mov r14, r10
    r14 = v2805;

    // 0x141550b25: imul rdx, rcx
    rdx = v5258;

    // 0x141550b29: mov rcx, r9
    rcx = v5154;

    // 0x141550b2c: or rcx, rdi
    rcx = t73;

    // 0x141550b2f: sete bl
    rbx = t74;

    // 0x141550b32: and bl, r13b
    rbx = t75;

    // 0x141550b3f: mov r8, r12
    r8 = v5028;

    // 0x141550b42: xor r8, rdi
    r8 = t76;

    // 0x141550b45: imul r8, rdi
    r8 = t77;

    // 0x141550b49: mov rcx, r8
    rcx = v5312;

    // 0x141550b4c: shr rcx, 0x3c
    rcx = t78;

    // 0x141550b50: mov r9, r8
    r9 = v5312;

    // 0x141550b53: shr r9, 0x20
    r9 = t79;

    // 0x141550b57: shr r9, cl
    r9 = t80;

    // 0x141550b5a: xor r9, r8
    r9 = t81;

    // 0x141550b5d: imul r9, rdi
    r9 = t82;

    // 0x141550b61: xor r9, rsi
    r9 = t83;

    // 0x141550b6e: xor rax, r9
    rax = t84;

    // 0x141550b7e: sete r10b
    r10 = t85;

    // 0x141550b82: movzx ecx, bl
    rcx = t86;

    // 0x141550b85: and r10d, ecx
    r10 = t87;

    // 0x141550b92: mov r8, r12
    r8 = v5028;

    // 0x141550b95: xor r8, rdi
    r8 = t88;

    // 0x141550b98: imul r8, rdi
    r8 = t89;

    // 0x141550b9c: mov rcx, r8
    rcx = v5406;

    // 0x141550b9f: shr rcx, 0x3c
    rcx = t90;

    // 0x141550ba3: mov r9, r8
    r9 = v5406;

    // 0x141550ba6: shr r9, 0x20
    r9 = t91;

    // 0x141550baa: shr r9, cl
    r9 = t92;

    // 0x141550bad: xor r9, r8
    r9 = t93;

    // 0x141550bb0: imul r9, rdi
    r9 = t94;

    // 0x141550bb4: xor r9, rsi
    r9 = t95;

    // 0x141550bb7: sub r9, r15
    r9 = t96;

    // 0x141550bba: sub r9, rdx
    r9 = t97;

    // 0x141550bc7: add rsi, r9
    rsi = t98;

    // 0x141550bd4: mov r13, qword ptr [rbp - 0x18]
    r13 = v3032;

    // 0x141550bd8: mov rdi, r13
    rdi = v5481;

    // 0x141550bdb: xor rdi, r9
    rdi = t99;

    // 0x141550bde: imul rdi, r9
    rdi = t100;

    // 0x141550be2: mov rcx, rdi
    rcx = v5492;

    // 0x141550be5: shr rcx, 0x3c
    rcx = t101;

    // 0x141550be9: mov r8, rdi
    r8 = v5492;

    // 0x141550bec: shr r8, 0x20
    r8 = t102;

    // 0x141550bf0: shr r8, cl
    r8 = t103;

    // 0x141550bf3: xor r8, rdi
    r8 = t104;

    // 0x141550c00: mov rbx, r13
    rbx = v5481;

    // 0x141550c03: xor rbx, r11
    rbx = t105;

    // 0x141550c06: imul rbx, r11
    rbx = t106;

    // 0x141550c0a: mov rcx, rbx
    rcx = v5539;

    // 0x141550c0d: shr rcx, 0x3c
    rcx = t107;

    // 0x141550c11: mov rdi, rbx
    rdi = v5539;

    // 0x141550c14: shr rdi, 0x20
    rdi = t108;

    // 0x141550c18: shr rdi, cl
    rdi = t109;

    // 0x141550c1b: imul r8, r9
    r8 = t110;

    // 0x141550c1f: xor rdi, rbx
    rdi = t111;

    // 0x141550c22: imul rdi, r11
    rdi = t112;

    // 0x141550c26: xor r8, rdi
    r8 = t113;

    // 0x141550c33: mov r11, r13
    r11 = v5481;

    // 0x141550c36: xor r11, r9
    r11 = t114;

    // 0x141550c39: imul r11, r9
    r11 = t115;

    // 0x141550c3d: mov rcx, r11
    rcx = v5601;

    // 0x141550c40: shr rcx, 0x3c
    rcx = t116;

    // 0x141550c44: mov rbx, r11
    rbx = v5601;

    // 0x141550c47: shr rbx, 0x20
    rbx = t117;

    // 0x141550c4b: shr rbx, cl
    rbx = t118;

    // 0x141550c58: xor rcx, r8
    rcx = t119;

    // 0x141550c5b: xor rbx, r11
    rbx = t120;

    // 0x141550c5e: imul rbx, r9
    rbx = t121;

    // 0x141550c62: xor rbx, rdi
    rbx = t122;

    // 0x141550c6f: xor r11, rbx
    r11 = t123;

    // 0x141550c72: or r11, rcx
    r11 = t124;

    // 0x141550c7f: mov r9, r13
    r9 = v5481;

    // 0x141550c82: xor r9, r8
    r9 = t125;

    // 0x141550c85: imul r9, r8
    r9 = t126;

    // 0x141550c89: mov rcx, r9
    rcx = v5684;

    // 0x141550c8c: shr rcx, 0x3c
    rcx = t127;

    // 0x141550c90: mov rbx, r9
    rbx = v5684;

    // 0x141550c93: shr rbx, 0x20
    rbx = t128;

    // 0x141550c97: shr rbx, cl
    rbx = t129;

    // 0x141550c9a: xor rbx, r9
    rbx = t130;

    // 0x141550c9d: imul rbx, r8
    rbx = t131;

    // 0x141550ca1: xor rbx, rdi
    rbx = t132;

    // 0x141550cae: xor rcx, rbx
    rcx = t133;

    // 0x141550cb1: mov r12, r10
    r12 = v5388;

    // 0x141550cbb: imul rsi, r10
    rsi = t134;

    // 0x141550cbf: mov rax, qword ptr [rbp - 0x38]
    rax = v3957;

    // 0x141550cc8: lea r8, [rdx + rsi]
    r8 = t135;

    // 0x141550ccc: add r8, r15
    r8 = t136;

    // 0x141550cd9: sub r9, r8
    r9 = t137;

    // 0x141550ceb: or rcx, r11
    rcx = t138;

    // 0x141550cee: sete r10b
    r10 = t139;

    // 0x141550cfc: mov rbx, r13
    rbx = v5481;

    // 0x141550cff: xor rbx, r11
    rbx = t140;

    // 0x141550d02: imul rbx, r11
    rbx = t141;

    // 0x141550d06: mov rcx, rbx
    rcx = v5832;

    // 0x141550d09: mov r13, rbx
    r13 = v5832;

    // 0x141550d0c: shr rcx, 0x3c
    rcx = t142;

    // 0x141550d10: shr rbx, 0x20
    rbx = t143;

    // 0x141550d14: shr rbx, cl
    rbx = t144;

    // 0x141550d1a: xor rbx, r13
    rbx = t145;

    // 0x141550d1d: imul rbx, r11
    rbx = t146;

    // 0x141550d21: xor rbx, rdi
    rbx = t147;

    // 0x141550d24: sub rbx, r15
    rbx = t148;

    // 0x141550d27: sub rbx, rdx
    rbx = t149;

    // 0x141550d2a: sub rbx, rsi
    rbx = t150;

    // 0x141550d2d: sub rbx, r9
    rbx = v5902;

    // 0x141550d3a: add rdx, rbx
    rdx = t151;

    // 0x141550d3d: add r8, qword ptr [rbp - 0x98]
    r8 = t152;

    // 0x141550d44: add r8, r9
    r8 = v5928;

    // 0x141550d51: add rax, r8
    rax = t153;

    // 0x141550d54: mov rsi, rax
    rsi = v5946;

    // 0x141550d68: mov rax, qword ptr [rbp - 0x80]
    rax = v3739;

    // 0x141550d6c: shr rax, cl
    rax = t154;

    // 0x141550d6f: add rsi, rdx
    rsi = v5954;

    // 0x141550d76: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3110;

    // 0x141550d7a: sub rax, rcx
    rax = t155;

    // 0x141550d7d: imul rax, qword ptr [rbp - 0x78]
    rax = v6018;

    // 0x141550d82: add rax, rcx
    rax = t156;

    // 0x141550dc0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3123;

    // 0x141550dc4: xor r11, rdx
    r11 = t157;

    // 0x141550dc7: xor rcx, rdx
    rcx = t158;

    // 0x141550dca: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2985;

    // 0x141550dce: sub rsi, rax
    rsi = t159;

    // 0x141550dd1: mov r13, qword ptr [rbp - 0x70]
    r13 = v4907;

    // 0x141550dd5: mov rdx, r13
    rdx = v6113;

    // 0x141550ddc: or r12, qword ptr [rbp - 0x28]
    r12 = t160;

    // 0x141550de4: sub r11, rax
    r11 = t161;

    // 0x141550de7: sub r11, rdx
    r11 = v6139;

    // 0x141550dea: imul r11, r12
    r11 = t162;

    // 0x141550dee: sub rcx, rax
    rcx = t163;

    // 0x141550df1: sub rcx, rdx
    rcx = v6159;

    // 0x141550df4: sub rcx, r11
    rcx = t164;

    // 0x141550df7: add r11, rdx
    r11 = v6155;

    // 0x141550dfa: sub rsi, r11
    rsi = t165;

    // 0x141550dfd: add r11, rax
    r11 = t166;

    // 0x141550e05: sub rsi, rcx
    rsi = v6191;

    // 0x141550e08: add r11, rcx
    r11 = v6199;

    // 0x141550e0f: add r11, rsi
    r11 = v6219;

    // 0x141550e17: mov r15, qword ptr [rbp - 0x58]
    r15 = v3084;

    // 0x141550e1b: mov r10, r15
    r10 = v6241;

    // 0x141550e21: mov rbx, r15
    rbx = v6241;

    // 0x141550e32: mov rcx, r8
    rcx = v6268;

    // 0x141550e40: mov r9, rax
    r9 = v6281;

    // 0x141550e4e: add r9, rdx
    r9 = v6294;

    // 0x141550e51: mov rsi, r9
    rsi = v6298;

    // 0x141550e54: add r9, rcx
    r9 = v6274;

    // 0x141550e61: mov r14, r9
    r14 = v6308;

    // 0x141550e67: add r14, r14
    r14 = v6320;

    // 0x141550e74: add rdi, r9
    rdi = v6335;

    // 0x141550e77: mov rcx, rdi
    rcx = v6337;

    // 0x141550e7a: sub rdi, r14
    rdi = v6337;

    // 0x141550e91: mov rbx, r15
    rbx = v6241;

    // 0x141550eaa: mov r10, qword ptr [rbp - 0x60]
    r10 = v3006;

    // 0x141550eae: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3136;

    // 0x141550eb2: sub r10, rbx
    r10 = t167;

    // 0x141550eca: mov r8, qword ptr [rbp - 0x68]
    r8 = v2911;

    // 0x141550ece: or r8, r14
    r8 = v6458;

    // 0x141550ed5: mov r12, r8
    r12 = v6478;

    // 0x141550ed8: or r12, r13
    r12 = v6113;

    // 0x141550eea: add rbx, r12
    rbx = v6424;

    // 0x141550eed: mov r12, rbx
    r12 = v6531;

    // 0x141550f04: mov rbx, r9
    rbx = v6308;

    // 0x141550f17: mov r8, r10
    r8 = v6561;

    // 0x141550f61: sub rdi, r12
    rdi = t168;

    // 0x141550f64: add rdi, r8
    rdi = t169;

    // 0x141550f6c: mov rsi, r15
    rsi = v6241;

    // 0x141550f72: mov rdx, r15
    rdx = v6241;

    // 0x141550f83: mov rcx, r9
    rcx = v6764;

    // 0x141550f91: mov rax, r8
    rax = v6777;

    // 0x141550f9f: add rax, r12
    rax = v6790;

    // 0x141550fa2: mov r13, rax
    r13 = v6794;

    // 0x141550fa5: add rax, rcx
    rax = v6770;

    // 0x141550fb8: mov rbx, rax
    rbx = v6804;

    // 0x141550fc8: mov r14, rax
    r14 = v6804;

    // 0x141550fcb: add rax, r10
    rax = v6830;

    // 0x141550fce: add rbx, rbx
    rbx = v6832;

    // 0x141550fd1: mov r10, rax
    r10 = v6841;

    // 0x141550fd4: sub rax, rbx
    rax = v6841;

    // 0x141550fea: imul rdi, qword ptr [rbp - 0x20]
    rdi = t170;

    // 0x141551020: mov rdx, rcx
    rdx = v6821;

    // 0x14155105e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4038;

    // 0x141551065: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4192;

    // 0x14155107d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6531;

    // 0x141551081: sub rax, rcx
    rax = t171;

    // 0x141551084: add rax, rdx
    rax = t172;

    // 0x141551087: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6426;

    // 0x14155108b: sub rdx, qword ptr [rbp - 0xa0]
    rdx = v7138;

    // 0x141551092: add rcx, rdi
    rcx = t173;

    // 0x141551095: sub rax, rdi
    rax = t174;

    // 0x141551098: sub rdx, rdi
    rdx = t175;

    // 0x14155109b: mov r15, qword ptr [rbp - 0x10]
    r15 = v5788;

    // 0x1415510a3: add rcx, rax
    rcx = v7148;

    // 0x1415510a6: sub rdx, rax
    rdx = v7164;

    // 0x1415510a9: mov r13, qword ptr [rbp - 0x38]
    r13 = v5861;

    // 0x1415510b1: add rdx, rcx
    rdx = v7178;

    // 0x1415510b4: mov rdi, rdx
    rdi = v7200;

    // 0x1415510c1: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5247;

    // 0x1415510cb: mov rax, qword ptr [rbp - 0x88]
    rax = v3019;

    // 0x1415510d2: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2892;

    // 0x1415510df: mov rdx, rax
    rdx = v7233;

    // 0x1415510ef: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5361;

    // 0x1415510f6: or r8, qword ptr [rbp - 0xc0]
    r8 = t176;

    // 0x1415510fd: mov rdx, r13
    rdx = v7194;

    // 0x141551100: or rdx, r15
    rdx = v7172;

    // 0x141551107: mov r10, qword ptr [rbp - 0x40]
    r10 = v6445;

    // 0x14155110e: or r8, qword ptr [rbp - 0xc8]
    r8 = t177;

    // 0x141551115: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x14155111c: mov r8, qword ptr [rbp - 0x18]
    r8 = v5997;

    // 0x14155112e: setne bl
    rbx = t178;

    // 0x141551131: or bl, sil
    rbx = t178;

    // 0x141551134: and bl, r10b
    rbx = t179;

    // 0x141551137: movzx esi, bl
    rsi = t180;

    // 0x14155113a: or rsi, rdx
    rsi = v7344;

    // 0x14155113d: imul rsi, rax
    rsi = t181;

    // 0x14155114e: add rsi, rax
    rsi = t182;

    // 0x141551151: add rsi, r9
    rsi = t183;

    // 0x141551159: mov r10, qword ptr [rbp - 0x80]
    r10 = v3739;

    // 0x14155115d: mov rcx, r10
    rcx = v7394;

    // 0x141551160: mov r8, qword ptr [rbp - 0x118]
    r8 = v3045;

    // 0x141551167: or rcx, r8
    rcx = t184;

    // 0x14155116a: lea rdx, [r10 + r8]
    rdx = t185;

    // 0x14155116e: mov rsi, rdx
    rsi = v7407;

    // 0x141551171: sub rdx, rcx
    rdx = t186;

    // 0x14155117e: mov rdi, r8
    rdi = v7398;

    // 0x141551181: and rdi, rcx
    rdi = t187;

    // 0x141551184: and rsi, rcx
    rsi = t188;

    // 0x141551187: shr r8, 0x27
    r8 = t189;

    // 0x14155118b: shr r10, 0x27
    r10 = t190;

    // 0x14155118f: mov ebx, r10d
    rbx = t191;

    // 0x141551192: or ebx, r8d
    rbx = t192;

    // 0x141551198: adc r10d, r8d
    r10 = t193;

    // 0x14155119b: and rdx, rcx
    rdx = t194;

    // 0x1415511a1: sbb r10d, ebx
    r10 = t195;

    // 0x1415511a4: shl r10, 0x27
    r10 = t196;

    // 0x1415511a8: or r10, rdx
    r10 = t197;

    // 0x1415511ab: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6478;

    // 0x1415511af: or rcx, r15
    rcx = v7172;

    // 0x1415511b2: or rcx, qword ptr [rbp - 0x28]
    rcx = v5266;

    // 0x1415511b6: mov r11, qword ptr [rbp - 0x70]
    r11 = v4907;

    // 0x1415511ba: or rcx, r11
    rcx = v7526;

    // 0x1415511bd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5388;

    // 0x1415511c4: or rdx, r13
    rdx = v7542;

    // 0x1415511c7: or rdx, rcx
    rdx = t198;

    // 0x1415511ca: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3071;

    // 0x1415511d1: sub rcx, r10
    rcx = t199;

    // 0x1415511d4: imul rcx, rdx
    rcx = t200;

    // 0x1415511d8: mov rsi, rdx
    rsi = v7551;

    // 0x1415511db: add rcx, r10
    rcx = t201;

    // 0x1415511e6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3084;

    // 0x1415511ea: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3602;

    // 0x1415511f1: sub rcx, rdx
    rcx = t202;

    // 0x1415511f4: imul rcx, rsi
    rcx = t203;

    // 0x1415511f8: add rcx, rdx
    rcx = t204;

    // 0x141551210: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3097;

    // 0x141551217: sub rdx, r9
    rdx = t205;

    // 0x14155121a: sub rdx, rcx
    rdx = t206;

    // 0x14155121d: mov rsi, rdx
    rsi = v7647;

    // 0x14155122a: add rdx, rsi
    rdx = t207;

    // 0x14155122d: mov r8, qword ptr [rbp - 0x100]
    r8 = v3925;

    // 0x141551234: or r8, qword ptr [rbp - 0x48]
    r8 = v7667;

    // 0x141551238: or r8, r13
    r8 = v7669;

    // 0x14155123b: imul r8, rdx
    r8 = v7659;

    // 0x14155124c: add r8, rdx
    r8 = t208;

    // 0x14155124f: add r8, r9
    r8 = t209;

    // 0x14155125a: mov rcx, r9
    rcx = v7223;

    // 0x14155125d: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3959;

    // 0x141551264: sub rcx, rdi
    rcx = t210;

    // 0x141551267: add rax, rcx
    rax = t211;

    // 0x14155126a: add rcx, rdx
    rcx = t212;

    // 0x14155126d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3149;

    // 0x141551274: sub rsi, rdi
    rsi = t213;

    // 0x141551277: mov r9, qword ptr [rbp - 0x50]
    r9 = v6498;

    // 0x14155127f: sub rax, r9
    rax = v7736;

    // 0x141551282: mov r8, qword ptr [rbp - 0x20]
    r8 = v6121;

    // 0x141551286: imul rax, r8
    rax = t214;

    // 0x14155128a: sub rcx, r9
    rcx = v7744;

    // 0x14155128d: mov rdx, rcx
    rdx = v7782;

    // 0x141551290: lea rcx, [r9 + rax]
    rcx = v7778;

    // 0x141551294: sub rdx, rax
    rdx = t215;

    // 0x141551297: add rdi, rcx
    rdi = t216;

    // 0x14155129a: sub rsi, rcx
    rsi = t217;

    // 0x1415512a1: add rdi, rdx
    rdi = v7802;

    // 0x1415512a4: sub rsi, rdx
    rsi = v7810;

    // 0x1415512ab: add rsi, rdi
    rsi = v7822;

    // 0x1415512e0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4601;

    // 0x141551303: add rcx, rdx
    rcx = v7904;

    // 0x141551306: imul rcx, qword ptr [rbp - 0x78]
    rcx = v7906;

    // 0x14155131f: sub rdx, rsi
    rdx = v7918;

    // 0x14155132f: imul rdi, r8
    rdi = t218;

    // 0x141551333: sub rdx, rdi
    rdx = t219;

    // 0x141551340: add r8, rdx
    r8 = t220;

    // 0x141551347: sub rdx, r8
    rdx = v7962;

    // 0x141551354: add r9, rdx
    r9 = t221;

    // 0x14155135b: add rax, qword ptr [rbp - 0x90]
    rax = v3058;

    // 0x141551365: add rax, rsi
    rax = v8014;

    // 0x141551368: add rax, rdi
    rax = t222;

    // 0x14155136b: add rax, r8
    rax = v8030;

    // 0x14155136e: add rax, r9
    rax = v8038;

    // 0x14155137b: add rcx, rax
    rcx = t223;

    // 0x14155137e: add rcx, qword ptr [rbp - 0x18]
    rcx = t224;

    // 0x141551389: pop rbp
    rbp = v2057;

    // 0x140450ea5: mov rsp, r12
    rsp = v7289;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6231;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7208;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7375;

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
    r9 = v7574;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7609;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7705;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7842;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8154;

    // 0x14001603c: mov rax, rcx
    rax = v8098;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8098;

    // 0x140016056: imul r10, r9
    r10 = t225;

    // 0x14001605a: mov rbx, r10
    rbx = v8242;

    // 0x14001605d: shr rbx, 0x20
    rbx = t226;

    // 0x140016061: mov rcx, r10
    rcx = v8242;

    // 0x140016064: shr rcx, 0x3c
    rcx = t227;

    // 0x140016068: shr rbx, cl
    rbx = t228;

    // 0x14001606b: xor rbx, r10
    rbx = t229;

    // 0x14001606e: imul rbx, r9
    rbx = t230;

    // 0x140016072: xor rbx, rax
    rbx = t231;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t232;

    // 0x140016099: xor rdi, rax
    rdi = t233;

    // 0x14001609c: xor rdi, rcx
    rdi = t234;

    // 0x14001609f: imul rbx, rdx
    rbx = t235;

    // 0x1400160aa: sub rax, rbx
    rax = t236;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8317;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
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
    *(uint8_t*)0x7fff001fee97 = t251;
    *(uint8_t*)0x7fff001fee96 = t252;
    *(uint8_t*)0x7fff001fee95 = t253;
    *(uint8_t*)0x7fff001fee94 = t254;
    *(uint8_t*)0x7fff001fee93 = t255;
    *(uint8_t*)0x7fff001fee92 = t256;
    *(uint8_t*)0x7fff001fee91 = t257;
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
    *(uint8_t*)0x7fff001feecf = t258;
    *(uint8_t*)0x7fff001feece = t259;
    *(uint8_t*)0x7fff001feecd = t260;
    *(uint8_t*)0x7fff001feecc = t261;
    *(uint8_t*)0x7fff001feecb = t262;
    *(uint8_t*)0x7fff001feeca = t263;
    *(uint8_t*)0x7fff001feec9 = t264;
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
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001fef2f = t272;
    *(uint8_t*)0x7fff001fef2e = t273;
    *(uint8_t*)0x7fff001fef2d = t274;
    *(uint8_t*)0x7fff001fef2c = t275;
    *(uint8_t*)0x7fff001fef2b = t276;
    *(uint8_t*)0x7fff001fef2a = t277;
    *(uint8_t*)0x7fff001fef29 = t278;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t279;
    *(uint8_t*)0x7fff001fef3e = t280;
    *(uint8_t*)0x7fff001fef3d = t281;
    *(uint8_t*)0x7fff001fef3c = t282;
    *(uint8_t*)0x7fff001fef3b = t283;
    *(uint8_t*)0x7fff001fef3a = t284;
    *(uint8_t*)0x7fff001fef39 = t285;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t286;
    *(uint8_t*)0x7fff001fef46 = t287;
    *(uint8_t*)0x7fff001fef45 = t288;
    *(uint8_t*)0x7fff001fef44 = t289;
    *(uint8_t*)0x7fff001fef43 = t290;
    *(uint8_t*)0x7fff001fef42 = t291;
    *(uint8_t*)0x7fff001fef41 = t292;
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
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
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
    *(uint8_t*)0x7fff001fef97 = t300;
    *(uint8_t*)0x7fff001fef96 = t301;
    *(uint8_t*)0x7fff001fef95 = t302;
    *(uint8_t*)0x7fff001fef94 = t303;
    *(uint8_t*)0x7fff001fef93 = t304;
    *(uint8_t*)0x7fff001fef92 = t305;
    *(uint8_t*)0x7fff001fef91 = t306;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t307;
    *(uint8_t*)0x7fff001fef9e = t308;
    *(uint8_t*)0x7fff001fef9d = t309;
    *(uint8_t*)0x7fff001fef9c = t310;
    *(uint8_t*)0x7fff001fef9b = t311;
    *(uint8_t*)0x7fff001fef9a = t312;
    *(uint8_t*)0x7fff001fef99 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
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

    // 0x14043a1b1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401f48a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401f48b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141550285: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141550294: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xe1;
    *(uint8_t*)0x7fff001fed9e = 0x7a;
    *(uint8_t*)0x7fff001fed9d = 0x4d;
    *(uint8_t*)0x7fff001fed9c = 0x7e;
    *(uint8_t*)0x7fff001fed9b = 0xd5;
    *(uint8_t*)0x7fff001fed9a = 0x1b;
    *(uint8_t*)0x7fff001fed99 = 0xae;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1415502ba: cmp r10, rax
    *(bytes<0>*)<sym> = 0x155cff40cfa2a685;

    // 0x1415502bd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1415502cd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x155cff40cfa2a686;

    // 0x1415502d6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x1415502e6: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x37db571cc11ed16a;

    // 0x1415502ec: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x141550304: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x37db571cc11ed169;

    // 0x14155030a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2911;

    // 0x141550343: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t321;
    *(uint8_t*)0x7fff001fee16 = t322;
    *(uint8_t*)0x7fff001fee15 = t323;
    *(uint8_t*)0x7fff001fee14 = t324;
    *(uint8_t*)0x7fff001fee13 = t325;
    *(uint8_t*)0x7fff001fee12 = t326;
    *(uint8_t*)0x7fff001fee11 = t327;
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x141550347: cmp dword ptr [r12 + 0xf8], 0
    *(bytes<0>*)<sym> = t328;

    // 0x141550355: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t329;
    *(uint8_t*)0x7fff001fedd6 = t330;
    *(uint8_t*)0x7fff001fedd5 = t331;
    *(uint8_t*)0x7fff001fedd4 = t332;
    *(uint8_t*)0x7fff001fedd3 = t333;
    *(uint8_t*)0x7fff001fedd2 = t334;
    *(uint8_t*)0x7fff001fedd1 = t335;
    *(uint64_t*)0x7fff001fedd0 = v3006;

    // 0x14155035e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v3019;

    // 0x14155036a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t336;
    *(uint8_t*)0x7fff001fee1e = t337;
    *(uint8_t*)0x7fff001fee1d = t338;
    *(uint8_t*)0x7fff001fee1c = t339;
    *(uint8_t*)0x7fff001fee1b = t340;
    *(uint8_t*)0x7fff001fee1a = t341;
    *(uint8_t*)0x7fff001fee19 = t342;
    *(uint64_t*)0x7fff001fee18 = v3032;

    // 0x141550376: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t343;
    *(uint8_t*)0x7fff001fed1e = t344;
    *(uint8_t*)0x7fff001fed1d = t345;
    *(uint8_t*)0x7fff001fed1c = t346;
    *(uint8_t*)0x7fff001fed1b = t347;
    *(uint8_t*)0x7fff001fed1a = t348;
    *(uint8_t*)0x7fff001fed19 = t349;
    *(uint64_t*)0x7fff001fed18 = v3045;

    // 0x141550385: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3058;

    // 0x141550394: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t350;
    *(uint8_t*)0x7fff001fed16 = t351;
    *(uint8_t*)0x7fff001fed15 = t352;
    *(uint8_t*)0x7fff001fed14 = t353;
    *(uint8_t*)0x7fff001fed13 = t354;
    *(uint8_t*)0x7fff001fed12 = t355;
    *(uint8_t*)0x7fff001fed11 = t356;
    *(uint64_t*)0x7fff001fed10 = v3071;

    // 0x1415503a3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3084;

    // 0x1415503af: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t357;
    *(uint8_t*)0x7fff001fed0e = t358;
    *(uint8_t*)0x7fff001fed0d = t359;
    *(uint8_t*)0x7fff001fed0c = t360;
    *(uint8_t*)0x7fff001fed0b = t361;
    *(uint8_t*)0x7fff001fed0a = t362;
    *(uint8_t*)0x7fff001fed09 = t363;
    *(uint64_t*)0x7fff001fed08 = v3097;

    // 0x1415503be: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t364;
    *(uint8_t*)0x7fff001fedee = t365;
    *(uint8_t*)0x7fff001feded = t366;
    *(uint8_t*)0x7fff001fedec = t367;
    *(uint8_t*)0x7fff001fedeb = t368;
    *(uint8_t*)0x7fff001fedea = t369;
    *(uint8_t*)0x7fff001fede9 = t370;
    *(uint64_t*)0x7fff001fede8 = v3110;

    // 0x1415503ca: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t371;
    *(uint8_t*)0x7fff001fede6 = t372;
    *(uint8_t*)0x7fff001fede5 = t373;
    *(uint8_t*)0x7fff001fede4 = t374;
    *(uint8_t*)0x7fff001fede3 = t375;
    *(uint8_t*)0x7fff001fede2 = t376;
    *(uint8_t*)0x7fff001fede1 = t377;
    *(uint64_t*)0x7fff001fede0 = v3123;

    // 0x1415503d6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t378;
    *(uint8_t*)0x7fff001fee06 = t379;
    *(uint8_t*)0x7fff001fee05 = t380;
    *(uint8_t*)0x7fff001fee04 = t381;
    *(uint8_t*)0x7fff001fee03 = t382;
    *(uint8_t*)0x7fff001fee02 = t383;
    *(uint8_t*)0x7fff001fee01 = t384;
    *(uint64_t*)0x7fff001fee00 = v3136;

    // 0x1415503e2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t385;
    *(uint8_t*)0x7fff001fed06 = t386;
    *(uint8_t*)0x7fff001fed05 = t387;
    *(uint8_t*)0x7fff001fed04 = t388;
    *(uint8_t*)0x7fff001fed03 = t389;
    *(uint8_t*)0x7fff001fed02 = t390;
    *(uint8_t*)0x7fff001fed01 = t391;
    *(uint64_t*)0x7fff001fed00 = v3149;

    // 0x14155045e: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14155058b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3602;

    // 0x1415505b6: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2892;

    // 0x1415505ca: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3602;

    // 0x14155060d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3739;

    // 0x1415506b5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8b5e5dc505c846e1;

    // 0x1415506bc: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3925;

    // 0x1415506cf: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8b5e5dc505c846e2;

    // 0x1415506dd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3959;

    // 0x14155070e: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3957;

    // 0x141550715: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xe1;
    *(uint8_t*)0x7fff001fed4e = 0x79;
    *(uint8_t*)0x7fff001fed4d = 0xe0;
    *(uint8_t*)0x7fff001fed4c = 0xce;
    *(uint8_t*)0x7fff001fed4b = 0xe9;
    *(uint8_t*)0x7fff001fed4a = 0x18;
    *(uint8_t*)0x7fff001fed49 = 0xdb;
    *(uint64_t*)0x7fff001fed48 = v4038;

    // 0x141550794: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t392;
    *(uint8_t*)0x7fff001fed5e = t393;
    *(uint8_t*)0x7fff001fed5d = t394;
    *(uint8_t*)0x7fff001fed5c = t395;
    *(uint8_t*)0x7fff001fed5b = t396;
    *(uint8_t*)0x7fff001fed5a = t397;
    *(uint8_t*)0x7fff001fed59 = t398;
    *(uint64_t*)0x7fff001fed58 = v4192;

    // 0x1415508c3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4d8ee3b1094fa100;

    // 0x1415508f4: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4601;

    // 0x14155098d: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4783;

    // 0x1415509e7: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbf56712c0a268219;

    // 0x1415509fb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4907;

    // 0x141550a2b: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x17;
    *(uint8_t*)0x7fff001fed66 = 0x8b;
    *(uint8_t*)0x7fff001fed65 = 0x4b;
    *(uint8_t*)0x7fff001fed64 = 0x80;
    *(uint8_t*)0x7fff001fed63 = 0xa2;
    *(uint8_t*)0x7fff001fed62 = 0x24;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v4976;

    // 0x141550abe: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t399;
    *(uint8_t*)0x7fff001fed6e = t400;
    *(uint8_t*)0x7fff001fed6d = t401;
    *(uint8_t*)0x7fff001fed6c = t402;
    *(uint8_t*)0x7fff001fed6b = t403;
    *(uint8_t*)0x7fff001fed6a = t404;
    *(uint8_t*)0x7fff001fed69 = t405;
    *(uint64_t*)0x7fff001fed68 = v5147;

    // 0x141550b01: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t406;
    *(uint8_t*)0x7fff001fed76 = t407;
    *(uint8_t*)0x7fff001fed75 = t408;
    *(uint8_t*)0x7fff001fed74 = t409;
    *(uint8_t*)0x7fff001fed73 = t410;
    *(uint8_t*)0x7fff001fed72 = t411;
    *(uint8_t*)0x7fff001fed71 = t412;
    *(uint64_t*)0x7fff001fed70 = v5227;

    // 0x141550b21: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5266;

    // 0x141550b71: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t413;
    *(uint8_t*)0x7fff001fed7e = t414;
    *(uint8_t*)0x7fff001fed7d = t415;
    *(uint8_t*)0x7fff001fed7c = t416;
    *(uint8_t*)0x7fff001fed7b = t417;
    *(uint8_t*)0x7fff001fed7a = t418;
    *(uint8_t*)0x7fff001fed79 = t419;
    *(uint64_t*)0x7fff001fed78 = v5361;

    // 0x141550b82: movzx ecx, bl
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x141550b85: and r10d, ecx
    *(bytes<0>*)<sym> = t422;

    // 0x141550cb4: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t423;
    *(uint8_t*)0x7fff001fed86 = t424;
    *(uint8_t*)0x7fff001fed85 = t425;
    *(uint8_t*)0x7fff001fed84 = t426;
    *(uint8_t*)0x7fff001fed83 = t427;
    *(uint8_t*)0x7fff001fed82 = t428;
    *(uint8_t*)0x7fff001fed81 = t429;
    *(uint64_t*)0x7fff001fed80 = v5388;

    // 0x141550ce0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5788;

    // 0x141550d5b: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5861;

    // 0x141550d72: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t430;
    *(uint8_t*)0x7fff001fee1e = t431;
    *(uint8_t*)0x7fff001fee1d = t432;
    *(uint8_t*)0x7fff001fee1c = t433;
    *(uint8_t*)0x7fff001fee1b = t434;
    *(uint8_t*)0x7fff001fee1a = t435;
    *(uint8_t*)0x7fff001fee19 = t436;
    *(uint64_t*)0x7fff001fee18 = v5997;

    // 0x141550d92: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x51;
    *(uint8_t*)0x7fff001fed8e = 0x9b;
    *(uint8_t*)0x7fff001fed8d = 0x1;
    *(uint8_t*)0x7fff001fed8c = 0x4e;
    *(uint8_t*)0x7fff001fed8b = 0x8b;
    *(uint8_t*)0x7fff001fed8a = 0xa;
    *(uint8_t*)0x7fff001fed89 = 0x9;
    *(uint64_t*)0x7fff001fed88 = v5247;

    // 0x141550de0: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t437;
    *(uint8_t*)0x7fff001fee16 = t438;
    *(uint8_t*)0x7fff001fee15 = t439;
    *(uint8_t*)0x7fff001fee14 = t440;
    *(uint8_t*)0x7fff001fee13 = t441;
    *(uint8_t*)0x7fff001fee12 = t442;
    *(uint8_t*)0x7fff001fee11 = t443;
    *(uint64_t*)0x7fff001fee10 = v6121;

    // 0x141550eb5: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t444;
    *(uint8_t*)0x7fff001fedd6 = t445;
    *(uint8_t*)0x7fff001fedd5 = t446;
    *(uint8_t*)0x7fff001fedd4 = t447;
    *(uint8_t*)0x7fff001fedd3 = t448;
    *(uint8_t*)0x7fff001fedd2 = t449;
    *(uint8_t*)0x7fff001fedd1 = t450;
    *(uint64_t*)0x7fff001fedd0 = v6426;

    // 0x141550ebe: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6445;

    // 0x141550ec6: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6458;

    // 0x141550ed1: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6478;

    // 0x141550edb: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6498;

    // 0x141550ee3: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6516;

    // 0x141550ef0: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t451;
    *(uint8_t*)0x7fff001fee06 = t452;
    *(uint8_t*)0x7fff001fee05 = t453;
    *(uint8_t*)0x7fff001fee04 = t454;
    *(uint8_t*)0x7fff001fee03 = t455;
    *(uint8_t*)0x7fff001fee02 = t456;
    *(uint8_t*)0x7fff001fee01 = t457;
    *(uint64_t*)0x7fff001fee00 = v6531;

    // 0x141550f21: cmp rdx, rsi
    *(bytes<0>*)<sym> = v6294;

    // 0x141550f28: cmp r10, rsi
    *(bytes<0>*)<sym> = v6561;

    // 0x141550f47: cmp rcx, rbx
    *(bytes<0>*)<sym> = v6579;

    // 0x141550f50: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141550ff1: cmp rax, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141551029: cmp r12, r13
    *(bytes<0>*)<sym> = v6790;

    // 0x141551030: cmp rcx, r13
    *(bytes<0>*)<sym> = v6821;

    // 0x14155104e: cmp r10, r14
    *(bytes<0>*)<sym> = v6876;

    // 0x14155106c: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001ff00f = t458;
    *(uint8_t*)0x7fff001ff00e = t459;
    *(uint8_t*)0x7fff001ff00d = t460;
    *(uint8_t*)0x7fff001ff00c = t461;
    *(uint8_t*)0x7fff001ff00b = t462;
    *(uint8_t*)0x7fff001ff00a = t463;
    *(uint8_t*)0x7fff001ff009 = t464;
    *(uint64_t*)0x7fff001ff008 = v7082;

    // 0x141551120: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t465;
    *(uint8_t*)0x7fff001fee46 = t466;
    *(uint8_t*)0x7fff001fee45 = t467;
    *(uint8_t*)0x7fff001fee44 = t468;
    *(uint8_t*)0x7fff001fee43 = t469;
    *(uint8_t*)0x7fff001fee42 = t470;
    *(uint8_t*)0x7fff001fee41 = t471;
    *(uint64_t*)0x7fff001fee40 = v7291;

    // 0x141551124: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v6231;

    // 0x141551129: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
    *(uint64_t*)0x7fff001fee70 = v7208;

    // 0x141551137: movzx esi, bl
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x141551154: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t488;
    *(uint8_t*)0x7fff001fee8e = t489;
    *(uint8_t*)0x7fff001fee8d = t490;
    *(uint8_t*)0x7fff001fee8c = t491;
    *(uint8_t*)0x7fff001fee8b = t492;
    *(uint8_t*)0x7fff001fee8a = t493;
    *(uint8_t*)0x7fff001fee89 = t494;
    *(uint64_t*)0x7fff001fee88 = v7375;

    // 0x14155118f: mov ebx, r10d
    *(bytes<0>*)<sym> = t495;

    // 0x141551192: or ebx, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x141551195: cmp rsi, rdi
    *(bytes<0>*)<sym> = t497;

    // 0x141551198: adc r10d, r8d
    *(bytes<0>*)<sym> = t498;

    // 0x14155119e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t499;

    // 0x1415511a1: sbb r10d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x1415511de: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t501;
    *(uint8_t*)0x7fff001fef2e = t502;
    *(uint8_t*)0x7fff001fef2d = t503;
    *(uint8_t*)0x7fff001fef2c = t504;
    *(uint8_t*)0x7fff001fef2b = t505;
    *(uint8_t*)0x7fff001fef2a = t506;
    *(uint8_t*)0x7fff001fef29 = t507;
    *(uint64_t*)0x7fff001fef28 = v7574;

    // 0x1415511fb: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t508;
    *(uint8_t*)0x7fff001fef36 = t509;
    *(uint8_t*)0x7fff001fef35 = t510;
    *(uint8_t*)0x7fff001fef34 = t511;
    *(uint8_t*)0x7fff001fef33 = t512;
    *(uint8_t*)0x7fff001fef32 = t513;
    *(uint8_t*)0x7fff001fef31 = t514;
    *(uint64_t*)0x7fff001fef30 = v7609;

    // 0x141551252: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t515;
    *(uint8_t*)0x7fff001fef46 = t516;
    *(uint8_t*)0x7fff001fef45 = t517;
    *(uint8_t*)0x7fff001fef44 = t518;
    *(uint8_t*)0x7fff001fef43 = t519;
    *(uint8_t*)0x7fff001fef42 = t520;
    *(uint8_t*)0x7fff001fef41 = t521;
    *(uint64_t*)0x7fff001fef40 = v7705;

    // 0x1415512ae: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t522;
    *(uint8_t*)0x7fff001fefb6 = t523;
    *(uint8_t*)0x7fff001fefb5 = t524;
    *(uint8_t*)0x7fff001fefb4 = t525;
    *(uint8_t*)0x7fff001fefb3 = t526;
    *(uint8_t*)0x7fff001fefb2 = t527;
    *(uint8_t*)0x7fff001fefb1 = t528;
    *(uint64_t*)0x7fff001fefb0 = v7842;

    // 0x1415512ce: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7871;

    // 0x140450ea8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xe;
    *(uint64_t*)0x7fff001fee38 = 0x140450ead;

    // 0x140450eb5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x140450eb9;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t529;
    *(uint8_t*)0x7fff001feff6 = t530;
    *(uint8_t*)0x7fff001feff5 = t531;
    *(uint8_t*)0x7fff001feff4 = t532;
    *(uint8_t*)0x7fff001feff3 = t533;
    *(uint8_t*)0x7fff001feff2 = t534;
    *(uint8_t*)0x7fff001feff1 = t535;
    *(uint64_t*)0x7fff001feff0 = v8110;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t536;
    *(uint8_t*)0x7fff001fefee = t537;
    *(uint8_t*)0x7fff001fefed = t538;
    *(uint8_t*)0x7fff001fefec = t539;
    *(uint8_t*)0x7fff001fefeb = t540;
    *(uint8_t*)0x7fff001fefea = t541;
    *(uint8_t*)0x7fff001fefe9 = t542;
    *(uint64_t*)0x7fff001fefe8 = v8118;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t543;
    *(uint8_t*)0x7fff001fefe6 = t544;
    *(uint8_t*)0x7fff001fefe5 = t545;
    *(uint8_t*)0x7fff001fefe4 = t546;
    *(uint8_t*)0x7fff001fefe3 = t547;
    *(uint8_t*)0x7fff001fefe2 = t548;
    *(uint8_t*)0x7fff001fefe1 = t549;
    *(uint64_t*)0x7fff001fefe0 = v8150;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t550;
    *(uint8_t*)0x7fff001fefde = t551;
    *(uint8_t*)0x7fff001fefdd = t552;
    *(uint8_t*)0x7fff001fefdc = t553;
    *(uint8_t*)0x7fff001fefdb = t554;
    *(uint8_t*)0x7fff001fefda = t555;
    *(uint8_t*)0x7fff001fefd9 = t556;
    *(uint64_t*)0x7fff001fefd8 = v8148;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff067 = t557;
    *(uint8_t*)0x7fff001ff066 = t558;
    *(uint8_t*)0x7fff001ff065 = t559;
    *(uint8_t*)0x7fff001ff064 = t560;
    *(uint8_t*)0x7fff001ff063 = t561;
    *(uint8_t*)0x7fff001ff062 = t562;
    *(uint8_t*)0x7fff001ff061 = t563;
    *(uint64_t*)0x7fff001ff060 = v8104;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x4ae5ef0221ce5b99: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t564;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t564;

    // 0x4ae5ef0221ce5b9b: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t565;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t565;

    // 0x4ae5ef0221ce5b9d: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t566;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t566;

    // 0x4ae5ef0221ce5b9f: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t567;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t567;

    // 0x4ae5ef0221ce5ba1: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t568;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t568;

    // 0x4ae5ef0221ce5ba3: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t569;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t569;

    // 0x4ae5ef0221ce5ba5: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t570;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t570;

    // 0x4ae5ef0221ce5ba7: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t571;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t571;

    // 0x4ae5ef0221ce5ba9: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t572;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t572;

    // 0x4ae5ef0221ce5bab: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t573;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t573;

    // 0x4ae5ef0221ce5bad: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t574;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t574;

    // 0x4ae5ef0221ce5baf: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t575;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t575;

    // 0x4ae5ef0221ce5bb1: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t576;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t576;

    // 0x4ae5ef0221ce5bb3: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t577;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t577;

    // 0x4ae5ef0221ce5bb5: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t578;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t578;

    // 0x4ae5ef0221ce5bb7: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t579;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t579;

    // 0x4ae5ef0221ce5bb9: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t580;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t580;

    // 0x4ae5ef0221ce5bbb: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t581;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t581;

    // 0x4ae5ef0221ce5bbd: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t582;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t582;

    // 0x4ae5ef0221ce5bbf: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t583;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t583;

    // 0x4ae5ef0221ce5bc1: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t584;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t584;

    // 0x4ae5ef0221ce5bc3: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t585;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t585;

    // 0x4ae5ef0221ce5bc5: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t586;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t586;

    // 0x4ae5ef0221ce5bc7: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t587;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t587;

    // 0x4ae5ef0221ce5bc9: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t588;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t588;

    // 0x4ae5ef0221ce5bcb: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t589;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t589;

    // 0x4ae5ef0221ce5bcd: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t590;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t590;

    // 0x4ae5ef0221ce5bcf: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t591;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t591;

    // 0x4ae5ef0221ce5bd1: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t592;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t592;

    // 0x4ae5ef0221ce5bd3: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t593;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t593;

    // 0x4ae5ef0221ce5bd5: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t594;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t594;

    // 0x4ae5ef0221ce5bd7: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t595;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t595;

    // 0x4ae5ef0221ce5bd9: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t596;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t596;

    // 0x4ae5ef0221ce5bdb: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t597;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t597;

    // 0x4ae5ef0221ce5bdd: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t598;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t598;

    // 0x4ae5ef0221ce5bdf: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t599;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t599;

    // 0x4ae5ef0221ce5be1: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t600;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t600;

    // 0x4ae5ef0221ce5be3: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t601;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t601;

    // 0x4ae5ef0221ce5be5: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t602;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t602;

    // 0x4ae5ef0221ce5be7: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t603;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t603;

    // 0x4ae5ef0221ce5be9: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t604;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t604;

    // 0x4ae5ef0221ce5beb: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t605;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t605;

    // 0x4ae5ef0221ce5bed: add byte ptr [rax], al
    *(uint8_t*)0x4ae5ef0221ce5b99 = t606;
    *(uint8_t*)0x4ae5ef0221ce5b99 = t606;
```
