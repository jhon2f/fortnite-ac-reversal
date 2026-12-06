# Devirtualized pseudocode — chain driver_1403ba054

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ba054` |
| seed | `0x2f04495eab6ff711` |
| insns_emulated | `3244` |
| expected_insns | `1049` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafddc7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 968 |
| raw mem_writes | 5577 |
| stmts after lifting | 2363 |
| constant-only writes before fold | 1326 |
| constant-only writes after fold  | 1326 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 646 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.00 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafddc9
```

## CSE common sub-expressions

```
    t1 = (v3037 ^ v3033)
    t2 = (v3039 * v3033)
    t3 = (v3050 >> 0x3c)
    t4 = (v3059 >> 0x20)
    t5 = (v3061 >> (zext<64>(extract<7:0>(v3052)) & 0x3f))
    t6 = (v3068 ^ v3046)
    t7 = (v3084 ^ v3082)
    t8 = (v3086 * v3082)
    t9 = (v3097 >> 0x3c)
   t10 = (v3106 >> 0x20)
   t11 = (v3108 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t12 = (v3075 * v3033)
   t13 = (v3115 ^ v3093)
   t14 = (v3126 * v3082)
   t15 = (v3122 ^ v3133)
   t16 = (v3146 ^ v3144)
   t17 = (v3161 * v3144)
   t18 = (v3172 >> 0x3c)
   t19 = (v3181 >> 0x20)
   t20 = (v3183 >> (zext<64>(extract<7:0>(v3174)) & 0x3f))
   t21 = (v3197 ^ v3137)
   t22 = (v3190 ^ v3168)
   t23 = (v3217 * v3144)
   t24 = (v3224 ^ v3133)
   t25 = (v3246 ^ v3228)
   t26 = (v3268 ^ v3266)
   t27 = (v3270 * v3266)
   t28 = (v3281 >> 0x3c)
   t29 = (v3290 >> 0x20)
   t30 = (v3292 >> (zext<64>(extract<7:0>(v3283)) & 0x3f))
   t31 = (v3299 ^ v3277)
   t32 = (v3306 * v3266)
   t33 = (v3313 ^ v3133)
   t34 = (v3324 ^ v3317)
   t35 = (v3389 ^ v3387)
   t36 = (v3391 * v3387)
   t37 = (v3402 >> 0x3c)
   t38 = (v3411 >> 0x20)
   t39 = (v3413 >> (zext<64>(extract<7:0>(v3404)) & 0x3f))
   t40 = (v3429 ^ v3427)
   t41 = (v3431 * v3427)
   t42 = (v3442 >> 0x3c)
   t43 = (v3451 >> 0x20)
   t44 = (v3453 >> (zext<64>(extract<7:0>(v3444)) & 0x3f))
   t45 = (v3420 ^ v3398)
   t46 = (v3467 * v3387)
   t47 = (v3460 ^ v3438)
   t48 = (v3478 * v3427)
   t49 = (v3485 ^ v3474)
   t50 = (v3496 ^ v3489)
   t51 = (v3518 ^ v3505)
   t52 = (v3520 * v3505)
   t53 = (v3531 >> 0x3c)
   t54 = (v3540 >> 0x20)
   t55 = (v3542 >> (zext<64>(extract<7:0>(v3533)) & 0x3f))
   t56 = (v3549 ^ v3527)
   t57 = (v3556 * v3505)
   t58 = (v3563 ^ v3474)
   t59 = (v3585 ^ v3567)
   t60 = (v3385 ^ v3594)
   t61 = (v3596 * v3594)
   t62 = (v3607 >> 0x3c)
   t63 = (v3616 >> 0x20)
   t64 = (v3618 >> (zext<64>(extract<7:0>(v3609)) & 0x3f))
   t65 = (v3587 | v3498)
   t66 = (v3625 ^ v3603)
   t67 = (v3639 * v3594)
   t68 = (v3646 ^ v3474)
   t69 = (v3657 ^ v3650)
   t70 = (v3659 | v3632)
   t71 = concat(0x0, ((v3682 == 1) ? 0x1 : 0x0))
   t72 = (v3326 | v3199)
   t73 = (v3746 | v3248)
   t74 = concat(0x531c78, ((v3758 == 0) ? 0x1 : 0x0))
   t75 = concat(0x531c78, (((v3758 == 0) ? 0x1 : 0x0) | 0x1))
   t76 = concat(0x531c78, ((((v3758 == 0) ? 0x1 : 0x0) | 0x1) & 0x13))
   t77 = zext<?>(v3777)
   t78 = (v3798 * v3780)
   t79 = (v3804 + v3800)
   t80 = (v3814 * v2057)
   t81 = (v4930 ^ v4926)
   t82 = (v4932 * v4926)
   t83 = (v4943 >> 0x3c)
   t84 = (v4952 >> 0x20)
   t85 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
   t86 = (v4961 ^ v4939)
   t87 = (v4978 * v4926)
   t88 = (v4991 ^ v4989)
   t89 = (v4993 * v4989)
   t90 = (v5004 >> 0x3c)
   t91 = (v5013 >> 0x20)
   t92 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t93 = (v5022 ^ v5000)
   t94 = (v5038 ^ v5036)
   t95 = (v5040 * v5036)
   t96 = (v5051 >> 0x3c)
   t97 = (v5060 >> 0x20)
   t98 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
   t99 = (v5029 * v4989)
  t100 = (v5069 ^ v5047)
  t101 = (v5080 * v5036)
  t102 = (v5087 ^ v5076)
  t103 = (v5100 ^ v5098)
  t104 = (v5102 * v5098)
  t105 = (v5113 >> 0x3c)
  t106 = (v5122 >> 0x20)
  t107 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
  t108 = (v5138 ^ v5091)
  t109 = (v5131 ^ v5109)
  t110 = (v5147 * v5098)
  t111 = (v5154 ^ v5076)
  t112 = (v5165 ^ v5158)
  t113 = (v4985 ^ v5076)
  t114 = (v5217 + v5199)
  t115 = (v5167 | v5140)
  t116 = concat(0x0, ((v5239 == 1) ? 0x1 : 0x0))
  t117 = (v5245 ^ v5243)
  t118 = (v5247 * v5243)
  t119 = (v5258 >> 0x3c)
  t120 = (v5267 >> 0x20)
  t121 = (v5269 >> (zext<64>(extract<7:0>(v5260)) & 0x3f))
  t122 = (v5276 ^ v5254)
  t123 = (v5283 * v5243)
  t124 = (v5290 ^ v5076)
  t125 = concat(0x0, ((v5316 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5526)
  t127 = (v5219 * v5527)
  t128 = (v5633 - v5607)
  t129 = (v5999 - v5991)
  t130 = (v6009 + v6001)
  t131 = (v6042 | v3199)
  t132 = (v6062 - v6034)
  t133 = (v6044 | v3326)
  t134 = concat(0x0, ((v6090 == 1) ? 0x1 : 0x0))
  t135 = (v6107 ^ v6105)
  t136 = (v6109 * v6105)
  t137 = (v6120 >> 0x3c)
  t138 = (v6129 >> 0x20)
  t139 = (v6131 >> (zext<64>(extract<7:0>(v6122)) & 0x3f))
  t140 = (v6138 ^ v6116)
  t141 = (v6145 * v6105)
  t142 = (v6152 ^ v3133)
  t143 = (v6174 - v6034)
  t144 = (v6192 + v6184)
  t145 = (v6204 ^ v6202)
  t146 = (v6206 * v6202)
  t147 = (v6217 >> 0x3c)
  t148 = (v6226 >> 0x20)
  t149 = (v6228 >> (zext<64>(extract<7:0>(v6219)) & 0x3f))
  t150 = (v6235 ^ v6213)
  t151 = (v6242 * v6202)
  t152 = (v6249 ^ v3474)
  t153 = zext<?>(v6260)
  t154 = (v6253 - v6034)
  t155 = (v6310 - v6278)
  t156 = (v6334 + v6326)
  t157 = (v6278 + v5320)
  t158 = (v6360 + v6352)
  t159 = (v6446 * v6448)
  t160 = (v6448 - v6439)
  t161 = (v6488 * v5527)
  t162 = (v6439 + v6490)
  t163 = -(v6494)
  t164 = (v6454 - v6514)
  t165 = (v6450 - v6494)
  t166 = (v6667 - v6669)
  t167 = (v6756 + v6669)
  t168 = (v6824 * v3780)
  t169 = (v6830 + v6826)
  t170 = (v6832 * v3935)
  t171 = (v7228 * v5527)
  t172 = (v7236 + v7226)
  t173 = (v7252 - v7240)
  t174 = (v7267 + v7259)
  t175 = -(v7240)
  t176 = (v7427 - v7429)
  t177 = zext<?>(v7560)
  t178 = (v7788 - v7786)
  t179 = (v7798 + v7790)
  t180 = (v7814 * v7816)
  t181 = (v7822 + v7818)
  t182 = (v7846 + v7838)
  t183 = -(v7867)
  t184 = (v7883 * v7867)
  t185 = (v7962 - v7954)
  t186 = (v7976 - v7954)
  t187 = (v7996 + v7994)
  t188 = (v7954 + v5320)
  t189 = (v8026 + v8018)
  t190 = (v8055 * v7816)
  t191 = (v8069 + v8061)
  t192 = (v8091 + v8083)
  t193 = (v8057 + v2809)
  t194 = (v8145 + v8137)
  t195 = (v8147 + v6376)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v3035)
  t281 = extract<55:48>(v3035)
  t282 = extract<47:40>(v3035)
  t283 = extract<39:32>(v3035)
  t284 = extract<31:24>(v3035)
  t285 = extract<23:16>(v3035)
  t286 = extract<15:8>(v3035)
  t287 = extract<63:56>(v3199)
  t288 = extract<55:48>(v3199)
  t289 = extract<47:40>(v3199)
  t290 = extract<39:32>(v3199)
  t291 = extract<31:24>(v3199)
  t292 = extract<23:16>(v3199)
  t293 = extract<15:8>(v3199)
  t294 = extract<63:56>(v3133)
  t295 = extract<55:48>(v3133)
  t296 = extract<47:40>(v3133)
  t297 = extract<39:32>(v3133)
  t298 = extract<31:24>(v3133)
  t299 = extract<23:16>(v3133)
  t300 = extract<15:8>(v3133)
  t301 = extract<63:56>(v3248)
  t302 = extract<55:48>(v3248)
  t303 = extract<47:40>(v3248)
  t304 = extract<39:32>(v3248)
  t305 = extract<31:24>(v3248)
  t306 = extract<23:16>(v3248)
  t307 = extract<15:8>(v3248)
  t308 = extract<63:56>(v3326)
  t309 = extract<55:48>(v3326)
  t310 = extract<47:40>(v3326)
  t311 = extract<39:32>(v3326)
  t312 = extract<31:24>(v3326)
  t313 = extract<23:16>(v3326)
  t314 = extract<15:8>(v3326)
  t315 = extract<63:56>(v3385)
  t316 = extract<55:48>(v3385)
  t317 = extract<47:40>(v3385)
  t318 = extract<39:32>(v3385)
  t319 = extract<31:24>(v3385)
  t320 = extract<23:16>(v3385)
  t321 = extract<15:8>(v3385)
  t322 = extract<63:56>(v3474)
  t323 = extract<55:48>(v3474)
  t324 = extract<47:40>(v3474)
  t325 = extract<39:32>(v3474)
  t326 = extract<31:24>(v3474)
  t327 = extract<23:16>(v3474)
  t328 = extract<15:8>(v3474)
  t329 = ((((v3758 == 0) ? 0x1 : 0x0) | 0x1) & 0x13)
  t330 = zext<?>(v3776)
  t331 = extract<63:56>(v3780)
  t332 = extract<55:48>(v3780)
  t333 = extract<47:40>(v3780)
  t334 = extract<39:32>(v3780)
  t335 = extract<31:24>(v3777)
  t336 = extract<23:16>(v3777)
  t337 = extract<15:8>(v3777)
  t338 = extract<63:56>(v4051)
  t339 = extract<55:48>(v4051)
  t340 = extract<47:40>(v4051)
  t341 = extract<39:32>(v4051)
  t342 = extract<31:24>(v4051)
  t343 = extract<23:16>(v4051)
  t344 = extract<15:8>(v4051)
  t345 = extract<63:56>(v5199)
  t346 = extract<55:48>(v5199)
  t347 = extract<47:40>(v5199)
  t348 = extract<39:32>(v5199)
  t349 = extract<31:24>(v5199)
  t350 = extract<23:16>(v5199)
  t351 = extract<15:8>(v5199)
  t352 = (v5294 - v5301)
  t353 = extract<63:56>(v5333)
  t354 = extract<55:48>(v5333)
  t355 = extract<47:40>(v5333)
  t356 = extract<39:32>(v5333)
  t357 = extract<31:24>(v5333)
  t358 = extract<23:16>(v5333)
  t359 = extract<15:8>(v5333)
  t360 = extract<63:56>(v5346)
  t361 = extract<55:48>(v5346)
  t362 = extract<47:40>(v5346)
  t363 = extract<39:32>(v5346)
  t364 = extract<31:24>(v5346)
  t365 = extract<23:16>(v5346)
  t366 = extract<15:8>(v5346)
  t367 = extract<63:56>(v5372)
  t368 = extract<55:48>(v5372)
  t369 = extract<47:40>(v5372)
  t370 = extract<39:32>(v5372)
  t371 = extract<31:24>(v5372)
  t372 = extract<23:16>(v5372)
  t373 = extract<15:8>(v5372)
  t374 = extract<63:56>(v5385)
  t375 = extract<55:48>(v5385)
  t376 = extract<47:40>(v5385)
  t377 = extract<39:32>(v5385)
  t378 = extract<31:24>(v5385)
  t379 = extract<23:16>(v5385)
  t380 = extract<15:8>(v5385)
  t381 = extract<63:56>(v5398)
  t382 = extract<55:48>(v5398)
  t383 = extract<47:40>(v5398)
  t384 = extract<39:32>(v5398)
  t385 = extract<31:24>(v5398)
  t386 = extract<23:16>(v5398)
  t387 = extract<15:8>(v5398)
  t388 = extract<63:56>(v5411)
  t389 = extract<55:48>(v5411)
  t390 = extract<47:40>(v5411)
  t391 = extract<39:32>(v5411)
  t392 = extract<31:24>(v5411)
  t393 = extract<23:16>(v5411)
  t394 = extract<15:8>(v5411)
  t395 = extract<63:56>(v5450)
  t396 = extract<55:48>(v5450)
  t397 = extract<47:40>(v5450)
  t398 = extract<39:32>(v5450)
  t399 = extract<31:24>(v5450)
  t400 = extract<23:16>(v5450)
  t401 = extract<15:8>(v5450)
  t402 = (extract<31:0>(v5484) & extract<31:0>(v5241))
  t403 = extract<63:56>(v5527)
  t404 = extract<55:48>(v5527)
  t405 = extract<47:40>(v5527)
  t406 = extract<39:32>(v5527)
  t407 = extract<31:24>(v5526)
  t408 = extract<23:16>(v5526)
  t409 = extract<15:8>(v5526)
  t410 = extract<63:56>(v6156)
  t411 = extract<55:48>(v6156)
  t412 = extract<47:40>(v6156)
  t413 = extract<39:32>(v6156)
  t414 = extract<31:24>(v6156)
  t415 = extract<23:16>(v6156)
  t416 = extract<15:8>(v6156)
  t417 = extract<31:0>(v6092)
  t418 = extract<63:56>(v6376)
  t419 = extract<55:48>(v6376)
  t420 = extract<47:40>(v6376)
  t421 = extract<39:32>(v6376)
  t422 = extract<31:24>(v6376)
  t423 = extract<23:16>(v6376)
  t424 = extract<15:8>(v6376)
  t425 = extract<63:56>(v6760)
  t426 = extract<55:48>(v6760)
  t427 = extract<47:40>(v6760)
  t428 = extract<39:32>(v6760)
  t429 = extract<31:24>(v6760)
  t430 = extract<23:16>(v6760)
  t431 = extract<15:8>(v6760)
  t432 = extract<63:56>(v7074)
  t433 = extract<55:48>(v7074)
  t434 = extract<47:40>(v7074)
  t435 = extract<39:32>(v7074)
  t436 = extract<31:24>(v7074)
  t437 = extract<23:16>(v7074)
  t438 = extract<15:8>(v7074)
  t439 = extract<63:56>(v6659)
  t440 = extract<55:48>(v6659)
  t441 = extract<47:40>(v6659)
  t442 = extract<39:32>(v6659)
  t443 = extract<31:24>(v6659)
  t444 = extract<23:16>(v6659)
  t445 = extract<15:8>(v6659)
  t446 = extract<63:56>(v7098)
  t447 = extract<55:48>(v7098)
  t448 = extract<47:40>(v7098)
  t449 = extract<39:32>(v7098)
  t450 = extract<31:24>(v7098)
  t451 = extract<23:16>(v7098)
  t452 = extract<15:8>(v7098)
  t453 = extract<63:56>(v6840)
  t454 = extract<55:48>(v6840)
  t455 = extract<47:40>(v6840)
  t456 = extract<39:32>(v6840)
  t457 = extract<31:24>(v6840)
  t458 = extract<23:16>(v6840)
  t459 = extract<15:8>(v6840)
  t460 = extract<63:56>(v7188)
  t461 = extract<55:48>(v7188)
  t462 = extract<47:40>(v7188)
  t463 = extract<39:32>(v7188)
  t464 = extract<31:24>(v7188)
  t465 = extract<23:16>(v7188)
  t466 = extract<15:8>(v7188)
  t467 = extract<63:56>(v7397)
  t468 = extract<55:48>(v7397)
  t469 = extract<47:40>(v7397)
  t470 = extract<39:32>(v7397)
  t471 = extract<31:24>(v7397)
  t472 = extract<23:16>(v7397)
  t473 = extract<15:8>(v7397)
  t474 = extract<63:56>(v7354)
  t475 = extract<55:48>(v7354)
  t476 = extract<47:40>(v7354)
  t477 = extract<39:32>(v7354)
  t478 = extract<31:24>(v7354)
  t479 = extract<23:16>(v7354)
  t480 = extract<15:8>(v7354)
  t481 = (extract<31:0>(v7558) | 0x531c7813)
  t482 = extract<63:56>(v7443)
  t483 = extract<55:48>(v7443)
  t484 = extract<47:40>(v7443)
  t485 = extract<39:32>(v7443)
  t486 = extract<31:24>(v7443)
  t487 = extract<23:16>(v7443)
  t488 = extract<15:8>(v7443)
  t489 = extract<63:56>(v7751)
  t490 = extract<55:48>(v7751)
  t491 = extract<47:40>(v7751)
  t492 = extract<39:32>(v7751)
  t493 = extract<31:24>(v7751)
  t494 = extract<23:16>(v7751)
  t495 = extract<15:8>(v7751)
  t496 = extract<63:56>(v7935)
  t497 = extract<55:48>(v7935)
  t498 = extract<47:40>(v7935)
  t499 = extract<39:32>(v7935)
  t500 = extract<31:24>(v7935)
  t501 = extract<23:16>(v7935)
  t502 = extract<15:8>(v7935)
  t503 = extract<63:56>(v8036)
  t504 = extract<55:48>(v8036)
  t505 = extract<47:40>(v8036)
  t506 = extract<39:32>(v8036)
  t507 = extract<31:24>(v8036)
  t508 = extract<23:16>(v8036)
  t509 = extract<15:8>(v8036)
  t510 = extract<7:0>(v8221)
  t511 = (0x2 * extract<7:0>(v8221))
  t512 = (0x3 * extract<7:0>(v8221))
  t513 = (0x4 * extract<7:0>(v8221))
  t514 = (0x5 * extract<7:0>(v8221))
  t515 = (0x6 * extract<7:0>(v8221))
  t516 = (0x7 * extract<7:0>(v8221))
  t517 = (0x8 * extract<7:0>(v8221))
  t518 = (0x9 * extract<7:0>(v8221))
  t519 = (0xa * extract<7:0>(v8221))
  t520 = (0xb * extract<7:0>(v8221))
  t521 = (0xc * extract<7:0>(v8221))
  t522 = (0xd * extract<7:0>(v8221))
  t523 = (0xe * extract<7:0>(v8221))
  t524 = (0xf * extract<7:0>(v8221))
  t525 = (0x10 * extract<7:0>(v8221))
  t526 = (0x11 * extract<7:0>(v8221))
  t527 = (0x12 * extract<7:0>(v8221))
  t528 = (0x13 * extract<7:0>(v8221))
  t529 = (0x14 * extract<7:0>(v8221))
  t530 = (0x15 * extract<7:0>(v8221))
  t531 = (0x16 * extract<7:0>(v8221))
  t532 = (0x17 * extract<7:0>(v8221))
  t533 = (0x18 * extract<7:0>(v8221))
  t534 = (0x19 * extract<7:0>(v8221))
  t535 = (0x1a * extract<7:0>(v8221))
  t536 = (0x1b * extract<7:0>(v8221))
  t537 = (0x1c * extract<7:0>(v8221))
  t538 = (0x1d * extract<7:0>(v8221))
  t539 = (0x1e * extract<7:0>(v8221))
  t540 = (0x1f * extract<7:0>(v8221))
  t541 = (0x20 * extract<7:0>(v8221))
  t542 = (0x21 * extract<7:0>(v8221))
  t543 = (0x22 * extract<7:0>(v8221))
  t544 = (0x23 * extract<7:0>(v8221))
  t545 = (0x24 * extract<7:0>(v8221))
  t546 = (0x25 * extract<7:0>(v8221))
  t547 = (0x26 * extract<7:0>(v8221))
  t548 = (0x27 * extract<7:0>(v8221))
  t549 = (0x28 * extract<7:0>(v8221))
  t550 = (0x29 * extract<7:0>(v8221))
  t551 = (0x2a * extract<7:0>(v8221))
  t552 = (0x2b * extract<7:0>(v8221))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a817cc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14183a105: mov rbp, rsp
    rbp = v2783;

    // 0x14183a10f: mov r15, r12
    r15 = v2673;

    // 0x14183a112: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x14183a11a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14183a122: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x14183a15f: mov r9, rsi
    r9 = v2864;

    // 0x14183a1a1: mov r14, r12
    r14 = v2939;

    // 0x14183a1a4: mov rax, rcx
    rax = v2809;

    // 0x14183a1b1: mov rcx, r14
    rcx = v2956;

    // 0x14183a1c4: or rsi, r9
    rsi = v2926;

    // 0x14183a1cb: imul rdi, rsi
    rdi = v2976;

    // 0x14183a1e3: mov rax, rbx
    rax = v2807;

    // 0x14183a1e6: mov r9, rbx
    r9 = v2807;

    // 0x14183a1e9: xor r9, r8
    r9 = t1;

    // 0x14183a1ec: imul r9, r8
    r9 = t2;

    // 0x14183a1f0: mov rcx, r9
    rcx = v3046;

    // 0x14183a1f3: shr rcx, 0x3c
    rcx = t3;

    // 0x14183a1f7: mov rdi, r9
    rdi = v3046;

    // 0x14183a1fa: shr rdi, 0x20
    rdi = t4;

    // 0x14183a1fe: shr rdi, cl
    rdi = t5;

    // 0x14183a201: xor rdi, r9
    rdi = t6;

    // 0x14183a20e: mov r10, rbx
    r10 = v2807;

    // 0x14183a211: xor r10, r9
    r10 = t7;

    // 0x14183a214: imul r10, r9
    r10 = t8;

    // 0x14183a218: mov rcx, r10
    rcx = v3093;

    // 0x14183a21b: shr rcx, 0x3c
    rcx = t9;

    // 0x14183a21f: mov rbx, r10
    rbx = v3093;

    // 0x14183a222: shr rbx, 0x20
    rbx = t10;

    // 0x14183a226: shr rbx, cl
    rbx = t11;

    // 0x14183a229: imul rdi, r8
    rdi = t12;

    // 0x14183a22d: xor rbx, r10
    rbx = t13;

    // 0x14183a230: imul rbx, r9
    rbx = t14;

    // 0x14183a234: xor rdi, rbx
    rdi = t15;

    // 0x14183a241: mov r9, rax
    r9 = v3035;

    // 0x14183a244: mov rdx, rax
    rdx = v3035;

    // 0x14183a24e: xor r9, r8
    r9 = t16;

    // 0x14183a251: imul r9, r8
    r9 = t17;

    // 0x14183a255: mov rcx, r9
    rcx = v3168;

    // 0x14183a258: shr rcx, 0x3c
    rcx = t18;

    // 0x14183a25c: mov r10, r9
    r10 = v3168;

    // 0x14183a25f: shr r10, 0x20
    r10 = t19;

    // 0x14183a263: shr r10, cl
    r10 = t20;

    // 0x14183a270: xor rax, rdi
    rax = t21;

    // 0x14183a277: xor r10, r9
    r10 = t22;

    // 0x14183a27a: imul r10, r8
    r10 = t23;

    // 0x14183a27e: xor r10, rbx
    r10 = t24;

    // 0x14183a28f: xor rax, r10
    rax = t25;

    // 0x14183a2a0: mov r8, rdx
    r8 = v3148;

    // 0x14183a2a3: xor r8, rdi
    r8 = t26;

    // 0x14183a2a6: imul r8, rdi
    r8 = t27;

    // 0x14183a2aa: mov rcx, r8
    rcx = v3277;

    // 0x14183a2ad: shr rcx, 0x3c
    rcx = t28;

    // 0x14183a2b1: mov r9, r8
    r9 = v3277;

    // 0x14183a2b4: shr r9, 0x20
    r9 = t29;

    // 0x14183a2b8: shr r9, cl
    r9 = t30;

    // 0x14183a2bb: xor r9, r8
    r9 = t31;

    // 0x14183a2be: imul r9, rdi
    r9 = t32;

    // 0x14183a2c2: xor r9, rbx
    r9 = t33;

    // 0x14183a2cf: xor rsi, r9
    rsi = t34;

    // 0x14183a2ee: mov r13, r11
    r13 = v2811;

    // 0x14183a2f7: mov rdx, qword ptr [r15 + 0x50]
    rdx = v2054;

    // 0x14183a305: mov r8, rdx
    r8 = v3385;

    // 0x14183a308: xor r8, rdi
    r8 = t35;

    // 0x14183a30b: imul r8, rdi
    r8 = t36;

    // 0x14183a30f: mov rcx, r8
    rcx = v3398;

    // 0x14183a312: shr rcx, 0x3c
    rcx = t37;

    // 0x14183a316: mov rax, r8
    rax = v3398;

    // 0x14183a319: shr rax, 0x20
    rax = t38;

    // 0x14183a31d: shr rax, cl
    rax = t39;

    // 0x14183a32a: mov r10, rdx
    r10 = v3385;

    // 0x14183a32d: xor r10, r9
    r10 = t40;

    // 0x14183a330: imul r10, r9
    r10 = t41;

    // 0x14183a334: mov rcx, r10
    rcx = v3438;

    // 0x14183a337: shr rcx, 0x3c
    rcx = t42;

    // 0x14183a33b: mov r11, r10
    r11 = v3438;

    // 0x14183a33e: shr r11, 0x20
    r11 = t43;

    // 0x14183a342: shr r11, cl
    r11 = t44;

    // 0x14183a345: xor rax, r8
    rax = t45;

    // 0x14183a348: imul rax, rdi
    rax = t46;

    // 0x14183a34c: xor r11, r10
    r11 = t47;

    // 0x14183a34f: imul r11, r9
    r11 = t48;

    // 0x14183a353: xor r11, rax
    r11 = t49;

    // 0x14183a360: xor rdi, r11
    rdi = t50;

    // 0x14183a374: mov r9, rdx
    r9 = v3385;

    // 0x14183a377: xor r9, r8
    r9 = t51;

    // 0x14183a37a: imul r9, r8
    r9 = t52;

    // 0x14183a37e: mov rcx, r9
    rcx = v3527;

    // 0x14183a381: shr rcx, 0x3c
    rcx = t53;

    // 0x14183a385: mov r10, r9
    r10 = v3527;

    // 0x14183a388: shr r10, 0x20
    r10 = t54;

    // 0x14183a38c: shr r10, cl
    r10 = t55;

    // 0x14183a38f: xor r10, r9
    r10 = t56;

    // 0x14183a392: imul r10, r8
    r10 = t57;

    // 0x14183a396: xor r10, rax
    r10 = t58;

    // 0x14183a3aa: xor r8, r10
    r8 = t59;

    // 0x14183a3b7: xor rdx, r9
    rdx = t60;

    // 0x14183a3ba: imul rdx, r9
    rdx = t61;

    // 0x14183a3be: mov rcx, rdx
    rcx = v3603;

    // 0x14183a3c1: shr rcx, 0x3c
    rcx = t62;

    // 0x14183a3c5: mov r11, rdx
    r11 = v3603;

    // 0x14183a3c8: shr r11, 0x20
    r11 = t63;

    // 0x14183a3cc: shr r11, cl
    r11 = t64;

    // 0x14183a3cf: or r8, rdi
    r8 = t65;

    // 0x14183a3d2: xor r11, rdx
    r11 = t66;

    // 0x14183a3d5: imul r11, r9
    r11 = t67;

    // 0x14183a3d9: xor r11, rax
    r11 = t68;

    // 0x14183a3e6: xor rcx, r11
    rcx = t69;

    // 0x14183a3f3: or rcx, r8
    rcx = t70;

    // 0x14183a3fb: sete cl
    rcx = t71;

    // 0x14183a413: or rcx, rax
    rcx = v3706;

    // 0x14183a422: or rsi, qword ptr [rbp - 0x20]
    rsi = t72;

    // 0x14183a426: or rsi, qword ptr [rbp - 0x50]
    rsi = t73;

    // 0x14183a42a: setne dil
    rdi = t74;

    // 0x14183a42e: or dil, al
    rdi = t75;

    // 0x14183a431: and dil, bl
    rdi = t76;

    // 0x14183a434: movzx edi, dil
    rdi = t77;

    // 0x14183a438: or rdi, rcx
    rdi = v3778;

    // 0x14183a44c: imul rcx, rdi
    rcx = t78;

    // 0x14183a45a: add rdi, rcx
    rdi = t79;

    // 0x14183a45d: mov r8, rdi
    r8 = v3806;

    // 0x14183a484: imul rcx, qword ptr [rbp - 0x18]
    rcx = v3846;

    // 0x14183a4c9: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x14183a4cd: mov rdi, qword ptr [r9 + 0xa8]
    rdi = v2315;

    // 0x14183a4db: sub r12, rdx
    r12 = v3925;

    // 0x14183a4f1: add rsi, rdx
    rsi = v3974;

    // 0x14183a4fc: add rsi, rcx
    rsi = v3982;

    // 0x14183a506: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x14183a512: mov rdi, rax
    rdi = v4013;

    // 0x14183a526: imul r8, qword ptr [r9 + 0x120]
    r8 = t80;

    // 0x14183a53c: mov r13, rbx
    r13 = v4066;

    // 0x14183a54e: add r13, rcx
    r13 = v4079;

    // 0x14183a558: mov r8, r10
    r8 = v4102;

    // 0x14183a55f: add r8, r13
    r8 = v4094;

    // 0x14183a586: mov r15, r8
    r15 = v4115;

    // 0x14183a5a9: mov r9, rcx
    r9 = v4143;

    // 0x14183a62b: add rdi, rax
    rdi = v4403;

    // 0x14183a632: mov rax, qword ptr [rbp - 0xd8]
    rax = v4013;

    // 0x14183a644: add rax, rbx
    rax = v4419;

    // 0x14183a647: add rax, rdi
    rax = v4411;

    // 0x14183a64e: add r10, rax
    r10 = v4447;

    // 0x14183a654: mov rax, rcx
    rax = v4143;

    // 0x14183a65d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4125;

    // 0x14183a6f0: mov r15, r11
    r15 = v4731;

    // 0x14183a6f3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4513;

    // 0x14183a6fe: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3374;

    // 0x14183a746: btr r15, 0x3f
    r15 = v4738;

    // 0x14183a75b: mov r12, rdi
    r12 = v4751;

    // 0x14183a779: mov r11, qword ptr [rbp - 0x108]
    r11 = v3035;

    // 0x14183a780: mov rsi, r11
    rsi = v4928;

    // 0x14183a783: xor rsi, rdx
    rsi = t81;

    // 0x14183a786: imul rsi, rdx
    rsi = t82;

    // 0x14183a78a: mov rcx, rsi
    rcx = v4939;

    // 0x14183a78d: shr rcx, 0x3c
    rcx = t83;

    // 0x14183a791: mov rdi, rsi
    rdi = v4939;

    // 0x14183a794: shr rdi, 0x20
    rdi = t84;

    // 0x14183a798: shr rdi, cl
    rdi = t85;

    // 0x14183a7a8: xor rdi, rsi
    rdi = t86;

    // 0x14183a7ab: imul rdi, rdx
    rdi = t87;

    // 0x14183a7b9: mov rsi, r11
    rsi = v4928;

    // 0x14183a7bc: xor rsi, rdx
    rsi = t88;

    // 0x14183a7bf: imul rsi, rdx
    rsi = t89;

    // 0x14183a7c3: mov rcx, rsi
    rcx = v5000;

    // 0x14183a7c6: shr rcx, 0x3c
    rcx = t90;

    // 0x14183a7ca: mov rax, rsi
    rax = v5000;

    // 0x14183a7cd: shr rax, 0x20
    rax = t91;

    // 0x14183a7d1: shr rax, cl
    rax = t92;

    // 0x14183a7d4: xor rax, rsi
    rax = t93;

    // 0x14183a7e1: mov r9, r11
    r9 = v4928;

    // 0x14183a7e4: xor r9, r8
    r9 = t94;

    // 0x14183a7e7: imul r9, r8
    r9 = t95;

    // 0x14183a7eb: mov rcx, r9
    rcx = v5047;

    // 0x14183a7ee: shr rcx, 0x3c
    rcx = t96;

    // 0x14183a7f2: mov rsi, r9
    rsi = v5047;

    // 0x14183a7f5: shr rsi, 0x20
    rsi = t97;

    // 0x14183a7f9: shr rsi, cl
    rsi = t98;

    // 0x14183a7fc: imul rax, rdx
    rax = t99;

    // 0x14183a800: xor rsi, r9
    rsi = t100;

    // 0x14183a803: imul rsi, r8
    rsi = t101;

    // 0x14183a807: xor rsi, rax
    rsi = t102;

    // 0x14183a814: mov r8, r11
    r8 = v4928;

    // 0x14183a817: xor r8, rdx
    r8 = t103;

    // 0x14183a81a: imul r8, rdx
    r8 = t104;

    // 0x14183a81e: mov rcx, r8
    rcx = v5109;

    // 0x14183a821: shr rcx, 0x3c
    rcx = t105;

    // 0x14183a825: mov r9, r8
    r9 = v5109;

    // 0x14183a828: shr r9, 0x20
    r9 = t106;

    // 0x14183a82c: shr r9, cl
    r9 = t107;

    // 0x14183a839: xor rcx, rsi
    rcx = t108;

    // 0x14183a83c: xor r9, r8
    r9 = t109;

    // 0x14183a83f: imul r9, rdx
    r9 = t110;

    // 0x14183a843: xor r9, rax
    r9 = t111;

    // 0x14183a850: xor r8, r9
    r8 = t112;

    // 0x14183a853: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2896;

    // 0x14183a85b: add r10, r15
    r10 = v4881;

    // 0x14183a865: xor rdi, rax
    rdi = t113;

    // 0x14183a879: add rsi, rdi
    rsi = t114;

    // 0x14183a87e: or r8, rcx
    r8 = t115;

    // 0x14183a881: sete dl
    rdx = t116;

    // 0x14183a88e: mov r9, r11
    r9 = v4928;

    // 0x14183a891: xor r9, r8
    r9 = t117;

    // 0x14183a894: imul r9, r8
    r9 = t118;

    // 0x14183a898: mov rcx, r9
    rcx = v5254;

    // 0x14183a89b: shr rcx, 0x3c
    rcx = t119;

    // 0x14183a89f: mov r10, r9
    r10 = v5254;

    // 0x14183a8a2: shr r10, 0x20
    r10 = t120;

    // 0x14183a8a6: shr r10, cl
    r10 = t121;

    // 0x14183a8a9: xor r10, r9
    r10 = t122;

    // 0x14183a8ac: imul r10, r8
    r10 = t123;

    // 0x14183a8b0: xor r10, rax
    r10 = t124;

    // 0x14183a8c2: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x14183a8c6: mov rdi, qword ptr [rax]
    rdi = v2710;

    // 0x14183a8cd: mov rdi, qword ptr [rax + 8]
    rdi = v2048;

    // 0x14183a8d8: mov rdi, qword ptr [rax + 0x30]
    rdi = v2050;

    // 0x14183a8eb: mov rdi, qword ptr [rax + 0xe8]
    rdi = v2051;

    // 0x14183a8f9: mov rdi, qword ptr [rax + 0xf8]
    rdi = v2053;

    // 0x14183a907: mov rdi, qword ptr [rax + 0x100]
    rdi = v2055;

    // 0x14183a915: mov rdi, qword ptr [rax + 0x150]
    rdi = v2403;

    // 0x14183a93f: mov rdi, qword ptr [rax + 0x170]
    rdi = v2049;

    // 0x14183a94d: mov rdi, qword ptr [rax + 0x198]
    rdi = v2729;

    // 0x14183a965: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3014;

    // 0x14183a96d: sete cl
    rcx = t125;

    // 0x14183a970: mov rdi, rcx
    rdi = v5482;

    // 0x14183a97d: mov r9, r14
    r9 = v5480;

    // 0x14183a980: xor r9, r8
    r9 = v5486;

    // 0x14183a987: mov rcx, r9
    rcx = v5497;

    // 0x14183a98e: mov rax, r9
    rax = v5497;

    // 0x14183a998: and edi, edx
    rdi = t126;

    // 0x14183a9a5: mov rdx, r14
    rdx = v5480;

    // 0x14183a9b2: xor rdx, r8
    rdx = v5558;

    // 0x14183a9b9: mov rcx, rdx
    rcx = v5567;

    // 0x14183a9c0: mov r9, rdx
    r9 = v5567;

    // 0x14183a9d1: imul rsi, rdi
    rsi = t127;

    // 0x14183a9d8: mov rdi, rbx
    rdi = v5174;

    // 0x14183a9eb: sub rbx, rsi
    rbx = t128;

    // 0x14183aa12: mov r10, rdx
    r10 = v5691;

    // 0x14183aa1c: mov rdx, r14
    rdx = v5480;

    // 0x14183aa29: xor rdx, r8
    rdx = v5708;

    // 0x14183aa30: mov rcx, rdx
    rcx = v5717;

    // 0x14183aa37: mov r9, rdx
    r9 = v5717;

    // 0x14183aa6c: mov rdx, r14
    rdx = v5480;

    // 0x14183aa79: xor rdx, r8
    rdx = v5802;

    // 0x14183aa80: mov rcx, rdx
    rcx = v5811;

    // 0x14183aa87: mov r9, rdx
    r9 = v5811;

    // 0x14183aace: mov r8, r14
    r8 = v5480;

    // 0x14183aadb: xor r8, r10
    r8 = v5924;

    // 0x14183aae2: mov rcx, r8
    rcx = v5933;

    // 0x14183aae9: mov rdi, r8
    rdi = v5933;

    // 0x14183ab04: add rbx, rsi
    rbx = v5607;

    // 0x14183ab07: mov rcx, rdi
    rcx = v5973;

    // 0x14183ab0a: sub rcx, rbx
    rcx = t129;

    // 0x14183ab17: add rax, rcx
    rax = t130;

    // 0x14183ab24: mov r13, rcx
    r13 = v6021;

    // 0x14183ab27: add rax, rbx
    rax = v5991;

    // 0x14183ab2a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3248;

    // 0x14183ab2e: or rdi, qword ptr [rbp - 0x20]
    rdi = t131;

    // 0x14183ab32: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2864;

    // 0x14183ab48: sub rdx, rax
    rdx = t132;

    // 0x14183ab55: or rdi, qword ptr [rbp - 0x58]
    rdi = t133;

    // 0x14183ab59: sete bl
    rbx = t134;

    // 0x14183ab6a: mov rdi, r11
    rdi = v4928;

    // 0x14183ab6d: xor rdi, r8
    rdi = t135;

    // 0x14183ab70: imul rdi, r8
    rdi = t136;

    // 0x14183ab74: mov rcx, rdi
    rcx = v6116;

    // 0x14183ab77: shr rcx, 0x3c
    rcx = t137;

    // 0x14183ab7b: mov r9, rdi
    r9 = v6116;

    // 0x14183ab7e: shr r9, 0x20
    r9 = t138;

    // 0x14183ab82: shr r9, cl
    r9 = t139;

    // 0x14183ab85: xor r9, rdi
    r9 = t140;

    // 0x14183ab88: imul r9, r8
    r9 = t141;

    // 0x14183ab8c: xor r9, qword ptr [rbp - 0x60]
    r9 = t142;

    // 0x14183ab94: mov rcx, r9
    rcx = v6156;

    // 0x14183ab97: sub rcx, rax
    rcx = t143;

    // 0x14183ab9a: sub rcx, rdx
    rcx = v6176;

    // 0x14183aba7: add r8, rcx
    r8 = t144;

    // 0x14183abb4: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3385;

    // 0x14183abbb: xor rdi, r11
    rdi = t145;

    // 0x14183abbe: imul rdi, r11
    rdi = t146;

    // 0x14183abc2: mov rcx, rdi
    rcx = v6213;

    // 0x14183abc5: shr rcx, 0x3c
    rcx = t147;

    // 0x14183abc9: mov r10, rdi
    r10 = v6213;

    // 0x14183abcc: shr r10, 0x20
    r10 = t148;

    // 0x14183abd0: shr r10, cl
    r10 = t149;

    // 0x14183abd3: xor r10, rdi
    r10 = t150;

    // 0x14183abd6: imul r10, r11
    r10 = t151;

    // 0x14183abda: xor r10, qword ptr [rbp - 0x170]
    r10 = t152;

    // 0x14183abe1: mov ecx, ebx
    rcx = t153;

    // 0x14183abe9: mov r11, rcx
    r11 = v6263;

    // 0x14183abf0: add rcx, rax
    rcx = v6034;

    // 0x14183abf3: sub r10, rax
    r10 = t154;

    // 0x14183abf6: sub r10, rdx
    r10 = v6286;

    // 0x14183abf9: sub r10, r8
    r10 = v6294;

    // 0x14183ac06: sub rax, rcx
    rax = t155;

    // 0x14183ac09: mov r9, qword ptr [rbp - 0x88]
    r9 = v3706;

    // 0x14183ac14: sub r10, rax
    r10 = v6302;

    // 0x14183ac21: add rdx, r10
    rdx = t156;

    // 0x14183ac24: add rcx, qword ptr [rbp - 0x48]
    rcx = t157;

    // 0x14183ac28: add rcx, rax
    rcx = v6344;

    // 0x14183ac35: add rax, rcx
    rax = t158;

    // 0x14183ac38: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3688;

    // 0x14183ac43: add rax, rdx
    rax = v6362;

    // 0x14183ac6d: or rcx, rax
    rcx = v6421;

    // 0x14183ac70: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4513;

    // 0x14183ac78: or rdx, rcx
    rdx = v6423;

    // 0x14183ac85: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5333;

    // 0x14183ac8c: imul rax, rdi
    rax = t159;

    // 0x14183ac90: sub rdi, rdx
    rdi = t160;

    // 0x14183ac9c: mov r8, r14
    r8 = v5480;

    // 0x14183aca2: mov rcx, rdi
    rcx = v6454;

    // 0x14183aca5: imul rcx, qword ptr [rbp - 0x28]
    rcx = t161;

    // 0x14183acaa: add rdx, rcx
    rdx = t162;

    // 0x14183acad: sub r8, rdx
    r8 = t163;

    // 0x14183acb5: add rcx, r8
    rcx = v6490;

    // 0x14183acb8: sub rdi, rcx
    rdi = t164;

    // 0x14183acbb: sub rax, rdx
    rax = t165;

    // 0x14183acbe: lea rcx, [rdx + r8]
    rcx = v6494;

    // 0x14183acc2: sub rax, r8
    rax = v6530;

    // 0x14183acc5: mov r8, rdi
    r8 = v6522;

    // 0x14183acc8: mov rdx, r13
    rdx = v6032;

    // 0x14183acd6: add rcx, r8
    rcx = v6538;

    // 0x14183acd9: sub rax, r8
    rax = v6540;

    // 0x14183acdc: sub rdi, r8
    rdi = v6522;

    // 0x14183acdf: mov r13, r11
    r13 = v6274;

    // 0x14183ace6: mov r8, r11
    r8 = v6274;

    // 0x14183acf0: or r8, r15
    r8 = v6072;

    // 0x14183acfb: add rcx, rax
    rcx = v6567;

    // 0x14183acfe: sub rdi, rax
    rdi = v6583;

    // 0x14183ad09: add rdi, rcx
    rdi = v6639;

    // 0x14183ad0c: mov r8, qword ptr [rbp - 0x10]
    r8 = v5346;

    // 0x14183ad10: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5411;

    // 0x14183ad17: sub r8, r10
    r8 = t166;

    // 0x14183ad1a: mov rax, r9
    rax = v6320;

    // 0x14183ad1d: or rax, r15
    rax = v6072;

    // 0x14183ad27: or rax, qword ptr [rbp - 0xe0]
    rax = v2926;

    // 0x14183ad3b: or r13, rsi
    r13 = v6370;

    // 0x14183ad3e: or rax, r13
    rax = v6699;

    // 0x14183ad41: or r15, rax
    r15 = v6733;

    // 0x14183ad44: or r15, rdx
    r15 = v6740;

    // 0x14183ad47: mov rcx, r8
    rcx = v6671;

    // 0x14183ad4a: imul rcx, r15
    rcx = v6754;

    // 0x14183ad4e: add rcx, r10
    rcx = t167;

    // 0x14183ad55: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5898;

    // 0x14183ad5f: mov rax, qword ptr [rbp - 0xc8]
    rax = v5781;

    // 0x14183ad6a: or rcx, rax
    rcx = v6781;

    // 0x14183ad77: imul rax, rcx
    rax = v6804;

    // 0x14183ad88: imul r12, qword ptr [rbp - 0xf8]
    r12 = v5359;

    // 0x14183ad9a: imul rax, qword ptr [rbp - 0x198]
    rax = t168;

    // 0x14183adac: add r9, rax
    r9 = t169;

    // 0x14183adaf: imul r9, qword ptr [rbp - 0x190]
    r9 = t170;

    // 0x14183adb7: mov r11, r14
    r11 = v5480;

    // 0x14183adde: or r10, rax
    r10 = v6882;

    // 0x14183ae08: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3866;

    // 0x14183ae44: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3994;

    // 0x14183ae4b: mov r11, qword ptr [rbp - 0x120]
    r11 = v5180;

    // 0x14183ae5b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x14183ae5f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6376;

    // 0x14183ae6a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6760;

    // 0x14183ae7d: mov r12, rcx
    r12 = v7072;

    // 0x14183ae97: or rcx, rax
    rcx = v7160;

    // 0x14183ae9a: mov rax, qword ptr [rbp - 0x118]
    rax = v5372;

    // 0x14183aea1: sub rax, rcx
    rax = v7174;

    // 0x14183aea4: imul rax, r15
    rax = v7176;

    // 0x14183aea8: add rax, rcx
    rax = v7184;

    // 0x14183aebd: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4013;

    // 0x14183aec7: add rax, qword ptr [rbp - 0x168]
    rax = v4638;

    // 0x14183aece: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4881;

    // 0x14183aed8: imul rax, qword ptr [rbp - 0x28]
    rax = t171;

    // 0x14183aedd: add rax, rcx
    rax = t172;

    // 0x14183aeea: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3374;

    // 0x14183aef4: sub rcx, rax
    rcx = t173;

    // 0x14183af01: add rdx, rcx
    rdx = t174;

    // 0x14183af04: or r13, qword ptr [rbp - 0x88]
    r13 = v6681;

    // 0x14183af0b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5678;

    // 0x14183af16: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2926;

    // 0x14183af1d: mov r10, qword ptr [rbp - 0x68]
    r10 = v6706;

    // 0x14183af24: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5781;

    // 0x14183af34: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5385;

    // 0x14183af3b: sub rdi, rsi
    rdi = v7327;

    // 0x14183af42: or rcx, r13
    rcx = v7337;

    // 0x14183af45: imul rcx, rdi
    rcx = v7329;

    // 0x14183af4e: add rcx, rsi
    rcx = v7346;

    // 0x14183af51: sub rsi, rax
    rsi = t175;

    // 0x14183af54: add rax, rdx
    rax = v7240;

    // 0x14183af57: sub rsi, rdx
    rsi = v7362;

    // 0x14183af5a: or r13, qword ptr [rbp - 0xb8]
    r13 = v6032;

    // 0x14183af65: add rsi, rax
    rsi = v7370;

    // 0x14183af78: mov r15, qword ptr [rbp - 0x140]
    r15 = v5463;

    // 0x14183af7f: mov rax, qword ptr [rbp - 0x148]
    rax = v5398;

    // 0x14183af86: sub r15, rax
    r15 = t176;

    // 0x14183af91: add r15, rax
    r15 = v7429;

    // 0x14183afa3: mov r14, qword ptr [rbp - 0x110]
    r14 = v5691;

    // 0x14183afad: mov rdi, r14
    rdi = v7471;

    // 0x14183afb0: mov r8, qword ptr [rbp - 0x150]
    r8 = v5424;

    // 0x14183afd3: mov rax, r14
    rax = v7482;

    // 0x14183afd9: mov rcx, rax
    rcx = v7496;

    // 0x14183afdc: add rdx, rsi
    rdx = v7488;

    // 0x14183afdf: mov r13, qword ptr [rbp - 0x160]
    r13 = v5437;

    // 0x14183afee: add r10, rdx
    r10 = v7503;

    // 0x14183aff1: mov rax, r8
    rax = v7480;

    // 0x14183aff4: add rcx, r8
    rcx = v7480;

    // 0x14183affa: mov rdx, r9
    rdx = v7250;

    // 0x14183b002: mov r11, qword ptr [rbp - 0x58]
    r11 = v6092;

    // 0x14183b006: or r11d, edx
    r11 = t177;

    // 0x14183b01a: mov r9, r8
    r9 = v7480;

    // 0x14183b020: mov r8, rax
    r8 = v7579;

    // 0x14183b031: add rdx, rax
    rdx = v7588;

    // 0x14183b038: add r13, rdx
    r13 = v7592;

    // 0x14183b053: mov rax, r14
    rax = v7482;

    // 0x14183b059: add rdx, rsi
    rdx = v7614;

    // 0x14183b060: add rdi, rdx
    rdi = v7627;

    // 0x14183b063: add r8, rax
    r8 = v7622;

    // 0x14183b066: mov rdx, r13
    rdx = v7604;

    // 0x14183b07c: add rcx, r8
    rcx = v7680;

    // 0x14183b082: mov rsi, rdx
    rsi = v7676;

    // 0x14183b08e: sub rax, r8
    rax = v7622;

    // 0x14183b091: sbb rdi, rsi
    rdi = v7639;

    // 0x14183b09c: add rax, rcx
    rax = v7684;

    // 0x14183b0a2: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4051;

    // 0x14183b0c1: mov r10, qword ptr [rbp - 0x180]
    r10 = v5199;

    // 0x14183b0c8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5973;

    // 0x14183b0cf: sub rcx, r10
    rcx = t178;

    // 0x14183b0dc: add rax, rcx
    rax = t179;

    // 0x14183b0df: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6032;

    // 0x14183b0f4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5527;

    // 0x14183b0f8: imul rdx, rbx
    rdx = t180;

    // 0x14183b106: add rcx, rdx
    rcx = t181;

    // 0x14183b109: mov r8, qword ptr [rbp - 0x18]
    r8 = v5615;

    // 0x14183b111: sub rdx, rcx
    rdx = v7818;

    // 0x14183b11e: add rdi, rdx
    rdi = t182;

    // 0x14183b125: or rsi, r8
    rsi = v7832;

    // 0x14183b128: mov r9, qword ptr [rbp - 0x188]
    r9 = v5450;

    // 0x14183b12f: mov r8, qword ptr [rbp - 0x70]
    r8 = v6960;

    // 0x14183b133: sub r8, r9
    r8 = t183;

    // 0x14183b144: imul r8, r9
    r8 = t184;

    // 0x14183b148: sub r8, rsi
    r8 = v7885;

    // 0x14183b14b: mov r11, qword ptr [rbp - 0x38]
    r11 = v6617;

    // 0x14183b153: add r8, rsi
    r8 = v7879;

    // 0x14183b156: add r9, r8
    r9 = v7867;

    // 0x14183b159: mov rsi, r9
    rsi = v7911;

    // 0x14183b15f: mov r9, qword ptr [rbp - 0x98]
    r9 = v3719;

    // 0x14183b16a: add r8, rsi
    r8 = v7919;

    // 0x14183b175: add rax, r10
    rax = v7786;

    // 0x14183b182: sub rsi, rax
    rsi = t185;

    // 0x14183b18d: mov r8, qword ptr [rbp - 0x50]
    r8 = v6156;

    // 0x14183b191: sub r8, rax
    r8 = t186;

    // 0x14183b194: sub r8, rsi
    r8 = v7978;

    // 0x14183b197: mov r10, r8
    r10 = v7986;

    // 0x14183b1a4: add r8, r10
    r8 = t187;

    // 0x14183b1ac: add rax, qword ptr [rbp - 0x48]
    rax = t188;

    // 0x14183b1b0: add rax, rsi
    rax = v8010;

    // 0x14183b1bd: add rsi, rax
    rsi = t189;

    // 0x14183b1c0: add rsi, r8
    rsi = v8028;

    // 0x14183b1d5: imul rax, rbx
    rax = t190;

    // 0x14183b1d9: sub rdx, rdi
    rdx = v7838;

    // 0x14183b1e6: add rsi, rdx
    rsi = t191;

    // 0x14183b1ed: sub rdx, rsi
    rdx = v8061;

    // 0x14183b1fa: add r8, rdx
    r8 = t192;

    // 0x14183b201: add rax, qword ptr [rbp - 0xa0]
    rax = t193;

    // 0x14183b208: add rax, rcx
    rax = v8105;

    // 0x14183b20b: add rax, rdi
    rax = v8113;

    // 0x14183b20e: add rax, rsi
    rax = v8121;

    // 0x14183b211: add rax, r8
    rax = v8129;

    // 0x14183b21e: add rcx, rax
    rcx = t194;

    // 0x14183b221: add rcx, qword ptr [rbp - 0x20]
    rcx = t195;

    // 0x14183b22c: pop rbp
    rbp = v2057;

    // 0x1403fa611: mov rsp, r12
    rsp = v7133;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6659;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7098;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6820;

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
    r9 = v7188;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7397;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7354;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7443;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7751;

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
    rdx = v7935;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fa621: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x1403ba06b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a817dd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a817eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a81800: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x5d;
    *(uint8_t*)0x7fff001fefe6 = 0x2;
    *(uint8_t*)0x7fff001fefe5 = 0x77;
    *(uint8_t*)0x7fff001fefe4 = 0x3a;
    *(uint8_t*)0x7fff001fefe3 = 0x53;
    *(uint8_t*)0x7fff001fefe2 = 0x1c;
    *(uint8_t*)0x7fff001fefe1 = 0x78;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14183a104: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14183a12a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14183a145: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe65cf357918e26e5;

    // 0x14183a158: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe65cf357918e26e6;

    // 0x14183a162: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2864;

    // 0x14183a175: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf00fd31822a2cb2a;

    // 0x14183a17c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2896;

    // 0x14183a18c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf00fd31822a2cb29;

    // 0x14183a193: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2926;

    // 0x14183a1a7: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2809;

    // 0x14183a1c7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2984;

    // 0x14183a1d5: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3014;

    // 0x14183a247: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t280;
    *(uint8_t*)0x7fff001fed2e = t281;
    *(uint8_t*)0x7fff001fed2d = t282;
    *(uint8_t*)0x7fff001fed2c = t283;
    *(uint8_t*)0x7fff001fed2b = t284;
    *(uint8_t*)0x7fff001fed2a = t285;
    *(uint8_t*)0x7fff001fed29 = t286;
    *(uint64_t*)0x7fff001fed28 = v3035;

    // 0x14183a273: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t287;
    *(uint8_t*)0x7fff001fee16 = t288;
    *(uint8_t*)0x7fff001fee15 = t289;
    *(uint8_t*)0x7fff001fee14 = t290;
    *(uint8_t*)0x7fff001fee13 = t291;
    *(uint8_t*)0x7fff001fee12 = t292;
    *(uint8_t*)0x7fff001fee11 = t293;
    *(uint64_t*)0x7fff001fee10 = v3199;

    // 0x14183a281: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t294;
    *(uint8_t*)0x7fff001fedd6 = t295;
    *(uint8_t*)0x7fff001fedd5 = t296;
    *(uint8_t*)0x7fff001fedd4 = t297;
    *(uint8_t*)0x7fff001fedd3 = t298;
    *(uint8_t*)0x7fff001fedd2 = t299;
    *(uint8_t*)0x7fff001fedd1 = t300;
    *(uint64_t*)0x7fff001fedd0 = v3133;

    // 0x14183a292: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t301;
    *(uint8_t*)0x7fff001fede6 = t302;
    *(uint8_t*)0x7fff001fede5 = t303;
    *(uint8_t*)0x7fff001fede4 = t304;
    *(uint8_t*)0x7fff001fede3 = t305;
    *(uint8_t*)0x7fff001fede2 = t306;
    *(uint8_t*)0x7fff001fede1 = t307;
    *(uint64_t*)0x7fff001fede0 = v3248;

    // 0x14183a2d2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t308;
    *(uint8_t*)0x7fff001fedde = t309;
    *(uint8_t*)0x7fff001feddd = t310;
    *(uint8_t*)0x7fff001feddc = t311;
    *(uint8_t*)0x7fff001feddb = t312;
    *(uint8_t*)0x7fff001fedda = t313;
    *(uint8_t*)0x7fff001fedd9 = t314;
    *(uint64_t*)0x7fff001fedd8 = v3326;

    // 0x14183a2eb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9ae14a4b1ec63c1e;

    // 0x14183a2f4: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x14183a36d: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t315;
    *(uint8_t*)0x7fff001fecbe = t316;
    *(uint8_t*)0x7fff001fecbd = t317;
    *(uint8_t*)0x7fff001fecbc = t318;
    *(uint8_t*)0x7fff001fecbb = t319;
    *(uint8_t*)0x7fff001fecba = t320;
    *(uint8_t*)0x7fff001fecb9 = t321;
    *(uint64_t*)0x7fff001fecb8 = v3385;

    // 0x14183a399: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t322;
    *(uint8_t*)0x7fff001fecc6 = t323;
    *(uint8_t*)0x7fff001fecc5 = t324;
    *(uint8_t*)0x7fff001fecc4 = t325;
    *(uint8_t*)0x7fff001fecc3 = t326;
    *(uint8_t*)0x7fff001fecc2 = t327;
    *(uint8_t*)0x7fff001fecc1 = t328;
    *(uint64_t*)0x7fff001fecc0 = v3474;

    // 0x14183a401: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3688;

    // 0x14183a40c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3706;

    // 0x14183a416: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3719;

    // 0x14183a434: movzx edi, dil
    *(bytes<0>*)<sym> = t329;
    *(bytes<0>*)<sym> = t330;

    // 0x14183a43b: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t331;
    *(uint8_t*)0x7fff001fec9e = t332;
    *(uint8_t*)0x7fff001fec9d = t333;
    *(uint8_t*)0x7fff001fec9c = t334;
    *(uint8_t*)0x7fff001fec9b = t335;
    *(uint8_t*)0x7fff001fec9a = t336;
    *(uint8_t*)0x7fff001fec99 = t337;
    *(uint64_t*)0x7fff001fec98 = v3780;

    // 0x14183a46a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x5d;
    *(uint8_t*)0x7fff001fed86 = 0x2;
    *(uint8_t*)0x7fff001fed85 = 0x77;
    *(uint8_t*)0x7fff001fed84 = 0x3a;
    *(uint8_t*)0x7fff001fed83 = 0x53;
    *(uint8_t*)0x7fff001fed82 = 0x1c;
    *(uint8_t*)0x7fff001fed81 = 0x78;
    *(uint64_t*)0x7fff001fed80 = v3374;

    // 0x14183a493: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3866;

    // 0x14183a4d4: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xf0;
    *(uint64_t*)0x7fff001feca0 = v3935;

    // 0x14183a4ff: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0xfe;
    *(uint8_t*)0x7fff001fec96 = 0xc2;
    *(uint8_t*)0x7fff001fec95 = 0x97;
    *(uint8_t*)0x7fff001fec94 = 0x52;
    *(uint8_t*)0x7fff001fec93 = 0x2;
    *(uint8_t*)0x7fff001fec92 = 0xdf;
    *(uint8_t*)0x7fff001fec91 = 0xcc;
    *(uint64_t*)0x7fff001fec90 = v3994;

    // 0x14183a515: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4013;

    // 0x14183a52e: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t338;
    *(uint8_t*)0x7fff001fec8e = t339;
    *(uint8_t*)0x7fff001fec8d = t340;
    *(uint8_t*)0x7fff001fec8c = t341;
    *(uint8_t*)0x7fff001fec8b = t342;
    *(uint8_t*)0x7fff001fec8a = t343;
    *(uint8_t*)0x7fff001fec89 = t344;
    *(uint64_t*)0x7fff001fec88 = v4051;

    // 0x14183a54a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4079;

    // 0x14183a56f: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v4125;

    // 0x14183a589: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4115;

    // 0x14183a5bd: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183a5c6: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183a5cf: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14183a5d7: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14183a5fd: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183a616: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183a661: cmp qword ptr [rbp - 0x18], rdx
    *(bytes<0>*)<sym> = v4079;

    // 0x14183a668: cmp rcx, rdx
    *(bytes<0>*)<sym> = v4143;

    // 0x14183a670: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v4513;

    // 0x14183a68f: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183a6a1: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183a6b8: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x9b;
    *(uint8_t*)0x7fff001feccb = 0x3e;
    *(uint8_t*)0x7fff001fecca = 0xaf;
    *(uint8_t*)0x7fff001fecc9 = 0xcd;
    *(uint64_t*)0x7fff001fecc8 = v4638;

    // 0x14183a708: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183a713: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183a720: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183a72f: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183a768: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0xaf;
    *(uint8_t*)0x7fff001fed0e = 0x80;
    *(uint8_t*)0x7fff001fed0d = 0x68;
    *(uint8_t*)0x7fff001fed0c = 0x9b;
    *(uint8_t*)0x7fff001fed0b = 0x3e;
    *(uint8_t*)0x7fff001fed0a = 0xaf;
    *(uint8_t*)0x7fff001fed09 = 0xcd;
    *(uint64_t*)0x7fff001fed08 = v4881;

    // 0x14183a85e: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xaf;
    *(uint8_t*)0x7fff001fed16 = 0x80;
    *(uint8_t*)0x7fff001fed15 = 0x68;
    *(uint8_t*)0x7fff001fed14 = 0x9b;
    *(uint8_t*)0x7fff001fed13 = 0x3e;
    *(uint8_t*)0x7fff001fed12 = 0xaf;
    *(uint8_t*)0x7fff001fed11 = 0xcd;
    *(uint64_t*)0x7fff001fed10 = v5180;

    // 0x14183a868: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t345;
    *(uint8_t*)0x7fff001fecb6 = t346;
    *(uint8_t*)0x7fff001fecb5 = t347;
    *(uint8_t*)0x7fff001fecb4 = t348;
    *(uint8_t*)0x7fff001fecb3 = t349;
    *(uint8_t*)0x7fff001fecb2 = t350;
    *(uint8_t*)0x7fff001fecb1 = t351;
    *(uint64_t*)0x7fff001fecb0 = v5199;

    // 0x14183a8bf: cmp r10, rax
    *(bytes<0>*)<sym> = t352;

    // 0x14183a8c9: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x5f;
    *(uint8_t*)0x7fff001fedee = 0xfe;
    *(uint8_t*)0x7fff001feded = 0xf9;
    *(uint8_t*)0x7fff001fedec = 0x8c;
    *(uint8_t*)0x7fff001fedeb = 0xbf;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x24;
    *(uint64_t*)0x7fff001fede8 = v5320;

    // 0x14183a8d1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t353;
    *(uint8_t*)0x7fff001fed4e = t354;
    *(uint8_t*)0x7fff001fed4d = t355;
    *(uint8_t*)0x7fff001fed4c = t356;
    *(uint8_t*)0x7fff001fed4b = t357;
    *(uint8_t*)0x7fff001fed4a = t358;
    *(uint8_t*)0x7fff001fed49 = t359;
    *(uint64_t*)0x7fff001fed48 = v5333;

    // 0x14183a8dc: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t360;
    *(uint8_t*)0x7fff001fee26 = t361;
    *(uint8_t*)0x7fff001fee25 = t362;
    *(uint8_t*)0x7fff001fee24 = t363;
    *(uint8_t*)0x7fff001fee23 = t364;
    *(uint8_t*)0x7fff001fee22 = t365;
    *(uint8_t*)0x7fff001fee21 = t366;
    *(uint64_t*)0x7fff001fee20 = v5346;

    // 0x14183a8e4: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v5359;

    // 0x14183a8f2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t367;
    *(uint8_t*)0x7fff001fed1e = t368;
    *(uint8_t*)0x7fff001fed1d = t369;
    *(uint8_t*)0x7fff001fed1c = t370;
    *(uint8_t*)0x7fff001fed1b = t371;
    *(uint8_t*)0x7fff001fed1a = t372;
    *(uint8_t*)0x7fff001fed19 = t373;
    *(uint64_t*)0x7fff001fed18 = v5372;

    // 0x14183a900: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t374;
    *(uint8_t*)0x7fff001fed06 = t375;
    *(uint8_t*)0x7fff001fed05 = t376;
    *(uint8_t*)0x7fff001fed04 = t377;
    *(uint8_t*)0x7fff001fed03 = t378;
    *(uint8_t*)0x7fff001fed02 = t379;
    *(uint8_t*)0x7fff001fed01 = t380;
    *(uint64_t*)0x7fff001fed00 = v5385;

    // 0x14183a90e: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t381;
    *(uint8_t*)0x7fff001fecee = t382;
    *(uint8_t*)0x7fff001feced = t383;
    *(uint8_t*)0x7fff001fecec = t384;
    *(uint8_t*)0x7fff001feceb = t385;
    *(uint8_t*)0x7fff001fecea = t386;
    *(uint8_t*)0x7fff001fece9 = t387;
    *(uint64_t*)0x7fff001fece8 = v5398;

    // 0x14183a91c: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t388;
    *(uint8_t*)0x7fff001fed46 = t389;
    *(uint8_t*)0x7fff001fed45 = t390;
    *(uint8_t*)0x7fff001fed44 = t391;
    *(uint8_t*)0x7fff001fed43 = t392;
    *(uint8_t*)0x7fff001fed42 = t393;
    *(uint8_t*)0x7fff001fed41 = t394;
    *(uint64_t*)0x7fff001fed40 = v5411;

    // 0x14183a92a: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5424;

    // 0x14183a938: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5437;

    // 0x14183a946: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t395;
    *(uint8_t*)0x7fff001fecae = t396;
    *(uint8_t*)0x7fff001fecad = t397;
    *(uint8_t*)0x7fff001fecac = t398;
    *(uint8_t*)0x7fff001fecab = t399;
    *(uint8_t*)0x7fff001fecaa = t400;
    *(uint8_t*)0x7fff001feca9 = t401;
    *(uint64_t*)0x7fff001feca8 = v5450;

    // 0x14183a954: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x5b;
    *(uint8_t*)0x7fff001fecf6 = 0xdf;
    *(uint8_t*)0x7fff001fecf5 = 0xfd;
    *(uint8_t*)0x7fff001fecf4 = 0x47;
    *(uint8_t*)0x7fff001fecf3 = 0x45;
    *(uint8_t*)0x7fff001fecf2 = 0x9a;
    *(uint8_t*)0x7fff001fecf1 = 0xb0;
    *(uint64_t*)0x7fff001fecf0 = v5463;

    // 0x14183a998: and edi, edx
    *(bytes<0>*)<sym> = t402;

    // 0x14183a99a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t403;
    *(uint8_t*)0x7fff001fee0e = t404;
    *(uint8_t*)0x7fff001fee0d = t405;
    *(uint8_t*)0x7fff001fee0c = t406;
    *(uint8_t*)0x7fff001fee0b = t407;
    *(uint8_t*)0x7fff001fee0a = t408;
    *(uint8_t*)0x7fff001fee09 = t409;
    *(uint64_t*)0x7fff001fee08 = v5527;

    // 0x14183a9dd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5615;

    // 0x14183aa04: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9ccff0ccbb9521c3;

    // 0x14183aa0b: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5678;

    // 0x14183aa15: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5691;

    // 0x14183aa57: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x660db048cf327c8d;

    // 0x14183aa5d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5781;

    // 0x14183aa68: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14183aab3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x885aaeb0d7e73052;

    // 0x14183aaba: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5898;

    // 0x14183aac8: mov dword ptr [rbp - 0xa4], edi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14183aafd: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x75;
    *(uint8_t*)0x7fff001fecfe = 0x7e;
    *(uint8_t*)0x7fff001fecfd = 0xaf;
    *(uint8_t*)0x7fff001fecfc = 0x3c;
    *(uint8_t*)0x7fff001fecfb = 0xb1;
    *(uint8_t*)0x7fff001fecfa = 0x9c;
    *(uint8_t*)0x7fff001fecf9 = 0x12;
    *(uint64_t*)0x7fff001fecf8 = v5973;

    // 0x14183ab5c: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6092;

    // 0x14183ab90: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t410;
    *(uint8_t*)0x7fff001fede6 = t411;
    *(uint8_t*)0x7fff001fede5 = t412;
    *(uint8_t*)0x7fff001fede4 = t413;
    *(uint8_t*)0x7fff001fede3 = t414;
    *(uint8_t*)0x7fff001fede2 = t415;
    *(uint8_t*)0x7fff001fede1 = t416;
    *(uint64_t*)0x7fff001fede0 = v6156;

    // 0x14183abe1: mov ecx, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x14183ac46: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t418;
    *(uint8_t*)0x7fff001fee16 = t419;
    *(uint8_t*)0x7fff001fee15 = t420;
    *(uint8_t*)0x7fff001fee14 = t421;
    *(uint8_t*)0x7fff001fee13 = t422;
    *(uint8_t*)0x7fff001fee12 = t423;
    *(uint8_t*)0x7fff001fee11 = t424;
    *(uint64_t*)0x7fff001fee10 = v6376;

    // 0x14183accb: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6032;

    // 0x14183ace2: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6274;

    // 0x14183ace9: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6072;

    // 0x14183acf3: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6617;

    // 0x14183ad20: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6681;

    // 0x14183ad33: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6706;

    // 0x14183ad51: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v6760;

    // 0x14183adfc: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x14183ae10: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6960;

    // 0x14183ae27: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x14183ae34: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x14183ae52: mov qword ptr [rsi + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v7044;

    // 0x14183ae58: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x14183ae63: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t432;
    *(uint8_t*)0x7fff001fee46 = t433;
    *(uint8_t*)0x7fff001fee45 = t434;
    *(uint8_t*)0x7fff001fee44 = t435;
    *(uint8_t*)0x7fff001fee43 = t436;
    *(uint8_t*)0x7fff001fee42 = t437;
    *(uint8_t*)0x7fff001fee41 = t438;
    *(uint64_t*)0x7fff001fee40 = v7074;

    // 0x14183ae66: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
    *(uint64_t*)0x7fff001fee48 = v6659;

    // 0x14183ae6e: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t446;
    *(uint8_t*)0x7fff001fee76 = t447;
    *(uint8_t*)0x7fff001fee75 = t448;
    *(uint8_t*)0x7fff001fee74 = t449;
    *(uint8_t*)0x7fff001fee73 = t450;
    *(uint8_t*)0x7fff001fee72 = t451;
    *(uint8_t*)0x7fff001fee71 = t452;
    *(uint64_t*)0x7fff001fee70 = v7098;

    // 0x14183ae72: mov qword ptr [rcx + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6820;

    // 0x14183ae76: mov qword ptr [rcx + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t453;
    *(uint8_t*)0x7fff001feeee = t454;
    *(uint8_t*)0x7fff001feeed = t455;
    *(uint8_t*)0x7fff001feeec = t456;
    *(uint8_t*)0x7fff001feeeb = t457;
    *(uint8_t*)0x7fff001feeea = t458;
    *(uint8_t*)0x7fff001feee9 = t459;
    *(uint64_t*)0x7fff001feee8 = v6840;

    // 0x14183aeab: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t460;
    *(uint8_t*)0x7fff001fef2e = t461;
    *(uint8_t*)0x7fff001fef2d = t462;
    *(uint8_t*)0x7fff001fef2c = t463;
    *(uint8_t*)0x7fff001fef2b = t464;
    *(uint8_t*)0x7fff001fef2a = t465;
    *(uint8_t*)0x7fff001fef29 = t466;
    *(uint64_t*)0x7fff001fef28 = v7188;

    // 0x14183af68: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t467;
    *(uint8_t*)0x7fff001fef36 = t468;
    *(uint8_t*)0x7fff001fef35 = t469;
    *(uint8_t*)0x7fff001fef34 = t470;
    *(uint8_t*)0x7fff001fef33 = t471;
    *(uint8_t*)0x7fff001fef32 = t472;
    *(uint8_t*)0x7fff001fef31 = t473;
    *(uint64_t*)0x7fff001fef30 = v7397;

    // 0x14183af70: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t474;
    *(uint8_t*)0x7fff001fef3e = t475;
    *(uint8_t*)0x7fff001fef3d = t476;
    *(uint8_t*)0x7fff001fef3c = t477;
    *(uint8_t*)0x7fff001fef3b = t478;
    *(uint8_t*)0x7fff001fef3a = t479;
    *(uint8_t*)0x7fff001fef39 = t480;
    *(uint64_t*)0x7fff001fef38 = v7354;

    // 0x14183b006: or r11d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x14183b06c: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t482;
    *(uint8_t*)0x7fff001fef46 = t483;
    *(uint8_t*)0x7fff001fef45 = t484;
    *(uint8_t*)0x7fff001fef44 = t485;
    *(uint8_t*)0x7fff001fef43 = t486;
    *(uint8_t*)0x7fff001fef42 = t487;
    *(uint8_t*)0x7fff001fef41 = t488;
    *(uint64_t*)0x7fff001fef40 = v7443;

    // 0x14183b0a9: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t489;
    *(uint8_t*)0x7fff001fef66 = t490;
    *(uint8_t*)0x7fff001fef65 = t491;
    *(uint8_t*)0x7fff001fef64 = t492;
    *(uint8_t*)0x7fff001fef63 = t493;
    *(uint8_t*)0x7fff001fef62 = t494;
    *(uint8_t*)0x7fff001fef61 = t495;
    *(uint64_t*)0x7fff001fef60 = v7751;

    // 0x14183b0b1: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7735;

    // 0x14183b0b9: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7743;

    // 0x14183b16d: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t496;
    *(uint8_t*)0x7fff001fefb6 = t497;
    *(uint8_t*)0x7fff001fefb5 = t498;
    *(uint8_t*)0x7fff001fefb4 = t499;
    *(uint8_t*)0x7fff001fefb3 = t500;
    *(uint8_t*)0x7fff001fefb2 = t501;
    *(uint8_t*)0x7fff001fefb1 = t502;
    *(uint64_t*)0x7fff001fefb0 = v7935;

    // 0x14183b1c3: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t503;
    *(uint8_t*)0x7fff001fefde = t504;
    *(uint8_t*)0x7fff001fefdd = t505;
    *(uint8_t*)0x7fff001fefdc = t506;
    *(uint8_t*)0x7fff001fefdb = t507;
    *(uint8_t*)0x7fff001fefda = t508;
    *(uint8_t*)0x7fff001fefd9 = t509;
    *(uint64_t*)0x7fff001fefd8 = v8036;

    // 0x1403fa614: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1403fa619;

    // 0x1403fa621: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1403fa625;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t510;
    *(uint8_t*)0xaf80689b3eafcd1d = t510;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t511;
    *(uint8_t*)0xaf80689b3eafcd1d = t511;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t512;
    *(uint8_t*)0xaf80689b3eafcd1d = t512;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t513;
    *(uint8_t*)0xaf80689b3eafcd1d = t513;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t514;
    *(uint8_t*)0xaf80689b3eafcd1d = t514;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t515;
    *(uint8_t*)0xaf80689b3eafcd1d = t515;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t516;
    *(uint8_t*)0xaf80689b3eafcd1d = t516;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t517;
    *(uint8_t*)0xaf80689b3eafcd1d = t517;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t518;
    *(uint8_t*)0xaf80689b3eafcd1d = t518;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t519;
    *(uint8_t*)0xaf80689b3eafcd1d = t519;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t520;
    *(uint8_t*)0xaf80689b3eafcd1d = t520;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t521;
    *(uint8_t*)0xaf80689b3eafcd1d = t521;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t522;
    *(uint8_t*)0xaf80689b3eafcd1d = t522;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t523;
    *(uint8_t*)0xaf80689b3eafcd1d = t523;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t524;
    *(uint8_t*)0xaf80689b3eafcd1d = t524;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t525;
    *(uint8_t*)0xaf80689b3eafcd1d = t525;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t526;
    *(uint8_t*)0xaf80689b3eafcd1d = t526;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t527;
    *(uint8_t*)0xaf80689b3eafcd1d = t527;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t528;
    *(uint8_t*)0xaf80689b3eafcd1d = t528;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t529;
    *(uint8_t*)0xaf80689b3eafcd1d = t529;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t530;
    *(uint8_t*)0xaf80689b3eafcd1d = t530;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t531;
    *(uint8_t*)0xaf80689b3eafcd1d = t531;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t532;
    *(uint8_t*)0xaf80689b3eafcd1d = t532;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t533;
    *(uint8_t*)0xaf80689b3eafcd1d = t533;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t534;
    *(uint8_t*)0xaf80689b3eafcd1d = t534;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t535;
    *(uint8_t*)0xaf80689b3eafcd1d = t535;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t536;
    *(uint8_t*)0xaf80689b3eafcd1d = t536;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t537;
    *(uint8_t*)0xaf80689b3eafcd1d = t537;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t538;
    *(uint8_t*)0xaf80689b3eafcd1d = t538;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t539;
    *(uint8_t*)0xaf80689b3eafcd1d = t539;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t540;
    *(uint8_t*)0xaf80689b3eafcd1d = t540;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t541;
    *(uint8_t*)0xaf80689b3eafcd1d = t541;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t542;
    *(uint8_t*)0xaf80689b3eafcd1d = t542;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t543;
    *(uint8_t*)0xaf80689b3eafcd1d = t543;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t544;
    *(uint8_t*)0xaf80689b3eafcd1d = t544;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t545;
    *(uint8_t*)0xaf80689b3eafcd1d = t545;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t546;
    *(uint8_t*)0xaf80689b3eafcd1d = t546;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t547;
    *(uint8_t*)0xaf80689b3eafcd1d = t547;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t548;
    *(uint8_t*)0xaf80689b3eafcd1d = t548;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t549;
    *(uint8_t*)0xaf80689b3eafcd1d = t549;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t550;
    *(uint8_t*)0xaf80689b3eafcd1d = t550;

    // 0xaf80689b3eafcd6f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t551;
    *(uint8_t*)0xaf80689b3eafcd1d = t551;

    // 0xaf80689b3eafcd71: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t552;
    *(uint8_t*)0xaf80689b3eafcd1d = t552;
```
