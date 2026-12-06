# Devirtualized pseudocode — chain bdll_1803ec0b5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ec0b5` |
| seed | `0x1b9b79fdacc9863d` |
| insns_emulated | `4000` |
| expected_insns | `829` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x184a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 782 |
| raw mem_writes | 7346 |
| stmts after lifting | 8128 |
| constant-only writes before fold | 7300 |
| constant-only writes after fold  | 7300 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 6737 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x184c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v3023 ^ v3021)
    t3 = (v3025 * v3021)
    t4 = (v3036 >> 0x3c)
    t5 = (v3045 >> 0x20)
    t6 = (v3047 >> (zext<64>(extract<7:0>(v3038)) & 0x3f))
    t7 = (v3054 ^ v3032)
    t8 = (v3061 * v3021)
    t9 = (v3074 ^ v3072)
   t10 = (v3078 * v3072)
   t11 = (v3089 >> 0x3c)
   t12 = (v3098 >> 0x20)
   t13 = (v3100 >> (zext<64>(extract<7:0>(v3091)) & 0x3f))
   t14 = (v3107 ^ v3085)
   t15 = (v3114 * v3072)
   t16 = (v3121 ^ v3068)
   t17 = (v3132 ^ v3125)
   t18 = (v3143 ^ v3141)
   t19 = (v3156 * v3141)
   t20 = (v3167 >> 0x3c)
   t21 = (v3176 >> 0x20)
   t22 = (v3178 >> (zext<64>(extract<7:0>(v3169)) & 0x3f))
   t23 = (v3185 ^ v3163)
   t24 = (v3192 * v3141)
   t25 = (v3199 ^ v3068)
   t26 = (v3210 ^ v3203)
   t27 = (v3212 | v3134)
   t28 = concat(0x0, ((v3231 == 1) ? 0x1 : 0x0))
   t29 = (v3237 ^ v3235)
   t30 = (v3239 * v3235)
   t31 = (v3250 >> 0x3c)
   t32 = (v3259 >> 0x20)
   t33 = (v3261 >> (zext<64>(extract<7:0>(v3252)) & 0x3f))
   t34 = (v3268 ^ v3246)
   t35 = (v3275 * v3235)
   t36 = (v3282 ^ v3068)
   t37 = concat(0x0, ((v3308 == 1) ? 0x1 : 0x0))
   t38 = (v3316 ^ v3314)
   t39 = (v3320 * v3314)
   t40 = (v3331 >> 0x3c)
   t41 = (v3340 >> 0x20)
   t42 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t43 = zext<?>(v3356)
   t44 = (v3349 ^ v3327)
   t45 = (v3364 * v3314)
   t46 = (v3377 ^ v3375)
   t47 = (v3379 * v3375)
   t48 = (v3390 >> 0x3c)
   t49 = (v3399 >> 0x20)
   t50 = (v3401 >> (zext<64>(extract<7:0>(v3392)) & 0x3f))
   t51 = (v3408 ^ v3386)
   t52 = (v3415 * v3375)
   t53 = (v3422 ^ v3371)
   t54 = (v3435 ^ v3433)
   t55 = (v3448 * v3433)
   t56 = (v3459 >> 0x3c)
   t57 = (v3468 >> 0x20)
   t58 = (v3470 >> (zext<64>(extract<7:0>(v3461)) & 0x3f))
   t59 = (v3484 ^ v3426)
   t60 = (v3477 ^ v3455)
   t61 = (v3493 * v3433)
   t62 = (v3500 ^ v3371)
   t63 = (v3511 ^ v3504)
   t64 = (v3513 | v3486)
   t65 = concat(extract<63:8>(v3520), ((v3525 == 1) ? 0x1 : 0x0))
   t66 = (v3531 ^ v3529)
   t67 = (v3533 * v3529)
   t68 = (v3544 >> 0x3c)
   t69 = (v3553 >> 0x20)
   t70 = (v3555 >> (zext<64>(extract<7:0>(v3546)) & 0x3f))
   t71 = (v3562 ^ v3540)
   t72 = (v3569 * v3529)
   t73 = concat(extract<63:8>(v3520), 0x0)
   t74 = (v3576 ^ v3371)
   t75 = concat(0x0, ((v3602 == 1) ? 0x1 : 0x0))
   t76 = (v3699 * v3357)
   t77 = (v3701 + v2234)
   t78 = (v3964 ^ v3962)
   t79 = (v3966 * v3962)
   t80 = (v3977 >> 0x3c)
   t81 = (v3986 >> 0x20)
   t82 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t83 = (v3995 ^ v3973)
   t84 = (v4002 * v3962)
   t85 = (v4009 ^ v3068)
   t86 = (v4020 + v4013)
   t87 = (v4226 * v4228)
   t88 = (v4247 * v4228)
   t89 = (v4260 * v4258)
   t90 = (v4254 + v4262)
   t91 = (v3906 + v4277)
   t92 = (v4022 * v3357)
   t93 = (v4362 - v4332)
   t94 = concat(extract<63:8>(v4230), 0x0)
   t95 = (v4372 + v4332)
   t96 = (v4548 - v4555)
   t97 = (v4571 + v4563)
   t98 = (v4791 - v4585)
   t99 = (v4964 - v4585)
  t100 = (v4971 - v4814)
  t101 = (v4989 ^ v4987)
  t102 = (v4991 * v4987)
  t103 = (v5002 >> 0x3c)
  t104 = (v5011 >> 0x20)
  t105 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
  t106 = (v5027 + v4979)
  t107 = (v5020 ^ v4998)
  t108 = (v5037 * v4987)
  t109 = (v5044 ^ v3371)
  t110 = (v5059 + v4585)
  t111 = (v5048 - v4585)
  t112 = (v5069 - v4814)
  t113 = (v5104 - v5061)
  t114 = (v5130 + v5122)
  t115 = (v5061 + v3724)
  t116 = (v5156 + v5148)
  t117 = (v5204 - v5202)
  t118 = (v5206 - v5193)
  t119 = (v5224 + v5222)
  t120 = (v5429 * v5431)
  t121 = (v5439 * v5431)
  t122 = (v5447 * v5445)
  t123 = (v5449 + v5433)
  t124 = (v5441 * v5427)
  t125 = (v5465 * v5431)
  t126 = (v5467 + v5471)
  t127 = (v5467 + v5297)
  t128 = (v5431 * v5445)
  t129 = (v5473 + v5461)
  t130 = (v5453 + v5526)
  t131 = (v5475 + v5461)
  t132 = (v5538 - v5526)
  t133 = (v5461 - v5526)
  t134 = (v5554 + v5483)
  t135 = (v5530 + v5570)
  t136 = (v5562 - v5570)
  t137 = (v5629 * v5636)
  t138 = (v5642 * v5636)
  t139 = (v5650 * v5648)
  t140 = (v5652 + v5638)
  t141 = (v5664 * v5636)
  t142 = zext<?>(v5685)
  t143 = zext<?>(v5688)
  t144 = zext<?>(v5698)
  t145 = zext<?>(v5701)
  t146 = (v5709 >> 0x1e)
  t147 = zext<?>(v5720)
  t148 = zext<?>(v5723)
  t149 = (v5731 >> 0x1e)
  t150 = concat(0x0, (((~(v5749) & ~(v5753)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v5767)
  t152 = zext<?>(v5776)
  t153 = zext<?>(v5785)
  t154 = (v5777 << 0x1e)
  t155 = (v5702 | v5793)
  t156 = (v5809 >> 0x3c)
  t157 = (v5711 >> 0x3c)
  t158 = concat(extract<63:8>(v5818), (extract<7:0>(v5818) + extract<7:0>(v5811)))
  t159 = concat(0x0, (((~(v5835) & ~(v5839)) == 1) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v5768), ((v5911 == 1) ? 0x1 : 0x0))
  t161 = concat(0x0, ((((~(v5749) & ~(v5753)) == 1) ? 0x1 : 0x0) & ((v5911 == 1) ? 0x1 : 0x0)))
  t162 = concat(0x0, (((((~(v5749) & ~(v5753)) == 1) ? 0x1 : 0x0) & ((v5911 == 1) ? 0x1 : 0x0)) | (((~(v5835) & ~(v5839)) == 1) ? 0x1 : 0x0)))
  t163 = concat(0x0, ((((((~(v5749) & ~(v5753)) == 1) ? 0x1 : 0x0) & ((v5911 == 1) ? 0x1 : 0x0)) | (((~(v5835) & ~(v5839)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5818) + extract<7:0>(v5811))))
  t164 = (v5937 & v5800)
  t165 = zext<?>(v5947)
  t166 = (v5948 << 0x3c)
  t167 = (v5939 + v5950)
  t168 = (v5644 * v5965)
  t169 = zext<?>(v5971)
  t170 = (v5974 + v5967)
  t171 = (v5957 + v5976)
  t172 = (v5972 + v5976)
  t173 = (v6000 * v6002)
  t174 = (v5656 + v6010)
  t175 = (v5992 - v6010)
  t176 = (v5967 - v6010)
  t177 = (v6030 + v6004)
  t178 = (v6014 + v6048)
  t179 = (v6038 - v6048)
  t180 = (v6095 * v6102)
  t181 = (v6110 * v6112)
  t182 = (v6114 + v6108)
  t183 = (v6102 * v6112)
  t184 = (v6126 + v6138)
  t185 = (v6156 - v6138)
  t186 = (v6166 - v6138)
  t187 = (v6168 + v6146)
  t188 = (v6148 + v6184)
  t189 = (v6176 - v6184)
  t190 = (v6253 * v6233)
  t191 = (v6585 * v3357)
  t192 = (v6591 + v6587)
  t193 = (v6587 - v6601)
  t194 = (v6613 + v6605)
  t195 = (v6635 + v6627)
  t196 = (v6627 - v6645)
  t197 = (v6657 + v6649)
  t198 = (v6679 + v6671)
  t199 = (v6701 + v6693)
  t200 = (v6601 + v3705)
  t201 = (v6723 + v6645)
  t202 = (v6763 + v6755)
  t203 = (v6765 + v5841)
  t204 = extract<63:56>(v2059)
  t205 = extract<55:48>(v2059)
  t206 = extract<47:40>(v2059)
  t207 = extract<39:32>(v2059)
  t208 = extract<31:24>(v2059)
  t209 = extract<23:16>(v2059)
  t210 = extract<15:8>(v2059)
  t211 = extract<63:56>(v2050)
  t212 = extract<55:48>(v2050)
  t213 = extract<47:40>(v2050)
  t214 = extract<39:32>(v2050)
  t215 = extract<31:24>(v2050)
  t216 = extract<23:16>(v2050)
  t217 = extract<15:8>(v2050)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2048)
  t226 = extract<55:48>(v2048)
  t227 = extract<47:40>(v2048)
  t228 = extract<39:32>(v2048)
  t229 = extract<31:24>(v2048)
  t230 = extract<23:16>(v2048)
  t231 = extract<15:8>(v2048)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2054)
  t247 = extract<55:48>(v2054)
  t248 = extract<47:40>(v2054)
  t249 = extract<39:32>(v2054)
  t250 = extract<31:24>(v2054)
  t251 = extract<23:16>(v2054)
  t252 = extract<15:8>(v2054)
  t253 = extract<63:56>(v2051)
  t254 = extract<55:48>(v2051)
  t255 = extract<47:40>(v2051)
  t256 = extract<39:32>(v2051)
  t257 = extract<31:24>(v2051)
  t258 = extract<23:16>(v2051)
  t259 = extract<15:8>(v2051)
  t260 = extract<63:56>(v2247)
  t261 = extract<55:48>(v2247)
  t262 = extract<47:40>(v2247)
  t263 = extract<39:32>(v2247)
  t264 = extract<31:24>(v2247)
  t265 = extract<23:16>(v2247)
  t266 = extract<15:8>(v2247)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2053)
  t275 = extract<55:48>(v2053)
  t276 = extract<47:40>(v2053)
  t277 = extract<39:32>(v2053)
  t278 = extract<31:24>(v2053)
  t279 = extract<23:16>(v2053)
  t280 = extract<15:8>(v2053)
  t281 = extract<63:56>(v2057)
  t282 = extract<55:48>(v2057)
  t283 = extract<47:40>(v2057)
  t284 = extract<39:32>(v2057)
  t285 = extract<31:24>(v2057)
  t286 = extract<23:16>(v2057)
  t287 = extract<15:8>(v2057)
  t288 = extract<63:56>(v3076)
  t289 = extract<55:48>(v3076)
  t290 = extract<47:40>(v3076)
  t291 = extract<39:32>(v3076)
  t292 = extract<31:24>(v3076)
  t293 = extract<23:16>(v3076)
  t294 = extract<15:8>(v3076)
  t295 = (v3286 - v3293)
  t296 = (extract<31:0>(v3310) & extract<31:0>(v3233))
  t297 = extract<63:56>(v3318)
  t298 = extract<55:48>(v3318)
  t299 = extract<47:40>(v3318)
  t300 = extract<39:32>(v3318)
  t301 = extract<31:24>(v3318)
  t302 = extract<23:16>(v3318)
  t303 = extract<15:8>(v3318)
  t304 = (v3587 - v3594)
  t305 = extract<63:56>(v3684)
  t306 = extract<55:48>(v3684)
  t307 = extract<47:40>(v3684)
  t308 = extract<39:32>(v3684)
  t309 = extract<31:24>(v3684)
  t310 = extract<23:16>(v3684)
  t311 = extract<15:8>(v3684)
  t312 = extract<63:56>(v3705)
  t313 = extract<55:48>(v3705)
  t314 = extract<47:40>(v3705)
  t315 = extract<39:32>(v3705)
  t316 = extract<31:24>(v3705)
  t317 = extract<23:16>(v3705)
  t318 = extract<15:8>(v3705)
  t319 = extract<63:56>(v3737)
  t320 = extract<55:48>(v3737)
  t321 = extract<47:40>(v3737)
  t322 = extract<39:32>(v3737)
  t323 = extract<31:24>(v3737)
  t324 = extract<23:16>(v3737)
  t325 = extract<15:8>(v3737)
  t326 = extract<63:56>(v3776)
  t327 = extract<55:48>(v3776)
  t328 = extract<47:40>(v3776)
  t329 = extract<39:32>(v3776)
  t330 = extract<31:24>(v3776)
  t331 = extract<23:16>(v3776)
  t332 = extract<15:8>(v3776)
  t333 = extract<63:56>(v3789)
  t334 = extract<55:48>(v3789)
  t335 = extract<47:40>(v3789)
  t336 = extract<39:32>(v3789)
  t337 = extract<31:24>(v3789)
  t338 = extract<23:16>(v3789)
  t339 = extract<15:8>(v3789)
  t340 = extract<63:56>(v3802)
  t341 = extract<55:48>(v3802)
  t342 = extract<47:40>(v3802)
  t343 = extract<39:32>(v3802)
  t344 = extract<31:24>(v3802)
  t345 = extract<23:16>(v3802)
  t346 = extract<15:8>(v3802)
  t347 = extract<63:56>(v3815)
  t348 = extract<55:48>(v3815)
  t349 = extract<47:40>(v3815)
  t350 = extract<39:32>(v3815)
  t351 = extract<31:24>(v3815)
  t352 = extract<23:16>(v3815)
  t353 = extract<15:8>(v3815)
  t354 = extract<63:56>(v3828)
  t355 = extract<55:48>(v3828)
  t356 = extract<47:40>(v3828)
  t357 = extract<39:32>(v3828)
  t358 = extract<31:24>(v3828)
  t359 = extract<23:16>(v3828)
  t360 = extract<15:8>(v3828)
  t361 = extract<63:56>(v3357)
  t362 = extract<55:48>(v3357)
  t363 = extract<47:40>(v3357)
  t364 = extract<39:32>(v3357)
  t365 = extract<31:24>(v3356)
  t366 = extract<23:16>(v3356)
  t367 = extract<15:8>(v3356)
  t368 = extract<63:56>(v4230)
  t369 = extract<55:48>(v4230)
  t370 = extract<47:40>(v4230)
  t371 = extract<39:32>(v4230)
  t372 = extract<31:24>(v4230)
  t373 = extract<23:16>(v4230)
  t374 = extract<15:8>(v4230)
  t375 = extract<63:56>(v4262)
  t376 = extract<55:48>(v4262)
  t377 = extract<47:40>(v4262)
  t378 = extract<39:32>(v4262)
  t379 = extract<31:24>(v4262)
  t380 = extract<23:16>(v4262)
  t381 = extract<15:8>(v4262)
  t382 = extract<63:56>(v4277)
  t383 = extract<55:48>(v4277)
  t384 = extract<47:40>(v4277)
  t385 = extract<39:32>(v4277)
  t386 = extract<31:24>(v4277)
  t387 = extract<23:16>(v4277)
  t388 = extract<15:8>(v4277)
  t389 = extract<63:56>(v4296)
  t390 = extract<55:48>(v4296)
  t391 = extract<47:40>(v4296)
  t392 = extract<39:32>(v4296)
  t393 = extract<31:24>(v4296)
  t394 = extract<23:16>(v4296)
  t395 = extract<15:8>(v4296)
  t396 = extract<63:56>(v5172)
  t397 = extract<55:48>(v5172)
  t398 = extract<47:40>(v5172)
  t399 = extract<39:32>(v5172)
  t400 = extract<31:24>(v5172)
  t401 = extract<23:16>(v5172)
  t402 = extract<15:8>(v5172)
  t403 = extract<63:56>(v5666)
  t404 = extract<55:48>(v5666)
  t405 = extract<47:40>(v5666)
  t406 = extract<39:32>(v5666)
  t407 = extract<31:24>(v5666)
  t408 = extract<23:16>(v5666)
  t409 = extract<15:8>(v5666)
  t410 = extract<31:0>(v5683)
  t411 = (v5685 & 0x3fffffff)
  t412 = extract<31:0>((v5471 + v5683))
  t413 = (v5698 & 0x3fffffff)
  t414 = extract<31:0>(v5713)
  t415 = (v5720 & 0x3fffffff)
  t416 = (v5688 - v5701)
  t417 = extract<7:0>(v5761)
  t418 = (extract<31:0>(v5733) + extract<31:0>(v5755))
  t419 = (extract<31:0>(v5713) + v5767)
  t420 = (0x3fffffff & v5776)
  t421 = (v5723 - v5785)
  t422 = extract<63:56>(v5841)
  t423 = extract<55:48>(v5841)
  t424 = extract<47:40>(v5841)
  t425 = extract<39:32>(v5841)
  t426 = extract<31:24>(v5841)
  t427 = extract<23:16>(v5841)
  t428 = extract<15:8>(v5841)
  t429 = extract<63:56>(v5619)
  t430 = extract<55:48>(v5619)
  t431 = extract<47:40>(v5619)
  t432 = extract<39:32>(v5619)
  t433 = extract<31:24>(v5619)
  t434 = extract<23:16>(v5619)
  t435 = extract<15:8>(v5619)
  t436 = (v5767 & 0x3fffffff)
  t437 = ((((((~(v5749) & ~(v5753)) == 1) ? 0x1 : 0x0) & ((v5911 == 1) ? 0x1 : 0x0)) | (((~(v5835) & ~(v5839)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5818) + extract<7:0>(v5811)))
  t438 = zext<?>(v5946)
  t439 = extract<31:0>(v5807)
  t440 = extract<63:56>(v6074)
  t441 = extract<55:48>(v6074)
  t442 = extract<47:40>(v6074)
  t443 = extract<39:32>(v6074)
  t444 = extract<31:24>(v6074)
  t445 = extract<23:16>(v6074)
  t446 = extract<15:8>(v6074)
  t447 = extract<63:56>(v6210)
  t448 = extract<55:48>(v6210)
  t449 = extract<47:40>(v6210)
  t450 = extract<39:32>(v6210)
  t451 = extract<31:24>(v6210)
  t452 = extract<23:16>(v6210)
  t453 = extract<15:8>(v6210)
  t454 = extract<63:56>(v6279)
  t455 = extract<55:48>(v6279)
  t456 = extract<47:40>(v6279)
  t457 = extract<39:32>(v6279)
  t458 = extract<31:24>(v6279)
  t459 = extract<23:16>(v6279)
  t460 = extract<15:8>(v6279)
  t461 = extract<63:56>(v6363)
  t462 = extract<55:48>(v6363)
  t463 = extract<47:40>(v6363)
  t464 = extract<39:32>(v6363)
  t465 = extract<31:24>(v6363)
  t466 = extract<23:16>(v6363)
  t467 = extract<15:8>(v6363)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181648933: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b55822: mov rbp, rsp
    rbp = v2770;

    // 0x180b5582c: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180b55834: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180b5583c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180b55894: seta bl
    rbx = t1;

    // 0x180b558c7: imul rax, rcx
    rax = v2838;

    // 0x180b558f9: mov r9, rcx
    r9 = v3006;

    // 0x180b5590a: mov rdx, rdi
    rdx = v2794;

    // 0x180b5590d: xor rdx, rax
    rdx = t2;

    // 0x180b55910: imul rdx, rax
    rdx = t3;

    // 0x180b55914: mov rcx, rdx
    rcx = v3032;

    // 0x180b55917: shr rcx, 0x3c
    rcx = t4;

    // 0x180b5591b: mov r11, rdx
    r11 = v3032;

    // 0x180b5591e: shr r11, 0x20
    r11 = t5;

    // 0x180b55922: shr r11, cl
    r11 = t6;

    // 0x180b55925: xor r11, rdx
    r11 = t7;

    // 0x180b55928: imul r11, rax
    r11 = t8;

    // 0x180b55936: mov rdx, rdi
    rdx = v2794;

    // 0x180b55939: mov r8, rdi
    r8 = v2794;

    // 0x180b5593c: xor rdx, rax
    rdx = t9;

    // 0x180b5593f: imul rdx, rax
    rdx = t10;

    // 0x180b55943: mov rcx, rdx
    rcx = v3085;

    // 0x180b55946: shr rcx, 0x3c
    rcx = t11;

    // 0x180b5594a: mov rdi, rdx
    rdi = v3085;

    // 0x180b5594d: shr rdi, 0x20
    rdi = t12;

    // 0x180b55951: shr rdi, cl
    rdi = t13;

    // 0x180b55954: xor rdi, rdx
    rdi = t14;

    // 0x180b55957: imul rdi, rax
    rdi = t15;

    // 0x180b5595b: xor rdi, r11
    rdi = t16;

    // 0x180b55968: xor rdx, rdi
    rdx = t17;

    // 0x180b55975: mov rdi, r8
    rdi = v3076;

    // 0x180b5597c: xor rdi, rax
    rdi = t18;

    // 0x180b5597f: imul rdi, rax
    rdi = t19;

    // 0x180b55983: mov rcx, rdi
    rcx = v3163;

    // 0x180b55986: shr rcx, 0x3c
    rcx = t20;

    // 0x180b5598a: mov r10, rdi
    r10 = v3163;

    // 0x180b5598d: shr r10, 0x20
    r10 = t21;

    // 0x180b55991: shr r10, cl
    r10 = t22;

    // 0x180b55994: xor r10, rdi
    r10 = t23;

    // 0x180b55997: imul r10, rax
    r10 = t24;

    // 0x180b5599b: xor r10, r11
    r10 = t25;

    // 0x180b559a8: xor rcx, r10
    rcx = t26;

    // 0x180b559ad: or rcx, rdx
    rcx = t27;

    // 0x180b559b0: sete al
    rax = t28;

    // 0x180b559bd: mov rdi, r8
    rdi = v3076;

    // 0x180b559c0: xor rdi, rdx
    rdi = t29;

    // 0x180b559c3: imul rdi, rdx
    rdi = t30;

    // 0x180b559c7: mov rcx, rdi
    rcx = v3246;

    // 0x180b559ca: shr rcx, 0x3c
    rcx = t31;

    // 0x180b559ce: mov r10, rdi
    r10 = v3246;

    // 0x180b559d1: shr r10, 0x20
    r10 = t32;

    // 0x180b559d5: shr r10, cl
    r10 = t33;

    // 0x180b559d8: xor r10, rdi
    r10 = t34;

    // 0x180b559db: imul r10, rdx
    r10 = t35;

    // 0x180b559df: xor r10, r11
    r10 = t36;

    // 0x180b559f2: sete r8b
    r8 = t37;

    // 0x180b559f6: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180b55a08: mov r14, rcx
    r14 = v3312;

    // 0x180b55a0b: mov rdx, rcx
    rdx = v3312;

    // 0x180b55a0e: xor r14, r10
    r14 = t38;

    // 0x180b55a11: imul r14, r10
    r14 = t39;

    // 0x180b55a15: mov rcx, r14
    rcx = v3327;

    // 0x180b55a18: shr rcx, 0x3c
    rcx = t40;

    // 0x180b55a1c: mov r13, r14
    r13 = v3327;

    // 0x180b55a1f: shr r13, 0x20
    r13 = t41;

    // 0x180b55a23: shr r13, cl
    r13 = t42;

    // 0x180b55a26: and r8d, eax
    r8 = t43;

    // 0x180b55a29: xor r13, r14
    r13 = t44;

    // 0x180b55a2c: imul r13, r10
    r13 = t45;

    // 0x180b55a3a: mov r14, rdx
    r14 = v3318;

    // 0x180b55a3d: xor r14, r10
    r14 = t46;

    // 0x180b55a40: imul r14, r10
    r14 = t47;

    // 0x180b55a44: mov rcx, r14
    rcx = v3386;

    // 0x180b55a47: shr rcx, 0x3c
    rcx = t48;

    // 0x180b55a4b: mov rax, r14
    rax = v3386;

    // 0x180b55a4e: shr rax, 0x20
    rax = t49;

    // 0x180b55a52: shr rax, cl
    rax = t50;

    // 0x180b55a55: xor rax, r14
    rax = t51;

    // 0x180b55a58: imul rax, r10
    rax = t52;

    // 0x180b55a5c: xor rax, r13
    rax = t53;

    // 0x180b55a69: mov r14, rdx
    r14 = v3318;

    // 0x180b55a70: xor r14, r10
    r14 = t54;

    // 0x180b55a73: imul r14, r10
    r14 = t55;

    // 0x180b55a77: mov rcx, r14
    rcx = v3455;

    // 0x180b55a7a: shr rcx, 0x3c
    rcx = t56;

    // 0x180b55a7e: mov r15, r14
    r15 = v3455;

    // 0x180b55a81: shr r15, 0x20
    r15 = t57;

    // 0x180b55a85: shr r15, cl
    r15 = t58;

    // 0x180b55a92: xor rcx, rax
    rcx = t59;

    // 0x180b55a95: xor r15, r14
    r15 = t60;

    // 0x180b55a98: imul r15, r10
    r15 = t61;

    // 0x180b55a9c: xor r15, r13
    r15 = t62;

    // 0x180b55aa9: xor rax, r15
    rax = t63;

    // 0x180b55aac: or rax, rcx
    rax = t64;

    // 0x180b55aaf: sete al
    rax = t65;

    // 0x180b55abc: mov r14, rdx
    r14 = v3318;

    // 0x180b55abf: xor r14, r10
    r14 = t66;

    // 0x180b55ac2: imul r14, r10
    r14 = t67;

    // 0x180b55ac6: mov rcx, r14
    rcx = v3540;

    // 0x180b55ac9: shr rcx, 0x3c
    rcx = t68;

    // 0x180b55acd: mov r15, r14
    r15 = v3540;

    // 0x180b55ad0: shr r15, 0x20
    r15 = t69;

    // 0x180b55ad4: shr r15, cl
    r15 = t70;

    // 0x180b55ad7: xor r15, r14
    r15 = t71;

    // 0x180b55ada: imul r15, r10
    r15 = t72;

    // 0x180b55ade: and al, r9b
    rax = t73;

    // 0x180b55ae1: xor r15, r13
    r15 = t74;

    // 0x180b55af6: sete cl
    rcx = t75;

    // 0x180b55b02: mov rdx, qword ptr [rbp - 8]
    rdx = v2796;

    // 0x180b55b10: or rax, rcx
    rax = v3610;

    // 0x180b55b1a: or rbx, rax
    rbx = v2987;

    // 0x180b55b27: imul rax, rbx
    rax = v3668;

    // 0x180b55b38: imul rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180b55b52: imul rax, r8
    rax = t76;

    // 0x180b55b56: add rax, qword ptr [r12 + 0x50]
    rax = t77;

    // 0x180b55b62: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b55b6d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b55b8b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b55b94: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b55ba0: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b55baf: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b55bbe: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180b55beb: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180b55c15: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x180b55c38: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x180b55c64: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3076;

    // 0x180b55c68: xor rsi, rax
    rsi = t78;

    // 0x180b55c6b: imul rsi, rax
    rsi = t79;

    // 0x180b55c6f: mov rcx, rsi
    rcx = v3973;

    // 0x180b55c72: shr rcx, 0x3c
    rcx = t80;

    // 0x180b55c76: mov r10, rsi
    r10 = v3973;

    // 0x180b55c79: shr r10, 0x20
    r10 = t81;

    // 0x180b55c7d: shr r10, cl
    r10 = t82;

    // 0x180b55c80: xor r10, rsi
    r10 = t83;

    // 0x180b55c83: imul r10, rax
    r10 = t84;

    // 0x180b55c87: xor r10, r11
    r10 = t85;

    // 0x180b55c94: add r11, r10
    r11 = t86;

    // 0x180b55ca1: mov r10, rdi
    r10 = v3910;

    // 0x180b55ca4: xor r10, rsi
    r10 = v4030;

    // 0x180b55cab: mov rcx, r10
    rcx = v4041;

    // 0x180b55cb2: mov rdx, r10
    rdx = v4041;

    // 0x180b55cc6: mov r14, rdi
    r14 = v3910;

    // 0x180b55cc9: xor r14, rbx
    r14 = v4070;

    // 0x180b55cd0: mov rcx, r14
    rcx = v4081;

    // 0x180b55cd7: mov r15, r14
    r15 = v4081;

    // 0x180b55d09: mov rbx, rdi
    rbx = v3910;

    // 0x180b55d0c: xor rbx, rsi
    rbx = v4148;

    // 0x180b55d13: mov rcx, rbx
    rcx = v4159;

    // 0x180b55d1a: mov r14, rbx
    r14 = v4159;

    // 0x180b55d3f: mov rbx, r8
    rbx = v3357;

    // 0x180b55d42: mov rax, qword ptr [rbp - 0x90]
    rax = v3802;

    // 0x180b55d49: imul rbx, rax
    rbx = t87;

    // 0x180b55d61: imul rsi, rax
    rsi = t88;

    // 0x180b55d6f: mov rax, rbx
    rax = v4230;

    // 0x180b55d72: imul rax, r14
    rax = t89;

    // 0x180b55d7d: add rsi, rax
    rsi = t90;

    // 0x180b55d87: add r9, rsi
    r9 = t91;

    // 0x180b55d91: mov rax, qword ptr [rbp - 0x50]
    rax = v3943;

    // 0x180b55d9e: imul r11, r8
    r11 = t92;

    // 0x180b55da2: mov r15, qword ptr [rbp - 8]
    r15 = v2796;

    // 0x180b55dc5: sub rsi, r11
    rsi = t93;

    // 0x180b55dc8: imul rsi, rax
    rsi = v4364;

    // 0x180b55dcf: sete bl
    rbx = t94;

    // 0x180b55ddc: mov r9, rdi
    r9 = v3910;

    // 0x180b55de6: mov rax, rdi
    rax = v3910;

    // 0x180b55de9: xor rax, r10
    rax = v4385;

    // 0x180b55df0: mov rcx, rax
    rcx = v4409;

    // 0x180b55df7: mov r14, rax
    r14 = v4409;

    // 0x180b55e29: mov rdi, rcx
    rdi = v4479;

    // 0x180b55e3a: xor r9, rax
    r9 = v4499;

    // 0x180b55e41: mov rcx, r9
    rcx = v4508;

    // 0x180b55e48: mov r10, r9
    r10 = v4508;

    // 0x180b55e5c: add rsi, r11
    rsi = t95;

    // 0x180b55e5f: sub r10, rsi
    r10 = t96;

    // 0x180b55e6c: add r11, r10
    r11 = t97;

    // 0x180b55e73: add r11, rsi
    r11 = v4555;

    // 0x180b55e80: mov r8, qword ptr [rbp - 0x78]
    r8 = v3867;

    // 0x180b55e84: mov r10, r8
    r10 = v4595;

    // 0x180b55e87: xor r10, r9
    r10 = v4593;

    // 0x180b55e8e: mov rcx, r10
    rcx = v4606;

    // 0x180b55e95: mov rax, r10
    rax = v4606;

    // 0x180b55ea9: mov rbx, r8
    rbx = v4595;

    // 0x180b55eac: xor rbx, rdx
    rbx = v4635;

    // 0x180b55eb3: mov rcx, rbx
    rcx = v4646;

    // 0x180b55eba: mov rsi, rbx
    rsi = v4646;

    // 0x180b55eec: mov rdx, r8
    rdx = v4595;

    // 0x180b55eef: xor rdx, rax
    rdx = v4713;

    // 0x180b55ef6: mov rcx, rdx
    rcx = v4724;

    // 0x180b55efd: mov r10, rdx
    r10 = v4724;

    // 0x180b55f32: sub rax, r11
    rax = t98;

    // 0x180b55f3c: imul rax, rdx
    rax = v4793;

    // 0x180b55f50: mov r10, r8
    r10 = v4595;

    // 0x180b55f53: xor r10, r9
    r10 = v4827;

    // 0x180b55f5a: mov rcx, r10
    rcx = v4838;

    // 0x180b55f61: mov rbx, r10
    rbx = v4838;

    // 0x180b55f9f: xor r8, rdx
    r8 = v4915;

    // 0x180b55fa6: mov rcx, r8
    rcx = v4924;

    // 0x180b55fad: mov r9, r8
    r9 = v4924;

    // 0x180b55fc1: sub r9, r11
    r9 = t99;

    // 0x180b55fc4: sub r9, rax
    r9 = t100;

    // 0x180b55fd1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3318;

    // 0x180b55fd5: xor rdi, rdx
    rdi = t101;

    // 0x180b55fd8: imul rdi, rdx
    rdi = t102;

    // 0x180b55fdc: mov rcx, rdi
    rcx = v4998;

    // 0x180b55fdf: shr rcx, 0x3c
    rcx = t103;

    // 0x180b55fe3: mov rsi, rdi
    rsi = v4998;

    // 0x180b55fe6: shr rsi, 0x20
    rsi = t104;

    // 0x180b55fea: shr rsi, cl
    rsi = t105;

    // 0x180b55ff7: add rcx, r9
    rcx = t106;

    // 0x180b55ffa: xor rsi, rdi
    rsi = t107;

    // 0x180b55ffd: imul rsi, rdx
    rsi = t108;

    // 0x180b56001: xor rsi, r13
    rsi = t109;

    // 0x180b56008: lea rdx, [rax + rcx]
    rdx = v4814;

    // 0x180b5600c: add rdx, r11
    rdx = t110;

    // 0x180b5600f: sub rsi, r11
    rsi = t111;

    // 0x180b56012: sub rsi, rax
    rsi = t112;

    // 0x180b56015: sub rsi, rcx
    rsi = v5077;

    // 0x180b56018: mov r9, qword ptr [rbp - 0x20]
    r9 = v3006;

    // 0x180b5602c: sub rcx, rdx
    rcx = t113;

    // 0x180b56036: mov r11, rax
    r11 = v5114;

    // 0x180b56039: sub rsi, rcx
    rsi = v5085;

    // 0x180b56046: add rax, rsi
    rax = t114;

    // 0x180b56049: add rdx, qword ptr [rbp - 0xa8]
    rdx = t115;

    // 0x180b56050: add rdx, rcx
    rdx = v5140;

    // 0x180b5605d: add rcx, rdx
    rcx = t116;

    // 0x180b56060: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3610;

    // 0x180b56068: add rcx, rax
    rcx = v5158;

    // 0x180b5607c: mov r8, r15
    r8 = v4336;

    // 0x180b5607f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2792;

    // 0x180b56083: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3737;

    // 0x180b5608a: sub rcx, rdi
    rcx = t117;

    // 0x180b5608d: sub rcx, rax
    rcx = t118;

    // 0x180b56090: mov rdx, rcx
    rdx = v5214;

    // 0x180b5609d: add rcx, rdx
    rcx = t119;

    // 0x180b560a0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2863;

    // 0x180b560a4: or rdx, r11
    rdx = v5120;

    // 0x180b560a7: mov r15, r11
    r15 = v5120;

    // 0x180b560b1: or rdx, r14
    rdx = v4908;

    // 0x180b560b8: or rdx, qword ptr [rbp - 0xc8]
    rdx = v3643;

    // 0x180b560c3: mov r10, rdx
    r10 = v5281;

    // 0x180b560d6: mov rdx, r9
    rdx = v5093;

    // 0x180b560de: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3750;

    // 0x180b560e2: mov rax, rdi
    rax = v5321;

    // 0x180b560e9: mov r8, rdx
    r8 = v5314;

    // 0x180b5610b: mov r9, qword ptr [rbp - 0x38]
    r9 = v3763;

    // 0x180b56117: add r13, rdx
    r13 = v5351;

    // 0x180b5611a: add r13, rsi
    r13 = v5344;

    // 0x180b5611d: add r10, rcx
    r10 = v5297;

    // 0x180b56124: add rax, rdi
    rax = v5321;

    // 0x180b5613c: mov r10, qword ptr [rbp - 0x40]
    r10 = v3776;

    // 0x180b56140: imul rdi, r10
    rdi = t120;

    // 0x180b56144: mov r9, qword ptr [rbp - 0x70]
    r9 = v3357;

    // 0x180b56148: mov r8, r9
    r8 = v5437;

    // 0x180b5614b: imul r8, r10
    r8 = t121;

    // 0x180b56159: mov rax, r8
    rax = v5441;

    // 0x180b5615c: imul rax, rsi
    rax = t122;

    // 0x180b56160: add rax, rdi
    rax = t123;

    // 0x180b56163: imul r8, rdx
    r8 = t124;

    // 0x180b5616b: imul rdx, r10
    rdx = t125;

    // 0x180b5616f: mov r11, qword ptr [rbp - 0x88]
    r11 = v3828;

    // 0x180b56176: lea rdi, [rdx + r11]
    rdi = t126;

    // 0x180b5617a: add rdx, rcx
    rdx = t127;

    // 0x180b5617d: imul r10, rsi
    r10 = t128;

    // 0x180b56185: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4479;

    // 0x180b56189: or rcx, qword ptr [rbp - 0xa0]
    rcx = v4349;

    // 0x180b56194: add rdi, r8
    rdi = t129;

    // 0x180b56197: imul rdi, rcx
    rdi = v5518;

    // 0x180b5619b: add rax, rdi
    rax = t130;

    // 0x180b5619e: add rdx, r8
    rdx = t131;

    // 0x180b561a1: sub rdx, rdi
    rdx = t132;

    // 0x180b561a4: sub r8, rdi
    r8 = t133;

    // 0x180b561a7: add r8, r10
    r8 = t134;

    // 0x180b561aa: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5546;

    // 0x180b561af: add rax, rdx
    rax = t135;

    // 0x180b561b2: sub r8, rdx
    r8 = t136;

    // 0x180b561b5: or rbx, r15
    rbx = v5243;

    // 0x180b561b8: or rbx, r14
    rbx = v4908;

    // 0x180b561c3: add r8, rax
    r8 = v5574;

    // 0x180b561d3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3789;

    // 0x180b561da: imul rax, rdx
    rax = t137;

    // 0x180b561de: mov r10, r9
    r10 = v5437;

    // 0x180b561e1: imul r10, rdx
    r10 = t138;

    // 0x180b561ef: mov r12, r10
    r12 = v5644;

    // 0x180b561f2: imul r12, rcx
    r12 = t139;

    // 0x180b561f6: add r12, rax
    r12 = t140;

    // 0x180b561fd: imul rax, rdx
    rax = t141;

    // 0x180b5620a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3815;

    // 0x180b56211: mov esi, ecx
    rsi = t142;

    // 0x180b56213: and esi, ebx
    rsi = t143;

    // 0x180b56215: mov rdx, r11
    rdx = v5471;

    // 0x180b56218: lea r9d, [r11 + rcx]
    r9 = t144;

    // 0x180b5621c: and r9d, ebx
    r9 = t145;

    // 0x180b5621f: mov rax, rcx
    rax = v5683;

    // 0x180b56222: mov r11, rcx
    r11 = v5683;

    // 0x180b56225: shr rax, 0x1e
    rax = t146;

    // 0x180b56229: mov r14d, eax
    r14 = t147;

    // 0x180b5622c: and r14d, ebx
    r14 = t148;

    // 0x180b5622f: mov rcx, rdx
    rcx = v5696;

    // 0x180b56232: shr rcx, 0x1e
    rcx = t149;

    // 0x180b5623b: seta dl
    rdx = t150;

    // 0x180b56245: mov r15, qword ptr [rbp - 0x50]
    r15 = v4317;

    // 0x180b56249: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3076;

    // 0x180b56251: add ecx, edx
    rcx = t151;

    // 0x180b56253: add eax, ecx
    rax = t152;

    // 0x180b56255: and ebx, eax
    rbx = t153;

    // 0x180b56257: shl rax, 0x1e
    rax = t154;

    // 0x180b5625b: or r9, rax
    r9 = t155;

    // 0x180b5625e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3828;

    // 0x180b56265: mov rax, rsi
    rax = v5807;

    // 0x180b56268: shr rax, 0x3c
    rax = t156;

    // 0x180b5626c: shr r11, 0x3c
    r11 = t157;

    // 0x180b56270: add r11b, al
    r11 = t158;

    // 0x180b56276: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5172;

    // 0x180b5627a: mov r15, qword ptr [rbp - 0x38]
    r15 = v2673;

    // 0x180b56281: mov rax, qword ptr [rbp - 0x58]
    rax = v5381;

    // 0x180b5628d: mov rax, qword ptr [rbp - 0x18]
    rax = v5400;

    // 0x180b56299: seta al
    rax = t159;

    // 0x180b562a2: sete cl
    rcx = t160;

    // 0x180b562a5: and dl, cl
    rdx = t161;

    // 0x180b562a7: or dl, al
    rdx = t162;

    // 0x180b562a9: add dl, r11b
    rdx = t163;

    // 0x180b562b6: and rcx, r9
    rcx = t164;

    // 0x180b562b9: movzx eax, dl
    rax = t165;

    // 0x180b562bc: shl rax, 0x3c
    rax = t166;

    // 0x180b562c0: add rcx, rax
    rcx = t167;

    // 0x180b562cd: imul r10, rax
    r10 = t168;

    // 0x180b562d1: mov eax, esi
    rax = t169;

    // 0x180b562d3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5666;

    // 0x180b562d7: add rdx, r10
    rdx = t170;

    // 0x180b562da: add rcx, rdx
    rcx = t171;

    // 0x180b562dd: add rax, rdx
    rax = t172;

    // 0x180b562e0: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3789;

    // 0x180b562f1: imul rdx, rsi
    rdx = t173;

    // 0x180b562f5: mov r11, qword ptr [rbp - 8]
    r11 = v5500;

    // 0x180b562f9: imul rcx, r11
    rcx = v5984;

    // 0x180b562fd: add r12, rcx
    r12 = t174;

    // 0x180b56300: sub rax, rcx
    rax = t175;

    // 0x180b56303: sub r10, rcx
    r10 = t176;

    // 0x180b56306: add r10, rdx
    r10 = t177;

    // 0x180b56309: mov r8, qword ptr [rbp - 0x68]
    r8 = v4801;

    // 0x180b5630d: imul rax, r8
    rax = v6022;

    // 0x180b56311: add r12, rax
    r12 = t178;

    // 0x180b56314: sub r10, rax
    r10 = t179;

    // 0x180b56317: mov r9, qword ptr [rbp - 0x40]
    r9 = v5597;

    // 0x180b5631f: add r10, r12
    r10 = v6052;

    // 0x180b56333: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3802;

    // 0x180b5633a: imul rax, rdx
    rax = t180;

    // 0x180b5633e: mov rcx, rax
    rcx = v6104;

    // 0x180b56341: mov rax, qword ptr [rbp - 0xd8]
    rax = v4230;

    // 0x180b56352: imul rax, rsi
    rax = t181;

    // 0x180b56356: add rax, rcx
    rax = t182;

    // 0x180b56359: mov rcx, rax
    rcx = v6118;

    // 0x180b5635c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4277;

    // 0x180b56363: add rdi, qword ptr [rbp - 0xd0]
    rdi = v6128;

    // 0x180b5636a: imul rdi, r11
    rdi = v6130;

    // 0x180b5636e: imul rdx, rsi
    rdx = t183;

    // 0x180b56372: mov rsi, rdx
    rsi = v6142;

    // 0x180b56375: add rcx, rdi
    rcx = t184;

    // 0x180b56378: mov rax, qword ptr [rbp - 0xe8]
    rax = v4296;

    // 0x180b5637f: sub rax, rdi
    rax = t185;

    // 0x180b56382: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4262;

    // 0x180b56389: sub rdx, rdi
    rdx = t186;

    // 0x180b5638c: add rdx, rsi
    rdx = t187;

    // 0x180b5638f: imul rax, r8
    rax = v6158;

    // 0x180b56393: mov r10, r8
    r10 = v6046;

    // 0x180b56396: add rcx, rax
    rcx = t188;

    // 0x180b56399: sub rdx, rax
    rdx = t189;

    // 0x180b563a0: add rdx, rcx
    rdx = v6190;

    // 0x180b563aa: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5120;

    // 0x180b563b1: mov rax, r9
    rax = v6229;

    // 0x180b563b4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3076;

    // 0x180b563ca: add rcx, rsi
    rcx = v6233;

    // 0x180b563d7: imul rdx, rsi
    rdx = t190;

    // 0x180b563e9: add rsi, rdx
    rsi = v6255;

    // 0x180b563ec: mov r14, qword ptr [rbp - 0x80]
    r14 = v3610;

    // 0x180b563f4: add rsi, rcx
    rsi = v6245;

    // 0x180b563fe: mov r8, qword ptr [rbp - 0x100]
    r8 = v3841;

    // 0x180b56405: mov rax, r8
    rax = v6298;

    // 0x180b56408: mov r12, qword ptr [rbp - 0x20]
    r12 = v5314;

    // 0x180b5642b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3854;

    // 0x180b5643a: add rsi, rdx
    rsi = v6317;

    // 0x180b5643d: add rsi, rcx
    rsi = v6310;

    // 0x180b56440: add rax, r8
    rax = v6298;

    // 0x180b56446: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3684;

    // 0x180b56462: mov rax, r9
    rax = v6229;

    // 0x180b56465: mov r11, r9
    r11 = v6229;

    // 0x180b56468: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3867;

    // 0x180b5647e: add rdx, rcx
    rdx = v6402;

    // 0x180b5649d: add rcx, rsi
    rcx = v6424;

    // 0x180b564a4: add rcx, rdx
    rcx = v6414;

    // 0x180b564a7: mov r9, qword ptr [rbp - 0x118]
    r9 = v3880;

    // 0x180b564ae: mov rax, r9
    rax = v6454;

    // 0x180b564d0: mov r8, qword ptr [rbp - 0x120]
    r8 = v3893;

    // 0x180b564df: add rdi, rdx
    rdi = v6471;

    // 0x180b564e2: add rdi, rsi
    rdi = v6464;

    // 0x180b564e5: add rax, r9
    rax = v6454;

    // 0x180b5651f: add rax, rcx
    rax = v6552;

    // 0x180b56533: imul rcx, qword ptr [rbp - 0x70]
    rcx = t191;

    // 0x180b56542: add rax, rcx
    rax = t192;

    // 0x180b56545: imul rax, qword ptr [rbp - 0xa0]
    rax = v6593;

    // 0x180b5654d: sub rcx, rax
    rcx = t193;

    // 0x180b5655a: add rdx, rcx
    rdx = t194;

    // 0x180b56562: sub rcx, rdx
    rcx = v6605;

    // 0x180b5656f: add rsi, rcx
    rsi = t195;

    // 0x180b56572: imul rsi, r10
    rsi = v6637;

    // 0x180b56576: sub rcx, rsi
    rcx = t196;

    // 0x180b56583: add rdi, rcx
    rdi = t197;

    // 0x180b5658b: sub rcx, rdi
    rcx = v6649;

    // 0x180b56598: add r8, rcx
    r8 = t198;

    // 0x180b5659f: sub rcx, r8
    rcx = v6671;

    // 0x180b565ac: add r9, rcx
    r9 = t199;

    // 0x180b565b3: add rax, qword ptr [rbp - 0x128]
    rax = t200;

    // 0x180b565ba: add rax, rdx
    rax = v6715;

    // 0x180b565bd: add rax, rsi
    rax = t201;

    // 0x180b565c0: add rax, rdi
    rax = v6731;

    // 0x180b565c3: add rax, r8
    rax = v6739;

    // 0x180b565c6: add rax, r9
    rax = v6747;

    // 0x180b565d3: add rcx, rax
    rcx = t202;

    // 0x180b565d6: add rcx, rbx
    rcx = t203;

    // 0x180b565d9: mov r12, r15
    r12 = v5843;

    // 0x180b565e3: pop rbp
    rbp = v2057;

    // 0x1803df79b: mov rsp, r12
    rsp = v6781;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5856;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5619;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6074;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6210;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rsi = v6279;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6363;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6446;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803df7ab: call qword ptr [rip - 0xd5509]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t204;
    *(uint8_t*)0x7fff001fee4e = t205;
    *(uint8_t*)0x7fff001fee4d = t206;
    *(uint8_t*)0x7fff001fee4c = t207;
    *(uint8_t*)0x7fff001fee4b = t208;
    *(uint8_t*)0x7fff001fee4a = t209;
    *(uint8_t*)0x7fff001fee49 = t210;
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
    *(uint8_t*)0x7fff001fee7f = t211;
    *(uint8_t*)0x7fff001fee7e = t212;
    *(uint8_t*)0x7fff001fee7d = t213;
    *(uint8_t*)0x7fff001fee7c = t214;
    *(uint8_t*)0x7fff001fee7b = t215;
    *(uint8_t*)0x7fff001fee7a = t216;
    *(uint8_t*)0x7fff001fee79 = t217;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001feebf = t225;
    *(uint8_t*)0x7fff001feebe = t226;
    *(uint8_t*)0x7fff001feebd = t227;
    *(uint8_t*)0x7fff001feebc = t228;
    *(uint8_t*)0x7fff001feebb = t229;
    *(uint8_t*)0x7fff001feeba = t230;
    *(uint8_t*)0x7fff001feeb9 = t231;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t232;
    *(uint8_t*)0x7fff001feec6 = t233;
    *(uint8_t*)0x7fff001feec5 = t234;
    *(uint8_t*)0x7fff001feec4 = t235;
    *(uint8_t*)0x7fff001feec3 = t236;
    *(uint8_t*)0x7fff001feec2 = t237;
    *(uint8_t*)0x7fff001feec1 = t238;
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
    *(uint8_t*)0x7fff001feee7 = t239;
    *(uint8_t*)0x7fff001feee6 = t240;
    *(uint8_t*)0x7fff001feee5 = t241;
    *(uint8_t*)0x7fff001feee4 = t242;
    *(uint8_t*)0x7fff001feee3 = t243;
    *(uint8_t*)0x7fff001feee2 = t244;
    *(uint8_t*)0x7fff001feee1 = t245;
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
    *(uint8_t*)0x7fff001feeff = t246;
    *(uint8_t*)0x7fff001feefe = t247;
    *(uint8_t*)0x7fff001feefd = t248;
    *(uint8_t*)0x7fff001feefc = t249;
    *(uint8_t*)0x7fff001feefb = t250;
    *(uint8_t*)0x7fff001feefa = t251;
    *(uint8_t*)0x7fff001feef9 = t252;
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
    *(uint8_t*)0x7fff001fef0f = t253;
    *(uint8_t*)0x7fff001fef0e = t254;
    *(uint8_t*)0x7fff001fef0d = t255;
    *(uint8_t*)0x7fff001fef0c = t256;
    *(uint8_t*)0x7fff001fef0b = t257;
    *(uint8_t*)0x7fff001fef0a = t258;
    *(uint8_t*)0x7fff001fef09 = t259;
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
    *(uint8_t*)0x7fff001fef37 = t260;
    *(uint8_t*)0x7fff001fef36 = t261;
    *(uint8_t*)0x7fff001fef35 = t262;
    *(uint8_t*)0x7fff001fef34 = t263;
    *(uint8_t*)0x7fff001fef33 = t264;
    *(uint8_t*)0x7fff001fef32 = t265;
    *(uint8_t*)0x7fff001fef31 = t266;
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
    *(uint8_t*)0x7fff001fef67 = t267;
    *(uint8_t*)0x7fff001fef66 = t268;
    *(uint8_t*)0x7fff001fef65 = t269;
    *(uint8_t*)0x7fff001fef64 = t270;
    *(uint8_t*)0x7fff001fef63 = t271;
    *(uint8_t*)0x7fff001fef62 = t272;
    *(uint8_t*)0x7fff001fef61 = t273;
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
    *(uint8_t*)0x7fff001fef7f = t274;
    *(uint8_t*)0x7fff001fef7e = t275;
    *(uint8_t*)0x7fff001fef7d = t276;
    *(uint8_t*)0x7fff001fef7c = t277;
    *(uint8_t*)0x7fff001fef7b = t278;
    *(uint8_t*)0x7fff001fef7a = t279;
    *(uint8_t*)0x7fff001fef79 = t280;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t281;
    *(uint8_t*)0x7fff001fefbe = t282;
    *(uint8_t*)0x7fff001fefbd = t283;
    *(uint8_t*)0x7fff001fefbc = t284;
    *(uint8_t*)0x7fff001fefbb = t285;
    *(uint8_t*)0x7fff001fefba = t286;
    *(uint8_t*)0x7fff001fefb9 = t287;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803ec0cc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181648944: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181648955: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b55821: push rbp
    *(uint8_t*)0x7fff001fee37 = t281;
    *(uint8_t*)0x7fff001fee36 = t282;
    *(uint8_t*)0x7fff001fee35 = t283;
    *(uint8_t*)0x7fff001fee34 = t284;
    *(uint8_t*)0x7fff001fee33 = t285;
    *(uint8_t*)0x7fff001fee32 = t286;
    *(uint8_t*)0x7fff001fee31 = t287;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b5585b: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x180b5587c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1fb0124051acd7c9;

    // 0x180b55883: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2863;

    // 0x180b55891: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1fb0124051acd7ca;

    // 0x180b558a7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x40c3e4cad1101b60;

    // 0x180b558ae: mov dword ptr [rbp - 0x10], r8d
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x180b558bc: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x40c3e4cad1101b5f;

    // 0x180b558dd: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2796;

    // 0x180b558e1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xecb9d1f16cc5b18f;

    // 0x180b558f3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xecb9d1f16cc5b190;

    // 0x180b558fc: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3006;

    // 0x180b55978: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t288;
    *(uint8_t*)0x7fff001fedd6 = t289;
    *(uint8_t*)0x7fff001fedd5 = t290;
    *(uint8_t*)0x7fff001fedd4 = t291;
    *(uint8_t*)0x7fff001fedd3 = t292;
    *(uint8_t*)0x7fff001fedd2 = t293;
    *(uint8_t*)0x7fff001fedd1 = t294;
    *(uint64_t*)0x7fff001fedd0 = v3076;

    // 0x180b559ef: cmp r10, rcx
    *(bytes<0>*)<sym> = t295;

    // 0x180b55a26: and r8d, eax
    *(bytes<0>*)<sym> = t296;

    // 0x180b55a6c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t297;
    *(uint8_t*)0x7fff001fee0e = t298;
    *(uint8_t*)0x7fff001fee0d = t299;
    *(uint8_t*)0x7fff001fee0c = t300;
    *(uint8_t*)0x7fff001fee0b = t301;
    *(uint8_t*)0x7fff001fee0a = t302;
    *(uint8_t*)0x7fff001fee09 = t303;
    *(uint64_t*)0x7fff001fee08 = v3318;

    // 0x180b55aee: cmp r15, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x180b55afe: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3610;

    // 0x180b55b13: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3643;

    // 0x180b55b41: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t305;
    *(uint8_t*)0x7fff001fed26 = t306;
    *(uint8_t*)0x7fff001fed25 = t307;
    *(uint8_t*)0x7fff001fed24 = t308;
    *(uint8_t*)0x7fff001fed23 = t309;
    *(uint8_t*)0x7fff001fed22 = t310;
    *(uint8_t*)0x7fff001fed21 = t311;
    *(uint64_t*)0x7fff001fed20 = v3684;

    // 0x180b55b5b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t312;
    *(uint8_t*)0x7fff001fed0e = t313;
    *(uint8_t*)0x7fff001fed0d = t314;
    *(uint8_t*)0x7fff001fed0c = t315;
    *(uint8_t*)0x7fff001fed0b = t316;
    *(uint8_t*)0x7fff001fed0a = t317;
    *(uint8_t*)0x7fff001fed09 = t318;
    *(uint64_t*)0x7fff001fed08 = v3705;

    // 0x180b55b66: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x44;
    *(uint8_t*)0x7fff001fed8e = 0x1f;
    *(uint8_t*)0x7fff001fed8d = 0xd4;
    *(uint8_t*)0x7fff001fed8c = 0x5b;
    *(uint8_t*)0x7fff001fed8b = 0xb3;
    *(uint8_t*)0x7fff001fed8a = 0xb3;
    *(uint8_t*)0x7fff001fed89 = 0xce;
    *(uint64_t*)0x7fff001fed88 = v3724;

    // 0x180b55b72: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t319;
    *(uint8_t*)0x7fff001fed76 = t320;
    *(uint8_t*)0x7fff001fed75 = t321;
    *(uint8_t*)0x7fff001fed74 = t322;
    *(uint8_t*)0x7fff001fed73 = t323;
    *(uint8_t*)0x7fff001fed72 = t324;
    *(uint8_t*)0x7fff001fed71 = t325;
    *(uint64_t*)0x7fff001fed70 = v3737;

    // 0x180b55b7e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3750;

    // 0x180b55b87: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3763;

    // 0x180b55b90: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t326;
    *(uint8_t*)0x7fff001fedf6 = t327;
    *(uint8_t*)0x7fff001fedf5 = t328;
    *(uint8_t*)0x7fff001fedf4 = t329;
    *(uint8_t*)0x7fff001fedf3 = t330;
    *(uint8_t*)0x7fff001fedf2 = t331;
    *(uint8_t*)0x7fff001fedf1 = t332;
    *(uint64_t*)0x7fff001fedf0 = v3776;

    // 0x180b55b99: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t333;
    *(uint8_t*)0x7fff001fed9e = t334;
    *(uint8_t*)0x7fff001fed9d = t335;
    *(uint8_t*)0x7fff001fed9c = t336;
    *(uint8_t*)0x7fff001fed9b = t337;
    *(uint8_t*)0x7fff001fed9a = t338;
    *(uint8_t*)0x7fff001fed99 = t339;
    *(uint64_t*)0x7fff001fed98 = v3789;

    // 0x180b55ba8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t340;
    *(uint8_t*)0x7fff001feda6 = t341;
    *(uint8_t*)0x7fff001feda5 = t342;
    *(uint8_t*)0x7fff001feda4 = t343;
    *(uint8_t*)0x7fff001feda3 = t344;
    *(uint8_t*)0x7fff001feda2 = t345;
    *(uint8_t*)0x7fff001feda1 = t346;
    *(uint64_t*)0x7fff001feda0 = v3802;

    // 0x180b55bb7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t347;
    *(uint8_t*)0x7fff001fed3e = t348;
    *(uint8_t*)0x7fff001fed3d = t349;
    *(uint8_t*)0x7fff001fed3c = t350;
    *(uint8_t*)0x7fff001fed3b = t351;
    *(uint8_t*)0x7fff001fed3a = t352;
    *(uint8_t*)0x7fff001fed39 = t353;
    *(uint64_t*)0x7fff001fed38 = v3815;

    // 0x180b55bc6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t354;
    *(uint8_t*)0x7fff001fedae = t355;
    *(uint8_t*)0x7fff001fedad = t356;
    *(uint8_t*)0x7fff001fedac = t357;
    *(uint8_t*)0x7fff001fedab = t358;
    *(uint8_t*)0x7fff001fedaa = t359;
    *(uint8_t*)0x7fff001feda9 = t360;
    *(uint64_t*)0x7fff001feda8 = v3828;

    // 0x180b55bd5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3841;

    // 0x180b55be4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3854;

    // 0x180b55bf3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3867;

    // 0x180b55bff: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3880;

    // 0x180b55c0e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3893;

    // 0x180b55c56: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3943;

    // 0x180b55d3b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t361;
    *(uint8_t*)0x7fff001fedc6 = t362;
    *(uint8_t*)0x7fff001fedc5 = t363;
    *(uint8_t*)0x7fff001fedc4 = t364;
    *(uint8_t*)0x7fff001fedc3 = t365;
    *(uint8_t*)0x7fff001fedc2 = t366;
    *(uint8_t*)0x7fff001fedc1 = t367;
    *(uint64_t*)0x7fff001fedc0 = v3357;

    // 0x180b55d4d: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t368;
    *(uint8_t*)0x7fff001fed5e = t369;
    *(uint8_t*)0x7fff001fed5d = t370;
    *(uint8_t*)0x7fff001fed5c = t371;
    *(uint8_t*)0x7fff001fed5b = t372;
    *(uint8_t*)0x7fff001fed5a = t373;
    *(uint8_t*)0x7fff001fed59 = t374;
    *(uint64_t*)0x7fff001fed58 = v4230;

    // 0x180b55d76: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t375;
    *(uint8_t*)0x7fff001fed46 = t376;
    *(uint8_t*)0x7fff001fed45 = t377;
    *(uint8_t*)0x7fff001fed44 = t378;
    *(uint8_t*)0x7fff001fed43 = t379;
    *(uint8_t*)0x7fff001fed42 = t380;
    *(uint8_t*)0x7fff001fed41 = t381;
    *(uint64_t*)0x7fff001fed40 = v4262;

    // 0x180b55d80: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t382;
    *(uint8_t*)0x7fff001fed56 = t383;
    *(uint8_t*)0x7fff001fed55 = t384;
    *(uint8_t*)0x7fff001fed54 = t385;
    *(uint8_t*)0x7fff001fed53 = t386;
    *(uint8_t*)0x7fff001fed52 = t387;
    *(uint8_t*)0x7fff001fed51 = t388;
    *(uint64_t*)0x7fff001fed50 = v4277;

    // 0x180b55d8a: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t389;
    *(uint8_t*)0x7fff001fed4e = t390;
    *(uint8_t*)0x7fff001fed4d = t391;
    *(uint8_t*)0x7fff001fed4c = t392;
    *(uint8_t*)0x7fff001fed4b = t393;
    *(uint8_t*)0x7fff001fed4a = t394;
    *(uint8_t*)0x7fff001fed49 = t395;
    *(uint64_t*)0x7fff001fed48 = v4296;

    // 0x180b55d9a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4317;

    // 0x180b55db4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4349;

    // 0x180b55ddf: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3910;

    // 0x180b55e18: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6acf21256b34cdab;

    // 0x180b55e2c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4479;

    // 0x180b55f38: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4801;

    // 0x180b55f82: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x70030eb6de3f3564;

    // 0x180b5606b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t396;
    *(uint8_t*)0x7fff001fee0e = t397;
    *(uint8_t*)0x7fff001fee0d = t398;
    *(uint8_t*)0x7fff001fee0c = t399;
    *(uint8_t*)0x7fff001fee0b = t400;
    *(uint8_t*)0x7fff001fee0a = t401;
    *(uint8_t*)0x7fff001fee09 = t402;
    *(uint64_t*)0x7fff001fee08 = v5172;

    // 0x180b560aa: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5120;

    // 0x180b560b4: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4908;

    // 0x180b560ec: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5314;

    // 0x180b56120: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v5381;

    // 0x180b56127: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5400;

    // 0x180b56181: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x180b56190: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5500;

    // 0x180b561bb: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5597;

    // 0x180b56201: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t403;
    *(uint8_t*)0x7fff001fee06 = t404;
    *(uint8_t*)0x7fff001fee05 = t405;
    *(uint8_t*)0x7fff001fee04 = t406;
    *(uint8_t*)0x7fff001fee03 = t407;
    *(uint8_t*)0x7fff001fee02 = t408;
    *(uint8_t*)0x7fff001fee01 = t409;
    *(uint64_t*)0x7fff001fee00 = v5666;

    // 0x180b56211: mov esi, ecx
    *(bytes<0>*)<sym> = t410;

    // 0x180b56213: and esi, ebx
    *(bytes<0>*)<sym> = t411;

    // 0x180b56218: lea r9d, [r11 + rcx]
    *(bytes<0>*)<sym> = t412;

    // 0x180b5621c: and r9d, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x180b56229: mov r14d, eax
    *(bytes<0>*)<sym> = t414;

    // 0x180b5622c: and r14d, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x180b56238: cmp esi, r9d
    *(bytes<0>*)<sym> = t416;

    // 0x180b5624d: mov byte ptr [r15 + rsi], dil
    *(uint8_t*)0x7fff001fed80 = t417;
    *(uint8_t*)0x7fff001fed80 = t417;

    // 0x180b56251: add ecx, edx
    *(bytes<0>*)<sym> = t418;

    // 0x180b56253: add eax, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x180b56255: and ebx, eax
    *(bytes<0>*)<sym> = t420;

    // 0x180b56273: cmp r14d, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x180b5627e: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v5841;

    // 0x180b56285: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v5856;

    // 0x180b56289: mov qword ptr [r15 + 0x20], r13
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v5419;

    // 0x180b56291: mov qword ptr [r15 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v5880;

    // 0x180b56295: mov qword ptr [r15 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t429;
    *(uint8_t*)0x7fff001fee7e = t430;
    *(uint8_t*)0x7fff001fee7d = t431;
    *(uint8_t*)0x7fff001fee7c = t432;
    *(uint8_t*)0x7fff001fee7b = t433;
    *(uint8_t*)0x7fff001fee7a = t434;
    *(uint8_t*)0x7fff001fee79 = t435;
    *(uint64_t*)0x7fff001fee78 = v5619;

    // 0x180b5629c: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t436;

    // 0x180b562b9: movzx eax, dl
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x180b562d1: mov eax, esi
    *(bytes<0>*)<sym> = t439;

    // 0x180b56322: mov qword ptr [r15 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t440;
    *(uint8_t*)0x7fff001feebe = t441;
    *(uint8_t*)0x7fff001feebd = t442;
    *(uint8_t*)0x7fff001feebc = t443;
    *(uint8_t*)0x7fff001feebb = t444;
    *(uint8_t*)0x7fff001feeba = t445;
    *(uint8_t*)0x7fff001feeb9 = t446;
    *(uint64_t*)0x7fff001feeb8 = v6074;

    // 0x180b563a3: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t447;
    *(uint8_t*)0x7fff001feec6 = t448;
    *(uint8_t*)0x7fff001feec5 = t449;
    *(uint8_t*)0x7fff001feec4 = t450;
    *(uint8_t*)0x7fff001feec3 = t451;
    *(uint8_t*)0x7fff001feec2 = t452;
    *(uint8_t*)0x7fff001feec1 = t453;
    *(uint64_t*)0x7fff001feec0 = v6210;

    // 0x180b563f7: mov qword ptr [r15 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
    *(uint64_t*)0x7fff001fef60 = v6279;

    // 0x180b5644d: mov qword ptr [r15 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t461;
    *(uint8_t*)0x7fff001fef7e = t462;
    *(uint8_t*)0x7fff001fef7d = t463;
    *(uint8_t*)0x7fff001fef7c = t464;
    *(uint8_t*)0x7fff001fef7b = t465;
    *(uint8_t*)0x7fff001fef7a = t466;
    *(uint8_t*)0x7fff001fef79 = t467;
    *(uint64_t*)0x7fff001fef78 = v6363;

    // 0x180b56454: mov qword ptr [r15 + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v6355;

    // 0x180b5645b: mov qword ptr [r15 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v6347;

    // 0x180b564eb: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6446;

    // 0x180b564f2: mov qword ptr [r15 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6509;

    // 0x180b564f9: mov qword ptr [r15 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6501;

    // 0x180b56522: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x9d;
    *(uint8_t*)0x7fff001fefde = 0xd5;
    *(uint8_t*)0x7fff001fefdd = 0xb8;
    *(uint8_t*)0x7fff001fefdc = 0x62;
    *(uint8_t*)0x7fff001fefdb = 0x25;
    *(uint8_t*)0x7fff001fefda = 0xa;
    *(uint8_t*)0x7fff001fefd9 = 0x81;
    *(uint64_t*)0x7fff001fefd8 = v6566;

    // 0x1803df79e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x1803df7a3;

    // 0x1803df7ab: call qword ptr [rip - 0xd5509]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x1803df7b1;

    // 0x184a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
