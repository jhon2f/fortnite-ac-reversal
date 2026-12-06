# Devirtualized pseudocode — chain driver_140450eb9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140450eb9` |
| seed | `0xc96799e09e11e050` |
| insns_emulated | `3690` |
| expected_insns | `1035` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1442` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 980 |
| raw mem_writes | 6294 |
| stmts after lifting | 2172 |
| constant-only writes before fold | 1172 |
| constant-only writes after fold  | 1172 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 582 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1444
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
   t39 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
   t40 = (v4095 - v3959)
   t41 = (v4068 + v4097)
   t42 = (v4087 + v4117)
   t43 = (v4135 + v4117)
   t44 = (v4178 + v4170)
   t45 = (v5030 ^ v5026)
   t46 = (v5032 * v5026)
   t47 = (v5043 >> 0x3c)
   t48 = (v5052 >> 0x20)
   t49 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
   t50 = (v5061 ^ v5039)
   t51 = (v5076 * v5026)
   t52 = (v5089 ^ v5087)
   t53 = (v5091 * v5087)
   t54 = (v5102 >> 0x3c)
   t55 = (v5111 >> 0x20)
   t56 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
   t57 = (v5120 ^ v5098)
   t58 = (v5127 * v5087)
   t59 = (v5134 ^ v5083)
   t60 = (v5145 ^ v5138)
   t61 = (v5169 ^ v5167)
   t62 = (v5171 * v5167)
   t63 = (v5182 >> 0x3c)
   t64 = (v5191 >> 0x20)
   t65 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
   t66 = (v5200 ^ v5178)
   t67 = (v5207 * v5167)
   t68 = (v5214 ^ v5083)
   t69 = (v5225 ^ v5218)
   t70 = (v5283 | v5227)
   t71 = concat(0xc53b80bede410a, ((v5290 == 1) ? 0x1 : 0x0))
   t72 = (v5303 ^ v5301)
   t73 = (v5305 * v5301)
   t74 = (v5316 >> 0x3c)
   t75 = (v5325 >> 0x20)
   t76 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
   t77 = (v5334 ^ v5312)
   t78 = (v5341 * v5301)
   t79 = (v5348 ^ v5083)
   t80 = (v5359 ^ v5352)
   t81 = concat(0x0, ((v5366 == 1) ? 0x1 : 0x0))
   t82 = (v5394 ^ v5392)
   t83 = (v5396 * v5392)
   t84 = (v5407 >> 0x3c)
   t85 = (v5416 >> 0x20)
   t86 = (v5418 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
   t87 = (v5425 ^ v5403)
   t88 = (v5432 * v5392)
   t89 = (v5439 ^ v5083)
   t90 = (v5466 + v5458)
   t91 = (v5480 ^ v5476)
   t92 = (v5482 * v5476)
   t93 = (v5493 >> 0x3c)
   t94 = (v5502 >> 0x20)
   t95 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
   t96 = (v5511 ^ v5489)
   t97 = (v5527 ^ v5525)
   t98 = (v5529 * v5525)
   t99 = (v5540 >> 0x3c)
  t100 = (v5549 >> 0x20)
  t101 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
  t102 = (v5518 * v5476)
  t103 = (v5558 ^ v5536)
  t104 = (v5569 * v5525)
  t105 = (v5565 ^ v5576)
  t106 = (v5589 ^ v5587)
  t107 = (v5591 * v5587)
  t108 = (v5602 >> 0x3c)
  t109 = (v5611 >> 0x20)
  t110 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
  t111 = (v5627 ^ v5580)
  t112 = (v5620 ^ v5598)
  t113 = (v5636 * v5587)
  t114 = (v5643 ^ v5576)
  t115 = (v5654 ^ v5647)
  t116 = (v5656 | v5629)
  t117 = (v5672 ^ v5670)
  t118 = (v5674 * v5670)
  t119 = (v5685 >> 0x3c)
  t120 = (v5694 >> 0x20)
  t121 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
  t122 = (v5703 ^ v5681)
  t123 = (v5710 * v5670)
  t124 = (v5717 ^ v5576)
  t125 = (v5728 ^ v5721)
  t126 = (v5730 | v5663)
  t127 = concat(0x0, ((v5814 == 1) ? 0x1 : 0x0))
  t128 = (v5820 ^ v5818)
  t129 = (v5822 * v5818)
  t130 = (v5833 >> 0x3c)
  t131 = (v5829 >> 0x20)
  t132 = (v5844 >> (zext<64>(extract<7:0>(v5837)) & 0x3f))
  t133 = (v5851 ^ v5835)
  t134 = (v5865 * v5818)
  t135 = (v5872 ^ v5576)
  t136 = (v5915 + v5907)
  t137 = (v5985 >> 0x10)
  t138 = (v5987 - v6013)
  t139 = (v6057 ^ v6084)
  t140 = (v6076 ^ v6084)
  t141 = (v6100 - v6027)
  t142 = (v6086 - v6027)
  t143 = (v6093 - v6027)
  t144 = (v6419 - v6421)
  t145 = (v6421 + v6513)
  t146 = (v6680 - v6536)
  t147 = (v6718 + v6711)
  t148 = (v6880 - v7117)
  t149 = (v7119 + v7110)
  t150 = (v7250 | v5227)
  t151 = (v7252 | v5147)
  t152 = concat(0x0, ((v7284 == 0) ? 0x1 : 0x0))
  t153 = concat(0x0, (((v7284 == 0) ? 0x1 : 0x0) | 0x1))
  t154 = concat(0x0, ((((v7284 == 0) ? 0x1 : 0x0) | 0x1) & 0x3))
  t155 = zext<?>(v7340)
  t156 = (v7343 * v7242)
  t157 = (v7350 + v7356)
  t158 = (v7364 + v7220)
  t159 = (v7393 | v7395)
  t160 = (v7391 + v7395)
  t161 = (v7404 - v7397)
  t162 = (v7418 & v7416)
  t163 = (v7406 & v7416)
  t164 = (v7395 >> 0x27)
  t165 = (v7391 >> 0x27)
  t166 = zext<?>(v7448)
  t167 = zext<?>(v7451)
  t168 = zext<?>(v7467)
  t169 = (v7408 & v7416)
  t170 = zext<?>(v7491)
  t171 = (v7492 << 0x27)
  t172 = (v7500 | v7476)
  t173 = (v7555 - v7507)
  t174 = (v7565 + v7507)
  t175 = -(v7592)
  t176 = (v7602 + v7592)
  t177 = (v7634 - v7220)
  t178 = (v7636 - v7627)
  t179 = (v7654 + v7652)
  t180 = (v7680 + v7686)
  t181 = (v7694 + v7220)
  t182 = (v7721 - v7723)
  t183 = (v7356 + v7725)
  t184 = (v7725 + v7686)
  t185 = (v7749 - v7723)
  t186 = (v7733 - v7761)
  t187 = (v7741 - v7761)
  t188 = (v7723 + v7789)
  t189 = (v7751 - v7789)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v2985)
  t275 = extract<55:48>(v2985)
  t276 = extract<47:40>(v2985)
  t277 = extract<39:32>(v2985)
  t278 = extract<31:24>(v2985)
  t279 = extract<23:16>(v2985)
  t280 = extract<15:8>(v2985)
  t281 = extract<31:0>(v2053)
  t282 = extract<63:56>(v3006)
  t283 = extract<55:48>(v3006)
  t284 = extract<47:40>(v3006)
  t285 = extract<39:32>(v3006)
  t286 = extract<31:24>(v3006)
  t287 = extract<23:16>(v3006)
  t288 = extract<15:8>(v3006)
  t289 = extract<63:56>(v3032)
  t290 = extract<55:48>(v3032)
  t291 = extract<47:40>(v3032)
  t292 = extract<39:32>(v3032)
  t293 = extract<31:24>(v3032)
  t294 = extract<23:16>(v3032)
  t295 = extract<15:8>(v3032)
  t296 = extract<63:56>(v3045)
  t297 = extract<55:48>(v3045)
  t298 = extract<47:40>(v3045)
  t299 = extract<39:32>(v3045)
  t300 = extract<31:24>(v3045)
  t301 = extract<23:16>(v3045)
  t302 = extract<15:8>(v3045)
  t303 = extract<63:56>(v3071)
  t304 = extract<55:48>(v3071)
  t305 = extract<47:40>(v3071)
  t306 = extract<39:32>(v3071)
  t307 = extract<31:24>(v3071)
  t308 = extract<23:16>(v3071)
  t309 = extract<15:8>(v3071)
  t310 = extract<63:56>(v3097)
  t311 = extract<55:48>(v3097)
  t312 = extract<47:40>(v3097)
  t313 = extract<39:32>(v3097)
  t314 = extract<31:24>(v3097)
  t315 = extract<23:16>(v3097)
  t316 = extract<15:8>(v3097)
  t317 = extract<63:56>(v3110)
  t318 = extract<55:48>(v3110)
  t319 = extract<47:40>(v3110)
  t320 = extract<39:32>(v3110)
  t321 = extract<31:24>(v3110)
  t322 = extract<23:16>(v3110)
  t323 = extract<15:8>(v3110)
  t324 = extract<63:56>(v3123)
  t325 = extract<55:48>(v3123)
  t326 = extract<47:40>(v3123)
  t327 = extract<39:32>(v3123)
  t328 = extract<31:24>(v3123)
  t329 = extract<23:16>(v3123)
  t330 = extract<15:8>(v3123)
  t331 = extract<63:56>(v3136)
  t332 = extract<55:48>(v3136)
  t333 = extract<47:40>(v3136)
  t334 = extract<39:32>(v3136)
  t335 = extract<31:24>(v3136)
  t336 = extract<23:16>(v3136)
  t337 = extract<15:8>(v3136)
  t338 = extract<63:56>(v3149)
  t339 = extract<55:48>(v3149)
  t340 = extract<47:40>(v3149)
  t341 = extract<39:32>(v3149)
  t342 = extract<31:24>(v3149)
  t343 = extract<23:16>(v3149)
  t344 = extract<15:8>(v3149)
  t345 = extract<63:56>(v5147)
  t346 = extract<55:48>(v5147)
  t347 = extract<47:40>(v5147)
  t348 = extract<39:32>(v5147)
  t349 = extract<31:24>(v5147)
  t350 = extract<23:16>(v5147)
  t351 = extract<15:8>(v5147)
  t352 = extract<63:56>(v5227)
  t353 = extract<55:48>(v5227)
  t354 = extract<47:40>(v5227)
  t355 = extract<39:32>(v5227)
  t356 = extract<31:24>(v5227)
  t357 = extract<23:16>(v5227)
  t358 = extract<15:8>(v5227)
  t359 = extract<63:56>(v5361)
  t360 = extract<55:48>(v5361)
  t361 = extract<47:40>(v5361)
  t362 = extract<39:32>(v5361)
  t363 = extract<31:24>(v5361)
  t364 = extract<23:16>(v5361)
  t365 = extract<15:8>(v5361)
  t366 = extract<63:56>(v6423)
  t367 = extract<55:48>(v6423)
  t368 = extract<47:40>(v6423)
  t369 = extract<39:32>(v6423)
  t370 = extract<31:24>(v6423)
  t371 = extract<23:16>(v6423)
  t372 = extract<15:8>(v6423)
  t373 = extract<63:56>(v6513)
  t374 = extract<55:48>(v6513)
  t375 = extract<47:40>(v6513)
  t376 = extract<39:32>(v6513)
  t377 = extract<31:24>(v6513)
  t378 = extract<23:16>(v6513)
  t379 = extract<15:8>(v6513)
  t380 = extract<63:56>(v6528)
  t381 = extract<55:48>(v6528)
  t382 = extract<47:40>(v6528)
  t383 = extract<39:32>(v6528)
  t384 = extract<31:24>(v6528)
  t385 = extract<23:16>(v6528)
  t386 = extract<15:8>(v6528)
  t387 = extract<63:56>(v6228)
  t388 = extract<55:48>(v6228)
  t389 = extract<47:40>(v6228)
  t390 = extract<39:32>(v6228)
  t391 = extract<31:24>(v6228)
  t392 = extract<23:16>(v6228)
  t393 = extract<15:8>(v6228)
  t394 = extract<63:56>(v7205)
  t395 = extract<55:48>(v7205)
  t396 = extract<47:40>(v7205)
  t397 = extract<39:32>(v7205)
  t398 = extract<31:24>(v7205)
  t399 = extract<23:16>(v7205)
  t400 = extract<15:8>(v7205)
  t401 = ((((v7284 == 0) ? 0x1 : 0x0) | 0x1) & 0x3)
  t402 = zext<?>(v7339)
  t403 = extract<63:56>(v7372)
  t404 = extract<55:48>(v7372)
  t405 = extract<47:40>(v7372)
  t406 = extract<39:32>(v7372)
  t407 = extract<31:24>(v7372)
  t408 = extract<23:16>(v7372)
  t409 = extract<15:8>(v7372)
  t410 = extract<31:0>(v7441)
  t411 = (v7448 | extract<31:0>(v7434))
  t412 = (v7427 - v7420)
  t413 = ((extract<31:0>(v7441) + extract<31:0>(v7434)) + zext<?>(v7461))
  t414 = (v7427 - v7476)
  t415 = (v7467 - (v7451 + zext<?>(v7485)))
  t416 = extract<63:56>(v7571)
  t417 = extract<55:48>(v7571)
  t418 = extract<47:40>(v7571)
  t419 = extract<39:32>(v7571)
  t420 = extract<31:24>(v7571)
  t421 = extract<23:16>(v7571)
  t422 = extract<15:8>(v7571)
  t423 = extract<63:56>(v7606)
  t424 = extract<55:48>(v7606)
  t425 = extract<47:40>(v7606)
  t426 = extract<39:32>(v7606)
  t427 = extract<31:24>(v7606)
  t428 = extract<23:16>(v7606)
  t429 = extract<15:8>(v7606)
  t430 = extract<63:56>(v7702)
  t431 = extract<55:48>(v7702)
  t432 = extract<47:40>(v7702)
  t433 = extract<39:32>(v7702)
  t434 = extract<31:24>(v7702)
  t435 = extract<23:16>(v7702)
  t436 = extract<15:8>(v7702)
  t437 = extract<63:56>(v7839)
  t438 = extract<55:48>(v7839)
  t439 = extract<47:40>(v7839)
  t440 = extract<39:32>(v7839)
  t441 = extract<31:24>(v7839)
  t442 = extract<23:16>(v7839)
  t443 = extract<15:8>(v7839)
  t444 = extract<7:0>(v8127)
  t445 = (0x2 * extract<7:0>(v8127))
  t446 = (0x3 * extract<7:0>(v8127))
  t447 = (0x4 * extract<7:0>(v8127))
  t448 = (0x5 * extract<7:0>(v8127))
  t449 = (0x6 * extract<7:0>(v8127))
  t450 = (0x7 * extract<7:0>(v8127))
  t451 = (0x8 * extract<7:0>(v8127))
  t452 = (0x9 * extract<7:0>(v8127))
  t453 = (0xa * extract<7:0>(v8127))
  t454 = (0xb * extract<7:0>(v8127))
  t455 = (0xc * extract<7:0>(v8127))
  t456 = (0xd * extract<7:0>(v8127))
  t457 = (0xe * extract<7:0>(v8127))
  t458 = (0xf * extract<7:0>(v8127))
  t459 = (0x10 * extract<7:0>(v8127))
  t460 = (0x11 * extract<7:0>(v8127))
  t461 = (0x12 * extract<7:0>(v8127))
  t462 = (0x13 * extract<7:0>(v8127))
  t463 = (0x14 * extract<7:0>(v8127))
  t464 = (0x15 * extract<7:0>(v8127))
  t465 = (0x16 * extract<7:0>(v8127))
  t466 = (0x17 * extract<7:0>(v8127))
  t467 = (0x18 * extract<7:0>(v8127))
  t468 = (0x19 * extract<7:0>(v8127))
  t469 = (0x1a * extract<7:0>(v8127))
  t470 = (0x1b * extract<7:0>(v8127))
  t471 = (0x1c * extract<7:0>(v8127))
  t472 = (0x1d * extract<7:0>(v8127))
  t473 = (0x1e * extract<7:0>(v8127))
  t474 = (0x1f * extract<7:0>(v8127))
  t475 = (0x20 * extract<7:0>(v8127))
  t476 = (0x21 * extract<7:0>(v8127))
  t477 = (0x22 * extract<7:0>(v8127))
  t478 = (0x23 * extract<7:0>(v8127))
  t479 = (0x24 * extract<7:0>(v8127))
  t480 = (0x25 * extract<7:0>(v8127))
  t481 = (0x26 * extract<7:0>(v8127))
  t482 = (0x27 * extract<7:0>(v8127))
  t483 = (0x28 * extract<7:0>(v8127))
  t484 = (0x29 * extract<7:0>(v8127))
  t485 = (0x2a * extract<7:0>(v8127))
  t486 = (0x2b * extract<7:0>(v8127))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e9663e: mov rax, qword ptr [r12]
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
    rsi = v2956;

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

    // 0x14155066d: add rdi, rax
    rdi = v3793;

    // 0x141550680: mov r11, rdi
    r11 = v3833;

    // 0x141550697: sub rdx, rcx
    rdx = v3874;

    // 0x14155069a: add rcx, rbx
    rcx = v3763;

    // 0x14155069d: mov r13, qword ptr [rbp - 0x10]
    r13 = v2847;

    // 0x1415506d6: mov rbx, rdi
    rbx = v3955;

    // 0x1415506d9: mov rdi, qword ptr [rdx + rcx]
    rdi = t39;

    // 0x1415506f4: sub rax, rsi
    rax = v3981;

    // 0x141550707: add r11, rsi
    r11 = v4007;

    // 0x141550712: add r11, rcx
    r11 = v4015;

    // 0x141550750: mov rax, r9
    rax = v3695;

    // 0x141550753: sub rax, rdi
    rax = t40;

    // 0x141550756: add rcx, rax
    rcx = t41;

    // 0x14155075d: sub rax, rcx
    rax = v4097;

    // 0x141550760: add rdx, rax
    rdx = t42;

    // 0x141550770: add rsi, rax
    rsi = t43;

    // 0x141550773: add rcx, rdi
    rcx = v3959;

    // 0x14155077a: add rcx, rdx
    rcx = v4150;

    // 0x14155077d: sub rsi, rdx
    rsi = v4142;

    // 0x14155078a: add rax, rsi
    rax = t44;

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
    rdi = v4764;

    // 0x141550a35: mov rcx, r11
    rcx = v4976;

    // 0x141550a38: sub rcx, rdi
    rcx = v5002;

    // 0x141550a56: mov r12, qword ptr [rbp - 0x30]
    r12 = v3136;

    // 0x141550a5a: mov r8, r12
    r8 = v5028;

    // 0x141550a5d: xor r8, rdx
    r8 = t45;

    // 0x141550a60: imul r8, rdx
    r8 = t46;

    // 0x141550a64: mov rcx, r8
    rcx = v5039;

    // 0x141550a67: shr rcx, 0x3c
    rcx = t47;

    // 0x141550a6b: mov rsi, r8
    rsi = v5039;

    // 0x141550a6e: shr rsi, 0x20
    rsi = t48;

    // 0x141550a72: shr rsi, cl
    rsi = t49;

    // 0x141550a75: add r15, rdi
    r15 = v4994;

    // 0x141550a78: xor rsi, r8
    rsi = t50;

    // 0x141550a7b: imul rsi, rdx
    rsi = t51;

    // 0x141550a89: mov rdi, r12
    rdi = v5028;

    // 0x141550a8c: xor rdi, rdx
    rdi = t52;

    // 0x141550a8f: imul rdi, rdx
    rdi = t53;

    // 0x141550a93: mov rcx, rdi
    rcx = v5098;

    // 0x141550a96: shr rcx, 0x3c
    rcx = t54;

    // 0x141550a9a: mov r8, rdi
    r8 = v5098;

    // 0x141550a9d: shr r8, 0x20
    r8 = t55;

    // 0x141550aa1: shr r8, cl
    r8 = t56;

    // 0x141550aa4: xor r8, rdi
    r8 = t57;

    // 0x141550aa7: imul r8, rdx
    r8 = t58;

    // 0x141550aab: xor r8, rsi
    r8 = t59;

    // 0x141550ab8: xor rcx, r8
    rcx = t60;

    // 0x141550abb: mov r9, rcx
    r9 = v5147;

    // 0x141550acf: mov rdi, r12
    rdi = v5028;

    // 0x141550ad2: xor rdi, rdx
    rdi = t61;

    // 0x141550ad5: imul rdi, rdx
    rdi = t62;

    // 0x141550ad9: mov rcx, rdi
    rcx = v5178;

    // 0x141550adc: shr rcx, 0x3c
    rcx = t63;

    // 0x141550ae0: mov r8, rdi
    r8 = v5178;

    // 0x141550ae3: shr r8, 0x20
    r8 = t64;

    // 0x141550ae7: shr r8, cl
    r8 = t65;

    // 0x141550aea: xor r8, rdi
    r8 = t66;

    // 0x141550aed: imul r8, rdx
    r8 = t67;

    // 0x141550af1: xor r8, rsi
    r8 = t68;

    // 0x141550afe: xor rdi, r8
    rdi = t69;

    // 0x141550b0b: mov r14, r10
    r14 = v2805;

    // 0x141550b1b: sub rdx, r15
    rdx = v5256;

    // 0x141550b29: mov rcx, r9
    rcx = v5154;

    // 0x141550b2c: or rcx, rdi
    rcx = t70;

    // 0x141550b2f: sete bl
    rbx = t71;

    // 0x141550b3f: mov r8, r12
    r8 = v5028;

    // 0x141550b42: xor r8, rdi
    r8 = t72;

    // 0x141550b45: imul r8, rdi
    r8 = t73;

    // 0x141550b49: mov rcx, r8
    rcx = v5312;

    // 0x141550b4c: shr rcx, 0x3c
    rcx = t74;

    // 0x141550b50: mov r9, r8
    r9 = v5312;

    // 0x141550b53: shr r9, 0x20
    r9 = t75;

    // 0x141550b57: shr r9, cl
    r9 = t76;

    // 0x141550b5a: xor r9, r8
    r9 = t77;

    // 0x141550b5d: imul r9, rdi
    r9 = t78;

    // 0x141550b61: xor r9, rsi
    r9 = t79;

    // 0x141550b6e: xor rax, r9
    rax = t80;

    // 0x141550b7e: sete r10b
    r10 = t81;

    // 0x141550b92: mov r8, r12
    r8 = v5028;

    // 0x141550b95: xor r8, rdi
    r8 = t82;

    // 0x141550b98: imul r8, rdi
    r8 = t83;

    // 0x141550b9c: mov rcx, r8
    rcx = v5403;

    // 0x141550b9f: shr rcx, 0x3c
    rcx = t84;

    // 0x141550ba3: mov r9, r8
    r9 = v5403;

    // 0x141550ba6: shr r9, 0x20
    r9 = t85;

    // 0x141550baa: shr r9, cl
    r9 = t86;

    // 0x141550bad: xor r9, r8
    r9 = t87;

    // 0x141550bb0: imul r9, rdi
    r9 = t88;

    // 0x141550bb4: xor r9, rsi
    r9 = t89;

    // 0x141550bb7: sub r9, r15
    r9 = v5443;

    // 0x141550bba: sub r9, rdx
    r9 = v5450;

    // 0x141550bc7: add rsi, r9
    rsi = t90;

    // 0x141550bd4: mov r13, qword ptr [rbp - 0x18]
    r13 = v3032;

    // 0x141550bd8: mov rdi, r13
    rdi = v5478;

    // 0x141550bdb: xor rdi, r9
    rdi = t91;

    // 0x141550bde: imul rdi, r9
    rdi = t92;

    // 0x141550be2: mov rcx, rdi
    rcx = v5489;

    // 0x141550be5: shr rcx, 0x3c
    rcx = t93;

    // 0x141550be9: mov r8, rdi
    r8 = v5489;

    // 0x141550bec: shr r8, 0x20
    r8 = t94;

    // 0x141550bf0: shr r8, cl
    r8 = t95;

    // 0x141550bf3: xor r8, rdi
    r8 = t96;

    // 0x141550c00: mov rbx, r13
    rbx = v5478;

    // 0x141550c03: xor rbx, r11
    rbx = t97;

    // 0x141550c06: imul rbx, r11
    rbx = t98;

    // 0x141550c0a: mov rcx, rbx
    rcx = v5536;

    // 0x141550c0d: shr rcx, 0x3c
    rcx = t99;

    // 0x141550c11: mov rdi, rbx
    rdi = v5536;

    // 0x141550c14: shr rdi, 0x20
    rdi = t100;

    // 0x141550c18: shr rdi, cl
    rdi = t101;

    // 0x141550c1b: imul r8, r9
    r8 = t102;

    // 0x141550c1f: xor rdi, rbx
    rdi = t103;

    // 0x141550c22: imul rdi, r11
    rdi = t104;

    // 0x141550c26: xor r8, rdi
    r8 = t105;

    // 0x141550c33: mov r11, r13
    r11 = v5478;

    // 0x141550c36: xor r11, r9
    r11 = t106;

    // 0x141550c39: imul r11, r9
    r11 = t107;

    // 0x141550c3d: mov rcx, r11
    rcx = v5598;

    // 0x141550c40: shr rcx, 0x3c
    rcx = t108;

    // 0x141550c44: mov rbx, r11
    rbx = v5598;

    // 0x141550c47: shr rbx, 0x20
    rbx = t109;

    // 0x141550c4b: shr rbx, cl
    rbx = t110;

    // 0x141550c58: xor rcx, r8
    rcx = t111;

    // 0x141550c5b: xor rbx, r11
    rbx = t112;

    // 0x141550c5e: imul rbx, r9
    rbx = t113;

    // 0x141550c62: xor rbx, rdi
    rbx = t114;

    // 0x141550c6f: xor r11, rbx
    r11 = t115;

    // 0x141550c72: or r11, rcx
    r11 = t116;

    // 0x141550c7f: mov r9, r13
    r9 = v5478;

    // 0x141550c82: xor r9, r8
    r9 = t117;

    // 0x141550c85: imul r9, r8
    r9 = t118;

    // 0x141550c89: mov rcx, r9
    rcx = v5681;

    // 0x141550c8c: shr rcx, 0x3c
    rcx = t119;

    // 0x141550c90: mov rbx, r9
    rbx = v5681;

    // 0x141550c93: shr rbx, 0x20
    rbx = t120;

    // 0x141550c97: shr rbx, cl
    rbx = t121;

    // 0x141550c9a: xor rbx, r9
    rbx = t122;

    // 0x141550c9d: imul rbx, r8
    rbx = t123;

    // 0x141550ca1: xor rbx, rdi
    rbx = t124;

    // 0x141550cae: xor rcx, rbx
    rcx = t125;

    // 0x141550cb1: mov r12, r10
    r12 = v5385;

    // 0x141550cbf: mov rax, qword ptr [rbp - 0x38]
    rax = v3957;

    // 0x141550ccc: add r8, r15
    r8 = v5068;

    // 0x141550cd9: sub r9, r8
    r9 = v5775;

    // 0x141550ceb: or rcx, r11
    rcx = t126;

    // 0x141550cee: sete r10b
    r10 = t127;

    // 0x141550cfc: mov rbx, r13
    rbx = v5478;

    // 0x141550cff: xor rbx, r11
    rbx = t128;

    // 0x141550d02: imul rbx, r11
    rbx = t129;

    // 0x141550d06: mov rcx, rbx
    rcx = v5829;

    // 0x141550d09: mov r13, rbx
    r13 = v5829;

    // 0x141550d0c: shr rcx, 0x3c
    rcx = t130;

    // 0x141550d10: shr rbx, 0x20
    rbx = t131;

    // 0x141550d14: shr rbx, cl
    rbx = t132;

    // 0x141550d1a: xor rbx, r13
    rbx = t133;

    // 0x141550d1d: imul rbx, r11
    rbx = t134;

    // 0x141550d21: xor rbx, rdi
    rbx = t135;

    // 0x141550d24: sub rbx, r15
    rbx = v5876;

    // 0x141550d27: sub rbx, rdx
    rbx = v5883;

    // 0x141550d2a: sub rbx, rsi
    rbx = v5891;

    // 0x141550d2d: sub rbx, r9
    rbx = v5899;

    // 0x141550d3a: add rdx, rbx
    rdx = t136;

    // 0x141550d3d: add r8, qword ptr [rbp - 0x98]
    r8 = v2792;

    // 0x141550d44: add r8, r9
    r8 = v5925;

    // 0x141550d54: mov rsi, rax
    rsi = v5943;

    // 0x141550d68: mov rax, qword ptr [rbp - 0x80]
    rax = v3739;

    // 0x141550d6c: shr rax, cl
    rax = t137;

    // 0x141550d6f: add rsi, rdx
    rsi = v5951;

    // 0x141550d76: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3110;

    // 0x141550d7a: sub rax, rcx
    rax = t138;

    // 0x141550d82: add rax, rcx
    rax = v6013;

    // 0x141550dc0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3123;

    // 0x141550dc4: xor r11, rdx
    r11 = t139;

    // 0x141550dc7: xor rcx, rdx
    rcx = t140;

    // 0x141550dca: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2985;

    // 0x141550dce: sub rsi, rax
    rsi = t141;

    // 0x141550dd1: mov r13, qword ptr [rbp - 0x70]
    r13 = v4907;

    // 0x141550dd5: mov rdx, r13
    rdx = v6110;

    // 0x141550ddc: or r12, qword ptr [rbp - 0x28]
    r12 = v5266;

    // 0x141550de4: sub r11, rax
    r11 = t142;

    // 0x141550de7: sub r11, rdx
    r11 = v6136;

    // 0x141550dee: sub rcx, rax
    rcx = t143;

    // 0x141550df1: sub rcx, rdx
    rcx = v6156;

    // 0x141550df4: sub rcx, r11
    rcx = v6164;

    // 0x141550df7: add r11, rdx
    r11 = v6114;

    // 0x141550dfa: sub rsi, r11
    rsi = v6102;

    // 0x141550dfd: add r11, rax
    r11 = v6027;

    // 0x141550e05: sub rsi, rcx
    rsi = v6188;

    // 0x141550e08: add r11, rcx
    r11 = v6196;

    // 0x141550e0f: add r11, rsi
    r11 = v6216;

    // 0x141550e17: mov r15, qword ptr [rbp - 0x58]
    r15 = v3084;

    // 0x141550e1b: mov r10, r15
    r10 = v6238;

    // 0x141550e21: mov rbx, r15
    rbx = v6238;

    // 0x141550e32: mov rcx, r8
    rcx = v6265;

    // 0x141550e40: mov r9, rax
    r9 = v6278;

    // 0x141550e4e: add r9, rdx
    r9 = v6291;

    // 0x141550e51: mov rsi, r9
    rsi = v6295;

    // 0x141550e54: add r9, rcx
    r9 = v6271;

    // 0x141550e61: mov r14, r9
    r14 = v6305;

    // 0x141550e67: add r14, r14
    r14 = v6317;

    // 0x141550e74: add rdi, r9
    rdi = v6332;

    // 0x141550e77: mov rcx, rdi
    rcx = v6334;

    // 0x141550e7a: sub rdi, r14
    rdi = v6334;

    // 0x141550e91: mov rbx, r15
    rbx = v6238;

    // 0x141550eaa: mov r10, qword ptr [rbp - 0x60]
    r10 = v3006;

    // 0x141550eae: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3136;

    // 0x141550eb2: sub r10, rbx
    r10 = t144;

    // 0x141550eca: mov r8, qword ptr [rbp - 0x68]
    r8 = v2911;

    // 0x141550ece: or r8, r14
    r8 = v6473;

    // 0x141550ed5: mov r12, r8
    r12 = v6475;

    // 0x141550ed8: or r12, r13
    r12 = v6493;

    // 0x141550edf: imul r12, r10
    r12 = v6423;

    // 0x141550eea: add rbx, r12
    rbx = t145;

    // 0x141550eed: mov r12, rbx
    r12 = v6528;

    // 0x141550f04: mov rbx, r9
    rbx = v6305;

    // 0x141550f17: mov r8, r10
    r8 = v6558;

    // 0x141550f61: sub rdi, r12
    rdi = t146;

    // 0x141550f64: add rdi, r8
    rdi = t147;

    // 0x141550f6c: mov rsi, r15
    rsi = v6238;

    // 0x141550f72: mov rdx, r15
    rdx = v6238;

    // 0x141550f83: mov rcx, r9
    rcx = v6761;

    // 0x141550f91: mov rax, r8
    rax = v6774;

    // 0x141550f9f: add rax, r12
    rax = v6787;

    // 0x141550fa2: mov r13, rax
    r13 = v6791;

    // 0x141550fa5: add rax, rcx
    rax = v6767;

    // 0x141550fb8: mov rbx, rax
    rbx = v6801;

    // 0x141550fc8: mov r14, rax
    r14 = v6801;

    // 0x141550fcb: add rax, r10
    rax = v6827;

    // 0x141550fce: add rbx, rbx
    rbx = v6829;

    // 0x141550fd1: mov r10, rax
    r10 = v6838;

    // 0x141550fd4: sub rax, rbx
    rax = v6838;

    // 0x141551020: mov rdx, rcx
    rdx = v6818;

    // 0x14155105e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4038;

    // 0x141551065: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4192;

    // 0x14155107d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6528;

    // 0x141551081: sub rax, rcx
    rax = t148;

    // 0x141551084: add rax, rdx
    rax = t149;

    // 0x141551087: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6423;

    // 0x141551092: add rcx, rdi
    rcx = v7117;

    // 0x141551095: sub rax, rdi
    rax = v7127;

    // 0x141551098: sub rdx, rdi
    rdx = v7137;

    // 0x14155109b: mov r15, qword ptr [rbp - 0x10]
    r15 = v5785;

    // 0x1415510a3: add rcx, rax
    rcx = v7145;

    // 0x1415510a6: sub rdx, rax
    rdx = v7161;

    // 0x1415510a9: mov r13, qword ptr [rbp - 0x38]
    r13 = v5858;

    // 0x1415510b1: add rdx, rcx
    rdx = v7175;

    // 0x1415510b4: mov rdi, rdx
    rdi = v7197;

    // 0x1415510c1: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5247;

    // 0x1415510cb: mov rax, qword ptr [rbp - 0x88]
    rax = v3019;

    // 0x1415510d2: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2892;

    // 0x1415510df: mov rdx, rax
    rdx = v7230;

    // 0x1415510ef: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5361;

    // 0x1415510f6: or r8, qword ptr [rbp - 0xc0]
    r8 = t150;

    // 0x1415510fd: mov rdx, r13
    rdx = v7191;

    // 0x141551100: or rdx, r15
    rdx = v7169;

    // 0x141551107: mov r10, qword ptr [rbp - 0x40]
    r10 = v6442;

    // 0x14155110e: or r8, qword ptr [rbp - 0xc8]
    r8 = t151;

    // 0x141551115: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x14155111c: mov r8, qword ptr [rbp - 0x18]
    r8 = v5994;

    // 0x14155112e: setne bl
    rbx = t152;

    // 0x141551131: or bl, sil
    rbx = t153;

    // 0x141551134: and bl, r10b
    rbx = t154;

    // 0x141551137: movzx esi, bl
    rsi = t155;

    // 0x14155113a: or rsi, rdx
    rsi = v7341;

    // 0x14155113d: imul rsi, rax
    rsi = t156;

    // 0x14155114e: add rsi, rax
    rsi = t157;

    // 0x141551151: add rsi, r9
    rsi = t158;

    // 0x141551159: mov r10, qword ptr [rbp - 0x80]
    r10 = v3739;

    // 0x14155115d: mov rcx, r10
    rcx = v7391;

    // 0x141551160: mov r8, qword ptr [rbp - 0x118]
    r8 = v3045;

    // 0x141551167: or rcx, r8
    rcx = t159;

    // 0x14155116a: lea rdx, [r10 + r8]
    rdx = t160;

    // 0x14155116e: mov rsi, rdx
    rsi = v7404;

    // 0x141551171: sub rdx, rcx
    rdx = t161;

    // 0x14155117e: mov rdi, r8
    rdi = v7395;

    // 0x141551181: and rdi, rcx
    rdi = t162;

    // 0x141551184: and rsi, rcx
    rsi = t163;

    // 0x141551187: shr r8, 0x27
    r8 = t164;

    // 0x14155118b: shr r10, 0x27
    r10 = t165;

    // 0x14155118f: mov ebx, r10d
    rbx = t166;

    // 0x141551192: or ebx, r8d
    rbx = t167;

    // 0x141551198: adc r10d, r8d
    r10 = t168;

    // 0x14155119b: and rdx, rcx
    rdx = t169;

    // 0x1415511a1: sbb r10d, ebx
    r10 = t170;

    // 0x1415511a4: shl r10, 0x27
    r10 = t171;

    // 0x1415511a8: or r10, rdx
    r10 = t172;

    // 0x1415511ab: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6475;

    // 0x1415511af: or rcx, r15
    rcx = v7514;

    // 0x1415511b2: or rcx, qword ptr [rbp - 0x28]
    rcx = v7516;

    // 0x1415511b6: mov r11, qword ptr [rbp - 0x70]
    r11 = v4907;

    // 0x1415511ba: or rcx, r11
    rcx = v7523;

    // 0x1415511bd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5385;

    // 0x1415511c4: or rdx, r13
    rdx = v7191;

    // 0x1415511c7: or rdx, rcx
    rdx = v7532;

    // 0x1415511ca: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3071;

    // 0x1415511d1: sub rcx, r10
    rcx = t173;

    // 0x1415511d4: imul rcx, rdx
    rcx = v7557;

    // 0x1415511d8: mov rsi, rdx
    rsi = v7548;

    // 0x1415511db: add rcx, r10
    rcx = t174;

    // 0x1415511e6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3084;

    // 0x1415511ea: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3602;

    // 0x1415511f1: sub rcx, rdx
    rcx = t175;

    // 0x1415511f4: imul rcx, rsi
    rcx = v7594;

    // 0x1415511f8: add rcx, rdx
    rcx = t176;

    // 0x141551210: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3097;

    // 0x141551217: sub rdx, r9
    rdx = t177;

    // 0x14155121a: sub rdx, rcx
    rdx = t178;

    // 0x14155121d: mov rsi, rdx
    rsi = v7644;

    // 0x14155122a: add rdx, rsi
    rdx = t179;

    // 0x14155122d: mov r8, qword ptr [rbp - 0x100]
    r8 = v3925;

    // 0x141551234: or r8, qword ptr [rbp - 0x48]
    r8 = v7664;

    // 0x141551238: or r8, r13
    r8 = v7666;

    // 0x14155123b: imul r8, rdx
    r8 = v7656;

    // 0x14155124c: add r8, rdx
    r8 = t180;

    // 0x14155124f: add r8, r9
    r8 = t181;

    // 0x14155125a: mov rcx, r9
    rcx = v7220;

    // 0x14155125d: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3959;

    // 0x141551264: sub rcx, rdi
    rcx = t182;

    // 0x141551267: add rax, rcx
    rax = t183;

    // 0x14155126a: add rcx, rdx
    rcx = t184;

    // 0x14155126d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3149;

    // 0x141551274: sub rsi, rdi
    rsi = t185;

    // 0x141551277: mov r9, qword ptr [rbp - 0x50]
    r9 = v6495;

    // 0x14155127b: imul r9, rsi
    r9 = v7751;

    // 0x14155127f: sub rax, r9
    rax = t186;

    // 0x141551282: mov r8, qword ptr [rbp - 0x20]
    r8 = v6118;

    // 0x14155128a: sub rcx, r9
    rcx = t187;

    // 0x14155128d: mov rdx, rcx
    rdx = v7779;

    // 0x141551290: lea rcx, [r9 + rax]
    rcx = v7761;

    // 0x141551294: sub rdx, rax
    rdx = v7787;

    // 0x141551297: add rdi, rcx
    rdi = t188;

    // 0x14155129a: sub rsi, rcx
    rsi = t189;

    // 0x1415512a1: add rdi, rdx
    rdi = v7799;

    // 0x1415512a4: sub rsi, rdx
    rsi = v7807;

    // 0x1415512ab: add rsi, rdi
    rsi = v7819;

    // 0x1415512e0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4601;

    // 0x141551303: add rcx, rdx
    rcx = v7901;

    // 0x14155130b: sub rdx, rcx
    rdx = v7897;

    // 0x141551318: add rsi, rdx
    rsi = v7923;

    // 0x14155131f: sub rdx, rsi
    rdx = v7915;

    // 0x14155132c: add rdi, rdx
    rdi = v7945;

    // 0x141551333: sub rdx, rdi
    rdx = v7937;

    // 0x141551340: add r8, rdx
    r8 = v7967;

    // 0x141551347: sub rdx, r8
    rdx = v7959;

    // 0x141551354: add r9, rdx
    r9 = v7989;

    // 0x14155135b: add rax, qword ptr [rbp - 0x90]
    rax = v3058;

    // 0x141551362: add rax, rcx
    rax = v8003;

    // 0x141551365: add rax, rsi
    rax = v8011;

    // 0x141551368: add rax, rdi
    rax = v8019;

    // 0x14155136b: add rax, r8
    rax = v8027;

    // 0x14155136e: add rax, r9
    rax = v8035;

    // 0x141551389: pop rbp
    rbp = v2057;

    // 0x1403a155f: mov rsp, r12
    rsp = v7286;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6228;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7205;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7372;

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
    r9 = v7571;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7606;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7702;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7839;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a156f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x140450ed0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e9664f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e96660: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141550285: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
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
    *(bytes<0>*)<sym> = 0xd10184fc19588813;

    // 0x1415502bd: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1415502cd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd10184fc19588814;

    // 0x1415502d6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x1415502e6: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf37fdcd80ad4b2f8;

    // 0x1415502ec: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x141550304: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf37fdcd80ad4b2f7;

    // 0x14155030a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2911;

    // 0x141550343: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t274;
    *(uint8_t*)0x7fff001fee16 = t275;
    *(uint8_t*)0x7fff001fee15 = t276;
    *(uint8_t*)0x7fff001fee14 = t277;
    *(uint8_t*)0x7fff001fee13 = t278;
    *(uint8_t*)0x7fff001fee12 = t279;
    *(uint8_t*)0x7fff001fee11 = t280;
    *(uint64_t*)0x7fff001fee10 = v2985;

    // 0x141550347: cmp dword ptr [r12 + 0xf8], 0
    *(bytes<0>*)<sym> = t281;

    // 0x141550355: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t282;
    *(uint8_t*)0x7fff001fedd6 = t283;
    *(uint8_t*)0x7fff001fedd5 = t284;
    *(uint8_t*)0x7fff001fedd4 = t285;
    *(uint8_t*)0x7fff001fedd3 = t286;
    *(uint8_t*)0x7fff001fedd2 = t287;
    *(uint8_t*)0x7fff001fedd1 = t288;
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
    *(uint8_t*)0x7fff001fee1f = t289;
    *(uint8_t*)0x7fff001fee1e = t290;
    *(uint8_t*)0x7fff001fee1d = t291;
    *(uint8_t*)0x7fff001fee1c = t292;
    *(uint8_t*)0x7fff001fee1b = t293;
    *(uint8_t*)0x7fff001fee1a = t294;
    *(uint8_t*)0x7fff001fee19 = t295;
    *(uint64_t*)0x7fff001fee18 = v3032;

    // 0x141550376: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t296;
    *(uint8_t*)0x7fff001fed1e = t297;
    *(uint8_t*)0x7fff001fed1d = t298;
    *(uint8_t*)0x7fff001fed1c = t299;
    *(uint8_t*)0x7fff001fed1b = t300;
    *(uint8_t*)0x7fff001fed1a = t301;
    *(uint8_t*)0x7fff001fed19 = t302;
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
    *(uint8_t*)0x7fff001fed17 = t303;
    *(uint8_t*)0x7fff001fed16 = t304;
    *(uint8_t*)0x7fff001fed15 = t305;
    *(uint8_t*)0x7fff001fed14 = t306;
    *(uint8_t*)0x7fff001fed13 = t307;
    *(uint8_t*)0x7fff001fed12 = t308;
    *(uint8_t*)0x7fff001fed11 = t309;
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
    *(uint8_t*)0x7fff001fed0f = t310;
    *(uint8_t*)0x7fff001fed0e = t311;
    *(uint8_t*)0x7fff001fed0d = t312;
    *(uint8_t*)0x7fff001fed0c = t313;
    *(uint8_t*)0x7fff001fed0b = t314;
    *(uint8_t*)0x7fff001fed0a = t315;
    *(uint8_t*)0x7fff001fed09 = t316;
    *(uint64_t*)0x7fff001fed08 = v3097;

    // 0x1415503be: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t317;
    *(uint8_t*)0x7fff001fedee = t318;
    *(uint8_t*)0x7fff001feded = t319;
    *(uint8_t*)0x7fff001fedec = t320;
    *(uint8_t*)0x7fff001fedeb = t321;
    *(uint8_t*)0x7fff001fedea = t322;
    *(uint8_t*)0x7fff001fede9 = t323;
    *(uint64_t*)0x7fff001fede8 = v3110;

    // 0x1415503ca: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t324;
    *(uint8_t*)0x7fff001fede6 = t325;
    *(uint8_t*)0x7fff001fede5 = t326;
    *(uint8_t*)0x7fff001fede4 = t327;
    *(uint8_t*)0x7fff001fede3 = t328;
    *(uint8_t*)0x7fff001fede2 = t329;
    *(uint8_t*)0x7fff001fede1 = t330;
    *(uint64_t*)0x7fff001fede0 = v3123;

    // 0x1415503d6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t331;
    *(uint8_t*)0x7fff001fee06 = t332;
    *(uint8_t*)0x7fff001fee05 = t333;
    *(uint8_t*)0x7fff001fee04 = t334;
    *(uint8_t*)0x7fff001fee03 = t335;
    *(uint8_t*)0x7fff001fee02 = t336;
    *(uint8_t*)0x7fff001fee01 = t337;
    *(uint64_t*)0x7fff001fee00 = v3136;

    // 0x1415503e2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t338;
    *(uint8_t*)0x7fff001fed06 = t339;
    *(uint8_t*)0x7fff001fed05 = t340;
    *(uint8_t*)0x7fff001fed04 = t341;
    *(uint8_t*)0x7fff001fed03 = t342;
    *(uint8_t*)0x7fff001fed02 = t343;
    *(uint8_t*)0x7fff001fed01 = t344;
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
    *(bytes<0>*)<sym> = 0x4702e3804f7e286f;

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
    *(bytes<0>*)<sym> = 0x4702e3804f7e2870;

    // 0x1415506dd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = v1039;
    *(uint8_t*)0x7fff001fed3e = v1037;
    *(uint8_t*)0x7fff001fed3d = v1035;
    *(uint8_t*)0x7fff001fed3c = v1033;
    *(uint8_t*)0x7fff001fed3b = v1031;
    *(uint8_t*)0x7fff001fed3a = v1029;
    *(uint8_t*)0x7fff001fed39 = v1027;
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
    *(uint8_t*)0x7fff001fed5f = v1039;
    *(uint8_t*)0x7fff001fed5e = v1037;
    *(uint8_t*)0x7fff001fed5d = v1035;
    *(uint8_t*)0x7fff001fed5c = v1033;
    *(uint8_t*)0x7fff001fed5b = v1031;
    *(uint8_t*)0x7fff001fed5a = v1029;
    *(uint8_t*)0x7fff001fed59 = v1027;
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
    *(uint8_t*)0x7fff001fed6f = t345;
    *(uint8_t*)0x7fff001fed6e = t346;
    *(uint8_t*)0x7fff001fed6d = t347;
    *(uint8_t*)0x7fff001fed6c = t348;
    *(uint8_t*)0x7fff001fed6b = t349;
    *(uint8_t*)0x7fff001fed6a = t350;
    *(uint8_t*)0x7fff001fed69 = t351;
    *(uint64_t*)0x7fff001fed68 = v5147;

    // 0x141550b01: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t352;
    *(uint8_t*)0x7fff001fed76 = t353;
    *(uint8_t*)0x7fff001fed75 = t354;
    *(uint8_t*)0x7fff001fed74 = t355;
    *(uint8_t*)0x7fff001fed73 = t356;
    *(uint8_t*)0x7fff001fed72 = t357;
    *(uint8_t*)0x7fff001fed71 = t358;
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
    *(uint8_t*)0x7fff001fed7f = t359;
    *(uint8_t*)0x7fff001fed7e = t360;
    *(uint8_t*)0x7fff001fed7d = t361;
    *(uint8_t*)0x7fff001fed7c = t362;
    *(uint8_t*)0x7fff001fed7b = t363;
    *(uint8_t*)0x7fff001fed7a = t364;
    *(uint8_t*)0x7fff001fed79 = t365;
    *(uint64_t*)0x7fff001fed78 = v5361;

    // 0x141550cb4: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5385;

    // 0x141550ce0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5785;

    // 0x141550d5b: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5858;

    // 0x141550d72: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x31;
    *(uint8_t*)0x7fff001fee1e = 0xa9;
    *(uint8_t*)0x7fff001fee1d = 0x5d;
    *(uint8_t*)0x7fff001fee1c = 0xa2;
    *(uint8_t*)0x7fff001fee1b = 0x29;
    *(uint8_t*)0x7fff001fee1a = 0xe;
    *(uint8_t*)0x7fff001fee19 = 0x7a;
    *(uint64_t*)0x7fff001fee18 = v5994;

    // 0x141550d92: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xd;
    *(uint8_t*)0x7fff001fed8e = 0x3f;
    *(uint8_t*)0x7fff001fed8d = 0x87;
    *(uint8_t*)0x7fff001fed8c = 0x9;
    *(uint8_t*)0x7fff001fed8b = 0xd4;
    *(uint8_t*)0x7fff001fed8a = 0xbf;
    *(uint8_t*)0x7fff001fed89 = 0xeb;
    *(uint64_t*)0x7fff001fed88 = v5247;

    // 0x141550de0: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6118;

    // 0x141550eb5: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t366;
    *(uint8_t*)0x7fff001fedd6 = t367;
    *(uint8_t*)0x7fff001fedd5 = t368;
    *(uint8_t*)0x7fff001fedd4 = t369;
    *(uint8_t*)0x7fff001fedd3 = t370;
    *(uint8_t*)0x7fff001fedd2 = t371;
    *(uint8_t*)0x7fff001fedd1 = t372;
    *(uint64_t*)0x7fff001fedd0 = v6423;

    // 0x141550ebe: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6442;

    // 0x141550ec6: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6455;

    // 0x141550ed1: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6475;

    // 0x141550edb: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6495;

    // 0x141550ee3: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t373;
    *(uint8_t*)0x7fff001fed96 = t374;
    *(uint8_t*)0x7fff001fed95 = t375;
    *(uint8_t*)0x7fff001fed94 = t376;
    *(uint8_t*)0x7fff001fed93 = t377;
    *(uint8_t*)0x7fff001fed92 = t378;
    *(uint8_t*)0x7fff001fed91 = t379;
    *(uint64_t*)0x7fff001fed90 = v6513;

    // 0x141550ef0: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t380;
    *(uint8_t*)0x7fff001fee06 = t381;
    *(uint8_t*)0x7fff001fee05 = t382;
    *(uint8_t*)0x7fff001fee04 = t383;
    *(uint8_t*)0x7fff001fee03 = t384;
    *(uint8_t*)0x7fff001fee02 = t385;
    *(uint8_t*)0x7fff001fee01 = t386;
    *(uint64_t*)0x7fff001fee00 = v6528;

    // 0x141550f21: cmp rdx, rsi
    *(bytes<0>*)<sym> = v6291;

    // 0x141550f28: cmp r10, rsi
    *(bytes<0>*)<sym> = v6558;

    // 0x141550f47: cmp rcx, rbx
    *(bytes<0>*)<sym> = v6576;

    // 0x141550f50: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141550ff1: cmp rax, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141551029: cmp r12, r13
    *(bytes<0>*)<sym> = v6787;

    // 0x141551030: cmp rcx, r13
    *(bytes<0>*)<sym> = v6818;

    // 0x14155104e: cmp r10, r14
    *(bytes<0>*)<sym> = v6873;

    // 0x14155106c: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v7079;

    // 0x141551120: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0x31;
    *(uint8_t*)0x7fff001fee46 = 0xa9;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0xa2;
    *(uint8_t*)0x7fff001fee43 = 0x29;
    *(uint8_t*)0x7fff001fee42 = 0xe;
    *(uint8_t*)0x7fff001fee41 = 0x7a;
    *(uint64_t*)0x7fff001fee40 = v7288;

    // 0x141551124: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v6228;

    // 0x141551129: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
    *(uint64_t*)0x7fff001fee70 = v7205;

    // 0x141551137: movzx esi, bl
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x141551154: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t403;
    *(uint8_t*)0x7fff001fee8e = t404;
    *(uint8_t*)0x7fff001fee8d = t405;
    *(uint8_t*)0x7fff001fee8c = t406;
    *(uint8_t*)0x7fff001fee8b = t407;
    *(uint8_t*)0x7fff001fee8a = t408;
    *(uint8_t*)0x7fff001fee89 = t409;
    *(uint64_t*)0x7fff001fee88 = v7372;

    // 0x14155118f: mov ebx, r10d
    *(bytes<0>*)<sym> = t410;

    // 0x141551192: or ebx, r8d
    *(bytes<0>*)<sym> = t411;

    // 0x141551195: cmp rsi, rdi
    *(bytes<0>*)<sym> = t412;

    // 0x141551198: adc r10d, r8d
    *(bytes<0>*)<sym> = t413;

    // 0x14155119e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t414;

    // 0x1415511a1: sbb r10d, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x1415511de: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t416;
    *(uint8_t*)0x7fff001fef2e = t417;
    *(uint8_t*)0x7fff001fef2d = t418;
    *(uint8_t*)0x7fff001fef2c = t419;
    *(uint8_t*)0x7fff001fef2b = t420;
    *(uint8_t*)0x7fff001fef2a = t421;
    *(uint8_t*)0x7fff001fef29 = t422;
    *(uint64_t*)0x7fff001fef28 = v7571;

    // 0x1415511fb: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t423;
    *(uint8_t*)0x7fff001fef36 = t424;
    *(uint8_t*)0x7fff001fef35 = t425;
    *(uint8_t*)0x7fff001fef34 = t426;
    *(uint8_t*)0x7fff001fef33 = t427;
    *(uint8_t*)0x7fff001fef32 = t428;
    *(uint8_t*)0x7fff001fef31 = t429;
    *(uint64_t*)0x7fff001fef30 = v7606;

    // 0x141551252: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t430;
    *(uint8_t*)0x7fff001fef46 = t431;
    *(uint8_t*)0x7fff001fef45 = t432;
    *(uint8_t*)0x7fff001fef44 = t433;
    *(uint8_t*)0x7fff001fef43 = t434;
    *(uint8_t*)0x7fff001fef42 = t435;
    *(uint8_t*)0x7fff001fef41 = t436;
    *(uint64_t*)0x7fff001fef40 = v7702;

    // 0x1415512ae: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t437;
    *(uint8_t*)0x7fff001fefb6 = t438;
    *(uint8_t*)0x7fff001fefb5 = t439;
    *(uint8_t*)0x7fff001fefb4 = t440;
    *(uint8_t*)0x7fff001fefb3 = t441;
    *(uint8_t*)0x7fff001fefb2 = t442;
    *(uint8_t*)0x7fff001fefb1 = t443;
    *(uint64_t*)0x7fff001fefb0 = v7839;

    // 0x1415512ce: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xfb;
    *(uint8_t*)0x7fff001fefde = 0x91;
    *(uint8_t*)0x7fff001fefdd = 0x7e;
    *(uint8_t*)0x7fff001fefdc = 0xd7;
    *(uint8_t*)0x7fff001fefdb = 0x54;
    *(uint8_t*)0x7fff001fefda = 0xdc;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint64_t*)0x7fff001fefd8 = v7868;

    // 0x1403a1562: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1403a1567;

    // 0x1403a156f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1403a1573;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;
```
