# Devirtualized pseudocode — chain driver_140443cbe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140443cbe` |
| seed | `0x7e8a37b30664a431` |
| insns_emulated | `3519` |
| expected_insns | `812` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd616189bfbd74466` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 809 |
| raw mem_writes | 6375 |
| stmts after lifting | 2070 |
| constant-only writes before fold | 932 |
| constant-only writes after fold  | 932 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 477 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x17fcd831280afe94
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd616189bfbd74468
```

## CSE common sub-expressions

```
    t1 = (v3004 ^ v3002)
    t2 = (v3006 * v3002)
    t3 = (v3017 >> 0x3c)
    t4 = (v3026 >> 0x20)
    t5 = (v3028 >> (zext<64>(extract<7:0>(v3019)) & 0x3f))
    t6 = (v3044 ^ v3042)
    t7 = (v3046 * v3042)
    t8 = (v3057 >> 0x3c)
    t9 = (v3066 >> 0x20)
   t10 = (v3068 >> (zext<64>(extract<7:0>(v3059)) & 0x3f))
   t11 = (v3035 ^ v3013)
   t12 = (v3082 * v3002)
   t13 = (v3075 ^ v3053)
   t14 = (v3093 * v3042)
   t15 = (v3089 ^ v3100)
   t16 = (v3111 ^ v3104)
   t17 = (v3144 ^ v3131)
   t18 = (v3146 * v3131)
   t19 = (v3157 >> 0x3c)
   t20 = (v3166 >> 0x20)
   t21 = (v3168 >> (zext<64>(extract<7:0>(v3159)) & 0x3f))
   t22 = (v3175 ^ v3153)
   t23 = (v3182 * v3131)
   t24 = (v3189 ^ v3100)
   t25 = (v3211 ^ v3193)
   t26 = (v3233 ^ v3231)
   t27 = (v3235 * v3231)
   t28 = (v3246 >> 0x3c)
   t29 = (v3255 >> 0x20)
   t30 = (v3257 >> (zext<64>(extract<7:0>(v3248)) & 0x3f))
   t31 = (v3264 ^ v3242)
   t32 = (v3271 * v3231)
   t33 = (v3278 ^ v3100)
   t34 = (v3289 ^ v3282)
   t35 = concat(0x0, ((v3303 == 1) ? 0x1 : 0x0))
   t36 = (v3335 ^ v3333)
   t37 = (v3339 * v3333)
   t38 = (v3350 >> 0x3c)
   t39 = (v3359 >> 0x20)
   t40 = (v3361 >> (zext<64>(extract<7:0>(v3352)) & 0x3f))
   t41 = (v3331 ^ v3375)
   t42 = (v3377 * v3375)
   t43 = (v3388 >> 0x3c)
   t44 = (v3397 >> 0x20)
   t45 = (v3399 >> (zext<64>(extract<7:0>(v3390)) & 0x3f))
   t46 = (v3368 ^ v3346)
   t47 = (v3413 * v3333)
   t48 = (v3406 ^ v3384)
   t49 = (v3424 * v3375)
   t50 = (v3431 ^ v3420)
   t51 = (v3442 ^ v3435)
   t52 = (v3464 ^ v3451)
   t53 = (v3466 * v3451)
   t54 = (v3477 >> 0x3c)
   t55 = (v3486 >> 0x20)
   t56 = (v3488 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t57 = (v3495 ^ v3473)
   t58 = (v3502 * v3451)
   t59 = (v3509 ^ v3420)
   t60 = (v3531 ^ v3513)
   t61 = (v3533 | v3444)
   t62 = concat(extract<63:8>(v3444), ((v3565 == 1) ? 0x1 : 0x0))
   t63 = (v3571 ^ v3569)
   t64 = (v3573 * v3569)
   t65 = (v3584 >> 0x3c)
   t66 = (v3593 >> 0x20)
   t67 = (v3595 >> (zext<64>(extract<7:0>(v3586)) & 0x3f))
   t68 = (v3602 ^ v3580)
   t69 = (v3609 * v3569)
   t70 = concat(extract<63:8>(v3444), (((v3565 == 1) ? 0x1 : 0x0) & 0x1))
   t71 = (v3616 ^ v3420)
   t72 = concat(0x0, ((v3642 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v3649)
   t74 = zext<?>(v3652)
   t75 = (v3994 | v3113)
   t76 = (v3298 | v3996)
   t77 = concat(extract<63:8>(v3996), ((v4032 == 0) ? 0x1 : 0x0))
   t78 = concat(extract<63:8>(v3996), (((v4032 == 0) ? 0x1 : 0x0) & 0x4e))
   t79 = (v4083 | v3653)
   t80 = zext<?>(v4117)
   t81 = (v4131 | v4118)
   t82 = (v4133 | v4085)
   t83 = (v4158 * v4140)
   t84 = (v4164 + v4160)
   t85 = (v4689 * v2057)
   t86 = (v4888 - v4845)
   t87 = (v4933 + v4926)
   t88 = (v4964 - v4845)
   t89 = (v4966 + v4957)
   t90 = (v4974 - v4949)
   t91 = (v4990 + v4982)
   t92 = (v5000 + v4949)
   t93 = (v5004 + v4845)
   t94 = (v5024 ^ v5020)
   t95 = (v5026 * v5020)
   t96 = (v5037 >> 0x3c)
   t97 = (v5046 >> 0x20)
   t98 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t99 = (v5055 ^ v5033)
  t100 = (v5071 ^ v5069)
  t101 = (v5073 * v5069)
  t102 = (v5084 >> 0x3c)
  t103 = (v5093 >> 0x20)
  t104 = (v5095 >> (zext<64>(extract<7:0>(v5086)) & 0x3f))
  t105 = (v5062 * v5020)
  t106 = (v5102 ^ v5080)
  t107 = (v5113 * v5069)
  t108 = (v5128 ^ v5126)
  t109 = (v5130 * v5126)
  t110 = (v5141 >> 0x3c)
  t111 = (v5150 >> 0x20)
  t112 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
  t113 = (v5159 ^ v5137)
  t114 = (v5166 * v5126)
  t115 = (v5173 ^ v5109)
  t116 = (v5184 ^ v5177)
  t117 = (v5195 ^ v5193)
  t118 = (v5197 * v5193)
  t119 = (v5208 >> 0x3c)
  t120 = (v5217 >> 0x20)
  t121 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
  t122 = (v5226 ^ v5204)
  t123 = (v5233 * v5193)
  t124 = (v5240 ^ v5109)
  t125 = (v5251 ^ v5244)
  t126 = (v5124 ^ v5109)
  t127 = (v5278 + v5260)
  t128 = (v5253 | v5186)
  t129 = zext<?>(v5306)
  t130 = zext<?>(v5313)
  t131 = concat(0x0, ((v5300 == 1) ? 0x1 : 0x0))
  t132 = (v5331 ^ v5329)
  t133 = (v5333 * v5329)
  t134 = (v5344 >> 0x3c)
  t135 = (v5353 >> 0x20)
  t136 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
  t137 = concat(0x0, 0x0, 0x0, 0x0, v4880, v4881, v4882, v4883)
  t138 = (v5362 ^ v5340)
  t139 = (v5397 * v5329)
  t140 = (v5404 ^ v5109)
  t141 = concat(0x0, ((v5423 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5429)
  t143 = (v5280 * v5430)
  t144 = (v5467 - v5437)
  t145 = concat(extract<63:8>(v5430), ((v5487 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, (0x1 & ((v5487 == 1) ? 0x1 : 0x0)))
  t147 = zext<?>(v5499)
  t148 = (v5022 ^ v5502)
  t149 = (v5504 * v5502)
  t150 = (v5515 >> 0x3c)
  t151 = (v5524 >> 0x20)
  t152 = (v5526 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
  t153 = zext<?>(v5542)
  t154 = (v5533 ^ v5511)
  t155 = (v5550 * v5502)
  t156 = (v5557 ^ v3100)
  t157 = (v5477 + v5437)
  t158 = (v5561 - v5568)
  t159 = (v5584 + v5576)
  t160 = (v5586 * v5543)
  t161 = (v4875 ^ v5600)
  t162 = (v5602 * v5600)
  t163 = (v5613 >> 0x3c)
  t164 = (v5622 >> 0x20)
  t165 = (v5624 >> (zext<64>(extract<7:0>(v5615)) & 0x3f))
  t166 = (v5594 + v5568)
  t167 = (v5631 ^ v5609)
  t168 = (v5646 * v5600)
  t169 = (v5653 ^ v3420)
  t170 = (v5664 - v5638)
  t171 = (v5678 - v5638)
  t172 = (v5680 - v5674)
  t173 = (v5696 + v5688)
  t174 = (v5706 * v5441)
  t175 = (v5712 + v5708)
  t176 = (v5708 - v5722)
  t177 = (v5745 + v5737)
  t178 = (v5747 * v5598)
  t179 = (v5598 | v5460)
  t180 = (v5307 - v4793)
  t181 = (v5777 * v5770)
  t182 = zext<?>(v5800)
  t183 = (v5801 - v4832)
  t184 = (v5803 * v5770)
  t185 = (v5698 * v5908)
  t186 = (v5674 + v5910)
  t187 = (v5914 + v5638)
  t188 = (v5901 - v5638)
  t189 = (v5924 - v5674)
  t190 = (v5932 - v5910)
  t191 = (v5948 - v5916)
  t192 = (v5940 - v5960)
  t193 = (v5972 + v5964)
  t194 = (v5916 + v4780)
  t195 = (v5982 + v5960)
  t196 = (v6000 + v5990)
  t197 = (v5657 - v4439)
  t198 = (v6043 + v6035)
  t199 = (v6045 * v5908)
  t200 = (v5737 - v5755)
  t201 = (v6076 + v6068)
  t202 = (v6068 - v6088)
  t203 = (v6111 + v6103)
  t204 = (v6113 * v5908)
  t205 = (v5908 | v6086)
  t206 = (v6143 * v6145)
  t207 = (v6147 - v6151)
  t208 = (v6153 * v6136)
  t209 = (v6161 + v6151)
  t210 = (v6165 + v6145)
  t211 = -(v6165)
  t212 = (v6202 - v6145)
  t213 = (v6184 ^ v4847)
  t214 = (v6204 + v6212)
  t215 = (v6192 + v6227)
  t216 = (v6194 - v6227)
  t217 = (v6283 - v6285)
  t218 = (v6287 * v6295)
  t219 = (v6297 + v6285)
  t220 = (v6320 * v6322)
  t221 = (v6324 - v5811)
  t222 = (v6328 * v6136)
  t223 = (v6336 + v5811)
  t224 = (v6322 + v6340)
  t225 = -(v6340)
  t226 = (v6366 + v6348)
  t227 = (v6425 * v4085)
  t228 = (v6433 + v6417)
  t229 = (v6456 - v6458)
  t230 = (v6460 * v6295)
  t231 = (v6468 + v6458)
  t232 = (v6506 - v6508)
  t233 = (v6510 * v6295)
  t234 = (v6518 + v6508)
  t235 = (v6541 - v6458)
  t236 = (v6551 | v6136)
  t237 = (v6553 * v6543)
  t238 = (v6504 - v6458)
  t239 = (v6564 - v6560)
  t240 = (v6560 + v6458)
  t241 = (v6543 - v6560)
  t242 = (v6584 + v6580)
  t243 = (v6586 - v6580)
  t244 = (v6633 + v5260)
  t245 = (v6635 * v6652)
  t246 = (v6654 + v6658)
  t247 = (v6670 - v6660)
  t248 = (v6686 + v6678)
  t249 = (v6688 * v6136)
  t250 = (v6700 + v6660)
  t251 = (v6702 + v6696)
  t252 = (v6739 + v6053)
  t253 = (v6766 * v6652)
  t254 = (v6103 - v6772)
  t255 = (v6782 + v6774)
  t256 = (v6768 + v6668)
  t257 = (v6796 + v5722)
  t258 = (v6804 + v5755)
  t259 = (v6812 + v6088)
  t260 = (v6820 + v6772)
  t261 = (v6828 + v6792)
  t262 = (v6844 + v6836)
  t263 = (v6846 + v6259)
  t264 = (v7014 * v7012)
  t265 = (v7020 >> 0x20)
  t266 = (v7029 >> 0x3c)
  t267 = (v7022 >> (zext<64>(extract<7:0>(v7031)) & 0x3f))
  t268 = (v7038 ^ v7016)
  t269 = (v7045 * v7012)
  t270 = (v7052 ^ v7010)
  t271 = (v7083 * v7056)
  t272 = -(v7085)
  t273 = (v7101 * v7056)
  t274 = -(v7103)
  t275 = (v7119 * v7056)
  t276 = (v7125 ^ v7010)
  t277 = (v7127 ^ v7121)
  t278 = (v7157 * v7056)
  t279 = (v7163 - v7159)
  t280 = extract<63:56>(v2048)
  t281 = extract<55:48>(v2048)
  t282 = extract<47:40>(v2048)
  t283 = extract<39:32>(v2048)
  t284 = extract<31:24>(v2048)
  t285 = extract<23:16>(v2048)
  t286 = extract<15:8>(v2048)
  t287 = extract<63:56>(v2050)
  t288 = extract<55:48>(v2050)
  t289 = extract<47:40>(v2050)
  t290 = extract<39:32>(v2050)
  t291 = extract<31:24>(v2050)
  t292 = extract<23:16>(v2050)
  t293 = extract<15:8>(v2050)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2057)
  t337 = extract<55:48>(v2057)
  t338 = extract<47:40>(v2057)
  t339 = extract<39:32>(v2057)
  t340 = extract<31:24>(v2057)
  t341 = extract<23:16>(v2057)
  t342 = extract<15:8>(v2057)
  t343 = extract<63:56>(v2403)
  t344 = extract<55:48>(v2403)
  t345 = extract<47:40>(v2403)
  t346 = extract<39:32>(v2403)
  t347 = extract<31:24>(v2403)
  t348 = extract<23:16>(v2403)
  t349 = extract<15:8>(v2403)
  t350 = extract<63:56>(v2059)
  t351 = extract<55:48>(v2059)
  t352 = extract<47:40>(v2059)
  t353 = extract<39:32>(v2059)
  t354 = extract<31:24>(v2059)
  t355 = extract<23:16>(v2059)
  t356 = extract<15:8>(v2059)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v3113)
  t365 = extract<55:48>(v3113)
  t366 = extract<47:40>(v3113)
  t367 = extract<39:32>(v3113)
  t368 = extract<31:24>(v3113)
  t369 = extract<23:16>(v3113)
  t370 = extract<15:8>(v3113)
  t371 = extract<63:56>(v2794)
  t372 = extract<55:48>(v2794)
  t373 = extract<47:40>(v2794)
  t374 = extract<39:32>(v2794)
  t375 = extract<31:24>(v2794)
  t376 = extract<23:16>(v2794)
  t377 = extract<15:8>(v2794)
  t378 = extract<63:56>(v3100)
  t379 = extract<55:48>(v3100)
  t380 = extract<47:40>(v3100)
  t381 = extract<39:32>(v3100)
  t382 = extract<31:24>(v3100)
  t383 = extract<23:16>(v3100)
  t384 = extract<15:8>(v3100)
  t385 = extract<63:56>(v3213)
  t386 = extract<55:48>(v3213)
  t387 = extract<47:40>(v3213)
  t388 = extract<39:32>(v3213)
  t389 = extract<31:24>(v3213)
  t390 = extract<23:16>(v3213)
  t391 = extract<15:8>(v3213)
  t392 = extract<63:56>(v3337)
  t393 = extract<55:48>(v3337)
  t394 = extract<47:40>(v3337)
  t395 = extract<39:32>(v3337)
  t396 = extract<31:24>(v3337)
  t397 = extract<23:16>(v3337)
  t398 = extract<15:8>(v3337)
  t399 = extract<63:56>(v3420)
  t400 = extract<55:48>(v3420)
  t401 = extract<47:40>(v3420)
  t402 = extract<39:32>(v3420)
  t403 = extract<31:24>(v3420)
  t404 = extract<23:16>(v3420)
  t405 = extract<15:8>(v3420)
  t406 = (v3627 - v3634)
  t407 = (((v3565 == 1) ? 0x1 : 0x0) & 0x1)
  t408 = zext<?>(v3648)
  t409 = (extract<31:0>(v3646) & v3649)
  t410 = extract<63:56>(v3653)
  t411 = extract<55:48>(v3653)
  t412 = extract<47:40>(v3653)
  t413 = extract<39:32>(v3653)
  t414 = extract<31:24>(v3652)
  t415 = extract<23:16>(v3652)
  t416 = extract<15:8>(v3652)
  t417 = extract<63:56>(v3996)
  t418 = extract<55:48>(v3996)
  t419 = extract<47:40>(v3996)
  t420 = extract<39:32>(v3996)
  t421 = extract<31:24>(v3996)
  t422 = extract<23:16>(v3996)
  t423 = extract<15:8>(v3996)
  t424 = extract<63:56>(v4085)
  t425 = extract<55:48>(v4085)
  t426 = extract<47:40>(v4085)
  t427 = extract<39:32>(v4085)
  t428 = extract<31:24>(v4085)
  t429 = extract<23:16>(v4085)
  t430 = extract<15:8>(v4085)
  t431 = (((v4032 == 0) ? 0x1 : 0x0) & 0x4e)
  t432 = zext<?>(v4116)
  t433 = extract<63:56>(v4118)
  t434 = extract<55:48>(v4118)
  t435 = extract<47:40>(v4118)
  t436 = extract<39:32>(v4118)
  t437 = extract<31:24>(v4117)
  t438 = extract<23:16>(v4117)
  t439 = extract<15:8>(v4117)
  t440 = extract<63:56>(v4140)
  t441 = extract<55:48>(v4140)
  t442 = extract<47:40>(v4140)
  t443 = extract<39:32>(v4140)
  t444 = extract<31:24>(v4140)
  t445 = extract<23:16>(v4140)
  t446 = extract<15:8>(v4140)
  t447 = extract<63:56>(v4166)
  t448 = extract<55:48>(v4166)
  t449 = extract<47:40>(v4166)
  t450 = extract<39:32>(v4166)
  t451 = extract<31:24>(v4166)
  t452 = extract<23:16>(v4166)
  t453 = extract<15:8>(v4166)
  t454 = extract<63:56>(v4691)
  t455 = extract<55:48>(v4691)
  t456 = extract<47:40>(v4691)
  t457 = extract<39:32>(v4691)
  t458 = extract<31:24>(v4691)
  t459 = extract<23:16>(v4691)
  t460 = extract<15:8>(v4691)
  t461 = extract<63:56>(v4793)
  t462 = extract<55:48>(v4793)
  t463 = extract<47:40>(v4793)
  t464 = extract<39:32>(v4793)
  t465 = extract<31:24>(v4793)
  t466 = extract<23:16>(v4793)
  t467 = extract<15:8>(v4793)
  t468 = extract<63:56>(v4806)
  t469 = extract<55:48>(v4806)
  t470 = extract<47:40>(v4806)
  t471 = extract<39:32>(v4806)
  t472 = extract<31:24>(v4806)
  t473 = extract<23:16>(v4806)
  t474 = extract<15:8>(v4806)
  t475 = extract<63:56>(v4819)
  t476 = extract<55:48>(v4819)
  t477 = extract<47:40>(v4819)
  t478 = extract<39:32>(v4819)
  t479 = extract<31:24>(v4819)
  t480 = extract<23:16>(v4819)
  t481 = extract<15:8>(v4819)
  t482 = extract<63:56>(v4832)
  t483 = extract<55:48>(v4832)
  t484 = extract<47:40>(v4832)
  t485 = extract<39:32>(v4832)
  t486 = extract<31:24>(v4832)
  t487 = extract<23:16>(v4832)
  t488 = extract<15:8>(v4832)
  t489 = extract<63:56>(v4847)
  t490 = extract<55:48>(v4847)
  t491 = extract<47:40>(v4847)
  t492 = extract<39:32>(v4847)
  t493 = extract<31:24>(v4847)
  t494 = extract<23:16>(v4847)
  t495 = extract<15:8>(v4847)
  t496 = extract<63:56>(v4860)
  t497 = extract<55:48>(v4860)
  t498 = extract<47:40>(v4860)
  t499 = extract<39:32>(v4860)
  t500 = extract<31:24>(v4860)
  t501 = extract<23:16>(v4860)
  t502 = extract<15:8>(v4860)
  t503 = extract<31:24>(v4875)
  t504 = extract<23:16>(v4875)
  t505 = extract<15:8>(v4875)
  t506 = extract<7:0>(v4875)
  t507 = extract<31:0>(v4875)
  t508 = extract<63:56>(v5260)
  t509 = extract<55:48>(v5260)
  t510 = extract<47:40>(v5260)
  t511 = extract<39:32>(v5260)
  t512 = extract<31:24>(v5260)
  t513 = extract<23:16>(v5260)
  t514 = extract<15:8>(v5260)
  t515 = extract<63:56>(v5314)
  t516 = extract<55:48>(v5314)
  t517 = extract<47:40>(v5314)
  t518 = extract<39:32>(v5314)
  t519 = extract<63:56>(v5012)
  t520 = extract<55:48>(v5012)
  t521 = extract<47:40>(v5012)
  t522 = extract<39:32>(v5012)
  t523 = extract<31:24>(v5012)
  t524 = extract<23:16>(v5012)
  t525 = extract<15:8>(v5012)
  t526 = (v5408 - v5415)
  t527 = (extract<31:0>(v5427) & extract<31:0>(v5327))
  t528 = extract<63:56>(v5430)
  t529 = extract<55:48>(v5430)
  t530 = extract<47:40>(v5430)
  t531 = extract<39:32>(v5430)
  t532 = extract<31:24>(v5429)
  t533 = extract<23:16>(v5429)
  t534 = extract<15:8>(v5429)
  t535 = (0x1 & ((v5487 == 1) ? 0x1 : 0x0))
  t536 = zext<?>(v5498)
  t537 = (extract<31:0>(v5540) & v5499)
  t538 = extract<63:56>(v5722)
  t539 = extract<55:48>(v5722)
  t540 = extract<47:40>(v5722)
  t541 = extract<39:32>(v5722)
  t542 = extract<31:24>(v5722)
  t543 = extract<23:16>(v5722)
  t544 = extract<15:8>(v5722)
  t545 = extract<63:56>(v5755)
  t546 = extract<55:48>(v5755)
  t547 = extract<47:40>(v5755)
  t548 = extract<39:32>(v5755)
  t549 = extract<31:24>(v5755)
  t550 = extract<23:16>(v5755)
  t551 = extract<15:8>(v5755)
  t552 = extract<63:56>(v5785)
  t553 = extract<55:48>(v5785)
  t554 = extract<47:40>(v5785)
  t555 = extract<39:32>(v5785)
  t556 = extract<31:24>(v5785)
  t557 = extract<23:16>(v5785)
  t558 = extract<15:8>(v5785)
  t559 = extract<63:56>(v6016)
  t560 = extract<55:48>(v6016)
  t561 = extract<47:40>(v6016)
  t562 = extract<39:32>(v6016)
  t563 = extract<31:24>(v6016)
  t564 = extract<23:16>(v6016)
  t565 = extract<15:8>(v6016)
  t566 = extract<63:56>(v6053)
  t567 = extract<55:48>(v6053)
  t568 = extract<47:40>(v6053)
  t569 = extract<39:32>(v6053)
  t570 = extract<31:24>(v6053)
  t571 = extract<23:16>(v6053)
  t572 = extract<15:8>(v6053)
  t573 = extract<63:56>(v6088)
  t574 = extract<55:48>(v6088)
  t575 = extract<47:40>(v6088)
  t576 = extract<39:32>(v6088)
  t577 = extract<31:24>(v6088)
  t578 = extract<23:16>(v6088)
  t579 = extract<15:8>(v6088)
  t580 = extract<63:56>(v6121)
  t581 = extract<55:48>(v6121)
  t582 = extract<47:40>(v6121)
  t583 = extract<39:32>(v6121)
  t584 = extract<31:24>(v6121)
  t585 = extract<23:16>(v6121)
  t586 = extract<15:8>(v6121)
  t587 = extract<63:56>(v6259)
  t588 = extract<55:48>(v6259)
  t589 = extract<47:40>(v6259)
  t590 = extract<39:32>(v6259)
  t591 = extract<31:24>(v6259)
  t592 = extract<23:16>(v6259)
  t593 = extract<15:8>(v6259)
  t594 = extract<63:56>(v6251)
  t595 = extract<55:48>(v6251)
  t596 = extract<47:40>(v6251)
  t597 = extract<39:32>(v6251)
  t598 = extract<31:24>(v6251)
  t599 = extract<23:16>(v6251)
  t600 = extract<15:8>(v6251)
  t601 = extract<63:56>(v6301)
  t602 = extract<55:48>(v6301)
  t603 = extract<47:40>(v6301)
  t604 = extract<39:32>(v6301)
  t605 = extract<31:24>(v6301)
  t606 = extract<23:16>(v6301)
  t607 = extract<15:8>(v6301)
  t608 = extract<63:56>(v6370)
  t609 = extract<55:48>(v6370)
  t610 = extract<47:40>(v6370)
  t611 = extract<39:32>(v6370)
  t612 = extract<31:24>(v6370)
  t613 = extract<23:16>(v6370)
  t614 = extract<15:8>(v6370)
  t615 = extract<63:56>(v6437)
  t616 = extract<55:48>(v6437)
  t617 = extract<47:40>(v6437)
  t618 = extract<39:32>(v6437)
  t619 = extract<31:24>(v6437)
  t620 = extract<23:16>(v6437)
  t621 = extract<15:8>(v6437)
  t622 = extract<63:56>(v6472)
  t623 = extract<55:48>(v6472)
  t624 = extract<47:40>(v6472)
  t625 = extract<39:32>(v6472)
  t626 = extract<31:24>(v6472)
  t627 = extract<23:16>(v6472)
  t628 = extract<15:8>(v6472)
  t629 = extract<63:56>(v6491)
  t630 = extract<55:48>(v6491)
  t631 = extract<47:40>(v6491)
  t632 = extract<39:32>(v6491)
  t633 = extract<31:24>(v6491)
  t634 = extract<23:16>(v6491)
  t635 = extract<15:8>(v6491)
  t636 = extract<63:56>(v6522)
  t637 = extract<55:48>(v6522)
  t638 = extract<47:40>(v6522)
  t639 = extract<39:32>(v6522)
  t640 = extract<31:24>(v6522)
  t641 = extract<23:16>(v6522)
  t642 = extract<15:8>(v6522)
  t643 = extract<63:56>(v6614)
  t644 = extract<55:48>(v6614)
  t645 = extract<47:40>(v6614)
  t646 = extract<39:32>(v6614)
  t647 = extract<31:24>(v6614)
  t648 = extract<23:16>(v6614)
  t649 = extract<15:8>(v6614)
  t650 = extract<63:56>(v6710)
  t651 = extract<55:48>(v6710)
  t652 = extract<47:40>(v6710)
  t653 = extract<39:32>(v6710)
  t654 = extract<31:24>(v6710)
  t655 = extract<23:16>(v6710)
  t656 = extract<15:8>(v6710)
  t657 = extract<63:56>(v6747)
  t658 = extract<55:48>(v6747)
  t659 = extract<47:40>(v6747)
  t660 = extract<39:32>(v6747)
  t661 = extract<31:24>(v6747)
  t662 = extract<23:16>(v6747)
  t663 = extract<15:8>(v6747)
  t664 = extract<63:56>(v6908)
  t665 = extract<55:48>(v6908)
  t666 = extract<47:40>(v6908)
  t667 = extract<39:32>(v6908)
  t668 = extract<31:24>(v6908)
  t669 = extract<23:16>(v6908)
  t670 = extract<15:8>(v6908)
  t671 = extract<63:56>(v6940)
  t672 = extract<55:48>(v6940)
  t673 = extract<47:40>(v6940)
  t674 = extract<39:32>(v6940)
  t675 = extract<31:24>(v6940)
  t676 = extract<23:16>(v6940)
  t677 = extract<15:8>(v6940)
  t678 = extract<63:56>(v6938)
  t679 = extract<55:48>(v6938)
  t680 = extract<47:40>(v6938)
  t681 = extract<39:32>(v6938)
  t682 = extract<31:24>(v6938)
  t683 = extract<23:16>(v6938)
  t684 = extract<15:8>(v6938)
  t685 = extract<7:0>(v7159)
  t686 = (0x2 * extract<7:0>(v7159))
  t687 = (0x3 * extract<7:0>(v7159))
  t688 = (0x4 * extract<7:0>(v7159))
  t689 = (0x5 * extract<7:0>(v7159))
  t690 = (0x6 * extract<7:0>(v7159))
  t691 = (0x7 * extract<7:0>(v7159))
  t692 = (0x8 * extract<7:0>(v7159))
  t693 = (0x9 * extract<7:0>(v7159))
  t694 = (0xa * extract<7:0>(v7159))
  t695 = (0xb * extract<7:0>(v7159))
  t696 = (0xc * extract<7:0>(v7159))
  t697 = (0xd * extract<7:0>(v7159))
  t698 = (0xe * extract<7:0>(v7159))
  t699 = (0xf * extract<7:0>(v7159))
  t700 = (0x10 * extract<7:0>(v7159))
  t701 = (0x11 * extract<7:0>(v7159))
  t702 = (0x12 * extract<7:0>(v7159))
  t703 = (0x13 * extract<7:0>(v7159))
  t704 = (0x14 * extract<7:0>(v7159))
  t705 = (0x15 * extract<7:0>(v7159))
  t706 = (0x16 * extract<7:0>(v7159))
  t707 = (0x17 * extract<7:0>(v7159))
  t708 = (0x18 * extract<7:0>(v7159))
  t709 = (0x19 * extract<7:0>(v7159))
  t710 = (0x1a * extract<7:0>(v7159))
  t711 = (0x1b * extract<7:0>(v7159))
  t712 = (0x1c * extract<7:0>(v7159))
  t713 = (0x1d * extract<7:0>(v7159))
  t714 = (0x1e * extract<7:0>(v7159))
  t715 = (0x1f * extract<7:0>(v7159))
  t716 = (0x20 * extract<7:0>(v7159))
  t717 = (0x21 * extract<7:0>(v7159))
  t718 = (0x22 * extract<7:0>(v7159))
  t719 = (0x23 * extract<7:0>(v7159))
  t720 = (0x24 * extract<7:0>(v7159))
  t721 = (0x25 * extract<7:0>(v7159))
  t722 = (0x26 * extract<7:0>(v7159))
  t723 = (0x27 * extract<7:0>(v7159))
  t724 = (0x28 * extract<7:0>(v7159))
  t725 = (0x29 * extract<7:0>(v7159))
  t726 = (0x2a * extract<7:0>(v7159))
  t727 = (0x2b * extract<7:0>(v7159))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d92dd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a76ffe: mov rbp, rsp
    rbp = v2770;

    // 0x141a77008: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141a77010: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141a77018: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x141a77020: mov r14, r12
    r14 = v2673;

    // 0x141a77042: mov rsi, rdx
    rsi = v2826;

    // 0x141a77068: mov r12, rax
    r12 = v2796;

    // 0x141a77074: mov r10, rsi
    r10 = v2828;

    // 0x141a7708c: mov rcx, r13
    rcx = v2913;

    // 0x141a7709f: imul rdx, rax
    rdx = v2933;

    // 0x141a770cd: mov r8, rdi
    r8 = v2794;

    // 0x141a770d0: xor r8, rsi
    r8 = t1;

    // 0x141a770d3: imul r8, rsi
    r8 = t2;

    // 0x141a770d7: mov rcx, r8
    rcx = v3013;

    // 0x141a770da: shr rcx, 0x3c
    rcx = t3;

    // 0x141a770de: mov rdx, r8
    rdx = v3013;

    // 0x141a770e1: shr rdx, 0x20
    rdx = t4;

    // 0x141a770e5: shr rdx, cl
    rdx = t5;

    // 0x141a770f2: mov r11, rdi
    r11 = v2794;

    // 0x141a770f5: xor r11, r9
    r11 = t6;

    // 0x141a770f8: imul r11, r9
    r11 = t7;

    // 0x141a770fc: mov rcx, r11
    rcx = v3053;

    // 0x141a770ff: shr rcx, 0x3c
    rcx = t8;

    // 0x141a77103: mov rax, r11
    rax = v3053;

    // 0x141a77106: shr rax, 0x20
    rax = t9;

    // 0x141a7710a: shr rax, cl
    rax = t10;

    // 0x141a7710d: xor rdx, r8
    rdx = t11;

    // 0x141a77110: imul rdx, rsi
    rdx = t12;

    // 0x141a77114: xor rax, r11
    rax = t13;

    // 0x141a77117: imul rax, r9
    rax = t14;

    // 0x141a7711b: xor rdx, rax
    rdx = t15;

    // 0x141a77128: xor rcx, rdx
    rcx = t16;

    // 0x141a77140: mov r8, rdi
    r8 = v2794;

    // 0x141a77143: xor r8, rdx
    r8 = t17;

    // 0x141a77146: imul r8, rdx
    r8 = t18;

    // 0x141a7714a: mov rcx, r8
    rcx = v3153;

    // 0x141a7714d: shr rcx, 0x3c
    rcx = t19;

    // 0x141a77151: mov r9, r8
    r9 = v3153;

    // 0x141a77154: shr r9, 0x20
    r9 = t20;

    // 0x141a77158: shr r9, cl
    r9 = t21;

    // 0x141a7715b: xor r9, r8
    r9 = t22;

    // 0x141a7715e: imul r9, rdx
    r9 = t23;

    // 0x141a77162: xor r9, rax
    r9 = t24;

    // 0x141a77173: xor rcx, r9
    rcx = t25;

    // 0x141a77184: mov r8, rdi
    r8 = v2794;

    // 0x141a77187: xor r8, rdx
    r8 = t26;

    // 0x141a7718a: imul r8, rdx
    r8 = t27;

    // 0x141a7718e: mov rcx, r8
    rcx = v3242;

    // 0x141a77191: shr rcx, 0x3c
    rcx = t28;

    // 0x141a77195: mov r9, r8
    r9 = v3242;

    // 0x141a77198: shr r9, 0x20
    r9 = t29;

    // 0x141a7719c: shr r9, cl
    r9 = t30;

    // 0x141a7719f: xor r9, r8
    r9 = t31;

    // 0x141a771a2: imul r9, rdx
    r9 = t32;

    // 0x141a771a6: xor r9, rax
    r9 = t33;

    // 0x141a771b5: xor rbx, r9
    rbx = t34;

    // 0x141a771b8: sete al
    rax = t35;

    // 0x141a771bf: mov rdi, r14
    rdi = v2798;

    // 0x141a771c9: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x141a771da: mov r9, rax
    r9 = v3331;

    // 0x141a771dd: mov rsi, rax
    rsi = v3331;

    // 0x141a771e0: xor r9, r8
    r9 = t36;

    // 0x141a771e3: imul r9, r8
    r9 = t37;

    // 0x141a771e7: mov rcx, r9
    rcx = v3346;

    // 0x141a771ea: shr rcx, 0x3c
    rcx = t38;

    // 0x141a771ee: mov rdx, r9
    rdx = v3346;

    // 0x141a771f1: shr rdx, 0x20
    rdx = t39;

    // 0x141a771f5: shr rdx, cl
    rdx = t40;

    // 0x141a77202: xor rax, r11
    rax = t41;

    // 0x141a77205: imul rax, r11
    rax = t42;

    // 0x141a77209: mov rcx, rax
    rcx = v3384;

    // 0x141a7720c: shr rcx, 0x3c
    rcx = t43;

    // 0x141a77210: mov r14, rax
    r14 = v3384;

    // 0x141a77213: shr r14, 0x20
    r14 = t44;

    // 0x141a77217: shr r14, cl
    r14 = t45;

    // 0x141a7721a: xor rdx, r9
    rdx = t46;

    // 0x141a7721d: imul rdx, r8
    rdx = t47;

    // 0x141a77221: xor r14, rax
    r14 = t48;

    // 0x141a77224: imul r14, r11
    r14 = t49;

    // 0x141a77228: xor r14, rdx
    r14 = t50;

    // 0x141a77235: xor rax, r14
    rax = t51;

    // 0x141a77249: mov r9, rsi
    r9 = v3337;

    // 0x141a7724c: xor r9, r8
    r9 = t52;

    // 0x141a7724f: imul r9, r8
    r9 = t53;

    // 0x141a77253: mov rcx, r9
    rcx = v3473;

    // 0x141a77256: shr rcx, 0x3c
    rcx = t54;

    // 0x141a7725a: mov r11, r9
    r11 = v3473;

    // 0x141a7725d: shr r11, 0x20
    r11 = t55;

    // 0x141a77261: shr r11, cl
    r11 = t56;

    // 0x141a77264: xor r11, r9
    r11 = t57;

    // 0x141a77267: imul r11, r8
    r11 = t58;

    // 0x141a7726b: xor r11, rdx
    r11 = t59;

    // 0x141a7727c: xor rcx, r11
    rcx = t60;

    // 0x141a7728c: or rcx, rax
    rcx = t61;

    // 0x141a7728f: sete al
    rax = t62;

    // 0x141a7729c: mov r9, rsi
    r9 = v3337;

    // 0x141a7729f: xor r9, r8
    r9 = t63;

    // 0x141a772a2: imul r9, r8
    r9 = t64;

    // 0x141a772a6: mov rcx, r9
    rcx = v3580;

    // 0x141a772a9: shr rcx, 0x3c
    rcx = t65;

    // 0x141a772ad: mov r14, r9
    r14 = v3580;

    // 0x141a772b0: shr r14, 0x20
    r14 = t66;

    // 0x141a772b4: shr r14, cl
    r14 = t67;

    // 0x141a772b7: xor r14, r9
    r14 = t68;

    // 0x141a772ba: imul r14, r8
    r14 = t69;

    // 0x141a772be: and al, r10b
    rax = t70;

    // 0x141a772c1: xor r14, rdx
    r14 = t71;

    // 0x141a772d7: sete r15b
    r15 = t72;

    // 0x141a772db: movzx eax, al
    rax = t73;

    // 0x141a772de: and r15d, eax
    r15 = t74;

    // 0x141a772e8: mov r10, qword ptr [rdi + 0xf0]
    r10 = v2406;

    // 0x141a772f9: mov r9, r10
    r9 = v3671;

    // 0x141a772fc: xor r9, r14
    r9 = v3673;

    // 0x141a77303: mov rcx, r9
    rcx = v3684;

    // 0x141a7730a: mov r8, r9
    r8 = v3684;

    // 0x141a7731e: mov rdx, r10
    rdx = v3671;

    // 0x141a77321: xor rdx, rsi
    rdx = v3713;

    // 0x141a77328: mov rcx, rdx
    rcx = v3724;

    // 0x141a7732f: mov rax, rdx
    rax = v3724;

    // 0x141a7734a: mov rsi, rax
    rsi = v3771;

    // 0x141a77364: mov r8, r10
    r8 = v3671;

    // 0x141a77367: xor r8, rax
    r8 = v3793;

    // 0x141a7736e: mov rcx, r8
    rcx = v3804;

    // 0x141a77375: mov r9, r8
    r9 = v3804;

    // 0x141a7739d: mov rax, qword ptr [rbp - 0x50]
    rax = v2989;

    // 0x141a773b4: mov r8, r10
    r8 = v3671;

    // 0x141a773b7: xor r8, rdi
    r8 = v3891;

    // 0x141a773be: mov rcx, r8
    rcx = v3902;

    // 0x141a773c5: mov r9, r8
    r9 = v3902;

    // 0x141a773d8: mov r8, rax
    r8 = v3873;

    // 0x141a773f8: mov rdx, rcx
    rdx = v3974;

    // 0x141a77402: mov rcx, qword ptr [rbp - 8]
    rcx = v3213;

    // 0x141a77406: or rcx, qword ptr [rbp - 0x18]
    rcx = t75;

    // 0x141a7741a: or rbx, rcx
    rbx = t76;

    // 0x141a7741d: setne cl
    rcx = t77;

    // 0x141a77420: or cl, sil
    rcx = t77;

    // 0x141a77423: and cl, al
    rcx = t78;

    // 0x141a77430: mov rax, rdx
    rax = v3981;

    // 0x141a77433: or rax, rsi
    rax = v4050;

    // 0x141a7743d: mov rdx, rax
    rdx = v4065;

    // 0x141a77440: or rdx, r15
    rdx = t79;

    // 0x141a77452: movzx eax, cl
    rax = t80;

    // 0x141a7745c: mov rcx, rsi
    rcx = v4103;

    // 0x141a7745f: or rcx, rax
    rcx = t81;

    // 0x141a77462: or rcx, rdx
    rcx = t82;

    // 0x141a77476: imul rax, rcx
    rax = t83;

    // 0x141a77484: add rcx, rax
    rcx = t84;

    // 0x141a77498: mov rax, r13
    rax = v2913;

    // 0x141a774ab: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2887;

    // 0x141a774af: imul rcx, rdx
    rcx = v4206;

    // 0x141a774b3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2792;

    // 0x141a774ce: mov rax, r13
    rax = v2913;

    // 0x141a774e1: imul rcx, rdx
    rcx = v4270;

    // 0x141a7750c: imul rax, rdx
    rax = v4328;

    // 0x141a7754a: mov rbx, r12
    rbx = v2870;

    // 0x141a7755e: imul rcx, qword ptr [rbp - 0x38]
    rcx = v4385;

    // 0x141a77566: mov r12, qword ptr [rbp - 0x90]
    r12 = v2798;

    // 0x141a7756d: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141a77592: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2885;

    // 0x141a77599: imul rdx, r15
    rdx = v4460;

    // 0x141a775bc: mov rax, r10
    rax = v3671;

    // 0x141a775c2: mov rdi, r10
    rdi = v3671;

    // 0x141a775d7: mov rdx, rsi
    rdx = v4574;

    // 0x141a775e5: mov rcx, r11
    rcx = v4587;

    // 0x141a775f3: add rcx, r14
    rcx = v4600;

    // 0x141a775f6: mov r13, rcx
    r13 = v4604;

    // 0x141a775f9: add rcx, rdx
    rcx = v4580;

    // 0x141a77611: mov rax, rdi
    rax = v4547;

    // 0x141a77628: mov rax, qword ptr [rbp - 0x20]
    rax = v4166;

    // 0x141a7762c: imul rax, qword ptr [r12 + 0x120]
    rax = t85;

    // 0x141a77639: mov rsi, r8
    rsi = v3949;

    // 0x141a7763c: imul rbx, r8
    rbx = v4528;

    // 0x141a7765a: add rcx, r8
    rcx = v4728;

    // 0x141a7765d: mov rax, rdx
    rax = v4721;

    // 0x141a77674: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141a7767c: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141a77688: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141a77694: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141a776a3: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141a776b2: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x141a776ba: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141a776c9: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141a776e2: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3337;

    // 0x141a776e9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2953;

    // 0x141a77711: sub rdx, r11
    rdx = t86;

    // 0x141a77714: add rdx, rax
    rdx = t87;

    // 0x141a77717: imul rdx, r15
    rdx = v4941;

    // 0x141a77725: mov r13, qword ptr [rbp - 0x80]
    r13 = v2870;

    // 0x141a7772c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4439;

    // 0x141a77730: sub rcx, r11
    rcx = t88;

    // 0x141a77733: add rcx, rax
    rcx = t89;

    // 0x141a77736: sub rcx, rdx
    rcx = t90;

    // 0x141a77743: add r14, rcx
    r14 = t91;

    // 0x141a77746: imul r14, rsi
    r14 = v4992;

    // 0x141a7774a: add r14, rdx
    r14 = t92;

    // 0x141a7774d: add r14, r11
    r14 = t93;

    // 0x141a7775a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2794;

    // 0x141a77761: mov rdx, rdi
    rdx = v5022;

    // 0x141a77764: xor rdx, rax
    rdx = t94;

    // 0x141a77767: imul rdx, rax
    rdx = t95;

    // 0x141a7776b: mov rcx, rdx
    rcx = v5033;

    // 0x141a7776e: shr rcx, 0x3c
    rcx = t96;

    // 0x141a77772: mov r15, rdx
    r15 = v5033;

    // 0x141a77775: shr r15, 0x20
    r15 = t97;

    // 0x141a77779: shr r15, cl
    r15 = t98;

    // 0x141a7777c: xor r15, rdx
    r15 = t99;

    // 0x141a77789: mov rsi, rdi
    rsi = v5022;

    // 0x141a7778c: xor rsi, rdx
    rsi = t100;

    // 0x141a7778f: imul rsi, rdx
    rsi = t101;

    // 0x141a77793: mov rcx, rsi
    rcx = v5080;

    // 0x141a77796: shr rcx, 0x3c
    rcx = t102;

    // 0x141a7779a: mov r10, rsi
    r10 = v5080;

    // 0x141a7779d: shr r10, 0x20
    r10 = t103;

    // 0x141a777a1: shr r10, cl
    r10 = t104;

    // 0x141a777a4: imul r15, rax
    r15 = t105;

    // 0x141a777a8: xor r10, rsi
    r10 = t106;

    // 0x141a777ab: imul r10, rdx
    r10 = t107;

    // 0x141a777af: mov r11, r10
    r11 = v5120;

    // 0x141a777bc: mov rdx, rdi
    rdx = v5022;

    // 0x141a777bf: xor rdx, rax
    rdx = t108;

    // 0x141a777c2: imul rdx, rax
    rdx = t109;

    // 0x141a777c6: mov rcx, rdx
    rcx = v5137;

    // 0x141a777c9: shr rcx, 0x3c
    rcx = t110;

    // 0x141a777cd: mov rsi, rdx
    rsi = v5137;

    // 0x141a777d0: shr rsi, 0x20
    rsi = t111;

    // 0x141a777d4: shr rsi, cl
    rsi = t112;

    // 0x141a777d7: xor rsi, rdx
    rsi = t113;

    // 0x141a777da: imul rsi, rax
    rsi = t114;

    // 0x141a777de: xor rsi, r15
    rsi = t115;

    // 0x141a777eb: xor rdx, rsi
    rdx = t116;

    // 0x141a777f8: mov rsi, rdi
    rsi = v5022;

    // 0x141a777fb: xor rsi, rax
    rsi = t117;

    // 0x141a777fe: imul rsi, rax
    rsi = t118;

    // 0x141a77802: mov rcx, rsi
    rcx = v5204;

    // 0x141a77805: shr rcx, 0x3c
    rcx = t119;

    // 0x141a77809: mov r10, rsi
    r10 = v5204;

    // 0x141a7780c: shr r10, 0x20
    r10 = t120;

    // 0x141a77810: shr r10, cl
    r10 = t121;

    // 0x141a77813: xor r10, rsi
    r10 = t122;

    // 0x141a77816: imul r10, rax
    r10 = t123;

    // 0x141a7781a: xor r10, r15
    r10 = t124;

    // 0x141a77827: xor rcx, r10
    rcx = t125;

    // 0x141a7782a: xor r11, r15
    r11 = t126;

    // 0x141a7783b: add r10, r11
    r10 = t127;

    // 0x141a77840: or rcx, rdx
    rcx = t128;

    // 0x141a7784d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4230;

    // 0x141a77851: mov r11d, dword ptr [rcx + rdx]
    r11 = t129;

    // 0x141a7785f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4290;

    // 0x141a77863: mov ecx, dword ptr [rcx + rdx]
    rcx = t130;

    // 0x141a7786a: sete al
    rax = t131;

    // 0x141a77877: mov rsi, rdi
    rsi = v5022;

    // 0x141a7787a: xor rsi, rdx
    rsi = t132;

    // 0x141a7787d: imul rsi, rdx
    rsi = t133;

    // 0x141a77881: mov rcx, rsi
    rcx = v5340;

    // 0x141a77884: shr rcx, 0x3c
    rcx = t134;

    // 0x141a77888: mov r8, rsi
    r8 = v5340;

    // 0x141a7788b: shr r8, 0x20
    r8 = t135;

    // 0x141a7788f: shr r8, cl
    r8 = t136;

    // 0x141a7789c: mov rcx, qword ptr [rcx + r9]
    rcx = t137;

    // 0x141a778a4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4499;

    // 0x141a778af: xor r8, rsi
    r8 = t138;

    // 0x141a778b2: imul r8, rdx
    r8 = t139;

    // 0x141a778b6: xor r8, r15
    r8 = t140;

    // 0x141a778cb: sete cl
    rcx = t141;

    // 0x141a778ce: and ecx, eax
    rcx = t142;

    // 0x141a778d0: imul r10, rcx
    r10 = t143;

    // 0x141a778d4: mov r8, rcx
    r8 = v5430;

    // 0x141a778de: mov r15, r13
    r15 = v4955;

    // 0x141a778e1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2847;

    // 0x141a778f2: sub rax, r10
    rax = t144;

    // 0x141a778f5: imul rax, r14
    rax = v5469;

    // 0x141a778fe: sete cl
    rcx = t145;

    // 0x141a77901: and dl, cl
    rdx = t146;

    // 0x141a77903: movzx edx, dl
    rdx = t147;

    // 0x141a77910: xor rdi, rsi
    rdi = t148;

    // 0x141a77913: imul rdi, rsi
    rdi = t149;

    // 0x141a77917: mov rcx, rdi
    rcx = v5511;

    // 0x141a7791a: shr rcx, 0x3c
    rcx = t150;

    // 0x141a7791e: mov r9, rdi
    r9 = v5511;

    // 0x141a77921: shr r9, 0x20
    r9 = t151;

    // 0x141a77925: shr r9, cl
    r9 = t152;

    // 0x141a77928: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3305;

    // 0x141a7792c: and ecx, edx
    rcx = t153;

    // 0x141a7792e: xor r9, rdi
    r9 = t154;

    // 0x141a77931: imul r9, rsi
    r9 = t155;

    // 0x141a77935: xor r9, qword ptr [rbp - 0x70]
    r9 = t156;

    // 0x141a77939: add rax, r10
    rax = t157;

    // 0x141a7793c: sub r9, rax
    r9 = t158;

    // 0x141a77949: add r10, r9
    r10 = t159;

    // 0x141a7794c: imul r10, rcx
    r10 = t160;

    // 0x141a77950: mov rsi, rcx
    rsi = v5543;

    // 0x141a7795d: xor r12, rdx
    r12 = t161;

    // 0x141a77960: imul r12, rdx
    r12 = t162;

    // 0x141a77964: mov rcx, r12
    rcx = v5609;

    // 0x141a77967: shr rcx, 0x3c
    rcx = t163;

    // 0x141a7796b: mov r13, r12
    r13 = v5609;

    // 0x141a7796e: shr r13, 0x20
    r13 = t164;

    // 0x141a77972: shr r13, cl
    r13 = t165;

    // 0x141a77975: add r10, rax
    r10 = t166;

    // 0x141a77978: xor r13, r12
    r13 = t167;

    // 0x141a7797b: imul r13, rdx
    r13 = t168;

    // 0x141a7797f: xor r13, qword ptr [rbp - 0x60]
    r13 = t169;

    // 0x141a7798d: sub rdi, r10
    rdi = t170;

    // 0x141a77990: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5666;

    // 0x141a77995: mov rax, r13
    rax = v5657;

    // 0x141a77998: sub rax, r10
    rax = t171;

    // 0x141a7799b: sub rax, rdi
    rax = t172;

    // 0x141a779a8: add r12, rax
    r12 = t173;

    // 0x141a779b5: imul rbx, r8
    rbx = t174;

    // 0x141a779c3: add rax, rbx
    rax = t175;

    // 0x141a779c6: imul rax, r14
    rax = v5714;

    // 0x141a779ce: sub rbx, rax
    rbx = t176;

    // 0x141a779db: add rax, rbx
    rax = t177;

    // 0x141a779de: imul rax, rsi
    rax = t178;

    // 0x141a779e6: or rsi, r14
    rsi = t179;

    // 0x141a779e9: sub r11, qword ptr [rbp - 0x98]
    r11 = t180;

    // 0x141a779f0: imul r11, rsi
    r11 = t181;

    // 0x141a779f8: mov r9d, dword ptr [rbp - 0x28]
    r9 = t182;

    // 0x141a779fc: sub r9, qword ptr [rbp - 0xa0]
    r9 = t183;

    // 0x141a77a03: imul r9, rsi
    r9 = t184;

    // 0x141a77a07: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3671;

    // 0x141a77a1d: add r14, rdx
    r14 = v5815;

    // 0x141a77a2d: sub r11, rdx
    r11 = v5837;

    // 0x141a77a3a: xor rdx, r8
    rdx = v5852;

    // 0x141a77a41: mov rcx, rdx
    rcx = v5861;

    // 0x141a77a48: mov rax, rdx
    rax = v5861;

    // 0x141a77a5d: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3653;

    // 0x141a77a64: imul r12, r15
    r12 = t185;

    // 0x141a77a68: lea rdx, [rdi + r12]
    rdx = t186;

    // 0x141a77a6c: add rdx, r10
    rdx = t187;

    // 0x141a77a6f: sub rax, r10
    rax = t188;

    // 0x141a77a72: sub rax, rdi
    rax = t189;

    // 0x141a77a75: sub rax, r12
    rax = t190;

    // 0x141a77a82: sub rcx, rdx
    rcx = t191;

    // 0x141a77a85: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4050;

    // 0x141a77a8c: imul rcx, r10
    rcx = v5950;

    // 0x141a77a90: sub rax, rcx
    rax = t192;

    // 0x141a77a9d: add r8, rax
    r8 = t193;

    // 0x141a77aa0: add rdx, qword ptr [rbp - 0x30]
    rdx = t194;

    // 0x141a77aa4: add rdx, rcx
    rdx = t195;

    // 0x141a77aa7: mov r12, qword ptr [rbp - 0x90]
    r12 = v2798;

    // 0x141a77ab8: add rax, rdx
    rax = t196;

    // 0x141a77abb: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3974;

    // 0x141a77ac6: add rax, r8
    rax = v6002;

    // 0x141a77acd: sub r13, qword ptr [rbp - 0x10]
    r13 = t197;

    // 0x141a77adb: add rax, r13
    rax = t198;

    // 0x141a77ade: imul rax, r15
    rax = t199;

    // 0x141a77ae6: sub rbx, qword ptr [rbp - 8]
    rbx = t200;

    // 0x141a77af4: add rcx, rbx
    rcx = t201;

    // 0x141a77af7: mov rax, qword ptr [rbp - 0x18]
    rax = v4103;

    // 0x141a77afb: imul rcx, rax
    rcx = v6078;

    // 0x141a77b03: sub rbx, rcx
    rbx = t202;

    // 0x141a77b10: add rcx, rbx
    rcx = t203;

    // 0x141a77b13: imul rcx, r15
    rcx = t204;

    // 0x141a77b1b: or r15, rax
    r15 = t205;

    // 0x141a77b28: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4793;

    // 0x141a77b2f: imul r8, rdx
    r8 = t206;

    // 0x141a77b33: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5785;

    // 0x141a77b37: sub r8, rcx
    r8 = t207;

    // 0x141a77b3a: imul r8, r15
    r8 = t208;

    // 0x141a77b3e: add r8, rcx
    r8 = t209;

    // 0x141a77b5c: lea r13, [r8 + rdx]
    r13 = t210;

    // 0x141a77b60: neg r8
    r8 = t211;

    // 0x141a77b63: mov rax, r8
    rax = v6194;

    // 0x141a77b66: sub rax, rdx
    rax = t212;

    // 0x141a77b69: xor rcx, qword ptr [rbp - 0xa8]
    rcx = t213;

    // 0x141a77b70: add rax, rcx
    rax = t214;

    // 0x141a77b73: imul rax, r10
    rax = v6219;

    // 0x141a77b77: add r13, rax
    r13 = t215;

    // 0x141a77b7a: sub r8, rax
    r8 = t216;

    // 0x141a77b81: add r8, r13
    r8 = v6231;

    // 0x141a77b84: mov r10, qword ptr [rbp - 0x58]
    r10 = v6016;

    // 0x141a77b91: mov rax, qword ptr [rbp - 0xe0]
    rax = v4806;

    // 0x141a77b98: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4819;

    // 0x141a77b9f: sub rax, rcx
    rax = t217;

    // 0x141a77ba2: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4140;

    // 0x141a77ba9: imul rax, rdx
    rax = t218;

    // 0x141a77bad: add rax, rcx
    rax = t219;

    // 0x141a77bbf: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4832;

    // 0x141a77bc6: imul rax, rcx
    rax = t220;

    // 0x141a77bca: sub rax, r9
    rax = t221;

    // 0x141a77bcd: imul rax, r15
    rax = t222;

    // 0x141a77bd1: add rax, r9
    rax = t223;

    // 0x141a77bd4: add rcx, rax
    rcx = t224;

    // 0x141a77bd7: neg rax
    rax = t225;

    // 0x141a77bda: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4065;

    // 0x141a77be1: imul rax, rdi
    rax = v6356;

    // 0x141a77be5: add rax, rcx
    rax = t226;

    // 0x141a77c0b: add rcx, rax
    rcx = v6397;

    // 0x141a77c0e: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6405;

    // 0x141a77c13: add r14, rcx
    r14 = v6413;

    // 0x141a77c19: imul rax, qword ptr [rbp - 0x108]
    rax = t227;

    // 0x141a77c21: add rax, r14
    rax = t228;

    // 0x141a77c2c: mov rax, qword ptr [rbp - 0xa8]
    rax = v4847;

    // 0x141a77c33: mov r8, qword ptr [rbp - 0x48]
    r8 = v5314;

    // 0x141a77c37: sub rax, r8
    rax = t229;

    // 0x141a77c3a: imul rax, rdx
    rax = t230;

    // 0x141a77c3e: add rax, r8
    rax = t231;

    // 0x141a77c49: mov rax, qword ptr [rbp - 0x20]
    rax = v4691;

    // 0x141a77c55: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2794;

    // 0x141a77c5c: mov rax, rcx
    rax = v6504;

    // 0x141a77c5f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5371;

    // 0x141a77c63: sub rax, rsi
    rax = t232;

    // 0x141a77c66: imul rax, rdx
    rax = t233;

    // 0x141a77c6a: add rax, rsi
    rax = t234;

    // 0x141a77c75: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4860;

    // 0x141a77c7c: sub rsi, r8
    rsi = t235;

    // 0x141a77c7f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4118;

    // 0x141a77c86: or rdx, r15
    rdx = t236;

    // 0x141a77c89: imul rdx, rsi
    rdx = t237;

    // 0x141a77c8d: sub rcx, r8
    rcx = t238;

    // 0x141a77c90: sub rcx, rdx
    rcx = t239;

    // 0x141a77c93: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v6572;

    // 0x141a77c9b: lea rax, [rdx + r8]
    rax = t240;

    // 0x141a77c9f: sub rsi, rdx
    rsi = t241;

    // 0x141a77ca2: add rax, rcx
    rax = t242;

    // 0x141a77ca5: sub rsi, rcx
    rsi = t243;

    // 0x141a77cb0: add rsi, rax
    rsi = v6594;

    // 0x141a77cc5: add rax, qword ptr [rbp - 0x50]
    rax = t244;

    // 0x141a77cd7: mov r9, qword ptr [rbp - 0x40]
    r9 = v5430;

    // 0x141a77cdb: imul rax, r9
    rax = t245;

    // 0x141a77cdf: mov r8, qword ptr [rbp - 0x30]
    r8 = v4780;

    // 0x141a77ce3: add rax, r8
    rax = t246;

    // 0x141a77ce6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4439;

    // 0x141a77ced: sub rcx, rax
    rcx = t247;

    // 0x141a77cfa: add rsi, rcx
    rsi = t248;

    // 0x141a77cfd: imul rsi, r15
    rsi = t249;

    // 0x141a77d0b: add rcx, rax
    rcx = t250;

    // 0x141a77d0e: add rcx, rsi
    rcx = t251;

    // 0x141a77d29: add rax, qword ptr [rbp - 0x70]
    rax = t252;

    // 0x141a77d3f: imul rax, r9
    rax = t253;

    // 0x141a77d43: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6121;

    // 0x141a77d47: sub rbx, rsi
    rbx = t254;

    // 0x141a77d54: add rcx, rbx
    rcx = t255;

    // 0x141a77d57: imul rcx, rdi
    rcx = v6784;

    // 0x141a77d5b: add rax, rdx
    rax = t256;

    // 0x141a77d5e: add rax, qword ptr [rbp - 0x38]
    rax = t257;

    // 0x141a77d62: add rax, qword ptr [rbp - 8]
    rax = t258;

    // 0x141a77d66: add rax, qword ptr [rbp - 0x78]
    rax = t259;

    // 0x141a77d6a: add rax, rsi
    rax = t260;

    // 0x141a77d6d: add rax, rcx
    rax = t261;

    // 0x141a77d7a: add rcx, rax
    rcx = t262;

    // 0x141a77d7d: add rcx, r10
    rcx = t263;

    // 0x141a77d87: pop rbp
    rbp = v2057;

    // 0x1404459de: mov rsp, r12
    rsp = v5998;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6251;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6301;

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
    r9 = v6370;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6437;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6472;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6491;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6522;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6614;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140081b01: mov rax, rcx
    rax = v6888;

    // 0x140081b0e: mov r9, rcx
    r9 = v6888;

    // 0x140081b11: imul r9, r8
    r9 = t264;

    // 0x140081b15: mov rbx, r9
    rbx = v7016;

    // 0x140081b18: shr rbx, 0x20
    rbx = t265;

    // 0x140081b1c: mov rcx, r9
    rcx = v7016;

    // 0x140081b1f: shr rcx, 0x3c
    rcx = t266;

    // 0x140081b23: shr rbx, cl
    rbx = t267;

    // 0x140081b26: xor rbx, r9
    rbx = t268;

    // 0x140081b29: imul rbx, r8
    rbx = t269;

    // 0x140081b2d: xor rbx, rax
    rbx = t270;

    // 0x140081b42: add rsi, r8
    rsi = v7067;

    // 0x140081b45: mov rdi, qword ptr [rcx]
    rdi = 0x0;

    // 0x140081b52: imul rcx, rbx
    rcx = t271;

    // 0x140081b5d: neg rcx
    rcx = t272;

    // 0x140081b6e: imul rdx, rbx
    rdx = t273;

    // 0x140081b79: neg rdx
    rdx = t274;

    // 0x140081b7c: mov rdx, qword ptr [r8 + rdx]
    rdx = 0x0;

    // 0x140081b8a: imul r9, rbx
    r9 = t275;

    // 0x140081b98: xor r8, rax
    r8 = t276;

    // 0x140081b9b: xor r8, r9
    r8 = t277;

    // 0x140081ba8: and r9, rcx
    r9 = 0x0;

    // 0x140081bab: shr rcx, 0x30
    rcx = 0x0;

    // 0x140081bb9: imul rax, rbx
    rax = t278;

    // 0x140081bc4: sub r10, rax
    r10 = t279;

    // 0x140081bc7: call r10
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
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
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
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
    *(uint8_t*)0x7fff001fee97 = t294;
    *(uint8_t*)0x7fff001fee96 = t295;
    *(uint8_t*)0x7fff001fee95 = t296;
    *(uint8_t*)0x7fff001fee94 = t297;
    *(uint8_t*)0x7fff001fee93 = t298;
    *(uint8_t*)0x7fff001fee92 = t299;
    *(uint8_t*)0x7fff001fee91 = t300;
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
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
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
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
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
    *(uint8_t*)0x7fff001fef2f = t315;
    *(uint8_t*)0x7fff001fef2e = t316;
    *(uint8_t*)0x7fff001fef2d = t317;
    *(uint8_t*)0x7fff001fef2c = t318;
    *(uint8_t*)0x7fff001fef2b = t319;
    *(uint8_t*)0x7fff001fef2a = t320;
    *(uint8_t*)0x7fff001fef29 = t321;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t322;
    *(uint8_t*)0x7fff001fef3e = t323;
    *(uint8_t*)0x7fff001fef3d = t324;
    *(uint8_t*)0x7fff001fef3c = t325;
    *(uint8_t*)0x7fff001fef3b = t326;
    *(uint8_t*)0x7fff001fef3a = t327;
    *(uint8_t*)0x7fff001fef39 = t328;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t329;
    *(uint8_t*)0x7fff001fef46 = t330;
    *(uint8_t*)0x7fff001fef45 = t331;
    *(uint8_t*)0x7fff001fef44 = t332;
    *(uint8_t*)0x7fff001fef43 = t333;
    *(uint8_t*)0x7fff001fef42 = t334;
    *(uint8_t*)0x7fff001fef41 = t335;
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
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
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
    *(uint8_t*)0x7fff001fef97 = t343;
    *(uint8_t*)0x7fff001fef96 = t344;
    *(uint8_t*)0x7fff001fef95 = t345;
    *(uint8_t*)0x7fff001fef94 = t346;
    *(uint8_t*)0x7fff001fef93 = t347;
    *(uint8_t*)0x7fff001fef92 = t348;
    *(uint8_t*)0x7fff001fef91 = t349;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t350;
    *(uint8_t*)0x7fff001fef9e = t351;
    *(uint8_t*)0x7fff001fef9d = t352;
    *(uint8_t*)0x7fff001fef9c = t353;
    *(uint8_t*)0x7fff001fef9b = t354;
    *(uint8_t*)0x7fff001fef9a = t355;
    *(uint8_t*)0x7fff001fef99 = t356;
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
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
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

    // 0x140443cd5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d92ee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d92ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a76ffd: push rbp
    *(uint8_t*)0x7fff001fee37 = t336;
    *(uint8_t*)0x7fff001fee36 = t337;
    *(uint8_t*)0x7fff001fee35 = t338;
    *(uint8_t*)0x7fff001fee34 = t339;
    *(uint8_t*)0x7fff001fee33 = t340;
    *(uint8_t*)0x7fff001fee32 = t341;
    *(uint8_t*)0x7fff001fee31 = t342;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a7703c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x44710e19942bb138;

    // 0x141a77051: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xa7dcd216dd1b424a;

    // 0x141a77057: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2847;

    // 0x141a77065: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xa7dcd216dd1b4249;

    // 0x141a7707a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2887;

    // 0x141a77085: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x141a770a9: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2953;

    // 0x141a770b9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x55be641b678f25c;

    // 0x141a770bf: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2989;

    // 0x141a7712b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t364;
    *(uint8_t*)0x7fff001fee1e = t365;
    *(uint8_t*)0x7fff001fee1d = t366;
    *(uint8_t*)0x7fff001fee1c = t367;
    *(uint8_t*)0x7fff001fee1b = t368;
    *(uint8_t*)0x7fff001fee1a = t369;
    *(uint8_t*)0x7fff001fee19 = t370;
    *(uint64_t*)0x7fff001fee18 = v3113;

    // 0x141a77139: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t371;
    *(uint8_t*)0x7fff001fedae = t372;
    *(uint8_t*)0x7fff001fedad = t373;
    *(uint8_t*)0x7fff001fedac = t374;
    *(uint8_t*)0x7fff001fedab = t375;
    *(uint8_t*)0x7fff001fedaa = t376;
    *(uint8_t*)0x7fff001feda9 = t377;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x141a77165: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t378;
    *(uint8_t*)0x7fff001fedc6 = t379;
    *(uint8_t*)0x7fff001fedc5 = t380;
    *(uint8_t*)0x7fff001fedc4 = t381;
    *(uint8_t*)0x7fff001fedc3 = t382;
    *(uint8_t*)0x7fff001fedc2 = t383;
    *(uint8_t*)0x7fff001fedc1 = t384;
    *(uint64_t*)0x7fff001fedc0 = v3100;

    // 0x141a77176: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t385;
    *(uint8_t*)0x7fff001fee2e = t386;
    *(uint8_t*)0x7fff001fee2d = t387;
    *(uint8_t*)0x7fff001fee2c = t388;
    *(uint8_t*)0x7fff001fee2b = t389;
    *(uint8_t*)0x7fff001fee2a = t390;
    *(uint8_t*)0x7fff001fee29 = t391;
    *(uint64_t*)0x7fff001fee28 = v3213;

    // 0x141a771bb: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3305;

    // 0x141a771c2: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2798;

    // 0x141a77242: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t392;
    *(uint8_t*)0x7fff001fed66 = t393;
    *(uint8_t*)0x7fff001fed65 = t394;
    *(uint8_t*)0x7fff001fed64 = t395;
    *(uint8_t*)0x7fff001fed63 = t396;
    *(uint8_t*)0x7fff001fed62 = t397;
    *(uint8_t*)0x7fff001fed61 = t398;
    *(uint64_t*)0x7fff001fed60 = v3337;

    // 0x141a7726e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t399;
    *(uint8_t*)0x7fff001fedd6 = t400;
    *(uint8_t*)0x7fff001fedd5 = t401;
    *(uint8_t*)0x7fff001fedd4 = t402;
    *(uint8_t*)0x7fff001fedd3 = t403;
    *(uint8_t*)0x7fff001fedd2 = t404;
    *(uint8_t*)0x7fff001fedd1 = t405;
    *(uint64_t*)0x7fff001fedd0 = v3420;

    // 0x141a77282: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2885;

    // 0x141a772ce: cmp r14, rcx
    *(bytes<0>*)<sym> = t406;

    // 0x141a772db: movzx eax, al
    *(bytes<0>*)<sym> = t407;
    *(bytes<0>*)<sym> = t408;

    // 0x141a772de: and r15d, eax
    *(bytes<0>*)<sym> = t409;

    // 0x141a772e1: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t410;
    *(uint8_t*)0x7fff001fed46 = t411;
    *(uint8_t*)0x7fff001fed45 = t412;
    *(uint8_t*)0x7fff001fed44 = t413;
    *(uint8_t*)0x7fff001fed43 = t414;
    *(uint8_t*)0x7fff001fed42 = t415;
    *(uint8_t*)0x7fff001fed41 = t416;
    *(uint64_t*)0x7fff001fed40 = v3653;

    // 0x141a77389: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3782;

    // 0x141a773e8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1009292d20b4cae8;

    // 0x141a773fb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3974;

    // 0x141a7740a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t417;
    *(uint8_t*)0x7fff001fee2e = t418;
    *(uint8_t*)0x7fff001fee2d = t419;
    *(uint8_t*)0x7fff001fee2c = t420;
    *(uint8_t*)0x7fff001fee2b = t421;
    *(uint8_t*)0x7fff001fee2a = t422;
    *(uint8_t*)0x7fff001fee29 = t423;
    *(uint64_t*)0x7fff001fee28 = v3996;

    // 0x141a77429: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4050;

    // 0x141a77436: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4065;

    // 0x141a77443: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t424;
    *(uint8_t*)0x7fff001fed2e = t425;
    *(uint8_t*)0x7fff001fed2d = t426;
    *(uint8_t*)0x7fff001fed2c = t427;
    *(uint8_t*)0x7fff001fed2b = t428;
    *(uint8_t*)0x7fff001fed2a = t429;
    *(uint8_t*)0x7fff001fed29 = t430;
    *(uint64_t*)0x7fff001fed28 = v4085;

    // 0x141a7744e: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4103;

    // 0x141a77452: movzx eax, cl
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x141a77455: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t433;
    *(uint8_t*)0x7fff001fed26 = t434;
    *(uint8_t*)0x7fff001fed25 = t435;
    *(uint8_t*)0x7fff001fed24 = t436;
    *(uint8_t*)0x7fff001fed23 = t437;
    *(uint8_t*)0x7fff001fed22 = t438;
    *(uint8_t*)0x7fff001fed21 = t439;
    *(uint64_t*)0x7fff001fed20 = v4118;

    // 0x141a77465: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t440;
    *(uint8_t*)0x7fff001fed3e = t441;
    *(uint8_t*)0x7fff001fed3d = t442;
    *(uint8_t*)0x7fff001fed3c = t443;
    *(uint8_t*)0x7fff001fed3b = t444;
    *(uint8_t*)0x7fff001fed3a = t445;
    *(uint8_t*)0x7fff001fed39 = t446;
    *(uint64_t*)0x7fff001fed38 = v4140;

    // 0x141a77487: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v4166;

    // 0x141a774bd: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4230;

    // 0x141a774eb: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4290;

    // 0x141a7754d: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xf4;
    *(uint8_t*)0x7fff001fedb6 = 0x2a;
    *(uint8_t*)0x7fff001fedb5 = 0xd0;
    *(uint8_t*)0x7fff001fedb4 = 0xd7;
    *(uint8_t*)0x7fff001fedb3 = 0x72;
    *(uint8_t*)0x7fff001fedb2 = 0x93;
    *(uint8_t*)0x7fff001fedb1 = 0x66;
    *(uint64_t*)0x7fff001fedb0 = v2870;

    // 0x141a77575: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v4439;

    // 0x141a775a0: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xbe;
    *(uint8_t*)0x7fff001fed76 = 0xc7;
    *(uint8_t*)0x7fff001fed75 = 0x27;
    *(uint8_t*)0x7fff001fed74 = 0x31;
    *(uint8_t*)0x7fff001fed73 = 0xd7;
    *(uint8_t*)0x7fff001fed72 = 0x3f;
    *(uint8_t*)0x7fff001fed71 = 0x33;
    *(uint64_t*)0x7fff001fed70 = v4499;

    // 0x141a775c5: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3671;

    // 0x141a77635: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t454;
    *(uint8_t*)0x7fff001fee16 = t455;
    *(uint8_t*)0x7fff001fee15 = t456;
    *(uint8_t*)0x7fff001fee14 = t457;
    *(uint8_t*)0x7fff001fee13 = t458;
    *(uint8_t*)0x7fff001fee12 = t459;
    *(uint8_t*)0x7fff001fee11 = t460;
    *(uint64_t*)0x7fff001fee10 = v4691;

    // 0x141a77667: cmp r14, r13
    *(bytes<0>*)<sym> = v4600;

    // 0x141a7766e: cmp rdx, r13
    *(bytes<0>*)<sym> = v4721;

    // 0x141a77678: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x3e;
    *(uint8_t*)0x7fff001fee06 = 0xa1;
    *(uint8_t*)0x7fff001fee05 = 0x56;
    *(uint8_t*)0x7fff001fee04 = 0x57;
    *(uint8_t*)0x7fff001fee03 = 0x3c;
    *(uint8_t*)0x7fff001fee02 = 0x5b;
    *(uint8_t*)0x7fff001fee01 = 0xd5;
    *(uint64_t*)0x7fff001fee00 = v4780;

    // 0x141a77681: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t461;
    *(uint8_t*)0x7fff001fed9e = t462;
    *(uint8_t*)0x7fff001fed9d = t463;
    *(uint8_t*)0x7fff001fed9c = t464;
    *(uint8_t*)0x7fff001fed9b = t465;
    *(uint8_t*)0x7fff001fed9a = t466;
    *(uint8_t*)0x7fff001fed99 = t467;
    *(uint64_t*)0x7fff001fed98 = v4793;

    // 0x141a7768d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t468;
    *(uint8_t*)0x7fff001fed56 = t469;
    *(uint8_t*)0x7fff001fed55 = t470;
    *(uint8_t*)0x7fff001fed54 = t471;
    *(uint8_t*)0x7fff001fed53 = t472;
    *(uint8_t*)0x7fff001fed52 = t473;
    *(uint8_t*)0x7fff001fed51 = t474;
    *(uint64_t*)0x7fff001fed50 = v4806;

    // 0x141a7769c: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t475;
    *(uint8_t*)0x7fff001fed5e = t476;
    *(uint8_t*)0x7fff001fed5d = t477;
    *(uint8_t*)0x7fff001fed5c = t478;
    *(uint8_t*)0x7fff001fed5b = t479;
    *(uint8_t*)0x7fff001fed5a = t480;
    *(uint8_t*)0x7fff001fed59 = t481;
    *(uint64_t*)0x7fff001fed58 = v4819;

    // 0x141a776ab: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t482;
    *(uint8_t*)0x7fff001fed96 = t483;
    *(uint8_t*)0x7fff001fed95 = t484;
    *(uint8_t*)0x7fff001fed94 = t485;
    *(uint8_t*)0x7fff001fed93 = t486;
    *(uint8_t*)0x7fff001fed92 = t487;
    *(uint8_t*)0x7fff001fed91 = t488;
    *(uint64_t*)0x7fff001fed90 = v4832;

    // 0x141a776c2: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t489;
    *(uint8_t*)0x7fff001fed8e = t490;
    *(uint8_t*)0x7fff001fed8d = t491;
    *(uint8_t*)0x7fff001fed8c = t492;
    *(uint8_t*)0x7fff001fed8b = t493;
    *(uint8_t*)0x7fff001fed8a = t494;
    *(uint8_t*)0x7fff001fed89 = t495;
    *(uint64_t*)0x7fff001fed88 = v4847;

    // 0x141a776d1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t496;
    *(uint8_t*)0x7fff001fed4e = t497;
    *(uint8_t*)0x7fff001fed4d = t498;
    *(uint8_t*)0x7fff001fed4c = t499;
    *(uint8_t*)0x7fff001fed4b = t500;
    *(uint8_t*)0x7fff001fed4a = t501;
    *(uint8_t*)0x7fff001fed49 = t502;
    *(uint64_t*)0x7fff001fed48 = v4860;

    // 0x141a776ed: mov dword ptr [rdx + rdi], r12d
    *(uint8_t*)0x7fff001fed1b = t503;
    *(uint8_t*)0x7fff001fed1a = t504;
    *(uint8_t*)0x7fff001fed19 = t505;
    *(uint8_t*)0x7fff001fed18 = t506;
    *(uint32_t*)0x7fff001fed18 = t507;

    // 0x141a77702: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a7782d: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t508;
    *(uint8_t*)0x7fff001fede6 = t509;
    *(uint8_t*)0x7fff001fede5 = t510;
    *(uint8_t*)0x7fff001fede4 = t511;
    *(uint8_t*)0x7fff001fede3 = t512;
    *(uint8_t*)0x7fff001fede2 = t513;
    *(uint8_t*)0x7fff001fede1 = t514;
    *(uint64_t*)0x7fff001fede0 = v5260;

    // 0x141a77851: mov r11d, dword ptr [rcx + rdx]
    *(bytes<0>*)<sym> = t507;

    // 0x141a77863: mov ecx, dword ptr [rcx + rdx]
    *(bytes<0>*)<sym> = t507;

    // 0x141a77866: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t515;
    *(uint8_t*)0x7fff001fedee = t516;
    *(uint8_t*)0x7fff001feded = t517;
    *(uint8_t*)0x7fff001fedec = t518;
    *(uint8_t*)0x7fff001fedeb = t503;
    *(uint8_t*)0x7fff001fedea = t504;
    *(uint8_t*)0x7fff001fede9 = t505;
    *(uint64_t*)0x7fff001fede8 = v5314;

    // 0x141a778a0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = v4880;
    *(uint8_t*)0x7fff001fee0a = v4881;
    *(uint8_t*)0x7fff001fee09 = v4882;
    *(uint64_t*)0x7fff001fee08 = v5371;

    // 0x141a778ab: mov qword ptr [rbx + rcx], r14
    *(uint8_t*)0x7fff001ff00f = t519;
    *(uint8_t*)0x7fff001ff00e = t520;
    *(uint8_t*)0x7fff001ff00d = t521;
    *(uint8_t*)0x7fff001ff00c = t522;
    *(uint8_t*)0x7fff001ff00b = t523;
    *(uint8_t*)0x7fff001ff00a = t524;
    *(uint8_t*)0x7fff001ff009 = t525;
    *(uint64_t*)0x7fff001ff008 = v5012;

    // 0x141a778c3: cmp r8, rcx
    *(bytes<0>*)<sym> = t526;

    // 0x141a778ce: and ecx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x141a778d7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t528;
    *(uint8_t*)0x7fff001fedf6 = t529;
    *(uint8_t*)0x7fff001fedf5 = t530;
    *(uint8_t*)0x7fff001fedf4 = t531;
    *(uint8_t*)0x7fff001fedf3 = t532;
    *(uint8_t*)0x7fff001fedf2 = t533;
    *(uint8_t*)0x7fff001fedf1 = t534;
    *(uint64_t*)0x7fff001fedf0 = v5430;

    // 0x141a778f9: cmp qword ptr [rbp - 8], 0
    *(bytes<0>*)<sym> = v3996;

    // 0x141a77903: movzx edx, dl
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x141a7792c: and ecx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x141a779ca: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t538;
    *(uint8_t*)0x7fff001fedfe = t539;
    *(uint8_t*)0x7fff001fedfd = t540;
    *(uint8_t*)0x7fff001fedfc = t541;
    *(uint8_t*)0x7fff001fedfb = t542;
    *(uint8_t*)0x7fff001fedfa = t543;
    *(uint8_t*)0x7fff001fedf9 = t544;
    *(uint64_t*)0x7fff001fedf8 = v5722;

    // 0x141a779e2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t545;
    *(uint8_t*)0x7fff001fee2e = t546;
    *(uint8_t*)0x7fff001fee2d = t547;
    *(uint8_t*)0x7fff001fee2c = t548;
    *(uint8_t*)0x7fff001fee2b = t549;
    *(uint8_t*)0x7fff001fee2a = t550;
    *(uint8_t*)0x7fff001fee29 = t551;
    *(uint64_t*)0x7fff001fee28 = v5755;

    // 0x141a779f4: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t552;
    *(uint8_t*)0x7fff001fedd6 = t553;
    *(uint8_t*)0x7fff001fedd5 = t554;
    *(uint8_t*)0x7fff001fedd4 = t555;
    *(uint8_t*)0x7fff001fedd3 = t556;
    *(uint8_t*)0x7fff001fedd2 = t557;
    *(uint8_t*)0x7fff001fedd1 = t558;
    *(uint64_t*)0x7fff001fedd0 = v5785;

    // 0x141a779f8: mov r9d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t507;

    // 0x141a77ac9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t559;
    *(uint8_t*)0x7fff001fedde = t560;
    *(uint8_t*)0x7fff001feddd = t561;
    *(uint8_t*)0x7fff001feddc = t562;
    *(uint8_t*)0x7fff001feddb = t563;
    *(uint8_t*)0x7fff001fedda = t564;
    *(uint8_t*)0x7fff001fedd9 = t565;
    *(uint64_t*)0x7fff001fedd8 = v6016;

    // 0x141a77ae2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t566;
    *(uint8_t*)0x7fff001fedc6 = t567;
    *(uint8_t*)0x7fff001fedc5 = t568;
    *(uint8_t*)0x7fff001fedc4 = t569;
    *(uint8_t*)0x7fff001fedc3 = t570;
    *(uint8_t*)0x7fff001fedc2 = t571;
    *(uint8_t*)0x7fff001fedc1 = t572;
    *(uint64_t*)0x7fff001fedc0 = v6053;

    // 0x141a77aff: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t573;
    *(uint8_t*)0x7fff001fedbe = t574;
    *(uint8_t*)0x7fff001fedbd = t575;
    *(uint8_t*)0x7fff001fedbc = t576;
    *(uint8_t*)0x7fff001fedbb = t577;
    *(uint8_t*)0x7fff001fedba = t578;
    *(uint8_t*)0x7fff001fedb9 = t579;
    *(uint64_t*)0x7fff001fedb8 = v6088;

    // 0x141a77b17: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t580;
    *(uint8_t*)0x7fff001fedce = t581;
    *(uint8_t*)0x7fff001fedcd = t582;
    *(uint8_t*)0x7fff001fedcc = t583;
    *(uint8_t*)0x7fff001fedcb = t584;
    *(uint8_t*)0x7fff001fedca = t585;
    *(uint8_t*)0x7fff001fedc9 = t586;
    *(uint64_t*)0x7fff001fedc8 = v6121;

    // 0x141a77b88: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t587;
    *(uint8_t*)0x7fff001fee46 = t588;
    *(uint8_t*)0x7fff001fee45 = t589;
    *(uint8_t*)0x7fff001fee44 = t590;
    *(uint8_t*)0x7fff001fee43 = t591;
    *(uint8_t*)0x7fff001fee42 = t592;
    *(uint8_t*)0x7fff001fee41 = t593;
    *(uint64_t*)0x7fff001fee40 = v6259;

    // 0x141a77b8c: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t594;
    *(uint8_t*)0x7fff001fee4e = t595;
    *(uint8_t*)0x7fff001fee4d = t596;
    *(uint8_t*)0x7fff001fee4c = t597;
    *(uint8_t*)0x7fff001fee4b = t598;
    *(uint8_t*)0x7fff001fee4a = t599;
    *(uint8_t*)0x7fff001fee49 = t600;
    *(uint64_t*)0x7fff001fee48 = v6251;

    // 0x141a77bb0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t601;
    *(uint8_t*)0x7fff001fee76 = t602;
    *(uint8_t*)0x7fff001fee75 = t603;
    *(uint8_t*)0x7fff001fee74 = t604;
    *(uint8_t*)0x7fff001fee73 = t605;
    *(uint8_t*)0x7fff001fee72 = t606;
    *(uint8_t*)0x7fff001fee71 = t607;
    *(uint64_t*)0x7fff001fee70 = v6301;

    // 0x141a77be8: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t608;
    *(uint8_t*)0x7fff001fef2e = t609;
    *(uint8_t*)0x7fff001fef2d = t610;
    *(uint8_t*)0x7fff001fef2c = t611;
    *(uint8_t*)0x7fff001fef2b = t612;
    *(uint8_t*)0x7fff001fef2a = t613;
    *(uint8_t*)0x7fff001fef29 = t614;
    *(uint64_t*)0x7fff001fef28 = v6370;

    // 0x141a77c24: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t615;
    *(uint8_t*)0x7fff001fef36 = t616;
    *(uint8_t*)0x7fff001fef35 = t617;
    *(uint8_t*)0x7fff001fef34 = t618;
    *(uint8_t*)0x7fff001fef33 = t619;
    *(uint8_t*)0x7fff001fef32 = t620;
    *(uint8_t*)0x7fff001fef31 = t621;
    *(uint64_t*)0x7fff001fef30 = v6437;

    // 0x141a77c41: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t622;
    *(uint8_t*)0x7fff001fef46 = t623;
    *(uint8_t*)0x7fff001fef45 = t624;
    *(uint8_t*)0x7fff001fef44 = t625;
    *(uint8_t*)0x7fff001fef43 = t626;
    *(uint8_t*)0x7fff001fef42 = t627;
    *(uint8_t*)0x7fff001fef41 = t628;
    *(uint64_t*)0x7fff001fef40 = v6472;

    // 0x141a77c4d: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t629;
    *(uint8_t*)0x7fff001fef66 = t630;
    *(uint8_t*)0x7fff001fef65 = t631;
    *(uint8_t*)0x7fff001fef64 = t632;
    *(uint8_t*)0x7fff001fef63 = t633;
    *(uint8_t*)0x7fff001fef62 = t634;
    *(uint8_t*)0x7fff001fef61 = t635;
    *(uint64_t*)0x7fff001fef60 = v6491;

    // 0x141a77c6d: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t636;
    *(uint8_t*)0x7fff001fef9e = t637;
    *(uint8_t*)0x7fff001fef9d = t638;
    *(uint8_t*)0x7fff001fef9c = t639;
    *(uint8_t*)0x7fff001fef9b = t640;
    *(uint8_t*)0x7fff001fef9a = t641;
    *(uint8_t*)0x7fff001fef99 = t642;
    *(uint64_t*)0x7fff001fef98 = v6522;

    // 0x141a77cb3: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
    *(uint64_t*)0x7fff001fefb0 = v6614;

    // 0x141a77d11: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t650;
    *(uint8_t*)0x7fff001fefde = t651;
    *(uint8_t*)0x7fff001fefdd = t652;
    *(uint8_t*)0x7fff001fefdc = t653;
    *(uint8_t*)0x7fff001fefdb = t654;
    *(uint8_t*)0x7fff001fefda = t655;
    *(uint8_t*)0x7fff001fefd9 = t656;
    *(uint64_t*)0x7fff001fefd8 = v6710;

    // 0x141a77d2d: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t657;
    *(uint8_t*)0x7fff001fefe6 = t658;
    *(uint8_t*)0x7fff001fefe5 = t659;
    *(uint8_t*)0x7fff001fefe4 = t660;
    *(uint8_t*)0x7fff001fefe3 = t661;
    *(uint8_t*)0x7fff001fefe2 = t662;
    *(uint8_t*)0x7fff001fefe1 = t663;
    *(uint64_t*)0x7fff001fefe0 = v6747;

    // 0x1404459e1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x1404459e6;

    // 0x1404459ee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1404459f2;

    // 0x140081afa: push rsi
    *(uint8_t*)0x7fff001feff7 = t664;
    *(uint8_t*)0x7fff001feff6 = t665;
    *(uint8_t*)0x7fff001feff5 = t666;
    *(uint8_t*)0x7fff001feff4 = t667;
    *(uint8_t*)0x7fff001feff3 = t668;
    *(uint8_t*)0x7fff001feff2 = t669;
    *(uint8_t*)0x7fff001feff1 = t670;
    *(uint64_t*)0x7fff001feff0 = v6908;

    // 0x140081afb: push rdi
    *(uint8_t*)0x7fff001fefef = t671;
    *(uint8_t*)0x7fff001fefee = t672;
    *(uint8_t*)0x7fff001fefed = t673;
    *(uint8_t*)0x7fff001fefec = t674;
    *(uint8_t*)0x7fff001fefeb = t675;
    *(uint8_t*)0x7fff001fefea = t676;
    *(uint8_t*)0x7fff001fefe9 = t677;
    *(uint64_t*)0x7fff001fefe8 = v6940;

    // 0x140081afc: push rbx
    *(uint8_t*)0x7fff001fefe7 = t678;
    *(uint8_t*)0x7fff001fefe6 = t679;
    *(uint8_t*)0x7fff001fefe5 = t680;
    *(uint8_t*)0x7fff001fefe4 = t681;
    *(uint8_t*)0x7fff001fefe3 = t682;
    *(uint8_t*)0x7fff001fefe2 = t683;
    *(uint8_t*)0x7fff001fefe1 = t684;
    *(uint64_t*)0x7fff001fefe0 = v6938;

    // 0x140081bc7: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0x1b;
    *(uint64_t*)0x7fff001fefb8 = 0x140081bca;

    // 0xd616189bfbd73018: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t685;
    *(uint8_t*)0x17fcd831280afe94 = t685;

    // 0xd616189bfbd7301a: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t686;
    *(uint8_t*)0x17fcd831280afe94 = t686;

    // 0xd616189bfbd7301c: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t687;
    *(uint8_t*)0x17fcd831280afe94 = t687;

    // 0xd616189bfbd7301e: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t688;
    *(uint8_t*)0x17fcd831280afe94 = t688;

    // 0xd616189bfbd73020: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t689;
    *(uint8_t*)0x17fcd831280afe94 = t689;

    // 0xd616189bfbd73022: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t690;
    *(uint8_t*)0x17fcd831280afe94 = t690;

    // 0xd616189bfbd73024: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t691;
    *(uint8_t*)0x17fcd831280afe94 = t691;

    // 0xd616189bfbd73026: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t692;
    *(uint8_t*)0x17fcd831280afe94 = t692;

    // 0xd616189bfbd73028: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t693;
    *(uint8_t*)0x17fcd831280afe94 = t693;

    // 0xd616189bfbd7302a: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t694;
    *(uint8_t*)0x17fcd831280afe94 = t694;

    // 0xd616189bfbd7302c: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t695;
    *(uint8_t*)0x17fcd831280afe94 = t695;

    // 0xd616189bfbd7302e: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t696;
    *(uint8_t*)0x17fcd831280afe94 = t696;

    // 0xd616189bfbd73030: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t697;
    *(uint8_t*)0x17fcd831280afe94 = t697;

    // 0xd616189bfbd73032: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t698;
    *(uint8_t*)0x17fcd831280afe94 = t698;

    // 0xd616189bfbd73034: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t699;
    *(uint8_t*)0x17fcd831280afe94 = t699;

    // 0xd616189bfbd73036: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t700;
    *(uint8_t*)0x17fcd831280afe94 = t700;

    // 0xd616189bfbd73038: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t701;
    *(uint8_t*)0x17fcd831280afe94 = t701;

    // 0xd616189bfbd7303a: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t702;
    *(uint8_t*)0x17fcd831280afe94 = t702;

    // 0xd616189bfbd7303c: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t703;
    *(uint8_t*)0x17fcd831280afe94 = t703;

    // 0xd616189bfbd7303e: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t704;
    *(uint8_t*)0x17fcd831280afe94 = t704;

    // 0xd616189bfbd73040: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t705;
    *(uint8_t*)0x17fcd831280afe94 = t705;

    // 0xd616189bfbd73042: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t706;
    *(uint8_t*)0x17fcd831280afe94 = t706;

    // 0xd616189bfbd73044: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t707;
    *(uint8_t*)0x17fcd831280afe94 = t707;

    // 0xd616189bfbd73046: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t708;
    *(uint8_t*)0x17fcd831280afe94 = t708;

    // 0xd616189bfbd73048: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t709;
    *(uint8_t*)0x17fcd831280afe94 = t709;

    // 0xd616189bfbd7304a: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t710;
    *(uint8_t*)0x17fcd831280afe94 = t710;

    // 0xd616189bfbd7304c: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t711;
    *(uint8_t*)0x17fcd831280afe94 = t711;

    // 0xd616189bfbd7304e: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t712;
    *(uint8_t*)0x17fcd831280afe94 = t712;

    // 0xd616189bfbd73050: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t713;
    *(uint8_t*)0x17fcd831280afe94 = t713;

    // 0xd616189bfbd73052: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t714;
    *(uint8_t*)0x17fcd831280afe94 = t714;

    // 0xd616189bfbd73054: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t715;
    *(uint8_t*)0x17fcd831280afe94 = t715;

    // 0xd616189bfbd73056: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t716;
    *(uint8_t*)0x17fcd831280afe94 = t716;

    // 0xd616189bfbd73058: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t717;
    *(uint8_t*)0x17fcd831280afe94 = t717;

    // 0xd616189bfbd7305a: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t718;
    *(uint8_t*)0x17fcd831280afe94 = t718;

    // 0xd616189bfbd7305c: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t719;
    *(uint8_t*)0x17fcd831280afe94 = t719;

    // 0xd616189bfbd7305e: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t720;
    *(uint8_t*)0x17fcd831280afe94 = t720;

    // 0xd616189bfbd73060: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t721;
    *(uint8_t*)0x17fcd831280afe94 = t721;

    // 0xd616189bfbd73062: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t722;
    *(uint8_t*)0x17fcd831280afe94 = t722;

    // 0xd616189bfbd73064: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t723;
    *(uint8_t*)0x17fcd831280afe94 = t723;

    // 0xd616189bfbd73066: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t724;
    *(uint8_t*)0x17fcd831280afe94 = t724;

    // 0xd616189bfbd73068: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t725;
    *(uint8_t*)0x17fcd831280afe94 = t725;

    // 0xd616189bfbd7306a: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t726;
    *(uint8_t*)0x17fcd831280afe94 = t726;

    // 0xd616189bfbd7306c: add byte ptr [rax], al
    *(uint8_t*)0x17fcd831280afe94 = t727;
    *(uint8_t*)0x17fcd831280afe94 = t727;
```
